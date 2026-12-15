"""/notes/finger-injury/: the second climbing note (2026-12-16), long-form
like overgrip. Igor's own text, EN and RU (bad-advice-1-full-rest-ru-en.txt),
set word for word but for the fixes he approved on 2026-12-16: four Russian
typos, the closing question cut at his word the same day, the elbow's pain limit made the same in both languages, and the safety
line (it now names a partial tear, which the plan covers, and says he is a
coach, not a doctor).

Sources read on 2026-12-16: Hooper's A2 guide and the BJSM blog match the
text; the NEJM letter's medians are 62.5 and 83.0 days from the injury (50
athletes; read as quoted in a search result, the page itself is closed). NOT read (paywalled or a video): MacLeod's timeline and
McVittie's elbow numbers stand on Igor's word. The figures' words (captions,
the notes in the drawings) are ours, not his: DRAFT. Fig. 1 is a sketch and
says so; Fig. 2 is to scale (vignettes.EARLY, LATE)."""
import vignettes
from overgrip import P, UL, VIG

SECTIONS = []   # (id, label_en, label_ru, h_en, h_ru, html)


def hot(t): return f'<strong class="mark mark--specimen">{t}</strong>'
def fix(t): return f'<strong class="mark mark--target">{t}</strong>'


def H(en, ru):
    return f'    <h3 class="essay__sub" data-l="en">{en}</h3>\n    <h3 class="essay__sub" data-l="ru">{ru}</h3>'


def SPEC(cols, rows):
    """When, at a glance: the two injuries side by side, only numbers the
    prose already gives. Big figure, small unit."""
    T = lambda en, ru: f'<span data-en="{en}" data-ru="{ru}">{en}</span>'
    head = "".join(f'<th scope="col">{T(*c)}</th>' for c in cols)
    body = "\n".join(f'      <tr><th scope="row">{T(*name)}</th>' + "".join(
        f'<td><b>{n}</b> {T(*unit)}</td>' for n, unit in cells) + "</tr>" for name, cells in rows)
    return f"""    <table class="essay__spec">
      <tr><td></td>{head}</tr>
{body}
    </table>"""


PULLEYS = "/notes/overgrip/#cost"       # the pulleys, drawn (overgrip's Fig. 5)


def source(en, ru, url, show):
    t = f'<span lang="en">{en}</span>' if ru is None else f'<span data-l="en">{en}</span><span data-l="ru">{ru}</span>'
    return f'<li>{t} <a href="{url}" target="_blank" rel="noopener">{show}</a></li>'


SOURCES = """  <div class="essay__src">
    <p class="label"><span data-en="Sources" data-ru="Источники">Sources</span></p>
    <ul>
      """ + "\n      ".join([
    source("Jason Hooper. Inaccurate Climbing Advice I Hear Every Day.", None,
           "https://www.hoopersbeta.com/library/inaccurate-climbing-advice-i-hear-every-day-even-from-pros", "hoopersbeta.com"),
    source("Bayer, Magnusson, Kjaer. Early versus delayed rehabilitation after acute muscle injury. <i>New England Journal of Medicine</i> 377, 2017.", None,
           "https://doi.org/10.1056/NEJMc1708134", "doi.org/10.1056/NEJMc1708134"),
    source("Ehiogu, Schöffl, Jones. Rehabilitation of annular pulley injuries of the fingers in climbers: a clinical commentary. <i>Current Sports Medicine Reports</i> 22, 2023.", None,
           "https://doi.org/10.1249/JSR.0000000000001107", "doi.org/10.1249/JSR.0000000000001107"),
    source("Jason Hooper. Ultimate A2 Pulley Injury Recovery Guide.", None,
           "https://www.hoopersbeta.com/library/ultimate-a2-pulley-injury-recovery-guide", "hoopersbeta.com"),
    source("Dave MacLeod. Training to work around a finger pulley injury (video).", "Dave MacLeod. Training to work around a finger pulley injury (видео).",
           "https://www.youtube.com/watch?v=P1yk4Zg0uJA", "youtube.com"),
    source("Andy McVittie. Treating Elbow Tendinopathies.", None,
           "https://www.ukclimbing.com/articles/injuries/treating_elbow_tendinopathies_whilst_in_lockdown-12697", "ukclimbing.com"),
    source("BJSM blog, 2023. When to be concerned about finger pain in an adolescent climber.", "Блог BJSM, 2023. When to be concerned about finger pain in an adolescent climber.",
           "https://blogs.bmj.com/bjsm/2023/09/08/when-to-be-concerned-about-finger-pain-in-an-adolescent-climber/", "blogs.bmj.com"),
]) + """
    </ul>
  </div>"""


INTRO = "\n".join([
    P("You tweak a finger. You ask around the gym what to do, and everyone says the same thing: don’t climb, rest, it’ll go away.",
      "Потянул палец. Спрашиваешь в зале, что делать, и все отвечают одно и то же: не лазай, отдыхай, само пройдёт."),
    P("So you rest. Three weeks, maybe a month. The finger feels fine. You come back, grab a crimp, and hello, same thing again.",
      "Ну ты и отдыхаешь. Три недели, может месяц. Вроде не болит. Возвращаешься, берёшь кримп, и привет, опять то же самое."),
    P("The first few days of rest are a good idea. The trouble starts when rest is the whole plan: lie around, wait for the pain to leave, then climb like nothing happened.",
      "Первые дни отдых правда нужен. Проблемы начинаются, когда кроме отдыха в плане ничего нет: лежим, ждём, пока перестанет болеть, а потом лезем так, будто ничего и не было."),
])

SECTIONS += [
    ("pain", "Pain", "Боль", "Pain leaves before strength comes back", "Боль уходит раньше, чем возвращается сила", "\n".join([
        P("Rest calms things down. The swelling drops, the pain fades, you can hold a mug again.",
          "Отдых успокаивает. Отёк спадает, боль стихает, кружку снова можно держать нормально."),
        P(f"But muscles, tendons and <a href=\"{PULLEYS}\">pulleys</a> get stronger when you load them. A month on the sofa is a month without load. So the finger doesn’t hurt, but " + hot("it’s already a good bit weaker than it was") + ". And you’re rested, you’ve missed climbing and you can’t wait to get back. It’s very easy to overestimate yourself in that state.",
          f"Но мышцы, сухожилия и <a href=\"{PULLEYS}\">связки</a> крепнут от нагрузки. Месяц на диване это месяц без неё. В итоге палец не болит, но " + hot("он уже прилично слабее, чем был") + ". А ты отдохнул, соскучился по лазанию и рвёшься в бой. В таком состоянии очень легко себя переоценить."),
        VIG(vignettes.gap(),
            "Fig. 1. The day the pain is gone, the strength isn’t back yet. A sketch, not data.",
            "Рис. 1. В день, когда боль ушла, сила ещё не вернулась. Это схема, а не данные.",
            alt=("Two lines over the weeks after an injury. Pain jumps, then fades to nothing. Strength drops and stays low. On the day the pain is gone strength is still far below where it was, and it climbs back only later.",
                 "Две линии в недели после травмы. Боль резко растёт и сходит на нет. Сила падает и остаётся низкой. В день, когда боль ушла, сила ещё далеко от прежней и возвращается только позже.")),
        P("I know several climbers who were stuck like that for years. Injury, a couple of months gone, back on the wall, injured again. Round and round.",
          "Я знаю нескольких скалолазов, которые так топтались на месте годами. Травма, пара месяцев мимо, вернулся, снова травма. И по кругу."),
    ])),
    ("timing", "Timing", "Сроки", "Start earlier, come back sooner", "Начнёшь раньше, быстрее вернёшься", "\n".join([
        P("In 2017 a Danish team took 50 amateur athletes with a bad thigh or calf strain. Half started rehab two days after the injury, the other half after nine. The early group was typically cleared to play again after about 62 days. The late group needed 83.",
          "В 2017 году датские учёные взяли 50 спортсменов-любителей с серьёзной травмой мышц бедра или голени. Одни начали реабилитацию через два дня после травмы, другие через девять. Первые вернулись в спорт примерно через 62 дня. Вторые через 83."),
        P(hot("They waited one extra week and lost three.") + " That’s rehab math)",
          hot("Подождали лишнюю неделю, потеряли три.") + " Такая вот математика)"),
        VIG(vignettes.two_starts(),
            "Fig. 2. Thigh and calf strains, both groups on one scale. One stroke is one day.",
            "Рис. 2. Травмы мышц бедра и голени, обе группы в одном масштабе. Один штрих — один день.",
            alt=("Two bars in days since the injury. Rehab from day 2: back after 62 days. Rehab from day 9: back after 83 days, three weeks later.",
                 "Две полосы в днях после травмы. Реабилитация со 2-го дня: вернулись через 62 дня. С 9-го дня: через 83, на три недели позже.")),
        P("Those are leg muscles though, not fingers. I couldn’t find a study that did the same with climbers’ fingers. The closest I got is a 2023 paper co-written by Volker Schöffl, a doctor who has studied climbing injuries for decades. It calls " + fix("gradual loading the foundation of pulley rehab") + ". Climbing is still a very underresearched sport, so stay cautious.",
          "И это всё-таки мышцы ног, а не пальцы. Такого же исследования на пальцах скалолазов я не нашёл. Ближе всего статья 2023 года, один из авторов которой Фолькер Шёффль, врач, который десятилетиями изучает травмы скалолазов. Там " + fix("постепенную нагрузку называют основой восстановления кольцевых связок") + ". Скалолазание вообще изучено слабо, так что относись ко всему этому с осторожностью."),
        P("I was never any good at resting myself. Hurt a pulley? Well, guess I’m climbing without that finger) Sometimes it worked and the pain went away with time. And sometimes I wrecked the finger anyway. Overall, it wasn’t worth it.",
          "Сам я отдыхать никогда не умел. Травмировал связку? Ну, значит, лазаем без этого пальца) Иногда прокатывало, и боль со временем уходила. А иногда я всё равно добивал палец. В целом, оно того не стоило."),
    ])),
    ("plan", "The plan", "План", "What to do instead", "Что делать вместо этого", "\n".join([
        P("I looked at how two people handle this. Jason Hooper is the physical therapist behind Hooper’s Beta. Dave MacLeod, a pro climber, wrote a whole book on injuries, Make or Break, and has hurt plenty of pulleys himself. They differ in the details, but the idea is the same: " + fix("a short break from climbing, and gentle loading almost from the start") + ".",
          "Я посмотрел, как к этому подходят два человека. Джейсон Хупер, физиотерапевт, ведёт канал Hooper’s Beta. Дэйв Маклеод, про-скалолаз, написал целую книгу о травмах, Make or Break, и сам травмировал кольцевые связки много раз. В деталях они расходятся, но идея общая: " + fix("небольшой перерыв в лазании и лёгкая нагрузка почти с первых дней") + "."),
        P("<strong>This part is for adults with a mild injury or a partial pulley tear. I’m a coach, not a doctor. If you’re under 18, or you’re not sure how bad it is, <a href=\"#stop\">read section 04 first</a>.</strong>",
          "<strong>Всё, что ниже, для взрослых с лёгкой травмой или частичным надрывом связки. Я тренер, а не врач. Если тебе нет 18 или ты не понимаешь, насколько всё серьёзно, <a href=\"#stop\">сначала прочитай часть 04</a>.</strong>",
          cls="essay__gate"),
        H("Pulleys, if it’s a mild sprain or a partial tear", "Кольцевые связки: лёгкое растяжение или частичный надрыв"),
        P("Hooper’s plan:", "План Хупера:"),
        UL([("Stop climbing. 7 to 10 days for a mild sprain, two weeks for a partial tear.",
             "Не лазать. При лёгком растяжении 7–10 дней, при частичном надрыве две недели."),
            ("Start loading the finger straight away, off the wall. Take a comfortable edge, 20 to 35 mm, keep your feet on the ground and pull gently. 30 seconds on, 30 seconds off, 8 to 12 times, twice a day. Mostly open hand, with a few half crimps.",
             "Нагружать палец сразу, но не на стене. Возьми удобную планку, 20–35 мм, ноги оставь на полу и тяни легонько. 30 секунд тянешь, 30 отдыхаешь, и так 8–12 раз, дважды в день. В основном открытым хватом, пару раз полузакрытым."),
            (fix("Keep the pain at 2 out of 10 or lower.") + " If it’s more than that, pull less.",
             "Следить за болью. " + fix("Не больше 2 из 10.") + " Если больше, тяни слабее."),
            ("Build up over the weeks: rows with a band, then slow hard pulls on an edge, then lifting weights with a block.",
             "Неделя за неделей добавлять: сначала тянуть планку с резинкой, потом медленно и сильно тянуть планку, потом поднимать вес, держась за планку.")], ordered=True),
        P("He expects full strength back in 6 to 8 weeks for a mild sprain and 10 to 12 for a partial tear.",
          "Полностью сила, по его словам, возвращается через 6–8 недель после лёгкого растяжения и через 10–12 после частичного надрыва."),
        SPEC([("Mild sprain", "Лёгкое растяжение"), ("Partial tear", "Частичный надрыв")],
             [(("No climbing", "Не лазать"), [("7–10", ("days", "дней")), ("2", ("weeks", "недели"))]),
              (("Full strength", "Полная сила"), [("6–8", ("weeks", "недель")), ("10–12", ("weeks", "недель"))])]),
        P("MacLeod filmed what he did with a very mild one in 2024. Two days of nothing. On day three he put his hands on a hangboard, feet on the ground, and pulled until he could just start to feel pain. He did that every day, very gently. A week after the injury he was back on his board, climbing with the injured finger open on every hold.",
          "Маклеод в 2024 году снял на видео, как восстанавливался сам. Травма была совсем лёгкая. Два дня он не делал ничего. На третий взялся за фингерборд, ноги на полу, и тянул до момента, когда боль только-только начинала чувствоваться. И так каждый день, очень аккуратно. Через неделю после травмы он уже лазал на своей тренировочной стенке, но больной палец на всех зацепках держал открытым хватом."),
        P("He says himself that this isn’t for everyone. He’s spent years climbing open-handed. If you crimp everything out of habit, you’ll forget for a second and your hand will do it for you. In that case I’d honestly sit out Hooper’s full 7 to 10 days.",
          "Он сам говорит, что такое подойдёт не всем. Он годами лазает открытым хватом. Если ты привык всё зажимать в закрытый, забудешься на секунду, и рука сделает это сама. В таком случае я бы честно отсидел 7–10 дней по Хуперу."),
        P("Yes, it’s boring. Your friends are on the Kilter and you’re standing on the floor pulling on an edge. But " + fix("the finger gets a small reason to get stronger every time") + ".",
          "Да, это скучно. Друзья на Килтере, а ты стоишь на полу и тянешь планку. Зато " + fix("у пальца каждый раз появляется маленький повод стать крепче") + "."),
        VIG(vignettes.floor_pull(),
            "Fig. 3. The boring part.", "Рис. 3. Скучная часть.", cls="essay__vig--figure",
            alt=("Engraving: a climber stands with both feet on the floor and pulls gently on a 20 to 35 mm edge, 30 seconds on, 30 off. A close-up shows the grip: an open hand, the finger nearly straight. Behind, small and faint, one friend climbs a Kilter board and another points at the next hold.",
                 "Гравюра: скалолаз стоит двумя ногами на полу и легонько тянет планку 20–35 мм, 30 секунд тянет, 30 отдыхает. Крупно показан хват: открытый, палец почти прямой. Позади, маленькие и бледные, один друг лезет по Килтеру, другой показывает ему следующую зацепку.")),
        H("Elbows", "Локти"),
        P("Tendons in the elbow follow the same logic.", "С сухожилиями в локте логика та же."),
        VIG(vignettes.elbow_sides(),
            "Fig. 4. The same arm from the palm side and from the back. Amber is where it hurts.",
            "Рис. 4. Одна и та же рука: со стороны ладони и с тыльной. Янтарным отмечено, где болит.",
            alt=("Engraving: the same arm hanging from a bar, drawn from the palm side and from the back. The muscles that close the hand start at the inner elbow, the muscles that open it at the outer elbow. Amber dots crowd at each of these two spots and thin out up the forearm.",
                 "Гравюра: одна и та же рука висит на перекладине, нарисована со стороны ладони и с тыльной. Мышцы, которые сжимают пальцы, начинаются у локтя изнутри, а те, что разжимают, снаружи. В этих двух местах густо стоят янтарные точки, выше по предплечью они редеют.")),
        P("First you give the elbow a bit of rest. Then you start with isometrics: hold a weight still, without moving. The pain limit is a bit higher here than for fingers: up to 3–4 out of 10 is considered ok. After that, a full 48 hours of rest. Keep going like that for several more sessions.",
          "Сначала даёшь локтю немного отдохнуть. Потом начинаешь с изометрии: держишь вес на месте, без движения. Боль здесь допускается чуть выше, чем с пальцами: до 3–4 из 10 считается нормальной. После этого полные 48 часов отдыха. И так ещё несколько тренировок."),
        P("Then switch to normal reps: 3 seconds up, 3 seconds down, 8 to 12 times. If the injury isn’t serious, after a couple of weeks of this you can go back on the wall and climb a little. But keep doing the exercises, tendons usually need around 12 weeks.",
          "Дальше переходишь на обычные повторения: 3 секунды поднимаешь, 3 секунды опускаешь, 8–12 раз. Если травма несерьёзная, то через пару недель в таком режиме можно возвращаться на стену и немного полазать. Но упражнения не бросай, сухожилиям обычно нужно около 12 недель."),
    ])),
    ("stop", "Stop", "Стоп", "When you really should stop", "Когда правда надо остановиться", "\n".join([
        P("Sometimes “stop climbing” is exactly the right advice.", "Иногда «не лазай» это ровно тот совет, который нужен."),
        UL([("You heard a pop, the finger is badly swollen, or the tendon lifts away from the bone when you bend it. " + fix("See a doctor first, load later."),
             "Ты услышал щелчок, палец сильно опух или сухожилие отходит от кости, когда сгибаешь палец. " + fix("Сначала к врачу, нагрузка потом.")),
            ("It gets worse from week to week.", "С каждой неделей становится хуже."),
            ("You’re a teenager and the middle joint of a finger hurts, especially on the back. Your bones are still growing, and repeated loading can injure the growth plate. " + fix("Get it scanned.") + " If that’s what it is, the advice is 6 to 8 weeks with no climbing at all, and no finger rehab until a scan shows it has healed. If you coach kids, please remember this one.",
             "Ты подросток, и болит средний сустав пальца, особенно с тыльной стороны. Кости ещё растут, и постоянная нагрузка может повредить зону роста. " + fix("Нужен снимок.") + " Если дело в ней, врачи советуют 6–8 недель не лазать совсем и не нагружать палец, пока снимок не покажет, что всё зажило. Если тренируешь детей, запомни, пожалуйста, именно этот пункт.")]),
        SOURCES,
    ])),
]


def words():
    import re
    text = INTRO + "".join(s[5] for s in SECTIONS)
    en = " ".join(re.findall(r'data-l="en">(.*?)</(?:p|span|h3)>', text, re.S))
    return len(re.sub(r"<[^>]+>", " ", en).split())


NOTE = dict(
    slug="finger-injury",
    shelf="climbing",
    longform=True,
    iso="2026-12",
    date_short_en="Dec 2026", date_short_ru="декабрь 2026",
    date_long_en="December 2026", date_long_ru="декабрь 2026",
    from_linkedin=False,
    kind_en="Climbing", kind_ru="Скалолазание",
    title_en="Rest alone won’t fix your finger.", title_ru="Одним отдыхом палец не вылечишь.",
    short_en="Rest alone won’t fix your finger", short_ru="Одним отдыхом палец не вылечишь",
    sub_en="Why “just rest it” works badly, and what to do instead", sub_ru="Почему «просто отдохни» плохо работает и что делать вместо этого",
    thumb=vignettes.gap,
    h1_en=["Rest alone", "won’t fix your finger."], h1_ru=["Одним отдыхом", "палец не вылечишь."],
    stand_en="Why does “just rest it” work badly and often get you injured again?",
    stand_ru="Почему «просто отдохни» плохо работает и часто приводит к повторной травме?",
    intro=INTRO,
    sections=SECTIONS,
    comment="/notes/finger-injury/: rest alone won't fix a finger, the second climbing note.",
    title="Finger pulley injury in climbing: why rest alone won’t fix it — Igor Shatsev",
    title_ru_head="Травма пальца у скалолаза: почему одного отдыха мало и что делать — Igor Shatsev",
    desc_en="Pain leaves a tweaked finger before strength comes back. Why early, gentle loading beats waiting, what a pulley plan looks like week by week, and when you really should stop. By Igor Shatsev, climbing coach in Yerevan.",
    desc_ru="Боль в пальце уходит раньше, чем возвращается сила. Почему лёгкая нагрузка с первых дней лучше ожидания, как выглядит план для кольцевой связки и когда правда надо остановиться. Igor Shatsev, тренер по скалолазанию в Ереване.",
    og_title="Rest alone won’t fix your finger — Igor Shatsev",
    og_desc="Pain leaves before strength comes back. What to do besides resting, and when you really should stop.",
    og_alt="Two lines after an injury: the pain is gone while the strength is still low. Rest alone won’t fix your finger, a climbing note by Igor Shatsev.",
    ld_headline="Rest alone won’t fix your finger",
    card_en="Rest alone won’t <em>fix your finger.</em>", card_ru="Одним отдыхом <em>палец не вылечишь.</em>",
    card_spec_en="Pain leaves before strength comes back.", card_spec_ru="Боль уходит раньше, чем возвращается сила.",
    card_figure=vignettes.gap_card,
    contact_lede_en="Coming back after a break, or stuck at one grade? Tell me what you climb now and what’s in the way. [[The 30-minute trial session is free]], and if we’re a good fit, we agree on a plan.",
    contact_lede_ru="Возвращаетесь после перерыва или застряли на одной категории? Напишите, что сейчас лазаете и что мешает. [[Пробное занятие — 30 минут, бесплатно]], а если подойдём друг другу, составим план.",
    tg_en="Hi! I came from your note about finger injuries. I’d like to book a free trial climbing session.",
    tg_ru="Здравствуйте! Я с вашей заметки про травмы пальцев. Хочу записаться на бесплатное занятие по скалолазанию.",
)
NOTE["minutes"] = max(1, round(words() / 220))
