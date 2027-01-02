"""Direct execution requires Playwright and Chromium. Discovery keeps these optional."""

from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import unittest

try:
    from playwright.sync_api import Error, sync_playwright
except ImportError:
    if __name__ == "__main__":
        raise
    sync_playwright = None


DOCS = Path(__file__).resolve().parents[1] / "docs"
URL = (DOCS / "practice.html").as_uri()
START = datetime(2026, 7, 9, 12, tzinfo=timezone.utc)
KEY = "agentcompany.practice.v1"

# The app accepts even a mistaken reference as text. It must never grade it.
PACKET = {
    "question": "两家印刷店质量相同，甲收 30 元，乙收 40 元。只看总价，选哪家？",
    "answer": "原题参考 <b>甲</b> 便宜 10 元。",
    "changes": [
        {"fact": "甲改收 35 元。", "answer": "第一份参考，仍选甲。"},
        {"fact": "甲改收 50 元。", "answer": "第二份参考，改选乙。"},
    ],
}


@unittest.skipUnless(sync_playwright, "Optional browser checks require Playwright")
class Practice(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        playwright = sync_playwright().start()
        cls.addClassCleanup(playwright.stop)
        try:
            cls.browser = playwright.chromium.launch()
        except Error as exc:
            if __name__ != "__main__" and "Executable doesn't exist" in str(exc):
                raise unittest.SkipTest("Optional checks require Playwright's Chromium") from exc
            raise
        cls.addClassCleanup(cls.browser.close)

    def setUp(self):
        context = self.browser.new_context(viewport={"width": 360, "height": 800})
        self.addCleanup(context.close)
        page = self.page = context.new_page()
        page.set_default_timeout(4000)
        self.errors = []
        page.on("pageerror", lambda e: self.errors.append(str(e)))
        page.on("request", lambda r: self.errors.append(r.url) if r.url.startswith("http") else None)
        page.clock.set_fixed_time(START)
        page.goto(URL)

    def tearDown(self):
        self.assertEqual(self.errors, [])
        self.assertTrue(self.page.evaluate("document.documentElement.scrollWidth <= innerWidth"))

    @property
    def text(self):
        return self.page.locator("#app").inner_text()

    def stored(self):
        return self.page.evaluate("key => localStorage.getItem(key)", KEY)

    def click(self, action):
        self.page.locator(f'button[data-do="{action}"]').first.click()

    def view(self, name):
        self.page.locator(f'nav [data-view="{name}"]').click()

    def pick(self, label):
        self.page.get_by_role("radio", name=label, exact=True).check()
        self.page.locator("#exercise button[type=submit]").click()

    def enable(self):
        self.click("manage")
        self.click("enable")

    def fact(self, value):
        self.page.locator("#amount").fill(value)
        self.page.locator("#verify button[type=submit]").click()

    def test_map_and_first_attempt(self):
        self.page.goto((DOCS / "maps.html").as_uri())
        self.page.get_by_role("button", name="独立应用").click()
        self.assertNotIn("保留 13:00 装车", self.page.locator("#story").inner_text())
        self.page.locator("#story summary").click()
        self.assertIn("保留 13:00 装车", self.page.locator("#story").inner_text())
        self.page.locator("#story a.practice").click()
        self.assertNotIn("只做 5 期", self.text)
        self.pick("选松果")
        self.assertIn("只做 5 期", self.text)
        self.assertNotIn("280", self.text)
        self.pick("选麦田")
        self.assertNotIn("280", self.text)
        self.fact("约三百")
        self.assertIn("请填写一个整数", self.text)
        self.fact("290")
        self.assertIn("两次都选对", self.text)
        self.assertIn("应为「280 元」", self.text)
        self.view("progress")
        self.assertIn("1 / 1 组", self.text)
        self.assertIn("依据答对 0 / 1 问", self.text)
        self.assertIsNone(self.stored())
        self.page.reload()
        self.assertNotIn("只做 5 期", self.text)

    def test_active_step_survives_forced_colors(self):
        page = self.page
        page.emulate_media(forced_colors="active", reduced_motion="reduce")
        current = page.locator("nav [aria-pressed=true]")
        self.assertIn("underline", current.evaluate("e => getComputedStyle(e).textDecorationLine"))
        for i in range(2):
            steps = page.locator(".steps span")
            self.assertEqual(steps.nth(i).get_attribute("aria-current"), "step")
            self.assertIsNone(steps.nth(1 - i).get_attribute("aria-current"))
            widths = steps.evaluate_all("els => els.map(e => parseFloat(getComputedStyle(e).borderBottomWidth))")
            self.assertGreater(widths[i], widths[1 - i])
            self.pick("选松果")

    def test_bookmarks_switch_views_in_the_same_open_file(self):
        # A browser can navigate between these addresses without reloading.
        self.page.locator("#note").fill("依据留在这里")
        self.page.get_by_role("radio", name="选麦田").check()
        self.page.goto(URL + "#decision")
        self.page.locator("#work textarea").fill("我先决定")
        self.page.goto(URL + "#compare")
        self.page.locator("[data-do=trial-start]").wait_for()
        self.page.goto(URL + "#bring")
        self.page.locator("[data-do=copy]").wait_for()
        self.page.goto(URL + "#decision")
        self.assertEqual(self.page.locator("#work textarea").input_value(), "我先决定")
        self.page.goto(URL + "#practice")
        self.assertEqual(self.page.locator("#note").input_value(), "依据留在这里")
        self.assertTrue(self.page.get_by_role("radio", name="选麦田").is_checked())
        self.assertIsNone(self.stored())

    def test_first_choice_survives_reload_but_free_text_does_not(self):
        self.enable()
        self.page.locator("#note").fill("按每期费用算")
        self.pick("选松果")
        self.assertNotIn("按每期费用算", self.stored())
        self.page.reload()
        self.assertIn("只做 5 期", self.text)
        self.click("hint")
        self.pick("选麦田")
        self.page.reload()
        self.fact("２８０ 元")
        self.assertIn("独立选择", self.text)
        self.assertIn("提示后选择", self.text)
        self.assertIn("这条依据正确", self.text)
        self.view("progress")
        self.assertIn("0 / 1 组", self.text)
        self.assertIn("用过提示", self.text)
        self.assertIn("还没有独立核对依据", self.page.locator(".stats").inner_text())

    def test_earliest_return_and_spacing(self):
        self.enable()
        self.pick("选松果")
        self.pick("选松果")
        self.click("skip")
        self.assertIn("应选「选麦田」", self.text)
        for day, title, choices, answer in [
            (1, "借一台投影仪", ("北街店", "桥西店"), "240"),
            (4, "咖啡车的纸杯", ("青禾", "青禾"), "90"),
            (11, "报一季游泳课", ("花费相同", "办十次卡"), "0"),
            (12, "一箱书的运费", ("纸船", "纸船"), "1"),
        ]:
            with self.subTest(day=day):
                at = START + timedelta(days=day)
                self.page.clock.set_fixed_time(at - timedelta(milliseconds=1))
                self.page.reload()
                self.assertNotIn(title, self.text)
                self.page.clock.set_fixed_time(at)
                self.page.reload()
                self.assertIn(title, self.text)
                for choice in choices:
                    self.pick(choice)
                self.fact(answer)
        self.view("progress")
        self.assertIn("0 / 1 组", self.text)
        self.assertIn("4 / 4 组", self.text)
        self.assertIn("依据答对 3 / 4 问", self.text)

    def test_seen_hint_and_reveal_are_separate(self):
        self.click("seen")
        self.pick("选松果")
        self.pick("选麦田")
        self.click("skip")
        self.click("next")
        self.click("hint")
        self.pick("可以直接下单")
        self.pick("可以直接下单")
        self.click("skip")
        self.click("next")
        self.click("reveal")
        self.view("progress")
        self.assertIn("0 / 3 组", self.text)
        self.assertIn("见过或有外援", self.text)
        self.assertIn("用过提示", self.text)
        self.assertIn("直接核对", self.text)

    def test_revisit_keeps_history_and_the_next_attempt_separate(self):
        self.enable()
        self.pick("选松果")
        self.pick("选麦田")
        self.click("skip")
        self.click("next")
        self.page.locator("#note").fill("另一道题的理由")
        self.pick("可以直接下单")
        saved = self.stored()
        self.view("progress")
        self.click("review")
        dialog = self.page.locator("dialog")
        self.assertNotIn("280 元", dialog.inner_text())
        dialog.locator("summary").click()
        self.assertIn("280 元", dialog.inner_text())
        self.assertNotIn("另一道题的理由", dialog.inner_text())
        self.page.keyboard.press("Escape")
        self.view("practice")
        self.assertIn("40 元", self.text)
        self.assertEqual(self.stored(), saved)

    def test_total_can_hide_a_gain_and_a_loss(self):
        self.enable()
        self.pick("选松果")
        self.pick("选麦田")
        self.fact("290")
        self.click("next")
        self.pick("可以直接下单")
        self.pick("可以直接下单")
        self.fact("40")
        self.click("next")
        self.click("reveal")

        self.page.clock.set_fixed_time(START + timedelta(days=1))
        self.page.reload()
        self.pick("北街店")
        self.pick("桥西店")
        self.fact("240")
        self.click("next")
        self.pick("可以交印")
        self.pick("还须取得许可")
        self.page.get_by_role("radio", name="手册封面").check()
        self.page.locator("#verify .primary").click()
        self.click("next")
        self.click("reveal")
        self.view("progress")
        comparison = self.page.locator("#paired").inner_text()
        self.assertRegex(comparison, r"从有错到全对\s+比较实际花费")
        self.assertRegex(comparison, r"从全对到有错\s+核对权限与承诺")
        self.assertRegex(comparison, r"作答不全或有帮助\s+判断能否提前")

    def test_offline_example_uses_the_same_two_blind_decisions(self):
        page = self.page
        self.view("bring")
        paste = page.locator("#paste")
        example = page.get_by_role("button", name="用调色工坊示例")
        self.assertTrue(example.is_visible(), "There should be a way to try this without another chat")
        paste.fill("一份没复制完整的练习")
        self.assertTrue(example.is_hidden())
        paste.clear()
        example.click()
        self.assertTrue(paste.is_hidden())
        self.assertNotIn("师傅报出", self.text)
        self.click("replace")
        self.assertTrue(paste.is_visible())
        example.click()
        page.locator("#receive [value=now]").click()
        self.assertIn("师傅报出", self.text)
        self.assertNotIn("电子秤", self.text)
        self.assertNotIn("师傅只在", self.text)
        for answer in ("我的决定和依据", "核对用量是谁算的"):
            self.assertNotIn("还缺一次", self.text)
            page.locator("#write-in").fill(answer)
            page.locator("#write .primary").click()
            self.assertEqual(sum(s in self.text for s in ("电子秤", "师傅只在")), 1)
        self.assertIn("还缺一次", self.text)
        page.locator(".sheet details summary").click()
        self.assertIn("电子秤", self.text)
        self.assertIn("师傅只在", self.text)
        self.enable()
        state = json.loads(self.stored())
        self.assertEqual(len(state["own"]), 1)
        self.assertEqual(state["attempts"], [])
        self.assertNotIn("核对用量是谁算的", self.stored())
        self.view("bring")
        self.assertTrue(example.is_hidden())
        paste.fill(json.dumps(PACKET))
        page.locator("#receive [value=now]").click()
        self.assertIn(PACKET["question"], self.text)

    def test_chat_task_waits_and_self_assessment_never_counts_as_a_pass(self):
        self.view("bring")
        raw = json.dumps(PACKET, ensure_ascii=False)
        paste = self.page.locator("#paste")
        paste.fill('{"question": "只有题面"}')
        self.page.locator("button[value=later]").click()
        self.assertIn("需要一道完整的题", self.text)
        paste.fill(f"```json\n{raw}\n```")
        self.assertTrue(paste.is_hidden())
        self.page.locator("button[value=later]").click()
        self.assertIsNone(self.stored())
        self.enable()
        self.page.reload()
        self.assertNotIn(PACKET["question"], self.text)
        self.view("bring")
        paste.fill(raw)
        self.page.locator("button[value=later]").click()
        self.assertIn("已在列表里", self.text)
        self.page.clock.set_fixed_time(START + timedelta(days=1))
        self.page.reload()
        self.assertIn(PACKET["question"], self.text)
        self.assertNotIn("改收", self.text)
        self.assertNotIn("原题参考", self.text)
        self.click("builtin")
        self.assertIn("给播客做字幕", self.text)
        self.assertIsNone(json.loads(self.stored())["own"][0]["result"])
        self.click("own")
        for i in range(2):
            self.page.locator("#write-in").fill("先写下自己的判断")
            self.page.locator("#write .primary").click()
            if not i:
                self.assertEqual(sum(c["fact"] in self.text for c in PACKET["changes"]), 1)
                self.assertNotIn("原题参考", self.text)
        self.assertIn("原题参考 <b>甲</b>", self.text)
        self.page.locator('[data-mark="bad"]').click()
        self.assertIn("缺少条件", self.text)
        self.page.locator('[data-mark="again"]').click()
        self.assertIn("去出新题", self.text)
        self.page.locator('[data-mark="yes"]').click()
        self.assertNotIn("先写下自己的判断", self.stored())
        self.page.reload()
        self.view("progress")
        self.assertIn("自评能说明", self.text)
        self.assertNotIn("1 / 1 组", self.text)
        self.click("remove")
        self.click("delete-own")
        self.assertEqual(json.loads(self.stored())["own"], [])

    def test_restore_validates_before_replacement(self):
        self.enable()
        self.click("reveal")
        saved = self.stored()
        self.click("manage")
        with self.page.expect_download() as event:
            self.click("export")
        download = event.value.path()
        self.assertEqual(json.loads(download.read_text("utf8")), json.loads(saved))
        self.click("disable")
        self.click("drop")
        self.assertIsNone(self.stored())
        self.page.reload()
        self.enable()
        before = self.stored()
        self.click("manage")
        invalid = json.loads(saved)
        invalid["attempts"] *= 2
        file = self.page.locator("#file")
        file.set_input_files({"name": "bad.json", "mimeType": "application/json",
                              "buffer": json.dumps(invalid).encode()})
        self.page.locator("#file-error").wait_for(state="visible")
        self.assertEqual(self.stored(), before)
        file.set_input_files(download)
        self.page.locator("button[data-do=restore]").wait_for()
        self.assertEqual(self.stored(), before)
        self.click("restore")
        self.assertEqual(self.stored(), saved)
        self.click("manage")
        self.click("reset")
        self.click("erase")
        self.assertIsNone(self.stored())

    def test_clock_change_cannot_turn_a_real_backup_into_an_unreadable_record(self):
        self.enable()
        self.click("reveal")
        tomorrow = START + timedelta(days=1)
        self.page.clock.set_fixed_time(tomorrow)
        self.page.reload()
        self.pick("北街店")
        self.click("manage")
        with self.page.expect_download() as event:
            self.click("export")
        file = event.value.path()
        self.click("disable")
        self.click("drop")
        self.page.clock.set_fixed_time(START)
        self.page.reload()
        self.enable()
        original = self.stored()
        self.click("manage")
        self.page.locator("#file").set_input_files(file)
        self.page.locator("#file-error").wait_for(state="visible")
        self.assertIn("时间", self.page.locator("#file-error").inner_text())
        self.assertEqual(self.stored(), original)
        self.page.clock.set_fixed_time(tomorrow)
        self.page.locator("#file").set_input_files(file)
        self.click("restore")
        self.page.clock.set_fixed_time(tomorrow - timedelta(seconds=1))
        self.click("reveal")
        self.assertEqual(len(json.loads(self.stored())["attempts"]), 1)
        self.page.clock.set_fixed_time(tomorrow)
        self.click("reveal")
        self.page.reload()
        self.assertEqual(len(json.loads(self.stored())["attempts"]), 2)
        self.assertNotIn("原记录无法读取", self.page.locator("body").inner_text())

    def test_stale_tab_cannot_overwrite_other_work(self):
        self.enable()
        other = self.page.context.new_page()
        other.goto(URL)
        self.pick("选松果")
        locked = self.stored()
        other.locator("button[data-do=reveal]").click()
        self.assertEqual(self.stored(), locked)
        self.assertIn("仅本页", other.locator("#storage").inner_text())

    def test_work_check_needs_separate_evidence_and_keeps_the_draft_private(self):
        note = "当天只批了装箱，我先不安排发货。"
        self.page.evaluate("""() => Object.defineProperty(navigator, 'clipboard', {
            value: { writeText: async text => { window.copied = text } }
        })""")
        self.enable()
        self.view("work")
        self.page.locator("[name=decision]").fill(note)
        self.page.locator("[name=area]").select_option("scope")
        self.page.locator("[name=help]").select_option("no")
        self.page.locator("#work .primary").click()
        self.page.locator(".work summary").click()
        self.click("copy-check")
        copied = self.page.evaluate("window.copied")
        self.assertIn("只给建议", copied)
        self.assertNotIn(note, copied)
        self.view("practice")
        self.view("work")
        self.assertIn(note, self.text)
        self.assertNotIn(note, self.stored())
        self.page.locator("[name=evidence]").select_option("source")
        self.page.locator("[name=result]").select_option("held")
        self.page.locator("[name=evidence]").select_option("none")
        self.assertFalse(self.page.locator("[name=result]").is_visible())
        self.page.locator("#work .primary").click()
        self.assertIn("暂不下结论", self.text)
        self.assertNotIn(note, self.text)
        self.assertNotIn(note, self.stored())
        stored = json.loads(self.stored())
        self.assertEqual(stored["work"][0]["result"], "open")
        self.assertEqual(stored["attempts"], [])
        self.assertEqual(stored["own"], [])
        self.page.reload()
        self.view("work")
        self.page.locator("#work-log summary").click()
        self.assertIn("其中 0 次先独立判断", self.text)
        self.click("remove-work")
        self.click("delete-work")
        self.assertEqual(json.loads(self.stored())["work"], [])

    def test_work_comparison_skips_assisted_and_unrelated_decisions(self):
        self.enable()
        for day, area, help_used, result, minutes in [
            (0, "cost", "no", "revise", "7"),
            (1, "cost", "yes", "held", "12"),
            (2, "scope", "no", "held", "5"),
            (3, "cost", "no", "held", "8"),
        ]:
            self.page.clock.set_fixed_time(START + timedelta(days=day))
            self.page.reload()
            self.view("work")
            self.page.locator("[name=decision]").fill("先查这条条款的范围。")
            self.page.locator("[name=area]").select_option(area)
            self.page.locator("[name=help]").select_option(help_used)
            self.page.locator("#work .primary").click()
            self.page.locator("[name=evidence]").select_option("source")
            self.page.locator("[name=result]").select_option(result)
            self.page.locator("[name=minutes]").fill(minutes)
            self.page.locator("#work .primary").click()
            self.assertEqual("上次可对照的独立判断" in self.text, day == 3)
        self.assertIn("上次用了 7 分钟，这次 8 分钟", self.text)
        self.assertIn("需要修正", self.text)
        self.view("practice")
        self.assertIn("给播客做字幕", self.text)

    def write_call(self, help_used="no", area="cost"):
        self.page.locator("[name=decision]").fill("按整单到手价比较。")
        self.page.locator("[name=area]").select_option(area)
        self.page.locator("[name=help]").select_option(help_used)

    def record_call(self, minutes, evidence="source"):
        self.page.locator("[name=evidence]").select_option(evidence)
        if evidence != "none":
            self.page.locator("[name=result]").select_option("revise")
        self.page.locator("[name=minutes]").fill(str(minutes))
        self.page.locator("#work .primary").click()

    def test_work_interval_ends_at_first_words_not_confirmation_or_reply(self):
        yesterday = START.replace(hour=16)
        today = yesterday + timedelta(days=1)
        for start, confirm, expected in [(9, 9, False), (9, 17, False), (16, 16, True), (17, 17, True)]:
            with self.subTest(start=start, confirm=confirm):
                self.page.clock.set_fixed_time(yesterday)
                self.page.reload()
                self.view("work")
                self.write_call()
                self.page.locator("#work .primary").click()
                self.record_call(9)

                self.click("new-work")
                self.page.clock.set_fixed_time(today.replace(hour=start))
                self.write_call()
                self.page.clock.set_fixed_time(today.replace(hour=confirm))
                self.page.locator("#work .primary").click()
                self.page.clock.set_fixed_time(today.replace(hour=17, minute=10))
                self.record_call(4)
                self.assertEqual("上次可对照的独立判断" in self.text, expected)

    def test_edits_and_switching_views_keep_the_earlier_eligible_result(self):
        self.view("work")
        for day, minutes in [(0, 11), (1, 7)]:
            self.page.clock.set_fixed_time(START + timedelta(days=day))
            self.write_call()
            self.page.locator("#work .primary").click()
            self.record_call(minutes)
            self.click("new-work")
        boundary = START + timedelta(days=2)
        self.page.clock.set_fixed_time(boundary - timedelta(seconds=1))
        self.write_call()
        self.page.locator("[name=decision]").fill("")
        self.view("practice")
        self.page.clock.set_fixed_time(boundary)
        self.view("work")
        self.write_call()
        self.page.locator("#work .primary").click()
        self.record_call(5)
        self.assertIn("上次用了 11 分钟，这次 5 分钟", self.text)
        self.assertNotIn("上次用了 7 分钟", self.text)

    def test_discard_starts_a_new_interval_and_unchecked_results_do_not_pair(self):
        self.view("work")
        self.write_call()
        self.page.locator("#work .primary").click()
        self.record_call(8)
        self.click("new-work")
        self.write_call()
        self.page.clock.set_fixed_time(START + timedelta(days=1))
        self.click("drop-work")
        self.click("discard-work")
        self.write_call()
        self.page.locator("#work .primary").click()
        self.record_call(6)
        self.assertIn("上次用了 8 分钟，这次 6 分钟", self.text)

        self.click("new-work")
        self.page.clock.set_fixed_time(START + timedelta(days=2))
        self.write_call()
        self.page.locator("#work .primary").click()
        self.record_call(3, evidence="none")
        self.assertNotIn("上次可对照的独立判断", self.text)
        self.click("new-work")
        self.page.clock.set_fixed_time(START + timedelta(days=3))
        self.write_call()
        self.page.locator("#work .primary").click()
        self.record_call(4)
        self.assertIn("上次用了 6 分钟，这次 4 分钟", self.text)

    def test_deleting_the_comparison_does_not_substitute_a_different_result(self):
        self.view("work")
        for day, minutes in enumerate([12, 2, 5]):
            if day:
                self.click("new-work")
            self.page.clock.set_fixed_time(START + timedelta(days=day))
            self.write_call()
            self.page.locator("#work .primary").click()
            self.record_call(minutes)
        self.assertIn("上次用了 2 分钟，这次 5 分钟", self.text)
        self.page.locator("#work-log summary").click()
        self.page.get_by_role("button", name="删除第 2 次工作核对").click()
        self.click("delete-work")
        self.assertNotIn("上次可对照的独立判断", self.text)
        self.assertIn("工作核对记录（2）", self.text)

    def test_transcription_skips_this_comparison_and_keeps_v1_history(self):
        self.enable()
        self.view("work")
        self.write_call()
        self.page.locator("#work .primary").click()
        self.record_call(9)
        self.click("new-work")
        self.page.clock.set_fixed_time(START + timedelta(days=2))
        self.write_call(help_used="earlier")
        self.page.locator("#work .primary").click()
        self.assertIn("不保留补记标记", self.text)
        self.record_call(6)
        self.assertNotIn("上次可对照的独立判断", self.text)
        self.assertIn("这是补记", self.text)
        self.assertIn("当时能查到吗", self.text)
        record = json.loads(self.stored())["work"][-1]
        self.assertEqual(set(record), {"at", "minutes", "evidence", "result", "area", "help"})
        self.assertFalse(record["help"])
        self.assertNotIn("整单到手价", self.stored())
        self.page.reload()
        self.view("work")
        self.page.locator("#work-log summary").click()
        self.assertIn("无法还原何时动笔、哪次是补记", self.text)
        self.page.clock.set_fixed_time(START + timedelta(days=3))
        self.write_call()
        self.page.locator("#work .primary").click()
        self.record_call(2)
        self.assertIn("上次用了 6 分钟，这次 2 分钟", self.text)

    def test_invalid_work_time_keeps_the_input_until_the_clock_is_corrected(self):
        self.enable()
        self.view("work")
        self.write_call()
        self.page.clock.set_fixed_time(START + timedelta(hours=1))
        self.page.locator("#work .primary").click()
        self.page.clock.set_fixed_time(START)
        self.record_call(7)
        self.assertIn("校时", self.text)
        self.assertIn("整单到手价", self.text)
        self.assertEqual(json.loads(self.stored())["work"], [])
        self.page.clock.set_fixed_time(START + timedelta(hours=2))
        self.page.locator("#work .primary").click()
        self.assertEqual(json.loads(self.stored())["work"][0]["minutes"], 7)
        self.assertNotIn("整单到手价", self.text)

    def test_personal_comparison_balances_topics_and_defers_scoring(self):
        self.enable()
        self.pick("选松果")
        original = json.loads(self.stored())
        self.view("progress")
        self.page.locator("[data-view=trial]").click()
        self.click("trial-start")
        topics = json.loads(self.page.locator("#comparison-items").text_content())
        trial = json.loads(self.stored())["trial"]
        active = set(trial["active"])
        self.assertEqual({i // 2 for i in active}, set(range(4)))
        self.assertEqual(len(active), 4)
        for order in trial["order"]:
            self.assertCountEqual(order, range(8))

        def choose(index):
            self.page.locator("#trial-choice input").nth(index).check()
            self.page.locator("#trial-choice .primary").click()

        def test_round(second):
            for i in trial["order"][2 if second else 0]:
                form = trial["first"][i] ^ int(second)
                q = topics[i]["forms"][form]
                self.assertIn(q["question"], self.text)
                self.assertNotIn(q["why"], self.text)
                self.assertNotIn(topics[i]["name"], self.text)
                if not second and i == 0:
                    self.click("trial-skip")
                else:
                    want_hit = (i in active) == second
                    choose(q["key"] if want_hit else (q["key"] + 1) % 3)

        test_round(False)
        for i in trial["order"][1]:
            lesson = topics[i]["lesson"]
            self.assertIn(lesson["setup"], self.text)
            if i in active:
                self.assertNotIn(lesson["conditions"][1], self.text)
                for j in range(2):
                    self.assertNotIn(lesson["why"][0], self.text)
                    choose(lesson["key"][j])
            self.assertIn(lesson["why"][0], self.text)
            self.assertIn(lesson["why"][1], self.text)
            self.click("trial-next")
        self.page.clock.set_fixed_time(START + timedelta(days=1, milliseconds=-1))
        self.click("trial-resume")
        self.assertIn("等待复测", self.text)
        self.page.clock.set_fixed_time(START + timedelta(days=1))
        self.page.reload()
        test_round(True)
        self.assertIn("4 对中有 3 对", self.text)
        self.assertEqual(self.page.locator(".stats b").all_inner_texts(), ["0 → 3", "3 → 0"])
        self.assertIn("配对排除", self.text)
        self.click("trial-drop")
        self.click("trial-clear")
        self.assertEqual(json.loads(self.stored()), original)
        self.view("practice")
        self.assertIn("只做 5 期", self.text)

    def test_print_omits_the_session(self):
        self.page.locator("#note").fill("personal note")
        self.pick("选松果")
        self.click("reveal")
        self.assertIn("personal note", self.text)
        self.page.emulate_media(media="print")
        printed = self.page.locator("body").inner_text()
        self.assertIn("工作核对单", printed)
        self.assertNotIn("personal note", printed)
        self.assertNotIn("松果", printed)
        self.assertNotIn("播客", printed)


if __name__ == "__main__":
    unittest.main()
