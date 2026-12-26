import json
import unittest
from datetime import datetime, timedelta, timezone

from prototype.vk_monitor import (
    DAILY_PRODUCTION_CAP,
    Portfolio,
    VKAPIError,
    VKReader,
    VKRequestBudgetExceeded,
    TriageUnavailable,
    candidate_id,
    collect_wall,
    deterministic_post_prefilter,
    high_confidence_comment_candidate,
    parse_opencode_json_events,
    validate_opencode_triage,
    discover_one_page,
    mark_unknown,
    rank_candidates,
    run_preview_cycle,
    sample_profile,
    sync_comment_replies,
    select_sequential_wall_sample,
    should_request_visual_review,
    accept_visual_triage_refinement,
)


class VKMonitorTests(unittest.TestCase):

    def test_prefilter_keeps_implicit_local_context_without_region_keywords(self):
        post = {
            "id": 901,
            "text": "Сегодня опять прошёл по знакомому двору. Дом изменился, а жители по-прежнему узнают друг друга.",
        }
        result = deterministic_post_prefilter(post, source_context="Публичный профиль местного автора")
        self.assertTrue(result["send_to_opencode"])
        self.assertEqual(result["bucket"], "contextual_review")

    def test_visual_refinement_requires_a_specific_high_confidence_anchor(self):
        initial = {
            "decision": "maybe", "history_relevance": "plausible",
            "regional_relevance": "explicit", "historical_anchor": "plausible",
            "commentability": "medium", "media_unverified": True,
        }
        vague = {
            **initial, "decision": "keep", "history_relevance": "strong",
            "historical_anchor": "strong", "media_unverified": False,
            "visual_anchor": "старое здание", "visual_observation": "На фото виден старый фасад.",
            "visual_anchor_confidence": "low",
        }
        self.assertEqual(accept_visual_triage_refinement(initial, vague), initial)
        concrete_but_not_visible = {
            **vague, "visual_anchor": "Кирха Побетена",
            "visual_observation": "На фото видна кирха Побетена с узнаваемой башней и читаемой табличкой.",
            "visual_anchor_confidence": "high", "media_unverified": True,
        }
        self.assertEqual(
            accept_visual_triage_refinement(initial, concrete_but_not_visible), initial
        )
        verified_medium = {**concrete_but_not_visible, "media_unverified": False}
        self.assertEqual(
            accept_visual_triage_refinement(initial, verified_medium), initial
        )
        verified = {**verified_medium, "commentability": "high"}
        accepted = accept_visual_triage_refinement(initial, verified)
        self.assertEqual(accepted["decision"], "keep")
        self.assertEqual(accepted["visual_anchor"], "Кирха Побетена")

    def test_prefilter_does_not_hard_drop_commercial_posts(self):
        post = {"id": 902, "text": "Скидка 20%, доставка по городу. Заказывайте, пишите в личные сообщения!"}
        result = deterministic_post_prefilter(post)
        self.assertTrue(result["send_to_opencode"])
        self.assertEqual(result["bucket"], "commercial_review")
        self.assertIn("commercial_promotion_marker", result["signals"])

    def test_prefilter_keeps_history_related_offer_even_if_it_is_commercial(self):
        post = {"id": 903, "text": "Экскурсия по бывшим немецким кварталам. Билет 900 рублей, записывайтесь!"}
        result = deterministic_post_prefilter(post)
        self.assertTrue(result["send_to_opencode"])

    def test_prefilter_drops_media_only_post_without_textual_anchor(self):
        post = {"id": 904, "text": "", "attachments": [{"type": "photo", "photo": {"id": 7}}]}
        result = deterministic_post_prefilter(post, source_context="локальный гид Калининградской области")
        self.assertFalse(result["send_to_opencode"])
        self.assertEqual(result["bucket"], "media_only_without_textual_anchor")
        self.assertTrue(result["media_unverified"])

    def test_prefilter_keeps_media_post_when_vk_supplies_historical_attachment_text(self):
        post = {
            "id": 905, "text": "",
            "attachments": [{"type": "photo", "photo": {"description": "Кирха XIV века в Романово"}}],
        }
        result = deterministic_post_prefilter(post, source_context="гид Калининградской области")
        self.assertTrue(result["send_to_opencode"])
        self.assertIn("history_or_memory_marker", result["signals"])

    def test_prefilter_uses_text_from_vk_repost_as_historical_context(self):
        post = {
            "id": 906,
            "text": "Ещё один исторический объект области обретает новую жизнь.",
            "copy_history": [{
                "owner_id": -190663987, "id": 9711, "date": 1790000000,
                "text": "Кирха Побетена в Романово, построенная в XIV веке, получила новую кровлю; сохранены старинные росписи.",
                "attachments": [{"type": "photo", "photo": {"id": 8}}],
            }],
        }
        result = deterministic_post_prefilter(post, source_context="Сергей Привалов, гид Калининград")
        self.assertTrue(result["send_to_opencode"])
        self.assertIn("reposted_textual_context", result["signals"])
        self.assertIn("history_or_memory_marker", result["signals"])

    def test_candidate_persistence_keeps_original_repost_text_and_provenance(self):
        store = Portfolio()
        store.add_source(-43714477, "Сергей Привалов")
        post = {
            "id": 1175, "date": 1790000000,
            "text": "Ещё один исторический объект области обретает новую жизнь.",
            "copy_history": [{
                "owner_id": -190663987, "id": 9711, "date": 1789990000,
                "text": "Кирха Побетена в Романово — кирха XIV века; сохранились остатки старинных росписей.",
            }],
        }
        store.save_wall_page(-43714477, [post])
        row = store.db.execute("SELECT text FROM posts WHERE owner_id=? AND post_id=?", (-43714477, 1175)).fetchone()
        self.assertIn("Ещё один исторический объект", row["text"])
        self.assertIn("Кирха Побетена", row["text"])
        self.assertIn("wall-190663987_9711", row["text"])
        store.close()

    def test_visual_review_requires_textual_history_context_and_actual_photo(self):
        triage = {
            "decision": "maybe", "history_relevance": "plausible",
            "regional_relevance": "explicit", "historical_anchor": "plausible",
            "commentability": "medium", "media_unverified": True,
            "visual_review": "identify_site",
        }
        post = {
            "id": 907,
            "text": "Экскурсия по Правдинску и Железнодорожному: посмотрим средневековые кирхи и поговорим об истории малых городов области.",
            "attachments": [{"type": "photo", "photo": {"sizes": [{"url": "https://sun9-1.userapi.com/photo.jpg"}]}}],
        }
        self.assertTrue(should_request_visual_review(post, triage))
        self.assertFalse(should_request_visual_review({**post, "text": ""}, triage))
        self.assertFalse(should_request_visual_review({
            **post, "attachments": [{"type": "video", "video": {"id": 9}}],
        }, triage))
        self.assertFalse(should_request_visual_review(post, {**triage, "visual_review": "none"}))
        self.assertFalse(should_request_visual_review(post, {**triage, "history_relevance": "none"}))
        self.assertFalse(should_request_visual_review(post, {**triage, "historical_anchor": "uncertain"}))
        self.assertFalse(should_request_visual_review(post, {**triage, "commentability": "low"}))
        self.assertFalse(should_request_visual_review(post, {**triage, "social_fit": "intrusive"}))

    def test_shortlist_gate_always_enforces_strict_ur025_with_supported_rkb(self):
        base = {
            "decision": "keep", "history_relevance": "strong",
            "regional_relevance": "explicit", "historical_anchor": "strong",
            "commentability": "high", "media_unverified": False,
        }
        self.assertTrue(high_confidence_comment_candidate(base))
        self.assertFalse(high_confidence_comment_candidate({**base, "historical_anchor": "plausible"}))
        self.assertFalse(high_confidence_comment_candidate({**base, "commentability": "medium"}))
        self.assertFalse(high_confidence_comment_candidate({**base, "media_unverified": True}))
        self.assertFalse(high_confidence_comment_candidate({**base, "decision": "maybe"}))
        self.assertFalse(high_confidence_comment_candidate({**base, "history_relevance": "plausible"}))
        self.assertFalse(high_confidence_comment_candidate({**base, "social_fit": "intrusive"}))
        self.assertTrue(high_confidence_comment_candidate({**base, "social_fit": "sensitive"}))
        self.assertTrue(high_confidence_comment_candidate({**base, "social_fit": "appropriate"}))
        supported = {
            **base,
            "rkb_screening": {"status": "supported", "basis": "supported",
                "supporting_passage_ids": ["passage-1"], "anchor_strength": "strong", "commentability": "high"},
        }
        self.assertTrue(high_confidence_comment_candidate(supported))
        supported_maybe = {
            **supported, "decision": "maybe", "history_relevance": "plausible",
            "historical_anchor": "none", "commentability": "medium",
        }
        self.assertFalse(high_confidence_comment_candidate(supported_maybe))
        self.assertFalse(high_confidence_comment_candidate({**supported_maybe, "social_fit": "intrusive"}))
        for status in ("partial", "not_found_in_checked_queries", "not_searchable"):
            self.assertFalse(high_confidence_comment_candidate({**base, "rkb_screening": {"status": status}}))
        self.assertTrue(high_confidence_comment_candidate({**base, "rkb_screening": {"status": "unavailable"}}))

    def test_prefilter_does_not_use_source_name_as_historical_evidence(self):
        post = {"id": 914, "text": "Рил Кёниг. Ратсхоф", "attachments": [{"type": "photo", "photo": {"id": 1}}]}
        result = deterministic_post_prefilter(
            post, source_context="Калининградская область — локальный гид по Кёнигсбергу"
        )
        self.assertTrue(result["send_to_opencode"])
        self.assertNotIn("history_or_memory_marker", result["signals"])
        self.assertIn("source_context_locality_hint", result["signals"])
        self.assertIn("media_content_unverified", result["signals"])

    def test_prefilter_marks_regional_settlement_history_as_historical(self):
        post = {
            "id": 916,
            "text": "Выставка о жизни первых переселенцев Калининградской области отправилась в Славск.",
        }
        result = deterministic_post_prefilter(post)
        self.assertTrue(result["send_to_opencode"])
        self.assertIn("history_or_memory_marker", result["signals"])
        self.assertIn("regional_marker", result["signals"])

    def test_prefilter_keeps_short_local_heritage_news_for_opencode(self):
        post = {"id": 915, "text": "На Литовском валу снесли старый Дом пожарных в Кёнигсберге."}
        result = deterministic_post_prefilter(post, source_context="guide_registry; Калининградская область")
        self.assertTrue(result["send_to_opencode"])
        self.assertIn("history_or_memory_marker", result["signals"])

    def test_reader_waits_with_injected_jitter_before_each_request(self):
        delays, calls = [], []
        reader = VKReader(
            "fixture",
            transport=lambda method, params: calls.append(method) or {"response": {"count": 0, "items": []}},
            request_delay_range=(2.0, 4.0),
            sleep_fn=delays.append,
            uniform_fn=lambda low, high: 3.25,
        )
        reader.wall(-10, count=1)
        reader.wall(-10, count=1)
        self.assertEqual(delays, [3.25, 3.25])
        self.assertEqual(reader.request_count, 2)
        self.assertEqual(calls, ["wall.get", "wall.get"])

    def test_reader_stops_without_retry_after_vk_flood_control(self):
        calls = []
        def transport(method, params):
            calls.append(method)
            return {"error": {"error_code": 9, "error_msg": "Flood control"}}
        reader = VKReader("dedicated-session", fallback_tokens=["must-not-be-used"], transport=transport)
        with self.assertRaises(VKAPIError) as raised:
            reader.wall(-10, count=1)
        self.assertEqual(raised.exception.code, 9)
        self.assertTrue(reader.rate_limited)
        with self.assertRaises(VKAPIError):
            reader.wall(-10, count=1)
        self.assertEqual(calls, ["wall.get"])
        self.assertEqual(reader.request_count, 1)

    def test_reader_stops_when_per_run_request_budget_is_exhausted(self):
        calls = []
        reader = VKReader(
            "fixture",
            transport=lambda method, params: calls.append(method) or {"response": {"count": 0, "items": []}},
            max_requests=1,
        )
        reader.wall(-10, count=1)
        with self.assertRaises(VKRequestBudgetExceeded):
            reader.wall(-10, count=1)
        self.assertEqual(calls, ["wall.get"])
        self.assertEqual(reader.request_count, 1)

    def test_wall_posts_by_ids_uses_read_only_owner_scoped_vk_method(self):
        calls=[]
        posts=[{"owner_id":-10,"id":1500,"date":100,"text":"Stored post"},{"owner_id":-10,"id":1501,"date":99,"text":"Another post"}]
        def transport(method,params):
            calls.append((method,dict(params)))
            return {"response":posts}
        reader=VKReader("fixture",transport=transport)
        self.assertEqual(reader.wall_posts_by_ids(-10,[1500,1501,1500]),posts)
        self.assertEqual(calls,[("wall.getById",{"posts":"-10_1500,-10_1501"})])
        self.assertEqual(reader.request_count,1)
        for invalid in ([True],[0]):
            with self.assertRaises(ValueError): reader.wall_posts_by_ids(-10,invalid)
        with self.assertRaises(ValueError): reader.wall_posts_by_ids(0,[1500])
        self.assertEqual(len(calls),1)

    def test_wall_posts_by_ids_rejects_cross_owner_or_unrequested_results(self):
        reader=VKReader("fixture",transport=lambda method,params:{"response":[{"owner_id":11,"id":1500,"date":100,"text":"Wrong owner"}]})
        with self.assertRaises(VKAPIError): reader.wall_posts_by_ids(-10,[1500])

    def test_subscriptions_discovery_normalizes_profiles_and_communities(self):
        def transport(method, params):
            self.assertEqual(method, "users.getSubscriptions")
            self.assertEqual(params["extended"], 1)
            return {"response": {"count": 3, "items": [
                {"id": 101, "type": "profile", "first_name": "A"},
                {"id": 202, "type": "page", "name": "Local group"},
                {"id": 303, "type": "group", "name": "Another group"},
            ]}}
        reader = VKReader("fixture", transport=transport)
        page = reader.discovery_page(77, "subscriptions", offset=0, count=20)
        self.assertEqual([x["owner_id"] for x in page["items"]], [101, -202, -303])

    def test_discovery_registry_accepts_signed_profile_and_group_ids(self):
        store = Portfolio()
        store.save_discovery_page(-10, "members", offset=0, total=2, user_ids=[22, -33], scanned=2)
        self.assertEqual([x["user_id"] for x in store.pending_profiles(10)], [-33, 22])
        store.close()

    def test_discovered_group_sampling_keeps_text_only_in_memory(self):
        def transport(method, params):
            if method == "groups.getById":
                return {"response": {"groups": [{"id": 33, "name": "Local history group", "members_count": 500}]}}
            if method == "wall.get":
                return {"response": {"count": 1, "items": [{"id": 700, "date": 250, "text": "Historic group post"}]}}
            raise AssertionError(method)
        reader, store = VKReader("fixture", transport=transport), Portfolio()
        store.save_discovery_page(-10, "members", offset=0, total=1, user_ids=[-33], scanned=1)
        sampled = sample_profile(reader, store, -33, posts=1)
        self.assertEqual(sampled["status"], "sampled")
        self.assertEqual(sampled["sample"]["posts"][0]["text_sample"], "Historic group post")
        stored = store.profile_review_queue(1)[0]["sample"]
        self.assertNotIn("text_sample", stored["posts"][0])
        self.assertEqual(store.db.execute("SELECT COUNT(*) FROM posts").fetchone()[0], 0)
        store.assess_profile(-33, "included", "local heritage group")
        self.assertEqual(store.sources(10)[0]["owner_id"], -33)
        store.close()

    def test_opencode_ndjson_text_event_is_parsed_and_validated(self):
        import json
        answer = {
            "post_id": 905, "decision": "maybe", "history_relevance": "plausible",
            "regional_relevance": "implicit", "historical_anchor": "plausible",
            "commentability": "medium", "social_fit": "appropriate",
            "social_fit_reason": "Пост образовательный и приглашает к разговору об истории.",
            "media_unverified": False, "score": 54,
            "reason": "Местный контекст вероятен, хотя в тексте нет названия города.",
            "signals": ["implicit_local_context"],
        }
        raw = json.dumps({
            "type": "text",
            "part": {"type": "text", "text": json.dumps(answer, ensure_ascii=False)},
        })
        parsed = parse_opencode_json_events(raw)
        checked = validate_opencode_triage(parsed, expected_post_id=905)
        self.assertEqual(checked["decision"], "maybe")
        self.assertEqual(checked["regional_relevance"], "implicit")
        self.assertEqual(checked["social_fit"], "appropriate")
        self.assertTrue(checked["social_fit_reason"])

    def test_opencode_triage_rejects_invalid_social_fit(self):
        value = {
            "post_id": 905, "decision": "keep", "history_relevance": "strong",
            "regional_relevance": "explicit", "historical_anchor": "strong",
            "commentability": "high", "social_fit": "maybe",
            "social_fit_reason": "Неопределённое поле.",
            "media_unverified": False, "score": 90, "reason": "Историческая тема.",
        }
        with self.assertRaisesRegex(ValueError, "social_fit"):
            validate_opencode_triage(value, expected_post_id=905)

    def test_opencode_triage_rejects_mismatched_post_identity(self):
        with self.assertRaises(ValueError):
            validate_opencode_triage({
                "post_id": 999, "decision": "keep", "history_relevance": "strong",
                "regional_relevance": "explicit", "score": 90, "reason": "Historical topic",
            }, expected_post_id=906)

    def test_selected_post_persists_opencode_triage_with_original(self):
        store = Portfolio()
        store.add_source(-99, "Seed community", 1000)
        triage = {
            "deterministic_prefilter": {"send_to_opencode": True, "bucket": "contextual_review", "signals": []},
            "opencode": {
                "post_id": 907, "decision": "keep", "history_relevance": "strong",
                "regional_relevance": "implicit", "historical_anchor": "strong",
                "commentability": "high", "social_fit": "sensitive",
                "social_fit_reason": "Пост о восстановлении объекта наследия; уместность потребует осторожной проверки.",
                "media_unverified": False, "score": 91,
                "reason": "The local context is implied.", "signals": ["implicit_context"],
            },
            "opencode_cli_version": "2.6.4", "opencode_model": "opencode/big-pickle",
        }
        store.save_wall_page(-99, [{"id": 907, "date": 100, "text": "Original", "_rkb_triage": triage}])
        row = store.db.execute("SELECT triage_json FROM posts WHERE owner_id=-99 AND post_id=907").fetchone()
        self.assertIn('"decision": "keep"', row["triage_json"])
        store.enqueue_candidates()
        candidate = store.list_pending_candidates()[0]
        self.assertEqual(candidate["opencode_triage"]["opencode"]["decision"], "keep")
        store.close()

    def test_signed_owner_identity_covers_community_and_profile(self):
        self.assertEqual(candidate_id(-12, 34), "vk:-12:34")
        self.assertEqual(candidate_id(56, 78), "vk:56:78")

    def test_reader_refuses_all_write_methods(self):
        client = VKReader("fixture", transport=lambda *_: {"response": {}})
        with self.assertRaises(ValueError):
            client.call("wall.createComment", {"owner_id": 1})

    def test_community_accepts_current_vk_groups_envelope(self):
        def transport(method, params):
            self.assertEqual(method, "groups.getById")
            self.assertEqual(params["group_ids"], "eto_koenig")
            return {"response": {
                "groups": [{"id": 128773382, "name": "Это Кёниг, детка!", "screen_name": "eto_koenig"}],
                "profiles": [],
            }}
        reader = VKReader("fixture", transport=transport)
        group = reader.community("eto_koenig")
        self.assertEqual(group["id"], 128773382)
        self.assertEqual(group["screen_name"], "eto_koenig")

    def test_resolve_source_accepts_community_and_profile_screen_names(self):
        calls = []
        def transport(method, params):
            calls.append(method)
            if method == "utils.resolveScreenName" and params["screen_name"] == "eto_koenig":
                return {"response": {"type": "group", "object_id": 128773382}}
            if method == "utils.resolveScreenName" and params["screen_name"] == "test_profile":
                return {"response": {"type": "user", "object_id": 77}}
            if method == "groups.getById":
                return {"response": {"groups": [{"id": 128773382, "name": "Test group"}], "profiles": []}}
            if method == "users.get":
                return {"response": [{"id": 77, "first_name": "Test", "last_name": "Profile"}]}
            raise AssertionError(method)
        reader = VKReader("fixture", transport=transport)
        community = reader.resolve_source("eto_koenig")
        profile = reader.resolve_source("test_profile")
        self.assertEqual((community["type"], community["owner_id"]), ("group", -128773382))
        self.assertEqual((profile["type"], profile["owner_id"]), ("user", 77))
        self.assertEqual(reader.community(community["object_id"])["id"], 128773382)
        self.assertEqual(reader.profile(profile["object_id"])["id"], 77)
        self.assertEqual(calls, [
            "utils.resolveScreenName", "utils.resolveScreenName", "groups.getById", "users.get"
        ])

    def test_reader_includes_safe_vk_error_detail_for_diagnosis(self):
        reader = VKReader("fixture", transport=lambda *_: {"response": {"unexpected": True}})
        with self.assertRaises(VKAPIError) as raised:
            reader.community("eto_koenig")
        self.assertIn("unexpected response shape", str(raised.exception))

    def test_discovery_uses_public_lists_and_advances_by_scanned_rows(self):
        seen = []
        def transport(method, params):
            seen.append((method, dict(params)))
            if method == "groups.getMembers":
                if params["offset"] == 0:
                    return {"response": {"count": 5, "items": [1, 1, 2, 3]}}
                return {"response": {"count": 5, "items": [4]}}
            raise AssertionError(method)
        reader, store = VKReader("fixture", transport=transport), Portfolio()
        first = discover_one_page(reader, store, -99, "members", count=4)
        self.assertEqual(first["new_profiles"], [1, 2, 3])
        self.assertEqual(first["next_offset"], 4)
        second = discover_one_page(reader, store, -99, "members", count=4)
        self.assertEqual(second["new_profiles"], [4])
        self.assertEqual(second["status"], "complete")
        self.assertEqual(seen[1][1]["offset"], 4)
        store.close()

    def test_discovery_round_robin_visits_members_followers_friends_and_subscriptions(self):
        calls = []
        def transport(method, params):
            calls.append((method, dict(params)))
            if method == "groups.getMembers":
                return {"response": {"count": 1, "items": [101]}}
            if method == "users.getFollowers":
                return {"response": {"count": 1, "items": [104]}}
            if method == "friends.get":
                return {"response": {"count": 1, "items": [102]}}
            if method == "users.getSubscriptions":
                self.assertEqual(params["extended"], 1)
                return {"response": {"count": 1, "items": [
                    {"id": 103, "type": "profile", "first_name": "Discovered"}
                ]}}
            raise AssertionError((method, params))

        reader, store = VKReader("fixture", transport=transport), Portfolio()
        store.add_source(-10, "Community")
        store.add_source(20, "Personal profile")
        result = run_preview_cycle(
            reader, store, "balanced-discovery-run",
            wall_sources=0, discovery_pages=4, profile_samples=0,
            triage_post=lambda *_: {}, triage_source=lambda *_: {},
        )
        self.assertEqual(result["status"], "complete")
        self.assertEqual(result["metrics"]["discovery_pages"], 4)
        self.assertEqual(
            [method for method, _ in calls],
            ["groups.getMembers", "users.getFollowers", "friends.get", "users.getSubscriptions"],
        )
        self.assertEqual([row["user_id"] for row in store.pending_profiles(10)], [101, 104, 102, 103])
        store.close()

    def test_discovery_relation_cursor_rotates_across_single_page_runs_and_retries_interruptions(self):
        calls = []
        fail_next = [False]

        def transport(method, params):
            calls.append((method, dict(params)))
            if fail_next[0]:
                fail_next[0] = False
                return {"error": {"error_code": 6, "error_msg": "Too many requests"}}
            offset = params.get("offset", 0)
            if method == "groups.getMembers":
                return {"response": {"count": 100, "items": [1000 + offset]}}
            if method == "users.getFollowers":
                return {"response": {"count": 100, "items": [2000 + offset]}}
            if method == "friends.get":
                return {"response": {"count": 100, "items": [3000 + offset]}}
            if method == "users.getSubscriptions":
                return {"response": {"count": 100, "items": [
                    {"id": 4000 + offset, "type": "profile"},
                ]}}
            raise AssertionError((method, params))

        reader = VKReader("fixture", transport=transport)
        store = Portfolio()
        store.add_source(-10, "Community")
        store.add_source(20, "Personal profile")

        def run(run_id):
            return run_preview_cycle(
                reader, store, run_id,
                wall_sources=0, discovery_pages=1, profile_samples=0,
                triage_post=lambda *_: {}, triage_source=lambda *_: {},
            )

        expected_relations = [
            "groups.getMembers", "users.getFollowers",
            "friends.get", "users.getSubscriptions",
        ]
        for index, expected_method in enumerate(expected_relations):
            result = run(f"single-discovery-page-{index}")
            self.assertEqual(result["status"], "complete")
            self.assertEqual(calls[-1][0], expected_method)

        self.assertEqual(store.get_meta("discovery_last_relation"), "subscriptions")
        fail_next[0] = True
        limited = run("discovery-rate-limited")
        self.assertEqual(limited["status"], "partial")
        self.assertEqual(limited["metrics"]["stop_reason"], "vk_rate_limit_6")
        self.assertEqual(calls[-1][0], "groups.getMembers")
        self.assertEqual(store.get_meta("discovery_last_relation"), "subscriptions")

        # A fresh reader represents the next run. The same relation is selected again
        # because the interrupted attempt did not produce an accepted page result.
        reader = VKReader("fixture", transport=transport, max_requests=1)
        resumed = run("discovery-after-rate-limit")
        self.assertEqual(resumed["status"], "complete")
        self.assertEqual(calls[-1][0], "groups.getMembers")
        self.assertEqual(store.get_meta("discovery_last_relation"), "members")

        # Exhaust the next reader's own request budget before another page is accepted.
        budget_limited = run("discovery-budget-limited")
        self.assertEqual(budget_limited["status"], "partial")
        self.assertEqual(budget_limited["metrics"]["stop_reason"], "vk_request_budget_exhausted")
        self.assertEqual(store.get_meta("discovery_last_relation"), "members")

        reader = VKReader("fixture", transport=transport)
        next_result = run("discovery-after-budget")
        self.assertEqual(next_result["status"], "complete")
        self.assertEqual(calls[-1][0], "users.getFollowers")
        self.assertEqual(store.get_meta("discovery_last_relation"), "followers")
        store.close()

    def test_discovery_registry_keeps_every_root_relation_for_a_seen_profile(self):
        store = Portfolio()
        store.save_discovery_page(-10, "members", offset=0, total=1, user_ids=[22], scanned=1)
        store.save_discovery_page(77, "friends", offset=0, total=1, user_ids=[22], scanned=1)
        rows = store.db.execute(
            "SELECT root_id,relation FROM discovery_hits WHERE user_id=? ORDER BY root_id,relation",
            (22,),
        ).fetchall()
        self.assertEqual([(r["root_id"], r["relation"]) for r in rows], [(-10, "members"), (77, "friends")])
        self.assertEqual(len(store.pending_profiles()), 1)
        store.close()

    def test_private_discovery_list_is_marked_blocked_without_retries(self):
        calls = []
        def transport(method, params):
            calls.append(method)
            return {"error": {"error_code": 30, "error_msg": "private"}}
        reader, store = VKReader("fixture", transport=transport), Portfolio()
        self.assertEqual(discover_one_page(reader, store, 77, "friends")["status"], "blocked")
        self.assertEqual(discover_one_page(reader, store, 77, "friends")["status"], "blocked")
        self.assertEqual(calls, ["friends.get"])
        store.close()

    def test_pending_profile_samples_rotate_across_discovery_relations(self):
        store = Portfolio()
        for root, relation, first_id in (
            (-10, "members", -101),
            (20, "followers", 201),
            (21, "friends", 301),
            (22, "subscriptions", 401),
        ):
            store.save_discovery_page(
                root, relation, offset=0, total=2,
                user_ids=[first_id, first_id - 1], scanned=2,
            )
        first_batch = store.pending_profiles(4)
        self.assertEqual([x["relation"] for x in first_batch], [
            "members", "followers", "friends", "subscriptions",
        ])
        for row in first_batch:
            store.save_profile_sample(row["user_id"], {
                "user_id": row["user_id"], "title": "sample", "audience": 10, "posts": [],
            })
            store.assess_profile(row["user_id"], "review", "sample checked")
        second_batch = store.pending_profiles(4)
        self.assertEqual({x["relation"] for x in second_batch}, {
            "members", "followers", "friends", "subscriptions",
        })
        self.assertEqual(len({x["user_id"] for x in second_batch}), 4)
        self.assertEqual(store.pending_profiles(0), [])
        store.close()

    def test_profile_sample_is_small_and_waits_for_model_decision(self):
        def transport(method, params):
            if method == "users.get":
                return {"response": [{"id": 22, "first_name": "Test", "last_name": "Author", "counters": {"followers": 12000}}]}
            if method == "wall.get":
                return {"response": {"count": 500, "items": [{"id": 301, "date": 100, "text": "First public post text", "views": {"count": 500}}]}}
            raise AssertionError(method)
        reader, store = VKReader("fixture", transport=transport), Portfolio()
        store.save_discovery_page(-10, "members", offset=0, total=1, user_ids=[22], scanned=1)
        result = sample_profile(reader, store, 22, posts=1)
        self.assertEqual(result["status"], "sampled")
        self.assertEqual(result["sample"]["audience"], 12000)
        review = store.profile_review_queue()[0]
        self.assertEqual(len(store.profile_review_queue()), 1)
        self.assertEqual(review["sample"]["posts"][0]["text_length"], len("First public post text"))
        self.assertNotIn("text_sample", review["sample"]["posts"][0])
        self.assertEqual(store.db.execute("SELECT COUNT(*) FROM posts WHERE owner_id=22").fetchone()[0], 0)
        self.assertEqual(store.sources(), [])
        store.assess_profile(22, "included", "active public wall; relevant posts")
        self.assertEqual(store.sources()[0]["owner_id"], 22)
        store.close()

    def test_excluded_profile_drops_its_sampled_wall_posts(self):
        def transport(method, params):
            if method == "users.get":
                return {"response": [{"id": 22, "first_name": "Test", "last_name": "Author", "counters": {"followers": 12000}}]}
            if method == "wall.get":
                return {"response": {"count": 1, "items": [{"id": 301, "date": 100, "text": "Sample only"}]}}
            raise AssertionError(method)
        reader, store = VKReader("fixture", transport=transport), Portfolio()
        store.save_discovery_page(-10, "members", offset=0, total=1, user_ids=[22], scanned=1)
        sample_profile(reader, store, 22, posts=1)
        self.assertEqual(store.db.execute("SELECT COUNT(*) FROM posts WHERE owner_id=22").fetchone()[0], 0)
        store.assess_profile(22, "excluded", "not relevant to monitoring")
        self.assertEqual(store.db.execute("SELECT COUNT(*) FROM posts WHERE owner_id=22").fetchone()[0], 0)
        store.close()

    def test_run_receipt_metrics_separate_monitored_roster_and_crawler_growth(self):
        calls = []

        def transport(method, params):
            calls.append((method, dict(params)))
            if method == "wall.get":
                owner_id = int(params["owner_id"])
                if owner_id == 20:
                    return {"response": {"count": 0, "items": []}}
                return {"response": {"count": 1, "items": [
                    {"id": 100000 + abs(owner_id), "date": 500, "text": "Short public sample post"}
                ]}}
            if method == "users.getFollowers":
                return {"response": {"count": 1, "items": [101]}}
            if method == "friends.get":
                return {"response": {"count": 1, "items": [102]}}
            if method == "users.getSubscriptions":
                self.assertEqual(params["extended"], 1)
                return {"response": {"count": 2, "items": [
                    {"id": 103, "type": "profile", "first_name": "Candidate"},
                    {"id": 202, "type": "group", "name": "Candidate community"},
                ]}}
            if method == "users.get":
                return {"response": [{
                    "id": params["user_ids"], "first_name": "Candidate",
                    "last_name": "Profile", "counters": {"followers": 100},
                }]}
            if method == "groups.getById":
                return {"response": {"groups": [
                    {"id": params["group_ids"], "name": "Candidate community", "members_count": 200}
                ]}}
            raise AssertionError((method, params))

        reader, store = VKReader("fixture", transport=transport), Portfolio()
        store.add_source(20, "Monitored personal profile", 1000)
        result = run_preview_cycle(
            reader, store, "transparent-run-metrics",
            wall_sources=1, wall_pages=1, discovery_pages=3, profile_samples=4,
            posts_per_source=1,
            triage_post=lambda *_: self.fail("empty monitored wall must not invoke post triage"),
            triage_source=lambda sample: {
                "decision": "include", "reason": "public regional source"
            },
        )
        metrics = result["metrics"]
        self.assertEqual(metrics["monitored_communities_total"], 0)
        self.assertEqual(metrics["monitored_profiles_total"], 1)
        self.assertEqual(metrics["monitor_profiles_selected"], 1)
        self.assertEqual(metrics["monitor_profiles_scanned"], 1)
        self.assertEqual(metrics["monitor_communities_scanned"], 0)
        self.assertEqual(metrics["crawler_profile_root_pages_scanned"], 3)
        self.assertEqual(metrics["crawler_community_root_pages_scanned"], 0)
        self.assertEqual(metrics["crawler_profiles_added"], 3)
        self.assertEqual(metrics["crawler_communities_added"], 1)
        self.assertEqual(metrics["crawler_profile_sample_attempts"], 3)
        self.assertEqual(metrics["crawler_community_sample_attempts"], 1)
        self.assertEqual(metrics["crawler_profile_samples_completed"], 3)
        self.assertEqual(metrics["crawler_community_samples_completed"], 1)
        self.assertEqual(metrics["crawler_profile_triage_assessed"], 3)
        self.assertEqual(metrics["crawler_community_triage_assessed"], 1)
        self.assertEqual(metrics["crawler_profiles_selected_for_monitoring"], 3)
        self.assertEqual(metrics["crawler_communities_selected_for_monitoring"], 1)
        self.assertEqual(metrics["crawler_profiles_total_after"], 3)
        self.assertEqual(metrics["crawler_communities_total_after"], 1)
        self.assertEqual(metrics["monitored_profiles_total_after"], 4)
        self.assertEqual(metrics["monitored_communities_total_after"], 1)
        self.assertEqual(metrics["crawler_profiles_pending_after"], 0)
        self.assertEqual(metrics["crawler_communities_pending_after"], 0)
        self.assertEqual(metrics["crawler_sample_posts_fetched"], 4)
        self.assertEqual(metrics["source_triage_assessed"], 4)
        self.assertEqual(metrics["source_triage_errors"], 0)
        self.assertEqual(metrics["crawler_community_sources_included"], 1)
        self.assertEqual(metrics["crawler_profile_sources_included"], 3)
        self.assertEqual(metrics["crawler_community_sources_reviewed"], 0)
        self.assertEqual(metrics["crawler_profile_sources_reviewed"], 0)
        self.assertEqual(metrics["crawler_community_sources_excluded"], 0)
        self.assertEqual(metrics["crawler_profile_sources_excluded"], 0)
        self.assertEqual(metrics["crawler_community_sources_blocked"], 0)
        self.assertEqual(metrics["crawler_profile_sources_blocked"], 0)
        self.assertEqual(metrics["crawler_community_sample_posts_fetched"], 1)
        self.assertEqual(metrics["crawler_profile_sample_posts_fetched"], 3)
        self.assertEqual(metrics["candidate_queue_pending_before"], 0)
        self.assertEqual(metrics["candidate_queue_pending_after"], 0)
        self.assertIsNone(metrics["retry_after_ms"])
        self.assertEqual(metrics["stop_reason"], "completed")
        self.assertEqual(metrics["stop_stage"], "cycle_complete")
        self.assertEqual(metrics["vk_requests_count"], reader.request_count)
        self.assertTrue(metrics["vk_requests_made"])
        self.assertEqual(metrics["vk_requests_count"], len(calls))
        self.assertEqual(metrics["discovery_pages"], 3)
        self.assertEqual(metrics["new_sources_discovered"], 4)
        self.assertEqual(len([call for call in calls if call[0] == "wall.get"]), 5)
        store.close()

    def test_wall_scan_marks_only_ids_and_persists_keep_posts(self):
        items = [{"id": 1000-i, "date": 300-i, "text": f"P{i}"} for i in range(5)]
        def transport(method, params):
            if method != "wall.get" or params.get("filter") != "owner":
                raise AssertionError((method, params))
            return {"response": {"count": len(items), "items": items}}
        reader, store = VKReader("fixture", transport=transport), Portfolio()
        store.add_source(-10, "Community", 1000)
        def triage(post, source, prefilter):
            if post["id"] == 1000:
                return {
                    "post_id": post["id"], "decision": "maybe", "history_relevance": "plausible",
                    "regional_relevance": "implicit", "historical_anchor": "plausible",
                    "commentability": "medium", "media_unverified": False, "score": 55,
                    "reason": "A place name without a concrete historical anchor.", "signals": [],
                }
            return {
                "post_id": post["id"], "decision": "keep", "history_relevance": "strong",
                "regional_relevance": "explicit", "historical_anchor": "strong",
                "commentability": "high", "media_unverified": False, "score": 95,
                "reason": "A concrete local historical fact.", "signals": ["named_historical_anchor"],
            }
        first = collect_wall(reader, store, store.sources()[0], pages=1, max_new_posts=2, triage_post=triage)
        self.assertEqual(first["new_posts_seen"], 2)
        self.assertEqual(first["prefilter_passed"], 2)
        self.assertEqual(first["prefilter_excluded"], 0)
        self.assertEqual(first["opencode_attempted"], 2)
        self.assertEqual(first["opencode_assessed"], 2)
        self.assertEqual(first["opencode_keep"], 1)
        self.assertEqual(first["opencode_maybe"], 1)
        self.assertEqual(first["opencode_triage_errors"], 0)
        self.assertEqual(first["shortlisted_posts_saved"], 1)
        self.assertEqual(store.db.execute("SELECT COUNT(*) FROM posts").fetchone()[0], 1)
        self.assertEqual(store.db.execute("SELECT COUNT(*) FROM scan_marks").fetchone()[0], 5)
        first_mark_counts = {
            row["decision"]: row["count"] for row in store.db.execute(
                "SELECT decision,COUNT(*) AS count FROM scan_marks GROUP BY decision"
            ).fetchall()
        }
        self.assertEqual(first_mark_counts, {"kept": 1, "maybe_reviewed": 1, "new_pending": 3})
        self.assertEqual(first["pending_new_posts_deferred"], 3)
        second = collect_wall(reader, store, store.sources()[0], pages=1, max_new_posts=2, triage_post=triage)
        self.assertEqual(second["new_posts_seen"], 2)
        self.assertEqual(second["posts_rechecked"], 0)
        self.assertEqual(second["pending_new_posts_resumed"], 2)
        self.assertEqual(store.db.execute("SELECT COUNT(*) FROM posts").fetchone()[0], 3)
        second_mark_counts = {
            row["decision"]: row["count"] for row in store.db.execute(
                "SELECT decision,COUNT(*) AS count FROM scan_marks GROUP BY decision"
            ).fetchall()
        }
        self.assertEqual(second_mark_counts, {"kept": 3, "maybe_reviewed": 1, "new_pending": 1})
        store.close()

    def test_visual_pending_scan_marks_resume_after_database_reopen(self):
        import tempfile
        from pathlib import Path

        for visual_status in ("unavailable", "unavailable_invalid_json", "run_budget_exhausted"):
            with self.subTest(visual_status=visual_status):
                with tempfile.TemporaryDirectory() as temp_dir:
                    path = str(Path(temp_dir) / "state.sqlite3")
                    post = {
                        "id": 1500,
                        "date": 100,
                        "text": "Дом построен в 1905 году в Славске.",
                    }
                    reader = VKReader(
                        "fixture",
                        transport=lambda method, params: {
                            "response": {"count": 1, "items": [post]}
                        },
                    )
                    first_store = Portfolio(path)
                    first_store.add_source(-10, "Visual review source", 1000)

                    initial_decision = "keep" if visual_status == "run_budget_exhausted" else "maybe"

                    def pending_triage(item, source, prefilter):
                        return {
                            "post_id": item["id"],
                            "decision": initial_decision,
                            "history_relevance": "strong",
                            "regional_relevance": "explicit",
                            "historical_anchor": "strong",
                            "commentability": "high",
                            "media_unverified": True,
                            "visual_status": visual_status,
                            "score": 90,
                            "reason": "The text needs a completed visual review.",
                            "signals": ["named_historical_anchor"],
                        }

                    first = collect_wall(
                        reader, first_store, first_store.sources()[0],
                        pages=1, max_new_posts=2, page_size=5, triage_post=pending_triage,
                    )
                    self.assertEqual(first["visual_review_pending"], 1)
                    self.assertEqual(first["opencode_assessed"], 1)
                    self.assertEqual(first["high_confidence_gate_rejected"], 0)
                    self.assertEqual(
                        first_store.db.execute(
                            "SELECT decision FROM scan_marks WHERE owner_id=-10 AND post_id=1500"
                        ).fetchone()["decision"],
                        "visual_pending",
                    )
                    first_store.close()

                    resumed_store = Portfolio(path)
                    self.assertFalse(resumed_store.was_scanned(-10, 1500))

                    def completed_triage(item, source, prefilter):
                        return {
                            "post_id": item["id"],
                            "decision": "keep",
                            "history_relevance": "strong",
                            "regional_relevance": "explicit",
                            "historical_anchor": "strong",
                            "commentability": "high",
                            "media_unverified": False,
                            "score": 96,
                            "reason": "A verified historical anchor for the named town.",
                            "signals": ["named_historical_anchor"],
                        }

                    second = collect_wall(
                        reader, resumed_store, resumed_store.sources()[0],
                        pages=1, max_new_posts=2, page_size=5, triage_post=completed_triage,
                    )
                    self.assertEqual(second["new_posts_seen"], 0)
                    self.assertEqual(second["posts_rechecked"], 1)
                    self.assertEqual(second["visual_review_pending"], 0)
                    self.assertEqual(second["shortlisted_posts_saved"], 1)
                    self.assertTrue(resumed_store.was_scanned(-10, 1500))
                    self.assertEqual(
                        resumed_store.db.execute(
                            "SELECT decision FROM scan_marks WHERE owner_id=-10 AND post_id=1500"
                        ).fetchone()["decision"],
                        "kept",
                    )
                    self.assertEqual(
                        resumed_store.db.execute(
                            "SELECT COUNT(*) FROM posts WHERE owner_id=-10 AND post_id=1500"
                        ).fetchone()[0],
                        1,
                    )
                    resumed_store.close()

    def test_legacy_maybe_marks_resume_once_after_database_reopen(self):
        import tempfile
        from pathlib import Path

        with tempfile.TemporaryDirectory() as temp_dir:
            path = str(Path(temp_dir) / "state.sqlite3")
            post = {"id": 1500, "date": 100, "text": "Дом построен в 1905 году в Славске."}
            reader = VKReader(
                "fixture",
                transport=lambda method, params: {
                    "response": {"count": 1, "items": [post]}
                },
            )
            first_store = Portfolio(path)
            first_store.add_source(-10, "Legacy maybe source", 1000)
            first_store.mark_scanned(-10, 1500, 100, "maybe")
            first_store.close()

            resumed_store = Portfolio(path)
            self.assertFalse(resumed_store.was_scanned(-10, 1500))
            triaged = []

            def maybe_triage(item, source, prefilter):
                triaged.append(int(item["id"]))
                return {
                    "post_id": item["id"],
                    "decision": "maybe",
                    "history_relevance": "strong",
                    "regional_relevance": "implicit",
                    "historical_anchor": "strong",
                    "commentability": "medium",
                    "media_unverified": False,
                    "score": 55,
                    "reason": "Rechecked once; evidence remains insufficient for keep.",
                    "signals": ["named_historical_anchor"],
                }

            first = collect_wall(
                reader, resumed_store, resumed_store.sources()[0],
                pages=1, max_new_posts=1, page_size=5, triage_post=maybe_triage,
            )
            self.assertEqual(triaged, [1500])
            self.assertEqual(first["new_posts_seen"], 0)
            self.assertEqual(first["posts_rechecked"], 1)
            self.assertEqual(first["opencode_maybe"], 1)
            self.assertEqual(first["opencode_assessed"], 1)
            self.assertEqual(
                resumed_store.db.execute(
                    "SELECT decision FROM scan_marks WHERE owner_id=-10 AND post_id=1500"
                ).fetchone()["decision"],
                "maybe_reviewed",
            )
            self.assertTrue(resumed_store.was_scanned(-10, 1500))
            resumed_store.close()

            final_store = Portfolio(path)
            self.assertTrue(final_store.was_scanned(-10, 1500))
            second = collect_wall(
                reader, final_store, final_store.sources()[0],
                pages=1, max_new_posts=1, page_size=5, triage_post=maybe_triage,
            )
            self.assertEqual(second["new_posts_seen"], 0)
            self.assertEqual(second["posts_rechecked"], 0)
            self.assertEqual(triaged, [1500])
            self.assertEqual(
                final_store.db.execute(
                    "SELECT decision FROM scan_marks WHERE owner_id=-10 AND post_id=1500"
                ).fetchone()["decision"],
                "maybe_reviewed",
            )
            final_store.close()

    def test_legacy_and_visual_pending_rows_do_not_block_never_reviewed_posts(self):
        import tempfile
        from pathlib import Path

        with tempfile.TemporaryDirectory() as temp_dir:
            path = str(Path(temp_dir) / "state.sqlite3")
            posts = [
                {"id": 1500, "date": 100, "text": "Дом построен в 1905 году в Славске."},
                {"id": 1502, "date": 99, "text": "История здания на старой площади."},
                {"id": 1501, "date": 101, "text": "В 1910 году открыт музей в Гусеве."},
            ]
            reader = VKReader(
                "fixture",
                transport=lambda method, params: {
                    "response": {"count": len(posts), "items": posts}
                },
            )
            store = Portfolio(path)
            store.add_source(-10, "Visual review source", 1000)
            store.mark_scanned(-10, 1500, 100, "maybe")
            store.mark_scanned(-10, 1502, 99, "visual_pending")
            triaged = []

            def triage(post, source, prefilter):
                post_id = int(post["id"])
                triaged.append(post_id)
                return {
                    "post_id": post_id,
                    "decision": "maybe" if post_id == 1500 else "keep",
                    "history_relevance": "strong",
                    "regional_relevance": "implicit" if post_id == 1500 else "explicit",
                    "historical_anchor": "strong",
                    "commentability": "medium" if post_id == 1500 else "high",
                    "media_unverified": False,
                    "score": 55 if post_id == 1500 else 96,
                    "reason": "Rechecked legacy maybe." if post_id == 1500 else "A verified historical anchor for the named town.",
                    "signals": ["named_historical_anchor"],
                }

            first = collect_wall(
                reader, store, store.sources()[0], pages=1,
                max_new_posts=1, page_size=5, triage_post=triage,
            )
            self.assertEqual(triaged, [1501])
            self.assertEqual(first["new_posts_seen"], 1)
            self.assertEqual(first["posts_rechecked"], 0)
            self.assertFalse(store.was_scanned(-10, 1500))
            self.assertFalse(store.was_scanned(-10, 1502))
            self.assertTrue(store.was_scanned(-10, 1501))

            triaged.clear()
            second = collect_wall(
                reader, store, store.sources()[0], pages=1,
                max_new_posts=1, page_size=5, triage_post=triage,
            )
            self.assertEqual(triaged, [1500])
            self.assertEqual(second["new_posts_seen"], 0)
            self.assertEqual(second["posts_rechecked"], 1)
            self.assertEqual(
                store.db.execute(
                    "SELECT decision FROM scan_marks WHERE owner_id=-10 AND post_id=1500"
                ).fetchone()["decision"],
                "maybe_reviewed",
            )
            self.assertTrue(store.was_scanned(-10, 1500))

            triaged.clear()
            third = collect_wall(
                reader, store, store.sources()[0], pages=1,
                max_new_posts=1, page_size=5, triage_post=triage,
            )
            self.assertEqual(triaged, [1502])
            self.assertEqual(third["new_posts_seen"], 0)
            self.assertEqual(third["posts_rechecked"], 1)
            self.assertTrue(store.was_scanned(-10, 1502))
            self.assertEqual(
                store.db.execute(
                    "SELECT decision FROM scan_marks WHERE owner_id=-10 AND post_id=1502"
                ).fetchone()["decision"],
                "kept",
            )
            store.close()

    def test_wall_page_budget_is_per_source_and_backfill_advances_with_deferred_ids(self):
        calls = []
        pages = {
            0: [
                {"id": 2000, "date": 300, "text": "В 1910 году открыт музей в Гусеве."},
                *[{"id": 1900 - i, "date": 290 - i, "text": "Already checked %s" % i} for i in range(4)],
            ],
            5: [
                {"id": 1800, "date": 200, "text": "В 1905 году построено здание в Славске."},
                *[{"id": 1700 - i, "date": 190 - i, "text": "Already checked older %s" % i} for i in range(4)],
            ],
        }

        def transport(method, params):
            calls.append((method, dict(params)))
            self.assertEqual(method, "wall.get")
            self.assertEqual(params.get("filter"), "owner")
            offset = int(params.get("offset", 0))
            return {"response": {"count": 10, "items": pages[offset]}}

        reader, store = VKReader("fixture", transport=transport), Portfolio()
        store.add_source(-10, "Two-page source", 1000)
        for offset in (0, 5):
            for item in pages[offset][1:]:
                store.mark_scanned(-10, item["id"], item["date"], "excluded")

        triaged = []

        def triage(item, source, prefilter):
            triaged.append(int(item["id"]))
            return {
                "post_id": item["id"],
                "decision": "keep",
                "history_relevance": "strong",
                "regional_relevance": "explicit",
                "historical_anchor": "strong",
                "commentability": "high",
                "social_fit": "appropriate",
                "social_fit_reason": "A concise historical fact fits the source context.",
                "media_unverified": False,
                "score": 96,
                "reason": "A concrete dated fact about a local historical place.",
                "signals": ["named_historical_anchor"],
            }

        result = collect_wall(
            reader, store, store.sources()[0], pages=2,
            max_new_posts=1, page_size=5, triage_post=triage,
        )

        self.assertEqual([params.get("offset", 0) for method, params in calls], [0, 5])
        self.assertEqual(triaged, [2000])
        self.assertEqual(result["new_posts_seen"], 1)
        self.assertEqual(result["posts_rechecked"], 0)
        self.assertEqual(result["pending_new_posts_deferred"], 1)
        self.assertEqual(
            store.db.execute(
                "SELECT decision FROM scan_marks WHERE owner_id=-10 AND post_id=1800"
            ).fetchone()["decision"],
            "new_pending",
        )
        cursor = store.wall_cursor(-10)
        self.assertEqual(cursor["offset"], 10)
        self.assertTrue(cursor["active"])
        store.close()
    def test_retry_behind_saved_wall_cursor_is_recovered_by_post_id(self):
        calls=[]
        post={"owner_id":-10,"id":1500,"date":100,"text":"Дом построен в 1905 году в Славске."}
        def transport(method,params):
            calls.append((method,dict(params)))
            if method=="wall.get": return {"response":{"count":0,"items":[]}}
            if method=="wall.getById": return {"response":[post]}
            raise AssertionError((method,params))
        reader,store=VKReader("fixture",transport=transport),Portfolio()
        store.add_source(-10,"Legacy retry source",1000)
        store.mark_scanned(-10,1500,100,"maybe")
        store.save_wall_cursor(-10,0,500,0,True)
        triaged=[]
        def triage(item,source,prefilter):
            triaged.append(int(item["id"]))
            return {"post_id":item["id"],"decision":"maybe","history_relevance":"strong","regional_relevance":"explicit","historical_anchor":"strong","commentability":"medium","media_unverified":False,"score":55,"reason":"Saved retry recovered by stable identity.","signals":["named_historical_anchor"]}
        result=collect_wall(reader,store,store.sources()[0],pages=1,max_new_posts=1,page_size=5,triage_post=triage)
        self.assertEqual([x[0] for x in calls],["wall.get","wall.getById"])
        self.assertEqual(triaged,[1500])
        self.assertEqual((result["new_posts_seen"],result["posts_rechecked"],result["retry_posts_fetched"],result["retry_posts_missing"]),(0,1,1,0))
        self.assertEqual(store.db.execute("SELECT decision FROM scan_marks WHERE owner_id=-10 AND post_id=1500").fetchone()["decision"],"maybe_reviewed")
        self.assertFalse(any(x[0] in {"wall.post","wall.createComment"} for x in calls))
        store.close()

    def test_retry_and_fresh_intake_alternate_under_sustained_one_item_budget(self):
        retry={"owner_id":-10,"id":1500,"date":100,"text":"Дом построен в 1905 году в Славске.","attachments":[{"type":"photo","photo":{"id":77}}]}
        next_id=2000
        fresh_posts={}
        triaged=[]
        def transport(method,params):
            nonlocal next_id
            if method=="wall.get":
                post_id=next_id; next_id+=1
                post={"owner_id":-10,"id":post_id,"date":200+post_id,"text":"Музей открыт в 1910 году в Гусеве."}
                fresh_posts[post_id]=post
                return {"response":{"count":1,"items":[post]}}
            if method=="wall.getById":
                requested=[int(value.rsplit("_",1)[1]) for value in params["posts"].split(",")]
                return {"response":[retry if post_id==1500 else fresh_posts[post_id] for post_id in requested if post_id==1500 or post_id in fresh_posts]}
            raise AssertionError((method,params))
        reader,store=VKReader("fixture",transport=transport),Portfolio()
        store.add_source(-10,"Continuous intake source",1000)
        store.mark_scanned(-10,1500,100,"visual_pending")
        def triage(item,source,prefilter):
            post_id=int(item["id"]); kind="retry" if post_id==1500 else "new"; triaged.append((kind,post_id))
            if kind=="retry":
                return {"post_id":post_id,"decision":"maybe","history_relevance":"strong","regional_relevance":"explicit","historical_anchor":"strong","commentability":"high","media_unverified":True,"visual_status":"unavailable","score":60,"reason":"Visual review remains unavailable.","signals":["named_historical_anchor"]}
            return {"post_id":post_id,"decision":"keep","history_relevance":"strong","regional_relevance":"explicit","historical_anchor":"strong","commentability":"high","media_unverified":False,"score":96,"reason":"Concrete local historical fact.","signals":["named_historical_anchor"]}
        results=[collect_wall(reader,store,store.sources()[0],pages=1,max_new_posts=1,page_size=5,triage_post=triage) for _ in range(4)]
        self.assertEqual(triaged,[("new",2000),("retry",1500),("new",2001),("retry",1500)])
        self.assertEqual([x["new_posts_seen"] for x in results],[1,0,1,0])
        self.assertEqual([x["posts_rechecked"] for x in results],[0,1,0,1])
        self.assertEqual([x["retry_posts_fetched"] for x in results],[1,1,1,1])
        self.assertEqual([x["pending_new_posts_fetched"] for x in results],[0,0,1,1])
        self.assertEqual([x["pending_new_posts_deferred"] for x in results],[0,1,1,1])
        self.assertEqual([x["pending_new_posts_resumed"] for x in results],[0,0,1,0])
        self.assertEqual(store.db.execute("SELECT decision FROM scan_marks WHERE owner_id=-10 AND post_id=1500").fetchone()["decision"],"visual_pending")
        self.assertEqual(store.db.execute("SELECT COUNT(*) FROM posts WHERE owner_id=-10").fetchone()[0],2)
        store.close()

    def test_read_only_run_outputs_high_confidence_posts_and_discovers_profiles(self):
        def transport(method, params):
            if method == "wall.get" and params["owner_id"] == -10:
                return {"response": {"count": 1, "items": [{"id": 500, "date": 300, "text": "Group post", "views": {"count": 700}}]}}
            if method == "groups.getMembers":
                return {"response": {"count": 1, "items": [22]}}
            if method == "users.get":
                return {"response": [{"id": 22, "first_name": "Profile", "last_name": "Author", "counters": {"followers": 9000}}]}
            if method == "wall.get" and params["owner_id"] == 22:
                return {"response": {"count": 1, "items": [{"id": 700, "date": 250, "text": "Profile sample"}]}}
            raise AssertionError((method, params))
        reader, store = VKReader("fixture", transport=transport), Portfolio()
        store.add_source(-10, "Seed community", 10000, source_kind="guide_project", base_region="Kaliningrad Oblast")
        triage_post = lambda post, source, prefilter: {
            "post_id": post["id"], "decision": "keep", "history_relevance": "strong",
            "regional_relevance": "explicit", "historical_anchor": "strong",
            "commentability": "high", "media_unverified": False, "score": 95,
            "reason": "A concrete local historical fact.", "signals": ["named_historical_anchor"],
        }
        triage_source = lambda sample: {
            "decision": "review", "reason": "The sampled wall is too short to establish sustained local heritage coverage."
        }
        post_audit, source_audit = [], []
        result = run_preview_cycle(
            reader, store, "fixture-run-1", wall_sources=1, wall_pages=1,
            discovery_pages=1, profile_samples=1, posts_per_source=2,
            triage_post=triage_post, triage_source=triage_source,
            audit_post=lambda post, source, prefilter, triage: post_audit.append((post["id"], triage["decision"])),
            audit_source_sample=lambda sample, outcome: source_audit.append((sample["user_id"], outcome["decision"])),
        )
        self.assertEqual(result["status"], "complete")
        self.assertEqual(post_audit, [(500, "keep")])
        self.assertEqual(source_audit, [(22, "review")])
        self.assertEqual(result["candidate_queue"][0]["candidate_id"], "vk:-10:500")
        self.assertEqual(
            store.db.execute("SELECT state FROM seen_profiles WHERE user_id=22").fetchone()["state"],
            "review",
        )
        self.assertEqual(store.db.execute("SELECT COUNT(*) FROM posts WHERE owner_id=22").fetchone()[0], 0)
        effects = store.db.execute("SELECT stage,mode FROM effects WHERE owner_id=-10 AND post_id=500").fetchone()
        self.assertIsNone(effects)
        queued = store.db.execute("SELECT status FROM candidate_queue WHERE owner_id=-10 AND post_id=500").fetchone()
        self.assertEqual(queued["status"], "pending")
        second = run_preview_cycle(
            reader, store, "fixture-run-2", wall_sources=1, wall_pages=1,
            discovery_pages=0, profile_samples=1, posts_per_source=2,
            triage_post=triage_post, triage_source=triage_source,
        )
        self.assertEqual([x["candidate_id"] for x in second["candidate_queue"]], ["vk:-10:500"])
        store.close()

    def test_collect_wall_audits_prefilter_excluded_and_model_assessed_posts(self):
        posts = [
            {"id": 801, "date": 100, "text": "", "attachments": []},
            {"id": 802, "date": 99, "text": "Дом построен в 1905 году в Славске."},
        ]
        reader, store = VKReader(
            "fixture",
            transport=lambda method, params: {"response": {"count": 2, "items": posts}},
        ), Portfolio()
        store.add_source(-10, "Local source")
        audit_rows = []

        def audit(post, source, prefilter, triage):
            audit_rows.append({
                "post_id": post["id"],
                "source": source["title"],
                "prefilter": dict(prefilter),
                "triage": dict(triage),
                "text": post["text"],
            })

        result = collect_wall(
            reader, store, store.sources()[0], pages=1, max_new_posts=2,
            triage_post=lambda post, *_: {
                "post_id": post["id"], "decision": "keep", "history_relevance": "strong",
                "regional_relevance": "explicit", "historical_anchor": "strong",
                "commentability": "high", "media_unverified": False, "score": 93,
                "reason": "A specific regional historical anchor.", "signals": ["year", "town"],
            },
            audit_post=audit,
        )
        self.assertEqual(len(audit_rows), 2)
        self.assertEqual([row["post_id"] for row in audit_rows], [801, 802])
        self.assertEqual(audit_rows[0]["triage"]["decision"], "prefilter_excluded")
        self.assertEqual(audit_rows[1]["triage"]["decision"], "keep")
        self.assertEqual(result["prefilter_excluded"], 1)
        self.assertEqual(result["opencode_decision_excluded"], 0)
        self.assertEqual(result["high_confidence_gate_passed"], 1)
        self.assertEqual(result["high_confidence_gate_rejected"], 0)
        self.assertEqual(result["shortlisted_posts_saved"], 1)
        self.assertEqual(store.db.execute("SELECT COUNT(*) FROM posts").fetchone()[0], 1)
        store.close()

    def test_sources_rotation_interleaves_communities_and_personal_profiles(self):
        store = Portfolio()
        for owner_id in (-1, -2, -3, 101, 102, 103):
            store.add_source(owner_id, str(owner_id), 100)
        selected = store.sources(6)
        self.assertEqual([row["owner_id"] for row in selected], [-1, 101, -2, 102, -3, 103])
        self.assertEqual(sum(row["kind"] == "community" for row in selected), 3)
        self.assertEqual(sum(row["kind"] == "profile" for row in selected), 3)
        store.close()

    def test_invalid_post_triage_output_does_not_stop_later_wall_work(self):
        calls = []
        triage_order = []
        audit_rows = []

        posts = {
            -10: [
                {"id": 700, "date": 300, "text": "В старой кирхе Гвардейска обнаружили историческую табличку."},
                {"id": 701, "date": 299, "text": "В бывшем здании школы Зеленоградска сохранились детали старой архитектуры."},
                {"id": 702, "date": 298, "text": "Историческая улица Пруссии в Калининградской области сохранила старую застройку."},
            ],
            22: [
                {"id": 800, "date": 250, "text": "В старом квартале Калининграда нашли исторический снимок довоенного дома."},
            ],
        }

        def transport(method, params):
            calls.append((method, dict(params)))
            if method == "wall.get":
                owner_id = int(params["owner_id"])
                return {"response": {"count": len(posts[owner_id]), "items": posts[owner_id]}}
            raise AssertionError((method, params))

        reader, store = VKReader("fixture", transport=transport), Portfolio()
        store.add_source(-10, "Community", 1000)
        store.add_source(22, "Personal profile", 1000)

        def triage_post(post, source, prefilter):
            triage_order.append((int(source["owner_id"]), int(post["id"])))
            if post["id"] == 700:
                raise TriageUnavailable("opencode_invalid_output", context="post 700 returned mismatched post_id")
            return {
                "post_id": post["id"], "decision": "keep", "history_relevance": "strong",
                "regional_relevance": "explicit", "historical_anchor": "strong",
                "commentability": "high", "media_unverified": False, "score": 95,
                "reason": "A specific regional historical anchor supports a useful addition.",
                "signals": ["named_historical_anchor"],
            }

        try:
            result = run_preview_cycle(
                reader, store, "invalid-output-continues",
                wall_sources=2, wall_pages=1, discovery_pages=0, profile_samples=0,
                posts_per_source=2, triage_post=triage_post,
                triage_source=lambda _sample: {"decision": "include", "reason": "unused fixture"},
                audit_post=lambda post, source, prefilter, triage: audit_rows.append(
                    (int(source["owner_id"]), int(post["id"]), dict(triage))
                ),
            )
            metrics = result["metrics"]
            self.assertEqual(result["status"], "partial")
            self.assertEqual(metrics["stop_reason"], "completed_with_errors")
            self.assertEqual(metrics["stop_stage"], "cycle_finished_with_errors")
            self.assertEqual(metrics["errors"], 1)
            self.assertEqual(metrics["opencode_triage_errors"], 1)
            self.assertEqual(metrics["opencode_attempted"], 3)
            self.assertEqual(metrics["opencode_assessed"], 2)
            self.assertEqual(metrics["high_confidence_gate_passed"], 2)
            self.assertEqual(metrics["pending_new_posts_deferred"], 1)
            self.assertEqual(triage_order, [(-10, 700), (-10, 701), (22, 800)])
            self.assertEqual([row[1] for row in audit_rows], [700, 701, 800])
            self.assertEqual(audit_rows[0][2]["decision"], "triage_error")
            self.assertEqual(audit_rows[0][2]["reason"], "opencode_invalid_output")
            self.assertEqual(
                store.db.execute(
                    "SELECT decision FROM scan_marks WHERE owner_id=-10 AND post_id=700"
                ).fetchone()["decision"],
                "new_pending",
            )
            self.assertEqual(
                store.db.execute(
                    "SELECT decision FROM scan_marks WHERE owner_id=-10 AND post_id=702"
                ).fetchone()["decision"],
                "new_pending",
            )
            candidate_ids = {row["candidate_id"] for row in result["candidate_queue"]}
            self.assertEqual(candidate_ids, {"vk:-10:701", "vk:22:800"})
            self.assertEqual([params["owner_id"] for method, params in calls if method == "wall.get"], [-10, 22])
        finally:
            store.close()


    def test_invalid_json_post_triage_error_does_not_stop_later_wall_work(self):
        calls = []
        triage_order = []
        audit_rows = []

        posts = {
            -10: [
                {"id": 700, "date": 300, "text": "В старой кирхе Гвардейска обнаружили историческую табличку."},
                {"id": 701, "date": 299, "text": "В бывшем здании школы Зеленоградска сохранились детали старой архитектуры."},
                {"id": 702, "date": 298, "text": "Историческая улица Пруссии в Калининградской области сохранила старую застройку."},
            ],
            22: [
                {"id": 800, "date": 250, "text": "В старом квартале Калининграда нашли исторический снимок довоенного дома."},
            ],
        }

        def transport(method, params):
            calls.append((method, dict(params)))
            if method == "wall.get":
                owner_id = int(params["owner_id"])
                return {"response": {"count": len(posts[owner_id]), "items": posts[owner_id]}}
            raise AssertionError((method, params))

        reader, store = VKReader("fixture", transport=transport), Portfolio()
        store.add_source(-10, "Community", 1000)
        store.add_source(22, "Personal profile", 1000)

        def triage_post(post, source, prefilter):
            triage_order.append((int(source["owner_id"]), int(post["id"])))
            if post["id"] == 700:
                raise TriageUnavailable("invalid_json", context="post 700 returned mismatched post_id")
            return {
                "post_id": post["id"], "decision": "keep", "history_relevance": "strong",
                "regional_relevance": "explicit", "historical_anchor": "strong",
                "commentability": "high", "media_unverified": False, "score": 95,
                "reason": "A specific regional historical anchor supports a useful addition.",
                "signals": ["named_historical_anchor"],
            }

        try:
            result = run_preview_cycle(
                reader, store, "invalid-json-continues",
                wall_sources=2, wall_pages=1, discovery_pages=0, profile_samples=0,
                posts_per_source=2, triage_post=triage_post,
                triage_source=lambda _sample: {"decision": "include", "reason": "unused fixture"},
                audit_post=lambda post, source, prefilter, triage: audit_rows.append(
                    (int(source["owner_id"]), int(post["id"]), dict(triage))
                ),
            )
            metrics = result["metrics"]
            self.assertEqual(result["status"], "partial")
            self.assertEqual(metrics["stop_reason"], "completed_with_errors")
            self.assertEqual(metrics["stop_stage"], "cycle_finished_with_errors")
            self.assertEqual(metrics["errors"], 1)
            self.assertEqual(metrics["opencode_triage_errors"], 1)
            self.assertEqual(metrics["opencode_attempted"], 3)
            self.assertEqual(metrics["opencode_assessed"], 2)
            self.assertEqual(metrics["high_confidence_gate_passed"], 2)
            self.assertEqual(metrics["pending_new_posts_deferred"], 1)
            self.assertEqual(triage_order, [(-10, 700), (-10, 701), (22, 800)])
            self.assertEqual([row[1] for row in audit_rows], [700, 701, 800])
            self.assertEqual(audit_rows[0][2]["decision"], "triage_error")
            self.assertEqual(audit_rows[0][2]["reason"], "invalid_json")
            self.assertEqual(
                store.db.execute(
                    "SELECT decision FROM scan_marks WHERE owner_id=-10 AND post_id=700"
                ).fetchone()["decision"],
                "new_pending",
            )
            self.assertEqual(
                store.db.execute(
                    "SELECT decision FROM scan_marks WHERE owner_id=-10 AND post_id=702"
                ).fetchone()["decision"],
                "new_pending",
            )
            candidate_ids = {row["candidate_id"] for row in result["candidate_queue"]}
            self.assertEqual(candidate_ids, {"vk:-10:701", "vk:22:800"})
            self.assertEqual([params["owner_id"] for method, params in calls if method == "wall.get"], [-10, 22])
        finally:
            store.close()

    def test_preview_cycle_keeps_crawler_and_later_wall_work_after_provider_free_limit(self):
        calls = []
        triage_order = []
        audit_rows = []

        def transport(method, params):
            calls.append((method, dict(params)))
            if method == "groups.getMembers":
                return {"response": {"count": 1, "items": [101]}}
            if method == "users.get":
                return {"response": {"profiles": [{
                    "id": 101, "first_name": "Candidate", "last_name": "Profile",
                    "counters": {"followers": 100},
                }]}}
            if method == "wall.get":
                owner_id = int(params["owner_id"])
                post_id = {-10: 500, 22: 700, 33: 800, 101: 900}[owner_id]
                return {"response": {"count": 1, "items": [
                    {"id": post_id, "date": 300, "text": "A concrete local history post"}
                ]}}
            raise AssertionError((method, params))

        reader, store = VKReader("fixture", transport=transport), Portfolio()
        store.add_source(-10, "Community", 1000)
        store.add_source(22, "Personal profile", 1000)
        store.add_source(33, "Another personal profile", 1000)

        def triage_post(post, source, prefilter):
            triage_order.append(f"post:{post['id']}")
            if post["id"] in {700, 800}:
                raise TriageUnavailable(
                    "provider_free_limit", context=f"post {post['id']}", retry_after_ms=3771000
                )
            return {
                "post_id": post["id"], "decision": "keep", "history_relevance": "strong",
                "regional_relevance": "explicit", "historical_anchor": "strong",
                "commentability": "high", "media_unverified": False, "score": 95,
                "reason": "A specific local historical fact supports a useful addition.",
                "signals": ["named_historical_anchor"],
            }

        def triage_source(sample):
            triage_order.append(f"source:{sample['user_id']}")
            return {"decision": "include", "reason": "fixture"}

        result = run_preview_cycle(
            reader, store, "partial-opencode-run",
            wall_sources=3, wall_pages=1, discovery_pages=1,
            profile_samples=1, posts_per_source=1,
            triage_post=triage_post, triage_source=triage_source,
            audit_post=lambda post, source, prefilter, triage: audit_rows.append(
                (post["id"], dict(triage))
            ),
        )
        metrics = result["metrics"]
        self.assertEqual(result["status"], "partial")
        self.assertEqual(metrics["stop_reason"], "completed_with_errors")
        self.assertEqual(metrics["stop_stage"], "cycle_finished_with_errors")
        self.assertEqual(metrics["errors"], 2)
        self.assertEqual(metrics["source_triage_attempted"], 1)
        self.assertEqual(metrics["source_triage_assessed"], 1)
        self.assertEqual(metrics["crawler_profile_sources_included"], 1)
        self.assertEqual(metrics["crawler_profiles_pending_after"], 0)
        self.assertEqual(metrics["sources_scanned"], 3)
        self.assertEqual(metrics["wall_pages"], 3)
        self.assertEqual(metrics["opencode_attempted"], 3)
        self.assertEqual(metrics["opencode_assessed"], 1)
        self.assertEqual(metrics["opencode_triage_errors"], 2)
        self.assertEqual(metrics["opencode_keep"], 1)
        self.assertEqual(metrics["high_confidence_gate_passed"], 1)
        self.assertEqual(metrics["shortlisted_posts_saved"], 1)
        self.assertEqual(triage_order, ["source:101", "post:500", "post:700", "post:800"])
        self.assertEqual([row[0] for row in audit_rows], [500, 700, 800])
        self.assertEqual(audit_rows[1][1]["reason"], "provider_free_limit")
        self.assertEqual(audit_rows[1][1]["retry_after_ms"], 3771000)
        self.assertEqual(
            store.db.execute(
                "SELECT decision FROM scan_marks WHERE owner_id=22 AND post_id=700"
            ).fetchone()["decision"],
            "new_pending",
        )
        self.assertEqual(
            store.db.execute(
                "SELECT decision FROM scan_marks WHERE owner_id=33 AND post_id=800"
            ).fetchone()["decision"],
            "new_pending",
        )
        self.assertEqual([row["candidate_id"] for row in result["candidate_queue"]], ["vk:-10:500"])
        self.assertEqual(
            [params["owner_id"] for method, params in calls if method == "wall.get"],
            [101, -10, 22, 33],
        )
        store.close()

    def test_crawler_quota_errors_preserve_discovery_and_continue_monitor_wall_phase(self):
        calls = []
        triage_order = []
        source_audits = []

        def transport(method, params):
            calls.append((method, dict(params)))
            if method == "groups.getMembers":
                return {"response": {"count": 2, "items": [101, 102]}}
            if method == "users.get":
                user_id = int(params["user_ids"])
                return {"response": [{
                    "id": user_id, "first_name": "Candidate", "last_name": str(user_id),
                    "counters": {"followers": 100},
                }]}
            if method == "wall.get":
                owner_id = int(params["owner_id"])
                post_id = {101: 901, 102: 902, -10: 500}[owner_id]
                return {"response": {"count": 1, "items": [
                    {"id": post_id, "date": 275, "text": "A concrete local history post"}
                ]}}
            raise AssertionError((method, params))

        reader, store = VKReader("fixture", transport=transport), Portfolio()
        store.add_source(-10, "Community", 1000)

        def unavailable_source(sample):
            triage_order.append(f"source:{sample['user_id']}")
            raise TriageUnavailable(
                "provider_free_limit", context=f"source {sample['user_id']}", retry_after_ms=3600000
            )

        def unavailable_post(post, source, prefilter):
            triage_order.append(f"post:{post['id']}")
            raise TriageUnavailable(
                "provider_free_limit", context=f"post {post['id']}", retry_after_ms=3600000
            )

        result = run_preview_cycle(
            reader, store, "crawler-quota-item-local",
            wall_sources=1, wall_pages=1, discovery_pages=1,
            profile_samples=2, posts_per_source=1,
            triage_post=unavailable_post, triage_source=unavailable_source,
            audit_source_sample=lambda sample, outcome: source_audits.append(
                (sample["user_id"], dict(outcome))
            ),
        )
        metrics = result["metrics"]
        self.assertEqual(result["status"], "partial")
        self.assertEqual(metrics["stop_reason"], "completed_with_errors")
        self.assertEqual(metrics["stop_stage"], "cycle_finished_with_errors")
        self.assertEqual(metrics["errors"], 3)
        self.assertEqual(metrics["discovery_pages"], 1)
        self.assertEqual(metrics["crawler_profiles_added"], 2)
        self.assertEqual(metrics["source_sample_attempts"], 2)
        self.assertEqual(metrics["source_samples"], 2)
        self.assertEqual(metrics["source_triage_attempted"], 2)
        self.assertEqual(metrics["source_triage_assessed"], 0)
        self.assertEqual(metrics["source_triage_errors"], 2)
        self.assertEqual(metrics["crawler_profile_triage_errors"], 2)
        self.assertEqual(metrics["crawler_profiles_pending_after"], 2)
        self.assertEqual(metrics["sources_scanned"], 1)
        self.assertEqual(metrics["wall_pages"], 1)
        self.assertEqual(metrics["opencode_attempted"], 1)
        self.assertEqual(metrics["opencode_triage_errors"], 1)
        self.assertEqual(triage_order, ["source:101", "source:102", "post:500"])
        self.assertEqual([row[0] for row in source_audits], [101, 102])
        self.assertEqual(
            [row["state"] for row in store.db.execute(
                "SELECT state FROM seen_profiles WHERE user_id IN (101,102) ORDER BY user_id"
            ).fetchall()],
            ["new", "new"],
        )
        self.assertEqual(
            store.db.execute(
                "SELECT decision FROM scan_marks WHERE owner_id=-10 AND post_id=500"
            ).fetchone()["decision"],
            "new_pending",
        )
        self.assertEqual(
            [params["owner_id"] for method, params in calls if method == "wall.get"],
            [101, 102, -10],
        )
        store.close()

    def test_pending_source_sample_is_refetched_with_text_and_review_is_reassessed(self):
        calls = []

        def transport(method, params):
            calls.append((method, dict(params)))
            if method == "groups.getMembers":
                return {"response": {"count": 1, "items": [22]}}
            if method == "users.get":
                return {"response": [{
                    "id": 22, "first_name": "Sampled", "last_name": "Profile",
                    "counters": {"followers": 100},
                }]}
            if method == "wall.get" and int(params["owner_id"]) == 22:
                return {"response": {"count": 1, "items": [
                    {"id": 2201, "date": 100, "text": "A public local-history sample"},
                ]}}
            raise AssertionError((method, params))

        reader, store = VKReader("fixture", transport=transport), Portfolio()
        store.add_source(-10, "Discovery root", 1000)

        def assert_metrics_persisted(result):
            row = store.db.execute(
                "SELECT status,metrics_json FROM runs WHERE run_id=?",
                (result["run_id"],),
            ).fetchone()
            self.assertIsNotNone(row)
            self.assertEqual(row["status"], result["status"])
            persisted = json.loads(row["metrics_json"])
            self.assertEqual(persisted, result["metrics"])
            for key in (
                "crawler_communities_review_pending_before",
                "crawler_profiles_review_pending_before",
                "crawler_communities_review_pending_after",
                "crawler_profiles_review_pending_after",
            ):
                self.assertIn(key, persisted)

        def interrupted_triage(sample):
            self.assertEqual(sample["user_id"], 22)
            self.assertEqual(sample["posts"][0]["text_sample"], "A public local-history sample")
            raise TriageUnavailable(
                "provider_free_limit", context="source 22", retry_after_ms=60000
            )

        first = run_preview_cycle(
            reader, store, "sample-retry-first",
            wall_sources=0, discovery_pages=1, profile_samples=1,
            triage_post=lambda *_: {},
            triage_source=interrupted_triage,
        )
        assert_metrics_persisted(first)
        self.assertEqual(first["status"], "partial")
        self.assertEqual(first["metrics"]["stop_reason"], "completed_with_errors")
        self.assertEqual(first["metrics"]["stop_stage"], "cycle_finished_with_errors")
        self.assertEqual(first["metrics"]["source_sample_attempts"], 1)
        self.assertEqual(first["metrics"]["source_triage_errors"], 1)
        self.assertEqual(first["metrics"]["crawler_profiles_pending_before"], 0)
        self.assertEqual(first["metrics"]["crawler_profiles_pending_after"], 1)
        self.assertEqual(first["metrics"]["crawler_profiles_review_pending_before"], 0)
        self.assertEqual(first["metrics"]["crawler_profiles_review_pending_after"], 0)
        self.assertEqual(first["metrics"]["crawler_communities_review_pending_before"], 0)
        self.assertEqual(first["metrics"]["crawler_communities_review_pending_after"], 0)
        saved = store.db.execute(
            "SELECT state,sample_json FROM seen_profiles WHERE user_id=22"
        ).fetchone()
        self.assertEqual(saved["state"], "new")
        saved_sample = json.loads(saved["sample_json"])
        self.assertNotIn("text_sample", json.dumps(saved_sample))
        self.assertEqual([method for method, _ in calls], [
            "groups.getMembers", "users.get", "wall.get",
        ])

        def review_with_real_text(sample):
            self.assertEqual(sample["user_id"], 22)
            self.assertEqual(sample["posts"][0]["text_sample"], "A public local-history sample")
            return {
                "decision": "review",
                "reason": "The current public sample remains borderline; reassess after new evidence.",
            }

        second = run_preview_cycle(
            reader, store, "sample-retry-second",
            wall_sources=0, discovery_pages=0, profile_samples=1,
            triage_post=lambda *_: {},
            triage_source=review_with_real_text,
        )
        assert_metrics_persisted(second)
        self.assertEqual([method for method, _ in calls], [
            "groups.getMembers", "users.get", "wall.get",
            "users.get", "wall.get",
        ])
        self.assertEqual(second["metrics"]["source_sample_attempts"], 1)
        self.assertEqual(second["metrics"]["source_samples"], 1)
        self.assertEqual(second["metrics"]["source_triage_attempted"], 1)
        self.assertEqual(second["metrics"]["source_triage_assessed"], 1)
        self.assertEqual(second["metrics"]["sources_reviewed"], 1)
        self.assertEqual(second["metrics"]["crawler_profiles_pending_before"], 1)
        self.assertEqual(second["metrics"]["crawler_profiles_pending_after"], 0)
        self.assertEqual(second["metrics"]["crawler_profiles_review_pending_before"], 0)
        self.assertEqual(second["metrics"]["crawler_profiles_review_pending_after"], 1)
        self.assertEqual(second["metrics"]["crawler_communities_review_pending_before"], 0)
        self.assertEqual(second["metrics"]["crawler_communities_review_pending_after"], 0)
        self.assertEqual(
            store.db.execute(
                "SELECT state FROM seen_profiles WHERE user_id=22"
            ).fetchone()["state"],
            "review",
        )
        self.assertEqual([row["user_id"] for row in store.pending_profiles(1)], [22])
        self.assertEqual(len(store.profile_review_queue(1)), 1)
        self.assertEqual(store.get_meta("profile_sample_last_relation"), "members")

        def include_on_repeat(sample):
            self.assertEqual(sample["posts"][0]["text_sample"], "A public local-history sample")
            return {
                "decision": "include",
                "reason": "The refreshed sample supplies sufficient regional historical relevance.",
            }

        third = run_preview_cycle(
            reader, store, "sample-review-third",
            wall_sources=0, discovery_pages=0, profile_samples=1,
            triage_post=lambda *_: {},
            triage_source=include_on_repeat,
        )
        assert_metrics_persisted(third)
        self.assertEqual([method for method, _ in calls], [
            "groups.getMembers", "users.get", "wall.get",
            "users.get", "wall.get", "users.get", "wall.get",
        ])
        self.assertEqual(third["metrics"]["source_sample_attempts"], 1)
        self.assertEqual(third["metrics"]["source_triage_attempted"], 1)
        self.assertEqual(third["metrics"]["source_triage_assessed"], 1)
        self.assertEqual(third["metrics"]["sources_included"], 1)
        self.assertEqual(third["metrics"]["crawler_profiles_pending_before"], 0)
        self.assertEqual(third["metrics"]["crawler_profiles_pending_after"], 0)
        self.assertEqual(third["metrics"]["crawler_profiles_review_pending_before"], 1)
        self.assertEqual(third["metrics"]["crawler_profiles_review_pending_after"], 0)
        self.assertEqual(third["metrics"]["crawler_communities_review_pending_before"], 0)
        self.assertEqual(third["metrics"]["crawler_communities_review_pending_after"], 0)
        self.assertEqual(
            store.db.execute(
                "SELECT state FROM seen_profiles WHERE user_id=22"
            ).fetchone()["state"],
            "included",
        )
        self.assertEqual(store.pending_profiles(1), [])
        self.assertEqual(store.profile_review_queue(1), [])
        self.assertEqual(
            store.db.execute("SELECT COUNT(*) FROM sources WHERE owner_id=22").fetchone()[0],
            1,
        )
        store.close()

    def test_diversity_rotation_can_select_personal_profile_after_top_community(self):
        rows = [
            {"owner_id": -1, "post_id": 1, "source_type": "community", "quality_score": .95, "audience": 100000, "views": 40000, "days_since_contact": 1, "contacts_30d": 4},
            {"owner_id": -1, "post_id": 2, "source_type": "community", "quality_score": .94, "audience": 100000, "views": 35000, "days_since_contact": 1, "contacts_30d": 4},
            {"owner_id": 2, "post_id": 3, "source_type": "profile", "quality_score": .88, "audience": 55000, "views": 24000, "days_since_contact": 90, "contacts_30d": 0},
        ]
        ranked = rank_candidates(rows, limit=2)
        self.assertEqual(ranked[0]["owner_id"], -1)
        self.assertEqual(ranked[1]["owner_id"], 2)

    def test_preview_outbox_reserves_post_before_handoff_and_blocks_debug_reuse(self):
        store = Portfolio()
        store.add_source(-99, "Seed community", 1000)
        store.save_wall_page(-99, [{"id": 333, "date": 100, "text": "Historic post"}])
        first = store.pending_posts(10)
        self.assertEqual(len(first), 1)
        reservation = store.reserve_preview_candidate(-99, 333)
        self.assertTrue(reservation["created"])
        self.assertEqual(reservation["effect"]["stage"], "preview_reserved")
        self.assertEqual(store.pending_posts(10), [])
        shown = store.preview_once(-99, 333, "A useful source-backed draft")
        self.assertTrue(shown["created"])
        self.assertEqual(shown["effect"]["stage"], "previewed")
        with self.assertRaises(RuntimeError):
            store.reserve_publish(-99, 333, "A different debug draft", mode="debug")
        store.close()


    def test_candidate_claim_is_idempotent_and_exclusive_between_tasks(self):
        store = Portfolio()
        store.add_source(-99, "Seed community", 1000)
        store.save_wall_page(-99, [{"id": 333, "date": 100, "text": "Historic post", "views": {"count": 50}}])
        self.assertEqual(store.enqueue_candidates(), 1)
        first = store.claim_pending_candidates("chat-task-a-run-1", limit=1)
        again = store.claim_pending_candidates("chat-task-a-run-1", limit=1)
        second = store.claim_pending_candidates("chat-task-b-run-1", limit=1)
        self.assertEqual(first, again)
        self.assertEqual(len(first["candidates"]), 1)
        self.assertEqual(second["candidates"], [])
        self.assertEqual(second["status"], "completed")
        effect = store.db.execute("SELECT * FROM effects WHERE owner_id=-99 AND post_id=333").fetchone()
        self.assertIsNone(effect)
        store.close()

    def test_expired_candidate_claim_requeues_without_creating_preview_effect(self):
        store = Portfolio()
        store.add_source(-99, "Seed community", 1000)
        store.save_wall_page(-99, [{
            "id": 334, "date": 100, "text": "Historic post",
            "_rkb_triage": {"deterministic_prefilter": {}, "opencode": {
                "decision": "keep", "history_relevance": "strong",
                "regional_relevance": "explicit", "historical_anchor": "strong",
                "commentability": "high", "social_fit": "appropriate",
                "media_unverified": False,
            }},
        }])
        store.enqueue_candidates()
        start = datetime(2026, 12, 22, 12, tzinfo=timezone.utc)
        first = store.claim_pending_candidates("abandoned-run", limit=1, lease_seconds=60, now=start)
        self.assertEqual(len(first["candidates"]), 1)
        repeated = store.claim_pending_candidates(
            "abandoned-run", limit=1, lease_seconds=60,
            now=datetime(2026, 12, 22, 12, 2, tzinfo=timezone.utc),
        )
        self.assertEqual(repeated["status"], "expired")
        self.assertEqual(repeated["candidates"], [])
        next_task = store.claim_pending_candidates(
            "new-run", limit=1, now=datetime(2026, 12, 22, 12, 2, tzinfo=timezone.utc),
        )
        self.assertEqual([x["candidate_id"] for x in next_task["candidates"]], ["vk:-99:334"])
        self.assertIsNone(store.db.execute("SELECT 1 FROM effects WHERE owner_id=-99 AND post_id=334").fetchone())
        store.close()

    def test_expired_invalid_candidate_is_abstained_before_new_claim_and_preview(self):
        store = Portfolio()
        store.add_source(-99, "Seed community", 1000)
        invalid_triage = {
            "decision": "maybe", "history_relevance": "plausible",
            "regional_relevance": "explicit", "historical_anchor": "plausible",
            "commentability": "medium", "social_fit": "appropriate",
            "media_unverified": False,
        }
        valid_triage = {
            "decision": "keep", "history_relevance": "strong",
            "regional_relevance": "explicit", "historical_anchor": "strong",
            "commentability": "high", "social_fit": "appropriate",
            "media_unverified": False,
        }
        store.save_wall_page(-99, [
            {"id": 335, "date": 100, "text": "Legacy maybe post",
             "_rkb_triage": {"deterministic_prefilter": {}, "opencode": invalid_triage}},
            {"id": 336, "date": 200, "text": "Current high-confidence post",
             "_rkb_triage": {"deterministic_prefilter": {}, "opencode": valid_triage}},
        ])
        self.assertEqual(store.enqueue_candidates(), 2)
        invalid_id = candidate_id(-99, 335)
        valid_id = candidate_id(-99, 336)
        original = store.db.execute(
            "SELECT triage_json FROM posts WHERE owner_id=-99 AND post_id=335"
        ).fetchone()["triage_json"]
        persisted_candidates = store.list_pending_candidates(10)
        self.assertEqual(
            {row["candidate_id"] for row in persisted_candidates},
            {invalid_id, valid_id},
        )

        # Model a claim persisted by the pre-fix code, using the same clock as reserve_claim_for_preview.
        start = datetime.now(timezone.utc).replace(microsecond=0)
        lease_until = start + timedelta(seconds=60)
        expired_at = start + timedelta(minutes=5)
        stamp = lambda value: value.isoformat(timespec="seconds").replace("+00:00", "Z")
        with store.db:
            store.db.execute("""
              INSERT INTO candidate_claims(request_key,candidates_json,created_at,lease_until,status)
              VALUES(?,?,?,?, 'active')
            """, (
                "legacy-claim",
                json.dumps(persisted_candidates, ensure_ascii=False, sort_keys=True),
                stamp(start),
                stamp(lease_until),
            ))
            store.db.execute("""
              UPDATE candidate_queue
              SET status='claimed',claim_request_key='legacy-claim',
                  lease_until=?,updated_at=?
              WHERE candidate_id IN (?,?)
            """, (stamp(lease_until), stamp(start), invalid_id, valid_id))

        expired = store.claim_pending_candidates(
            "legacy-claim", limit=2,
            now=expired_at,
        )
        self.assertEqual((expired["status"], expired["candidates"]), ("expired", []))
        stale_reservation = store.reserve_claim_for_preview("legacy-claim")
        self.assertEqual(stale_reservation, [])
        self.assertIsNone(store.db.execute(
            "SELECT 1 FROM effects WHERE owner_id=-99 AND post_id IN (335,336)"
        ).fetchone())

        second = store.claim_pending_candidates(
            "new-run", limit=2,
            now=expired_at,
        )
        self.assertEqual([row["candidate_id"] for row in second["candidates"]], [valid_id])
        stale_after_reclaim = store.reserve_claim_for_preview("legacy-claim")
        self.assertEqual(stale_after_reclaim, [])
        self.assertIsNone(store.db.execute(
            "SELECT 1 FROM effects WHERE owner_id=-99 AND post_id=336"
        ).fetchone())
        queue_row = store.db.execute(
            "SELECT status FROM candidate_queue WHERE candidate_id=?", (invalid_id,)
        ).fetchone()
        self.assertEqual(queue_row["status"], "abstained")
        review = store.db.execute(
            "SELECT decision,result_json FROM candidate_reviews WHERE candidate_id=?", (invalid_id,)
        ).fetchone()
        self.assertEqual(review["decision"], "abstain")
        self.assertEqual(json.loads(review["result_json"])["original_triage_json"], original)
        expired_claim = store.db.execute(
            "SELECT status FROM candidate_claims WHERE request_key='legacy-claim'"
        ).fetchone()
        self.assertEqual(expired_claim["status"], "expired")

        reserved = store.reserve_claim_for_preview("new-run")
        self.assertEqual([row["candidate_id"] for row in reserved], [valid_id])
        invalid_effect = store.db.execute(
            "SELECT * FROM effects WHERE owner_id=-99 AND post_id=335"
        ).fetchone()
        valid_effect = store.db.execute(
            "SELECT stage,mode FROM effects WHERE owner_id=-99 AND post_id=336"
        ).fetchone()
        self.assertIsNone(invalid_effect)
        self.assertEqual((valid_effect["stage"], valid_effect["mode"]), ("preview_reserved", "preview"))
        self.assertEqual(store.reserve_claim_for_preview("new-run"), reserved)
        self.assertEqual(store.reserve_claim_for_preview("legacy-claim"), [])
        store.close()


    def test_record_candidate_review_writes_evidence_and_preview_effect_atomically(self):
        store = Portfolio()
        store.add_source(-99, "Seed community", 1000)
        store.save_wall_page(-99, [{"id": 335, "date": 100, "text": "Historic post"}])
        store.enqueue_candidates()
        batch = store.claim_pending_candidates("review-run", limit=1)
        result = {
            "decision": "draft", "quality_score": 0.9,
            "claims": [{"claim": "The site was built in 1901", "status": "supported"}],
            "rkb_evidence": [{"title": "Regional book", "page": 42, "passage": "..."}],
            "strategy": "chronology", "draft_comment": "A source-backed addition.",
        }
        reserved = store.reserve_claim_for_preview("review-run")
        self.assertEqual(len(reserved), 1)
        pre_effect = store.db.execute("SELECT stage FROM effects WHERE owner_id=-99 AND post_id=335").fetchone()
        self.assertEqual(pre_effect["stage"], "preview_reserved")
        saved = store.record_candidate_review(batch["candidates"][0]["candidate_id"], "review-run", result)
        repeated = store.record_candidate_review(batch["candidates"][0]["candidate_id"], "review-run", result)
        self.assertTrue(saved["created"])
        self.assertFalse(repeated["created"])
        effect = store.db.execute("SELECT stage,mode FROM effects WHERE owner_id=-99 AND post_id=335").fetchone()
        self.assertEqual((effect["stage"], effect["mode"]), ("previewed", "preview"))
        review = store.db.execute("SELECT result_json FROM candidate_reviews WHERE candidate_id=?", ("vk:-99:335",)).fetchone()
        self.assertEqual(__import__("json").loads(review["result_json"])["rkb_evidence"][0]["page"], 42)
        self.assertEqual(store.db.execute("SELECT status FROM candidate_queue WHERE candidate_id='vk:-99:335'").fetchone()[0], "reviewed")
        store.close()

    def test_abstain_is_persisted_without_creating_publication_effect(self):
        store = Portfolio()
        store.add_source(-99, "Seed community", 1000)
        store.save_wall_page(-99, [{"id": 336, "date": 100, "text": "Weakly related post"}])
        store.enqueue_candidates()
        batch = store.claim_pending_candidates("abstain-run", limit=1)
        saved = store.record_candidate_review(batch["candidates"][0]["candidate_id"], "abstain-run", {
            "decision": "abstain", "quality_score": 0.1, "abstain_reason": "No relevant RKB evidence.",
            "claims": [], "rkb_evidence": [],
        })
        self.assertTrue(saved["created"])
        self.assertIsNone(store.db.execute("SELECT 1 FROM effects WHERE owner_id=-99 AND post_id=336").fetchone())
        self.assertEqual(store.db.execute("SELECT status FROM candidate_queue WHERE candidate_id='vk:-99:336'").fetchone()[0], "abstained")
        store.close()

    def test_candidate_queue_survives_portfolio_reopen(self):
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as temp_dir:
            path = str(Path(temp_dir) / "state.sqlite3")
            first = Portfolio(path)
            first.add_source(-99, "Seed community", 1000)
            first.save_wall_page(-99, [{"id": 337, "date": 100, "text": "Historic post"}])
            first.enqueue_candidates()
            first.close()
            reopened = Portfolio(path)
            batch = reopened.claim_pending_candidates("resumed-run", limit=1)
            self.assertEqual([x["candidate_id"] for x in batch["candidates"]], ["vk:-99:337"])
            reopened.close()

    def test_preview_outbox_reservation_survives_expired_claim_and_prevents_reissue(self):
        store = Portfolio()
        store.add_source(-99, "Seed community", 1000)
        store.save_wall_page(-99, [{
            "id": 338, "date": 100, "text": "Historic post",
            "_rkb_triage": {"deterministic_prefilter": {}, "opencode": {
                "decision": "keep", "history_relevance": "strong",
                "regional_relevance": "explicit", "historical_anchor": "strong",
                "commentability": "high", "social_fit": "appropriate",
                "media_unverified": False,
            }},
        }])
        store.enqueue_candidates()
        start = datetime.now(timezone.utc).replace(microsecond=0)
        batch = store.claim_pending_candidates("chatgpt-run-1", limit=1, lease_seconds=60, now=start)
        self.assertEqual(store.reserve_claim_for_preview("chatgpt-run-1"), batch["candidates"])
        expired = store.claim_pending_candidates(
            "chatgpt-run-1", limit=1, lease_seconds=60,
            now=start + timedelta(minutes=2),
        )
        self.assertEqual(expired["status"], "expired")
        self.assertEqual(store.reserve_claim_for_preview("chatgpt-run-1"), batch["candidates"])
        self.assertEqual(store.list_pending_candidates(10), [])
        next_batch = store.claim_pending_candidates(
            "chatgpt-run-2", limit=1,
            now=start + timedelta(minutes=2),
        )
        self.assertEqual(next_batch["candidates"], [])
        effect = store.db.execute("SELECT stage,mode FROM effects WHERE owner_id=-99 AND post_id=338").fetchone()
        self.assertEqual((effect["stage"], effect["mode"]), ("preview_reserved", "preview"))
        store.close()

    def test_preview_and_debug_reservation_never_repeat_same_post(self):
        store = Portfolio()
        first = store.preview_once(-1, 100, "A useful source-backed comment")
        second = store.preview_once(-1, 100, "Changed draft")
        self.assertTrue(first["created"])
        self.assertFalse(second["created"])
        with self.assertRaises(RuntimeError):
            store.reserve_publish(-1, 100, "draft", mode="debug")
        store.reserve_publish(2, 101, "debug draft", mode="debug")
        store.close()

    def test_unknown_publish_intent_cannot_be_reissued_with_new_key(self):
        store = Portfolio()
        effect = store.reserve_publish(2, 101, "draft", mode="debug")
        self.assertEqual(effect["request_key"], "rkb-comment-" + effect["request_key"].split("rkb-comment-")[-1])
        mark_unknown(store, 2, 101)
        with self.assertRaises(RuntimeError):
            store.reserve_publish(2, 101, "draft", mode="debug")
        store.confirm_published(2, 101, 501)
        store.confirm_published(2, 101, 501)
        with self.assertRaises(RuntimeError):
            store.confirm_published(2, 101, 502)
        store.close()

    def test_production_cap_counts_yesterday_intent_that_published_today(self):
        store = Portfolio()
        yesterday = datetime(2026, 12, 21, 20, tzinfo=timezone.utc)
        today = datetime(2026, 12, 22, 12, tzinfo=timezone.utc)
        effect = store.reserve_publish(3000, 900, "draft", mode="production", now=yesterday)
        store.db.execute(
            "UPDATE effects SET stage='published',published_at=?,provider_comment_id=? WHERE owner_id=? AND post_id=?",
            (today.isoformat().replace("+00:00", "Z"), 700, 3000, 900),
        )
        store.db.commit()
        self.assertEqual(store.production_slots_today(now=today), 1)
        self.assertEqual(store.published_today(now=today), 1)
        store.close()

    def test_production_daily_cap_counts_intents_and_excludes_debug(self):
        store = Portfolio()
        fixed = datetime(2026, 12, 22, 12, tzinfo=timezone.utc)
        for i in range(45):
            store.reserve_publish(1000+i, i+1, "debug", mode="debug", now=fixed)
        self.assertEqual(store.production_slots_today(now=fixed), 0)
        for i in range(DAILY_PRODUCTION_CAP):
            store.reserve_publish(2000+i, i+1, "production", mode="production", now=fixed)
        self.assertEqual(store.published_today(now=fixed), 0)
        self.assertEqual(store.production_slots_today(now=fixed), DAILY_PRODUCTION_CAP)
        with self.assertRaises(RuntimeError):
            store.reserve_publish(99999, 999, "over cap", mode="production", now=fixed)
        store.close()



    def test_reader_uses_user_session_only_after_token_required_response(self):
        calls = []
        reader = None
        def transport(method, params):
            calls.append(reader.active_token_index)
            if reader.active_token_index == 0:
                return {"error": {"error_code": 15, "error_msg": "Access denied: token required"}}
            return {"response": {"count": 1, "items": []}}
        reader = VKReader("service-session", fallback_tokens=["user-session"], transport=transport)
        page = reader.wall(-10, count=1)
        self.assertEqual(page["count"], 1)
        self.assertEqual(calls, [0, 1])
        self.assertEqual(reader.active_token_index, 1)

    def test_reader_does_not_fallback_around_private_wall_denial(self):
        calls = []
        reader = None
        def transport(method, params):
            calls.append(reader.active_token_index)
            return {"error": {"error_code": 30, "error_msg": "This profile is private"}}
        reader = VKReader("service-session", fallback_tokens=["user-session"], transport=transport)
        with self.assertRaises(VKAPIError):
            reader.wall(77, count=1)
        self.assertEqual(calls, [0])

    def test_candidate_handoff_contains_exact_post_text_and_safe_attachment_refs(self):
        store = Portfolio()
        store.add_source(-10, "Test community", 1000)
        store.save_wall_page(-10, [{
            "id": 880, "date": 123, "from_id": 456, "text": "Full original post text",
            "attachments": [{"type": "link", "link": {
                "url": "https://example.org/archive", "title": "Archive", "access_key": "do-not-export"
            }}],
        }])
        self.assertEqual(store.enqueue_candidates(), 1)
        batch = store.claim_pending_candidates("original-post-test", limit=1)
        item = batch["candidates"][0]
        self.assertEqual(item["original_text"], "Full original post text")
        self.assertEqual(item["author_id"], 456)
        self.assertEqual(item["attachments"], [{
            "type": "link", "url": "https://example.org/archive", "title": "Archive"
        }])
        store.close()

    def test_project_comment_and_replies_are_saved_as_one_conversation(self):
        store = Portfolio()
        store.add_source(-10, "Test community", 1000)
        store.save_wall_page(-10, [{
            "id": 881, "date": 123, "from_id": 456, "text": "Exact original post",
        }])
        saved = store.record_published_comment(
            -10, 881, 9901, "Exact text actually published",
            published_at="2026-12-22T12:00:00Z",
            rkb_evidence=[{"title": "Book", "page": 42}],
        )
        self.assertEqual(saved["source_post"]["text"], "Exact original post")
        self.assertEqual(saved["comment_text"], "Exact text actually published")
        self.assertEqual(saved["rkb_evidence"][0]["page"], 42)
        reply_result = store.save_comment_replies(-10, 881, 9901, [{
            "id": 9902, "from_id": 777, "date": 124, "text": "Reply text",
            "reply_to_comment": 9901,
        }])
        self.assertEqual(reply_result["saved"], 1)
        conversation = store.get_comment_conversation(-10, 881)
        self.assertEqual(conversation["replies"][0]["reply_id"], 9902)
        self.assertEqual(conversation["replies"][0]["parent_comment_id"], 9901)
        self.assertEqual(conversation["replies"][0]["text"], "Reply text")
        with self.assertRaises(RuntimeError):
            store.record_published_comment(-10, 881, 9903, "A different comment")
        store.close()

    def test_review_rejects_neural_cliche_before_persisting_preview(self):
        store = Portfolio()
        store.add_source(-10, "Test community", 1000)
        store.save_wall_page(-10, [{"id": 882, "date": 123, "text": "Original post"}])
        store.enqueue_candidates()
        batch = store.claim_pending_candidates("style-reject-test", limit=1)
        with self.assertRaisesRegex(ValueError, "style guard"):
            store.record_candidate_review(batch["candidates"][0]["candidate_id"], "style-reject-test", {
                "decision": "draft", "quality_score": 0.9,
                "claims": [{"claim": "Fact", "status": "supported"}],
                "rkb_evidence": [{"title": "Book", "page": 1}],
                "strategy": "context",
                "draft_comment": "Стоит отметить, что это действительно интересная история.",
            })
        self.assertEqual(
            store.db.execute("SELECT COUNT(*) FROM candidate_reviews").fetchone()[0], 0
        )
        self.assertIsNone(
            store.db.execute("SELECT 1 FROM effects WHERE owner_id=-10 AND post_id=882").fetchone()
        )
        store.close()

    def test_vk_comment_thread_reader_uses_read_only_api_method(self):
        calls = []
        def transport(method, params):
            calls.append((method, dict(params)))
            return {"response": {"count": 1, "current_level_count": 1, "items": [
                {"id": 9902, "from_id": 777, "date": 124, "text": "Reply",
                 "reply_to_comment": 9901}
            ]}}
        reader, store = VKReader("fixture", transport=transport), Portfolio()
        store.add_source(-10, "Test community", 1000)
        store.save_wall_page(-10, [{"id": 881, "date": 123, "text": "Post"}])
        store.record_published_comment(-10, 881, 9901, "Project comment")
        result = sync_comment_replies(reader, store, -10, 881, 9901)
        self.assertEqual((result["received"], result["saved"]), (1, 1))
        self.assertEqual(calls[0][0], "wall.getComments")
        self.assertEqual(calls[0][1]["comment_id"], 9901)
        self.assertEqual(store.get_comment_conversation(-10, 881)["replies"][0]["reply_id"], 9902)
        store.close()


    def test_wall_sample_excludes_pinned_post_and_preserves_vk_order(self):
        items = [
            {"id": 999, "date": 999, "is_pinned": 1, "text": "Pinned"},
            {"id": 100, "date": 900, "text": "Latest"},
            {"id": 99, "date": 800, "text": "Next"},
            {"id": 98, "date": 700, "text": "Older"},
        ]
        sample = select_sequential_wall_sample(items, 3)
        self.assertEqual([item["id"] for item in sample], [100, 99, 98])

    def test_wall_reader_uses_owner_filter_for_first_party_wall_sample(self):
        calls = []
        reader = VKReader("fixture", transport=lambda method, params: (
            calls.append((method, dict(params))) or {"response": {"count": 0, "items": []}}
        ))
        reader.wall(-10, count=31, filter="owner")
        self.assertEqual(calls[0][0], "wall.get")
        self.assertEqual(calls[0][1]["filter"], "owner")
        self.assertEqual(calls[0][1]["count"], 31)

    def test_reply_sync_rejects_truncated_nested_thread(self):
        calls = []
        def transport(method, params):
            calls.append(method)
            return {"response": {"count": 1, "items": [{
                "id": 9901, "thread": {"count": 11, "items": [
                    {"id": 9902 + i, "from_id": 777, "date": 124 + i, "text": f"Reply {i}"}
                    for i in range(10)
                ]},
            }]}}
        reader, store = VKReader("fixture", transport=transport), Portfolio()
        store.add_source(-10, "Test community", 1000)
        store.save_wall_page(-10, [{"id": 881, "date": 123, "text": "Post"}])
        store.record_published_comment(-10, 881, 9901, "Project comment")
        with self.assertRaisesRegex(RuntimeError, "truncated nested reply thread"):
            sync_comment_replies(reader, store, -10, 881, 9901)
        self.assertEqual(
            store.db.execute("SELECT COUNT(*) FROM comment_replies").fetchone()[0], 0
        )
        store.close()


    def test_reader_does_not_fallback_on_permission_denied_error_code_5(self):
        calls = []
        reader = None
        def transport(method, params):
            calls.append(reader.active_token_index)
            return {"error": {"error_code": 5, "error_msg": "Permission to perform this action is denied"}}
        reader = VKReader("service-session", fallback_tokens=["user-session"], transport=transport)
        with self.assertRaises(VKAPIError):
            reader.wall(-10, count=1)
        self.assertEqual(calls, [0])


    def test_crawler_source_metrics_split_decisions_and_blocked_by_owner_kind(self):
        def transport(method, params):
            if method == "wall.get":
                owner_id = int(params["owner_id"])
                if int(params.get("count", 100)) == 100:
                    return {"response": {"count": 0, "items": []}}
                return {"response": {"count": 1, "items": [
                    {"id": 900000 + abs(owner_id), "date": 500, "text": "Short public sample post"}
                ]}}
            if method == "groups.getById":
                group_id = int(params["group_ids"])
                if group_id == 101:
                    return {"error": {"error_code": 30, "error_msg": "Community is private"}}
                return {"response": {"groups": [
                    {"id": group_id, "name": f"Community {group_id}", "members_count": 100}
                ]}}
            if method == "users.get":
                user_id = int(params["user_ids"])
                return {"response": [{
                    "id": user_id, "first_name": "Candidate",
                    "last_name": str(user_id), "counters": {"followers": 100},
                }]}
            raise AssertionError((method, params))

        reader, store = VKReader("fixture", transport=transport), Portfolio()
        store.add_source(-20, "Monitored community root", 1000)
        store.add_source(30, "Monitored profile root", 1000)
        store.save_discovery_page(
            -20, "members", offset=0, total=2, user_ids=[-101, -102], scanned=2,
        )
        store.save_discovery_page(
            30, "followers", offset=0, total=2, user_ids=[201, 202], scanned=2,
        )
        with store.db:
            store.db.execute("UPDATE seen_profiles SET state='review' WHERE user_id IN (-102, 202)")
        decisions = {-102: "include", 201: "review", 202: "exclude"}
        result = run_preview_cycle(
            reader, store, "crawler-kind-metrics",
            wall_sources=2, wall_pages=1, discovery_pages=0, profile_samples=4,
            posts_per_source=1,
            triage_post=lambda *_: self.fail("empty monitored walls must not invoke post triage"),
            triage_source=lambda sample: {
                "decision": decisions[sample["owner_id"]],
                "reason": "deterministic fixture decision",
            },
        )
        metrics = result["metrics"]
        self.assertEqual(metrics["crawler_community_sample_attempts"], 2)
        self.assertEqual(metrics["crawler_profile_sample_attempts"], 2)
        self.assertEqual(metrics["crawler_community_new_sample_attempts"], 1)
        self.assertEqual(metrics["crawler_community_review_sample_attempts"], 1)
        self.assertEqual(metrics["crawler_profile_new_sample_attempts"], 1)
        self.assertEqual(metrics["crawler_profile_review_sample_attempts"], 1)
        self.assertEqual(
            metrics["crawler_community_new_sample_attempts"] + metrics["crawler_community_review_sample_attempts"],
            metrics["crawler_community_sample_attempts"],
        )
        self.assertEqual(
            metrics["crawler_profile_new_sample_attempts"] + metrics["crawler_profile_review_sample_attempts"],
            metrics["crawler_profile_sample_attempts"],
        )
        self.assertEqual(metrics["crawler_community_samples_completed"], 1)
        self.assertEqual(metrics["crawler_profile_samples_completed"], 2)
        self.assertEqual(metrics["crawler_community_samples_blocked"], 1)
        self.assertEqual(metrics["crawler_profile_samples_blocked"], 0)
        self.assertEqual(metrics["crawler_community_sources_blocked"], 1)
        self.assertEqual(metrics["crawler_profile_sources_blocked"], 0)
        self.assertEqual(metrics["crawler_community_sample_posts_fetched"], 1)
        self.assertEqual(metrics["crawler_profile_sample_posts_fetched"], 2)
        self.assertEqual(metrics["crawler_community_triage_assessed"], 1)
        self.assertEqual(metrics["crawler_profile_triage_assessed"], 2)
        self.assertEqual(metrics["crawler_community_sources_included"], 1)
        self.assertEqual(metrics["crawler_community_sources_reviewed"], 0)
        self.assertEqual(metrics["crawler_community_sources_excluded"], 0)
        self.assertEqual(metrics["crawler_profile_sources_included"], 0)
        self.assertEqual(metrics["crawler_profile_sources_reviewed"], 1)
        self.assertEqual(metrics["crawler_profile_sources_excluded"], 1)
        self.assertEqual(metrics["blocked"], 1)
        self.assertEqual(metrics["candidate_queue_pending_before"], 0)
        self.assertEqual(metrics["candidate_queue_pending_after"], 0)
        self.assertEqual(metrics["stop_reason"], "completed")
        self.assertEqual(metrics["stop_stage"], "cycle_complete")
        store.close()



    def test_crawler_sample_attempt_state_is_captured_before_triage_unavailable(self):
        def transport(method, params):
            if method == "users.get":
                user_id = int(params["user_ids"])
                return {"response": [{
                    "id": user_id, "first_name": "Candidate",
                    "last_name": str(user_id), "counters": {"followers": 100},
                }]}
            if method == "wall.get":
                return {"response": {"count": 1, "items": [
                    {"id": 910201, "date": 501, "text": "A concrete local history post"}
                ]}}
            raise AssertionError((method, params))

        reader, store = VKReader("fixture", transport=transport), Portfolio()
        store.add_source(30, "Monitored profile root", 1000)
        store.save_discovery_page(
            30, "followers", offset=0, total=1, user_ids=[201], scanned=1,
        )
        with store.db:
            store.db.execute("UPDATE seen_profiles SET state='review' WHERE user_id=201")

        def unavailable(_sample):
            raise TriageUnavailable("provider_free_limit", context="source sampling fixture")

        def unavailable_post(post, _source, _prefilter):
            self.assertEqual(post["id"], 910201)
            raise TriageUnavailable("provider_free_limit", context="monitor wall fixture")

        try:
            result = run_preview_cycle(
                reader, store, "crawler-state-triage-resumable",
                wall_sources=1, wall_pages=1, discovery_pages=0, profile_samples=1,
                posts_per_source=1,
                triage_post=unavailable_post,
                triage_source=unavailable,
            )
            metrics = result["metrics"]
            self.assertEqual(metrics["crawler_profile_sample_attempts"], 1)
            self.assertEqual(metrics["crawler_profile_new_sample_attempts"], 0)
            self.assertEqual(metrics["crawler_profile_review_sample_attempts"], 1)
            self.assertEqual(
                metrics["crawler_profile_new_sample_attempts"] + metrics["crawler_profile_review_sample_attempts"],
                metrics["crawler_profile_sample_attempts"],
            )
            self.assertEqual(metrics["source_triage_errors"], 1)
            self.assertEqual(metrics["crawler_profile_triage_errors"], 1)
            self.assertEqual(metrics["opencode_triage_errors"], 1)
            self.assertEqual(metrics["errors"], 2)
            self.assertEqual(metrics["stop_reason"], "completed_with_errors")
            self.assertEqual(metrics["stop_stage"], "cycle_finished_with_errors")
            self.assertEqual(metrics["sources_scanned"], 1)
            self.assertEqual(metrics["wall_pages"], 1)
            self.assertEqual(
                store.db.execute(
                    "SELECT decision FROM scan_marks WHERE owner_id=30 AND post_id=910201"
                ).fetchone()["decision"],
                "new_pending",
            )
        finally:
            store.close()

    def test_collect_wall_separates_model_exclude_from_high_confidence_gate_rejection(self):
        posts = [
            {"id": 1001, "date": 400, "text": "Дом построен в 1905 году в Славске."},
            {"id": 1002, "date": 399, "text": "Историческое здание сносят в Калининграде после долгой борьбы."},
            {"id": 1003, "date": 398, "text": "Улица города и старый дом, история местных жителей."},
            {"id": 1004, "date": 397, "text": "Рекламное сообщение о скидке."},
        ]
        reader, store = VKReader(
            "fixture",
            transport=lambda method, params: {"response": {"count": len(posts), "items": posts}},
        ), Portfolio()
        store.add_source(-10, "Local source")

        decisions = {
            1001: ("keep", False),
            1002: ("keep", True),
            1003: ("maybe", False),
            1004: ("exclude", False),
        }

        def triage(post, source, prefilter):
            decision, media_unverified = decisions[post["id"]]
            if decision == "keep":
                return {
                    "post_id": post["id"], "decision": decision,
                    "history_relevance": "strong", "regional_relevance": "explicit",
                    "historical_anchor": "strong", "commentability": "high",
                    "media_unverified": media_unverified, "score": 95,
                    "reason": "A specific local historical anchor supports a useful addition.",
                    "signals": ["named_historical_anchor"],
                }
            if decision == "maybe":
                return {
                    "post_id": post["id"], "decision": decision,
                    "history_relevance": "plausible", "regional_relevance": "implicit",
                    "historical_anchor": "plausible", "commentability": "medium",
                    "media_unverified": False, "score": 55,
                    "reason": "A local context exists but needs a stronger anchor.",
                    "signals": ["local_context"],
                }
            return {
                "post_id": post["id"], "decision": decision,
                "history_relevance": "weak", "regional_relevance": "implicit",
                "historical_anchor": "none", "commentability": "low",
                "media_unverified": False, "score": 10,
                "reason": "No useful historical contribution is available.",
                "signals": [],
            }

        result = collect_wall(
            reader, store, store.sources()[0], pages=1, max_new_posts=4,
            triage_post=triage,
        )
        self.assertEqual(result["opencode_attempted"], 4)
        self.assertEqual(result["opencode_assessed"], 4)
        self.assertEqual(result["opencode_keep"], 2)
        self.assertEqual(result["opencode_maybe"], 1)
        self.assertEqual(result["opencode_decision_excluded"], 1)
        self.assertEqual(result["high_confidence_gate_passed"], 1)
        self.assertEqual(result["high_confidence_gate_rejected"], 1)
        self.assertEqual(result["opencode_excluded"], 2)
        self.assertEqual(result["shortlisted_posts_saved"], 1)
        store.close()


    def test_legacy_pending_candidates_failing_ur025_are_abstained_without_losing_provenance(self):
        store = Portfolio()
        store.add_source(-99, "Seed community", 1000)
        invalid_triage = {
            "decision": "maybe", "history_relevance": "plausible",
            "regional_relevance": "explicit", "historical_anchor": "plausible",
            "commentability": "medium", "social_fit": "appropriate",
            "media_unverified": False,
        }
        valid_triage = {
            "decision": "keep", "history_relevance": "strong",
            "regional_relevance": "explicit", "historical_anchor": "strong",
            "commentability": "high", "social_fit": "appropriate",
            "media_unverified": False,
        }
        store.save_wall_page(-99, [
            {"id": 901, "date": 100, "text": "Legacy maybe post",
             "_rkb_triage": {"deterministic_prefilter": {}, "opencode": invalid_triage}},
            {"id": 902, "date": 200, "text": "Current high-confidence post",
             "_rkb_triage": {"deterministic_prefilter": {}, "opencode": valid_triage}},
        ])
        self.assertEqual(store.enqueue_candidates(), 2)
        invalid_id = candidate_id(-99, 901)
        original = store.db.execute(
            "SELECT triage_json FROM posts WHERE owner_id=-99 AND post_id=901"
        ).fetchone()["triage_json"]
        now = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
        with store.db:
            store.db.execute("""
              INSERT INTO effects(owner_id,post_id,candidate_id,request_key,stage,mode,draft_sha,
                provider_comment_id,published_at,created_at,updated_at)
              VALUES(?,?,?,?, 'preview_reserved','preview',?,NULL,NULL,?,?)
            """, (
                -99, 901, invalid_id, store._key(-99, 901),
                "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
                now, now,
            ))

        reconciled = store.reconcile_noncompliant_pending_candidates()
        self.assertEqual(reconciled, {"count": 1, "candidate_ids": [invalid_id]})
        self.assertEqual(
            store.db.execute(
                "SELECT status FROM candidate_queue WHERE candidate_id=?", (invalid_id,)
            ).fetchone()["status"],
            "abstained",
        )
        saved_review = store.db.execute(
            "SELECT decision,result_json FROM candidate_reviews WHERE candidate_id=?", (invalid_id,)
        ).fetchone()
        self.assertEqual(saved_review["decision"], "abstain")
        self.assertEqual(json.loads(saved_review["result_json"])["original_triage_json"], original)
        effect = store.db.execute(
            "SELECT stage,mode,provider_comment_id,published_at FROM effects WHERE owner_id=-99 AND post_id=901"
        ).fetchone()
        self.assertEqual(tuple(effect), ("preview_reserved", "preview", None, None))
        self.assertEqual(store.reconcile_noncompliant_pending_candidates(), {"count": 0, "candidate_ids": []})

        claimed = store.claim_pending_candidates("current-run", limit=1)
        self.assertEqual([x["candidate_id"] for x in claimed["candidates"]], [candidate_id(-99, 902)])
        store.close()

if __name__ == "__main__":
    unittest.main()

