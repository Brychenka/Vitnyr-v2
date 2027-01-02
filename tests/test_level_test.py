"""The English level test, /english/test/ (2026-12-20).

A sitting from the opening screen to the result, and the promises the page
makes: the saved answers survive a reload and a language switch, a double
click answers one question, the menu is away during the questions, nothing is
fetched from or sent to anyone else, and the page keeps the site's rules on
colour, corners and contrast."""

import re
from urllib.parse import unquote

import pytest

from conftest import NARROW, REPO_ROOT, WIDE, horizontal_overflow, there_and_back

PATH = "english/test/"
HTML = (REPO_ROOT / PATH / "index.html").read_text()
CSS = re.sub(r"/\*.*?\*/", "", (REPO_ROOT / PATH / "test.css").read_text(), flags=re.S)
STATE = "JSON.parse(localStorage.getItem('vitnyr-test-v2'))"
LEVELS = ["A1", "A2", "B1", "B2", "C1", "A1–A2", "A2–B1", "B1–B2", "B2–C1"]   # C1 is "C1 or above"; there is no C2
LOCK = 430   # an answer ignores taps for 400ms, so a double click can't answer two


def tap(page, selector):
    """A tap by a reader who took their time. The page's clock moves on instead
    of the test waiting: the waits were nearly all of a sitting's 35 seconds.
    The double-click test below waits for real."""
    page.evaluate("ms => { const now = Date.now; Date.now = () => now() + ms; }", LOCK)
    page.locator(selector).first.click()


def sit(page, until="result", field="it", goal="interview", level="4"):
    """Answers everything right up to a screen (or to the end)."""
    def at():
        return page.evaluate(STATE)["sc"] if page.evaluate(STATE) else "intro"
    steps = {
        "intro": lambda: tap(page, "#start"),
        "role": lambda: (tap(page, f"[data-field={field}]"), tap(page, f"[data-goal={goal}]"), tap(page, "#nx")),
        "self": lambda: tap(page, f"[data-self='{level}']"),
        "study": lambda: tap(page, "#nx"),
        "rf": lambda: tap(page, "[data-rf='%d']" % page.evaluate(
            "RF.find(r => r[0] === document.querySelector('.word').textContent)[1]")),
        "predB": lambda: tap(page, "[data-pred=predB][data-v='5']"),
        "bug": lambda: tap(page, "#nx" if page.locator("#nx").count() else "[data-bug='1']"),
        "predC": lambda: tap(page, "[data-pred=predC][data-v='5']"),
        "log": lambda: (page.evaluate("document.querySelectorAll('.cw input').length"),
                        tap(page, "#chk"), tap(page, "#nx")),
        "sen": lambda: tap(page, "[data-sen='0']"),
        "glorp": lambda: ([tap(page, f"[data-gl{q}='0']") for q in range(4)], tap(page, "#nx")),
        "recall": lambda: (tap(page, "#rchk"), tap(page, "#nx")),
        "hab": lambda: tap(page, "[data-hab='0']"),
    }
    for _ in range(120):
        if at() == until:
            return
        steps[at()]()
    raise AssertionError(f"never reached {until}, stuck at {at()}")


# --- a sitting ---------------------------------------------------------------

def test_a_sitting_ends_in_a_result_and_a_way_to_message_igor(open_site, console_guard):
    page, _ = open_site(path=PATH, lang="en", reduced_motion=True)
    console_guard.watch(page)
    asked = []
    # a face the page first needs mid-test is the one thing it may still fetch
    page.on("request", lambda r: (r.method, r.resource_type) == ("GET", "font") and r.url.startswith(page.url.split("/english/")[0])
            or asked.append(r.url))
    sit(page)
    assert page.locator(".big span").inner_text() in LEVELS
    links = page.locator('#app a[href^="https://t.me/vitnyr"]')
    # under the level, for phones and tablets, and at the end: the same message;
    # then the smaller step, a voice message
    assert links.count() == 3
    voice = unquote(links.nth(2).get_attribute("href"))
    assert "It puts me at " in voice and "60-second voice message" in voice and "trial" not in voice
    assert links.nth(0).get_attribute("href") == links.nth(1).get_attribute("href")
    assert not links.nth(0).is_visible() and links.nth(1).is_visible()
    assert "It puts me at " in unquote(links.nth(1).get_attribute("href"))
    # the footer and the email link say the same (2026-12-26)
    foot = page.locator(".foot__move")
    assert foot.get_attribute("href") == links.nth(1).get_attribute("href")
    mail = page.locator("#contact .contact__mail a").get_attribute("href")
    assert mail.startswith("mailto:igor@vitnyrcoach.com?subject=Free%20trial%20English%20lesson&body=")
    assert mail.split("&body=")[1] == links.nth(1).get_attribute("href").split("?text=")[1]
    # the answers stay in the browser, as the opening screen promises
    assert asked == [], asked
    # back from Telegram, the app is offered the same result (test_sent.py)
    there_and_back(page, links.nth(1))
    app, again = [a.get_attribute("href") for a in page.locator(".sent a").all()]
    assert unquote(app).split("text=")[1] == unquote(links.nth(1).get_attribute("href")).split("text=")[1]
    assert unquote(again) == unquote(mail)   # and so is the email, from the result's own link
    page.locator(".sent button").click()
    # a new sitting puts the footer's greeting back
    tap(page, "#again")
    assert foot.get_attribute("href") == foot.get_attribute("data-href-en")
    console_guard.assert_clean()


def test_a_russian_sitting_outside_it(open_site, console_guard):
    page, _ = open_site(path=PATH, lang="ru", reduced_motion=True, viewport=NARROW, has_touch=True)
    console_guard.watch(page)
    sit(page, field="health", goal="travel", level="2")
    assert "Ваши навыки" in page.locator("#app").inner_text()
    assert not horizontal_overflow(page)
    console_guard.assert_clean()


def test_everyone_answers_one_question_about_what_they_do(open_site):
    """It used to open with eight IT jobs and "Not in IT", and never used the
    job: a student had to say what they weren't before finding themselves."""
    page, _ = open_site(path=PATH, lang="en", reduced_motion=True, viewport=NARROW, has_touch=True)
    sit(page, until="role")
    fields = page.locator("[data-field]")
    assert fields.evaluate_all("b => b.map(x => x.dataset.field)")[:2] == ["it", "student"]
    goals = lambda: page.locator("[data-goal]").evaluate_all("b => b.map(x => x.dataset.goal)")
    for i in range(fields.count()):
        tap(page, f"[data-field] >> nth={i}")
        assert page.locator("[data-field][aria-pressed=true]").count() == 1
        assert ("interview" in goals()) == (i == 0)      # the IT goals are for IT


@pytest.mark.parametrize("role,field,now", [("dev", "", "it"), ("new", "", "it"), ("nonit", "health", "health"), ("nonit", "", ""), ("", "", "")])
def test_a_sitting_saved_before_the_one_question_carries_on(open_site, role, field, now):
    page, _ = open_site(path=PATH, lang="en", reduced_motion=True)
    sit(page, until="self")
    page.evaluate("""([role, field]) => { const s = JSON.parse(localStorage.getItem('vitnyr-test-v2'));
        s.role = role; s.field = field; localStorage.setItem('vitnyr-test-v2', JSON.stringify(s)); }""", [role, field])
    page.reload()
    tap(page, "#undo")
    state = page.evaluate(STATE)
    assert (state["field"], state["sc"], "role" in state) == (now, "role", False)
    pressed = page.locator("[data-field][aria-pressed=true]").evaluate_all("b => b.map(x => x.dataset.field)")
    assert pressed == ([now] if now else [])


def test_up_to_three_goals_each_with_a_line_in_the_plan(open_site):
    page, _ = open_site(path=PATH, lang="en", reduced_motion=True)
    sit(page, until="role")
    tap(page, "[data-field=it]")
    offered = page.locator("[data-goal]").all_inner_texts()
    goals = ["life", "interview", "own"]
    for goal in goals:
        tap(page, f"[data-goal={goal}]")
        assert page.locator("[data-goal]").all_inner_texts() == offered   # "life" used to swap the list for the other track's
    assert page.locator("[data-goal][aria-pressed=true]").count() == 3
    assert page.locator("[data-goal=move]").is_disabled()
    assert page.locator("#nx").is_disabled()          # "Something else" still wants its few words
    page.locator("#goalOwn").fill("read papers for $& money")
    tap(page, "[data-goal=interview]")                # a second tap takes one off and frees the rest
    assert page.locator("[data-goal=move]").is_enabled()
    tap(page, "[data-goal=interview]")
    page.reload()
    assert page.evaluate(STATE)["goals"] == ["life", "own", "interview"]
    tap(page, "#nx")
    sit(page)
    plan = page.locator(".plan li").all_inner_texts()
    assert len(plan) == 5
    assert "outside work" in plan[0] and "$& money" in plan[1] and "Mock interviews" in plan[2]
    # Igor gets them in the message too, in the language the reader is in
    message = lambda: unquote(page.locator('#contact .tcta[href^="https://t.me/"]').get_attribute("href").split("?text=")[1])
    assert "My goals: everyday life and travel; read papers for $& money; pass interviews. I’d like" in message()
    page.locator(".langswitch").click()
    assert "Мои цели: повседневная жизнь и путешествия; read papers for $& money; пройти собеседования. Хочу" in message()
    letter = unquote(page.locator("#contact .contact__mail a").get_attribute("href"))
    assert letter == f"mailto:igor@vitnyrcoach.com?subject=Бесплатное пробное занятие по английскому&body={message()}"
    assert unquote(page.locator(".foot__move").get_attribute("href")).endswith("?text=" + message())


def test_a_first_level_result_asks_for_no_voice_message(open_site):
    """A minute of spoken English is too much to ask at A1; the lesson stays."""
    page, _ = open_site(path=PATH, lang="en", reduced_motion=True)
    sit(page)
    assert page.locator(".res__alt").count() == 1
    # knows none of the words, says so, and gets the rest wrong
    page.evaluate("""() => { const s = JSON.parse(localStorage.getItem('vitnyr-test-v2'));
        s.self = 0; Object.keys(s.rf).forEach(i => { s.rf[i] = false; });
        s.bugs.forEach(b => { b.ok = false; }); s.sen.forEach(x => { x.ok = false; });
        Object.values(s.logAns).forEach(a => { a.ok = false; });
        localStorage.setItem('vitnyr-test-v2', JSON.stringify(s)); }""")
    page.reload()
    assert page.locator(".big span").inner_text() in ("A1", "A1–A2")
    assert page.locator(".res__alt").count() == 0
    assert page.locator("#contact .tcta").count() == 1


def test_a_sitting_saved_with_one_goal_still_opens(open_site):
    page, _ = open_site(path=PATH, lang="en", reduced_motion=True)
    sit(page)
    plan = page.locator(".plan li").all_inner_texts()
    page.evaluate("() => { const s = " + STATE + "; s.goal = s.goals[0]; delete s.goals; localStorage.setItem('vitnyr-test-v2', JSON.stringify(s)); }")
    page.reload()
    assert page.locator(".plan li").all_inner_texts() == plan


# Which answer to each of the ten habit questions, and what the result then shows. A saved sitting holds the answers,
# not the result, so one finished before this rule gets it too.
HABIT_ANSWERS = [1, 1, 2, 0, 0, 1, 2, 2, 2, 1]   # no habit named; retrieval, errorlog, chunks and noticing to praise


@pytest.mark.parametrize("lang", ["en", "ru"])
def test_a_result_never_praises_the_opposite_of_what_it_says(open_site, lang):
    page, _ = open_site(path=PATH, lang=lang, reduced_motion=True)
    sit(page)
    cases = [   # question: answer, the habit named, the type, the good points shown
        ({1: 0, 2: 0, 7: 0, 9: 0}, [], ("The Engineer", "Инженер"),
         ["retrieval", "spacing", "output", "errorlog", "chunks", "noticing", "target", "wtc"]),
        ({2: 0, 3: 1, 9: 0}, ["avoid"], ("The Engineer", "Инженер"), ["retrieval", "chunks", "noticing"]),
        ({1: 3}, ["noreview"], ("The Sprinter", "Спринтер"), ["retrieval", "errorlog", "chunks", "noticing"]),
        ({4: 1}, ["words"], ("The Collector", "Коллекционер"), ["retrieval", "errorlog"]),
        ({4: 2}, ["nocapture"], ("The Collector", "Коллекционер"), ["retrieval", "errorlog"]),
        # not reviewing words has a line of its own, unless "no regular practice" already covers it
        ({0: 3}, ["norevisit"], ("The Sprinter", "Спринтер"), ["errorlog", "chunks", "noticing"]),
        ({0: 3, 1: 3}, ["noreview"], ("The Sprinter", "Спринтер"), ["errorlog", "chunks", "noticing"]),
        # whoever practises a little most days is told neither "no regular practice" nor "you study in bursts"
        ({0: 3, 1: 0}, ["norevisit"], ("The Engineer", "Инженер"), ["spacing", "errorlog", "chunks", "noticing"]),
        ({0: 0, 1: 0}, ["reread"], ("The Engineer", "Инженер"), ["spacing", "errorlog", "chunks", "noticing"]),
        ({1: 0, 5: 3}, [], ("The Engineer", "Инженер"), ["retrieval", "spacing", "errorlog", "chunks"]),
        # here only the type says the opposite
        ({3: 2, 7: 0}, ["forget"], ("The Wanderer", "Странник"), ["retrieval", "chunks", "noticing"]),
        ({5: 2, 8: 1}, ["pretend"], ("The Silent Expert", "Молчаливый эксперт"), ["retrieval", "errorlog", "chunks"]),
    ]
    k = ["en", "ru"].index(lang)
    plain = lambda texts: [x.replace("\u00a0", " ").replace("’", "'") for x in texts]
    for answers, habits, kind, good in cases:
        # every new word known and the self-rating near the score, so only the habits pick the type
        page.evaluate("""hab => { const s = %s; s.hab = hab; s.self = 5; s.known = Object.fromEntries([...Array(12).keys()].map(i => [i, true]));
            localStorage.setItem('vitnyr-test-v2', JSON.stringify(s)); }""" % STATE, [answers.get(i, a) for i, a in enumerate(HABIT_ANSWERS)])
        page.reload()
        want = page.evaluate("([h, g, k]) => [h.map(x => HABIT_INFO[x].n[k]), g.map(x => GOOD_INFO[x][k])]", [habits, good, k])
        assert plain(page.locator(".holds h4").all_text_contents()) == want[0], answers
        assert page.locator(".aname").text_content() == kind[k], answers
        assert plain(page.locator("h3.mt + ul.plain li").all_text_contents()) == want[1], answers


def test_a_double_click_answers_one_word(open_site):
    page, _ = open_site(path=PATH, lang="en", reduced_motion=True)
    sit(page, until="rf")
    page.wait_for_timeout(LOCK)
    page.locator("[data-rf='1']").dblclick()
    assert len(page.evaluate(STATE)["rf"]) == 1
    page.wait_for_timeout(LOCK)                       # and the next word can be answered by itself
    page.locator("[data-rf='1']").click()
    assert len(page.evaluate(STATE)["rf"]) == 2


def test_answers_survive_a_reload_and_a_language_switch(open_site):
    page, _ = open_site(path=PATH, lang="en", reduced_motion=True)
    sit(page, until="log")
    page.locator("#g0").fill("x")
    page.reload()
    assert page.locator("#g0").input_value() == "x"
    page.locator(".langswitch").click()
    assert page.locator("#chk").inner_text() == "Проверить"
    assert page.locator("#g0").input_value() == "x"


def test_each_gap_takes_the_whole_word_and_cyrillic_lookalikes(open_site):
    page, _ = open_site(path=PATH, lang="en", reduced_motion=True)
    sit(page, until="log")
    gaps = page.evaluate("[...LOGS.find(l => l.id === " + STATE + ".log).t.matchAll(/\\{([^|}]*)\\|([^}]*)\\}/g)]"
                         ".map(m => [m[1], m[2].split('/')[0]])")
    to_cyrillic = str.maketrans("aeopcyx", "аеорсух")
    for i, (start, end) in enumerate(gaps):
        page.locator(f"#g{i}").focus()
        page.keyboard.type(start + end if i % 2 else end.translate(to_cyrillic))
    tap(page, "#chk")
    assert page.locator(".cw.no").count() == 0


# --- how sure the result sounds (2026-12-22) ---------------------------------------

@pytest.mark.parametrize("lang,top", [("en", "C1 or above"), ("ru", "C1 или выше")])
def test_a_perfect_run_stops_at_c1_or_above(open_site, lang, top):
    """Twelve minutes with no speaking or listening used to end in "a solid C2"."""
    page, _ = open_site(path=PATH, lang=lang, reduced_motion=True)
    sit(page, until="log", level="5.8")
    ends = page.evaluate("[...LOGS.find(l => l.id === " + STATE + ".log).t.matchAll(/\\|([^}\\/]*)/g)].map(m => m[1])")
    for i, end in enumerate(ends):
        page.locator(f"#g{i}").fill(end)
    tap(page, "#chk")
    assert page.locator(".cw.no").count() == 0
    tap(page, "#nx")
    sit(page)
    assert " ".join(page.locator(".big").inner_text().split()) == top
    assert top in unquote(page.locator("#contact .tcta").get_attribute("href"))
    assert "C2" in page.locator(".sure li").first.inner_text()      # it says what it can't tell apart
    band = page.evaluate("(() => { const b = document.querySelector('.band').getBoundingClientRect(), t = document.querySelector('.track').getBoundingClientRect(); return [(b.left - t.left) / t.width, (b.right - t.left) / t.width] })()")
    assert band == pytest.approx([.8, 1], abs=.01)


def test_the_headline_shows_two_levels_when_both_are_likely(open_site):
    page, _ = open_site(path=PATH, lang="en", reduced_motion=True)
    sit(page)
    seen = set()
    for wrong in range(7):
        page.evaluate("n => { const s = " + STATE + "; s.bugs.forEach((b, i) => { b.ok = i >= n; }); localStorage.setItem('vitnyr-test-v2', JSON.stringify(s)); }", wrong)
        page.reload()
        level, small = page.locator(".big span").inner_text(), page.locator(".big small").inner_text()
        assert level in LEVELS
        seen.add(level)
        if "–" in level:
            # neither is favoured, and each has its own list: the likelier one is right little more than half the time
            assert small == "could be either"
            assert [h[-len("B1 can usually"):][:2] for h in page.locator(".cando h3").all_inner_texts()][:1] == [level[:2]]
            assert page.locator(".cando h3").last.inner_text() == f"People around {level[-2:]} can also"
            assert page.locator(".cando ul").count() == 2
            assert f"It puts me at about {level}," in unquote(page.locator("#contact .tcta").get_attribute("href"))
        else:
            assert small == ("or above" if level == "C1" else "or close to it")
            assert page.locator(".cando ul").count() == 1
        assert page.locator(".sure li").count() == 3
    assert any("–" in x for x in seen) and any("–" not in x for x in seen), seen


@pytest.mark.parametrize("lang,same,weaker,even", [("en", "About the same", "Looks weaker", "No clear gaps"),
                                                   ("ru", "Примерно наравне", "Похоже, слабее", "Явных перекосов нет")])
def test_no_skill_gets_a_level_of_its_own(open_site, lang, same, weaker, even):
    """A clear gap shows as weaker or stronger; when there is none, one sentence says so instead of four equal rows."""
    page, _ = open_site(path=PATH, lang=lang, reduced_motion=True, viewport=NARROW, has_touch=True)
    sit(page)
    box, found = page.locator(".res").nth(1), {}
    for name, right, words in [("even", "x => true", 7), ("uneven", "(x, k) => k === 'sen' ? false : x.b < 5.5", 4.6)]:
        page.evaluate("""([right, words]) => { const f = eval(right), s = %s;
          s.rfOrder.forEach(i => { s.rf[i] = RF[i][1] && RF[i][2] < words ? 1 : 0; });
          for (const [k, bank] of [['bugs', BUGS], ['sen', SENIOR]]) s[k].forEach(x => { x.ok = !!f(bank.find(y => y.id === x.id), k); });
          LOGS.find(l => l.id === s.log).bs.forEach((b, i) => { s.logAns[i] = { v: '', ok: !!f({ b }, 'log') }; });
          localStorage.setItem('vitnyr-test-v2', JSON.stringify(s)); }""" % STATE, [right, words])
        page.reload()
        found[name] = (page.locator(".srow").count(), box.inner_text())
        assert not re.search(r"[ABC][12]", box.inner_text())
    assert found["even"][0] == 0 and even in found["even"][1]
    assert found["uneven"][0] == 4 and weaker in found["uneven"][1] and same in found["uneven"][1]


def test_nothing_on_the_way_in_promises_c2():
    words = re.sub(r'<svg.*?</svg>|(?:data-)?href[\w-]*="[^"]*"', "", HTML, flags=re.S)     # a path or an encoded link may hold the letters
    assert "C1" in words and "C2" not in words
    scale = re.search(r'class="test-card__scale".*?</ol>', (REPO_ROOT / "english" / "index.html").read_text()).group(0)
    assert re.findall(r"<li>(.*?)</li>", scale) == ["A1", "A2", "B1", "B2", "C1+"]


def test_every_question_can_be_scored(open_site):
    page, _ = open_site(path=PATH, lang="en", reduced_motion=True)
    assert page.evaluate("""() => {
      const bad = [], ids = [...BUGS, ...SENIOR, ...LOGS].map(x => x.id);
      if (new Set(ids).size !== ids.length) bad.push('an id is used twice');
      for (const b of BUGS) {
        if ((b.t.match(/\\[\\[.+?\\]\\]/g) || []).length !== 1) bad.push(b.id + ': one marked mistake');
        const words = b.t.replace(/[\\[\\]]/g, '').split(' ').map(w => w.replace(/[.,;:?!]+$/, ''));
        for (const w of b.also || []) if (!words.includes(w)) bad.push(b.id + ': no word ' + w);
      }
      for (const s of SENIOR) if (s.o.length !== 4 || new Set(s.o).size !== 4) bad.push(s.id + ': four different answers');
      for (const l of LOGS) if (l.bs.length !== l.t.match(/\\{/g).length) bad.push(l.id + ': a difficulty per gap');
      for (const x of [...BUGS, ...SENIOR]) if (!(x.b >= 1 && x.b <= 6)) bad.push(x.id + ': difficulty');
      return bad;
    }""") == []


# --- the frame ---------------------------------------------------------------

def test_the_menu_is_away_during_the_questions_and_back_with_the_result(open_site):
    page, _ = open_site(path=PATH, lang="en", reduced_motion=True)
    notes, switch, hint = (page.locator(s) for s in (".masthead .tools__notes", ".langswitch", ".tools__hint"))
    assert notes.is_visible() and hint.get_attribute("href") == "/english/#contact"
    sit(page, until="self")
    assert not notes.is_visible() and not hint.is_visible() and switch.is_visible()
    assert page.locator(".lockup").is_visible()
    sit(page)
    assert notes.is_visible() and hint.get_attribute("href") == "#contact"
    assert page.locator("#contact").count() == 1


def test_it_scrolls_and_points_like_the_rest_of_the_site(open_site, console_guard):
    page, _ = open_site(path=PATH, lang="en")
    console_guard.watch(page)
    page.wait_for_function("document.documentElement.classList.contains('hero-done')")
    page.mouse.move(400, 300)
    page.locator("html.has-cursor.lenis").wait_for(state="attached")
    assert page.evaluate("getComputedStyle(document.querySelector('.masthead')).position") == "fixed"
    page.mouse.wheel(0, 500)
    page.wait_for_function("document.documentElement.classList.contains('is-scrolled')")
    # a new screen starts at its top, though the smooth scroll is still running
    page.mouse.wheel(0, 400)
    page.evaluate("document.querySelector('#start').click()")
    page.wait_for_timeout(700)
    assert page.evaluate("scrollY") == 0
    assert not page.locator(".foot").is_visible()
    # the title rises once; put back by "Start again" it is simply there
    page.on("dialog", lambda d: d.accept())
    tap(page, "#restart")
    assert page.evaluate("new DOMMatrix(getComputedStyle(document.querySelector('.line__inner')).transform).f") == 0
    assert page.locator(".foot").count() == 1
    console_guard.assert_clean()


def test_it_runs_when_the_animation_scripts_never_arrive(open_site):
    page, _ = open_site(path=PATH, lang="en")
    page.route("**/assets/vendor/*", lambda r: r.abort())
    page.reload()
    assert page.evaluate("!window.gsap && !document.documentElement.classList.contains('js')")
    assert not page.locator(".nojs").is_visible()
    tap(page, "#start")
    assert page.locator("[data-field=it]").is_visible()


@pytest.mark.parametrize("lang,start", [("en", "Mistakes don’t"), ("ru", "Ошибки сами")])
@pytest.mark.parametrize("viewport", [WIDE, NARROW])
def test_the_opening_screen(open_site, lang, start, viewport):
    page, _ = open_site(path=PATH, lang=lang, viewport=viewport, has_touch=viewport is NARROW)
    assert page.locator("h1").inner_text().startswith(start)
    assert not horizontal_overflow(page)
    assert page.evaluate("[...document.querySelectorAll('main *')].every(e => e.getBoundingClientRect().right <= innerWidth + 1)")


@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("size", [(320, 568), (375, 553), (390, 664), (430, 740)])
def test_start_is_on_a_phones_first_screen(open_site, lang, size):
    """2026-12-25: it stood under the list of what the test tells, 671px down
    in English and 759 in Russian, on a 664px screen."""
    page, _ = open_site(path=PATH, lang=lang, viewport=dict(zip(("width", "height"), size)), has_touch=True, reduced_motion=True)
    start, first = page.locator("#start").bounding_box(), page.locator(".parts li").first.bounding_box()
    assert start["y"] + start["height"] <= size[1]
    assert first["y"] > start["y"] + start["height"]


@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("size", [(768, 700), (1024, 600), (1280, 600), (1440, 780)])
def test_start_is_on_a_laptops_first_screen(open_site, lang, size):
    """In a 1280x600 window its foot was at 719px, 824 in Russian, beside an
    empty half. From 900px the list stands there."""
    page, _ = open_site(path=PATH, lang=lang, viewport=dict(zip(("width", "height"), size)), reduced_motion=True)
    start, know = page.locator("#start").bounding_box(), page.locator(".tintro__know").bounding_box()
    assert start["y"] + start["height"] <= size[1]
    if size[0] >= 900:
        lede = page.locator(".tintro > .tlede").bounding_box()
        assert abs(know["y"] - lede["y"]) < 1 and know["x"] > lede["x"] + lede["width"]
    else:
        assert know["y"] > start["y"] + start["height"]


def test_russian_lines_break_well_in_the_screens_the_script_writes(open_site):
    page, _ = open_site(path=PATH, lang="ru", reduced_motion=True)
    sit(page, until="self")
    text = page.locator("#app").evaluate("e => e.textContent")
    assert "\u00a0" in text
    assert not re.search(r"(?<![\w-])[а-яё] \w|\w [—–] ", text, re.I), text


def test_no_lookbehind_in_the_script():
    """Safari before 16.4 refuses a whole file that has one."""
    assert "(?<" not in (REPO_ROOT / PATH / "test.js").read_text()


def test_a_phones_result_offers_the_lesson_under_the_level(open_site):
    page, _ = open_site(path=PATH, lang="en", viewport={"width": 390, "height": 664}, has_touch=True, reduced_motion=True)
    sit(page)
    link = page.locator(".tnow a")
    assert link.is_visible()
    assert link.evaluate("e => e.getBoundingClientRect().top + scrollY") < 2 * 664
    assert not horizontal_overflow(page)


@pytest.mark.parametrize("theme", ["dark", "light"])
@pytest.mark.parametrize("viewport", [{"width": 1440, "height": 800}, WIDE, NARROW])
def test_the_page_has_no_footer_down_its_sides(open_site, theme, viewport):
    """<main> is the curtain over the pinned footer: if its ground were only
    the text column wide, the footer's inverted ground showed down both
    sides of the first screen (2026-12-21, a fresh browser, 1440 wide)."""
    page, _ = open_site(path=PATH, lang="en", theme=theme, viewport=viewport, reduced_motion=True)
    edges = """() => [4, innerWidth - 4].every(x => document.elementFromPoint(x, innerHeight * .6).closest('main'))"""
    for screen in ("intro", "role"):
        if screen == "role":
            sit(page, until="role")
        width = page.evaluate("document.querySelector('main').getBoundingClientRect().width")
        assert abs(width - page.evaluate("innerWidth")) < 1, screen
        assert page.evaluate(edges), screen


def test_the_opening_screen_reads_without_scripts(open_site):
    page, _ = open_site(path=PATH, java_script_enabled=False)
    assert page.locator("h1").inner_text().startswith("Mistakes don’t")
    assert "needs JavaScript" in page.locator("main").inner_text()


# --- the site's rules ----------------------------------------------------------

def test_colours_come_from_the_sites_tokens_and_corners_are_square():
    assert not re.search(r"#[0-9a-f]{3,8}\b|rgba?\(|hsl", CSS, re.I)
    assert not re.search(r"gradient|box-shadow|text-shadow", CSS)
    assert set(re.findall(r"border-radius:\s*([^;}]+)", CSS)) <= {"0"}


CONTRAST = """() => {
  const lum = c => { const [r, g, b] = c.map(v => { v /= 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }); return .2126 * r + .7152 * g + .0722 * b; };
  const rgb = s => s.match(/[\\d.]+/g).map(Number);
  const ground = el => { for (; el; el = el.parentElement) { const c = rgb(getComputedStyle(el).backgroundColor); if (c.length < 4 || c[3] > 0) return c.slice(0, 3); } };
  const bad = [];
  for (const el of document.querySelectorAll('main *')) {
    if (![...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) || !el.getClientRects().length || el.closest('.vh, :disabled.go')) continue;
    const cs = getComputedStyle(el), a = lum(rgb(cs.color).slice(0, 3)), b = lum(ground(el));
    const ratio = (Math.max(a, b) + .05) / (Math.min(a, b) + .05), need = parseFloat(cs.fontSize) >= 24 ? 3 : 4.49;
    if (ratio < need) bad.push(`${el.tagName}.${el.className} "${el.textContent.trim().slice(0, 30)}" ${ratio.toFixed(2)}`);
  }
  return bad;
}"""


@pytest.mark.parametrize("theme", ["light", "dark"])
def test_text_contrast_on_every_kind_of_screen(open_site, theme):
    page, _ = open_site(path=PATH, lang="en", theme=theme, reduced_motion=True)
    assert page.evaluate(CONTRAST) == []
    for screen in ("role", "self", "study", "rf", "bug", "log", "sen", "glorp", "recall", "hab", "result"):
        sit(page, until=screen)
        if screen == "bug":
            tap(page, "#nofind")          # a miss: the mistake in amber, the fix beside it
        assert page.evaluate(CONTRAST) == [], screen
    page.locator("summary").click()
    assert page.evaluate(CONTRAST) == []


# --- the ways in -------------------------------------------------------------------

def test_open_and_linked_from_the_english_pages_only():
    """Opened 2026-12-20 on Igor's word. Five ways in on /english/ and one at the
    end of every English note; home, chess and climbing don't offer it."""
    assert 'name="robots"' not in HTML
    links = lambda p: len(re.findall(r'href="/english/test/"', p.read_text()))
    assert links(REPO_ROOT / "english" / "index.html") == 6      # the hero, the end of "Test yourself", one per language under "Test yourself", the card, the phone bar
    for d in ("", "chess", "climbing", "notes", "notes/chess", "notes/climbing"):
        assert links(REPO_ROOT / d / "index.html") == 0, d
    english = re.findall(r'class="ledger__link" href="/([^"]+)"', (REPO_ROOT / "notes" / "index.html").read_text())
    assert english
    for note in (REPO_ROOT / "notes").glob("*/index.html"):
        if note.parent.name not in ("chess", "climbing"):
            assert links(note) == (2 if f"notes/{note.parent.name}/" in english else 0), note


@pytest.mark.parametrize("path,where", [("english/", "#hero"), ("english/", "#ear"), ("notes/feel/", "main")])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_links_open_the_test(open_site, path, where, lang):
    page, _ = open_site(path=path, lang=lang, reduced_motion=True, viewport=NARROW, has_touch=True)
    page.locator(f'{where} a[href^="/english/test/"]:visible').click()
    page.wait_for_url("**/english/test/*")
    assert page.locator("#start").is_visible()


# --- the corner card and the phone bar (2026-12-20) ----------------------------------

CARD_ON = "document.querySelector('.test-card').classList.contains('is-on')"


def scroll_to(page, selector, offset=0):
    page.evaluate("([s, o]) => window.scrollTo(0, document.querySelector(s).getBoundingClientRect().top + scrollY + o)", [selector, offset])


SHOWING = "() => Math.round(innerHeight - document.querySelector('.test-card').getBoundingClientRect().top)"


def test_the_card_is_there_from_the_start_and_sinks_once_the_reader_scrolls(open_site, console_guard):
    page, _ = open_site(path="english/", reduced_motion=True)
    console_guard.watch(page)
    page.locator(".test-card").wait_for()                     # nobody has scrolled
    assert page.evaluate(SHOWING) > 150
    for y, low in ((40, False), (300, True), (2000, True), (1500, True), (40, True), (0, False), (300, True)):   # up again is not a reason to rise, the top is
        page.evaluate("y => window.scrollTo(0, y)", y)
        page.wait_for_timeout(120)
        assert (page.evaluate(SHOWING) == 64) is low, y
        assert page.evaluate(CARD_ON)
    scroll_to(page, "#who", 0)
    page.wait_for_function(f"({SHOWING})() == 64")
    page.locator(".test-card__title").click()                 # pointed at, tapped or tabbed to, it comes up whole
    page.mouse.move(5, 300)
    page.wait_for_function(f"({SHOWING})() > 150")
    page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
    page.wait_for_function(f"!{CARD_ON}")                     # the footer's links are in that corner
    console_guard.assert_clean()


@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("size", [(900, 700), (1280, 720), (1440, 900), (1920, 1080)])
def test_the_card_makes_way_for_the_reviews(open_site, lang, size):
    """Igor, 2027-01-01: folded, it lay over a reviewer's name and the row's own
    controls. Gone while they are in its corner, whichever way the reader comes."""
    page, _ = open_site(path="english/", lang=lang, reduced_motion=True, viewport={"width": size[0], "height": size[1]})
    page.locator(".test-card").wait_for()
    top, end = page.evaluate("(() => { const r = document.querySelector('#voices').getBoundingClientRect(); return [r.top + scrollY, r.bottom + scrollY]; })()")
    last = end - size[1] * .84                                 # from here on they are above its corner
    down = list(range(int(top) - size[1] + 20, int(last) - 20, size[1] // 4))
    for y in down + down[::-1]:
        page.evaluate("y => window.scrollTo(0, y)", y)
        page.wait_for_function(f"!{CARD_ON}", timeout=2000)
    for y in (top - size[1] - 200, last + 20):                 # back as soon as they have passed
        page.evaluate("y => window.scrollTo(0, y)", y)
        page.wait_for_function(CARD_ON, timeout=2000)


@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("size", [(900, 700), (1000, 700), (1280, 500), (1280, 585), (1280, 640), (1280, 720), (1366, 768), (1536, 819), (1536, 820), (1440, 900)])
def test_the_card_covers_none_of_the_first_screens_words(open_site, lang, size):
    page, _ = open_site(path="english/", lang=lang, reduced_motion=True, viewport={"width": size[0], "height": size[1]})
    page.locator(".test-card").wait_for()
    assert page.evaluate("""() => {
      const c = document.querySelector('.test-card').getBoundingClientRect();
      return [...document.querySelectorAll('#hero a, #hero .stand, #hero .creds li, #hero .line__inner, #hero figcaption')].filter(e => {
        const g = document.createRange(); g.selectNodeContents(e); const r = g.getBoundingClientRect();
        return r.width && r.right > c.left && r.bottom > c.top && r.top < c.bottom; }).map(e => e.textContent.trim());
    }""") == []


@pytest.mark.parametrize("how", ["close", "follow"])
def test_the_card_is_done_once_closed_or_followed(open_site, how):
    page, _ = open_site(path="english/", reduced_motion=True)
    scroll_to(page, "#specimen", 150)
    page.wait_for_function(CARD_ON)
    if how == "close":
        page.get_by_role("button", name="Close").click()
        page.wait_for_function(f"!{CARD_ON}")
        page.reload()
    else:
        page.locator(".test-card__title").hover()             # folded by now; the pointer opens it
        page.locator(".test-card a").click()
        page.wait_for_url("**/english/test/*")
        page.go_back()
    scroll_to(page, "#method", 150)
    page.wait_for_timeout(400)
    assert not page.locator(".test-card").is_visible()


def test_no_card_for_a_reader_with_a_sitting_saved(open_site):
    page, _ = open_site(path="english/", reduced_motion=True)
    page.evaluate("k => localStorage.setItem(k, '{}')", re.search(r"const KEY = '([^']+)'", (REPO_ROOT / PATH / "test.js").read_text()).group(1))
    page.reload()
    scroll_to(page, "#specimen", 150)
    page.wait_for_timeout(400)
    assert not page.locator(".test-card").is_visible()


@pytest.mark.parametrize("width", [320, 375, 768])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_phone_bar_holds_both_links(open_site, width, lang):
    page, _ = open_site(path="english/", lang=lang, reduced_motion=True, viewport={"width": width, "height": 700}, has_touch=True)
    scroll_to(page, "#specimen", 150)
    page.locator(".dock.is-on").wait_for()
    assert not page.locator(".test-card").is_visible()
    test, msg = page.locator(".dock__test").bounding_box(), page.locator(".dock__msg").bounding_box()
    assert test["height"] >= 44 and msg["height"] >= 44
    assert test["x"] >= 0 and test["x"] + test["width"] <= msg["x"] + 1 and msg["x"] + msg["width"] <= width
    for half in (".dock__test", ".dock__msg .dock__v"):      # one line each
        assert page.evaluate("s => { const r = document.createRange(); r.selectNodeContents(document.querySelector(s)); return r.getBoundingClientRect().height }", half) < 30
    page.locator(".dock__test").click()
    page.wait_for_url("**/english/test/*")


def test_a_pick_reaches_the_phone_bars_message_and_not_its_test_link(open_site):
    page, _ = open_site(path="english/", reduced_motion=True, viewport=NARROW, has_touch=True)
    before = page.locator(".dock__msg").get_attribute("href")
    page.locator(".chain .rows > li.is-front .row__pick").click()
    assert page.locator(".dock__msg").get_attribute("href") == page.locator(".contact__cta").get_attribute("href") != before
    assert page.locator(".dock__test").get_attribute("href") == "/english/test/"


def test_notes_keep_the_plain_phone_bar():
    for note in (REPO_ROOT / "notes").glob("**/index.html"):
        html = note.read_text()
        assert "test-card" not in html and "dock--two" not in html and html.count('<a class="dock"') == 1 == html.count("dock__k"), note
