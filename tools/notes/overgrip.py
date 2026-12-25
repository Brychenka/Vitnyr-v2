"""/notes/overgrip/: the first climbing note (2026-12-13), and the first
long-form one: an essay in six parts with two engraved plates, not the
English notes' fix / why / practice. Igor's own text, EN and RU, checked
on 2026-12-13: the Russian-only details (the injury clause, the trigger
finger and the bone spur) were carried into the English, and the Russian
had punctuation fixed. Shelf: climbing (build.py SHELVES), so its frame
(masthead, contact, Telegram prefills) is the climbing page's.

The plates are Igor's PNGs (assets/notes/overgrip/), one per language,
WebP beside each. The studies were identified on 2026-12-25
and the abstracts read (PubMed, OpenAlex; Fuss 2020 only in a summary): Danion's margins were 155%
and 148% on top of the minimum, so about two and a half times the force
needed, not one and a half."""
import sys as _sys
from pathlib import Path as _Path
_sys.path.insert(0, str(_Path(__file__).resolve().parents[1] / "engraving"))
import vignettes  # noqa: E402  (the spot figures between the plates)

SECTIONS = []   # (id, label_en, label_ru, h_en, h_ru, html)


def P(en, ru, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'    <p{c} data-l="en">{en}</p>\n    <p{c} data-l="ru">{ru}</p>'


def source(text, doi):
    return f'<li><span lang="en">{text}</span> <a href="https://doi.org/{doi}" target="_blank" rel="noopener">doi.org/{doi}</a></li>'


SOURCES = """  <div class="essay__src">
    <p class="label"><span data-en="The studies" data-ru="Исследования">The studies</span></p>
    <ul>
      """ + "\n      ".join([
    source("Fryer, Stoner, Lucero et al. Haemodynamic kinetics and intermittent finger flexor performance in rock climbers. <i>International Journal of Sports Medicine</i> 36, 2015.", "10.1055/s-0034-1385887"),
    source("Danion. Grip force safety margin in rock climbers. <i>International Journal of Sports Medicine</i> 29, 2008 (online 2007).", "10.1055/s-2007-965112"),
    source("Fuss, Weizman, Niegl, Tan. Climbers’ perception of hold surface properties: roughness versus slip resistance. <i>Frontiers in Psychology</i> 11, 2020.", "10.3389/fpsyg.2020.00252"),
    source("Pijpers, Oudejans, Bakker. Anxiety-induced changes in movement behaviour during the execution of a complex whole-body task. <i>Quarterly Journal of Experimental Psychology A</i> 58, 2005.", "10.1080/02724980343000945"),
    source("Pijpers, Oudejans, Bakker, Beek. The role of anxiety in perceiving and realizing affordances. <i>Ecological Psychology</i> 18, 2006.", "10.1207/s15326969eco1803_1"),
]) + """
    </ul>
  </div>"""


def UL(items, ordered=False):
    tag = "ol" if ordered else "ul"
    rows = "\n".join(f'      <li><span data-l="en">{en}</span><span data-l="ru">{ru}</span></li>' for en, ru in items)
    return f'    <{tag} class="essay__list{" essay__list--steps" if ordered else ""}">\n{rows}\n    </{tag}>'


# on a phone these figures are wider than the screen (.essay__scroll)
SWIPE = ('<span class="essay__swipe" aria-hidden="true" data-en="Swipe the figure sideways." '
         'data-ru="Рисунок шире экрана — сдвинь его вбок.">Swipe the figure sideways.</span>')


def VIG(svg, cap_en, cap_ru, cls="", alt=None):
    """A spot engraving from tools/engraving/vignettes.py: drawn inline, so it
    follows the theme; its hand-written notes carry both languages and the
    page's [data-l] rule shows one."""
    c = f" {cls}" if cls else ""
    vh = (f'<span class="vh" data-l="en">{alt[0]}</span><span class="vh" data-l="ru">{alt[1]}</span>\n    ') if alt else ""
    swipe = SWIPE if cls == "essay__vig--wide" else ""
    if cls == "essay__vig--wide":
        svg = f'<div class="essay__scroll">{svg}</div>'
    return f"""  <figure class="essay__vig vig reveal{c}">
    {vh}{svg}
    <figcaption>{swipe}<span data-l="en">{cap_en}</span><span data-l="ru">{cap_ru}</span></figcaption>
  </figure>"""


INTRO = "\n".join([
    P("When I started climbing, every route was a fight to the death. I clung to the wall and squeezed every hold like there was lava on the mats. I was afraid to slip, afraid to fall, afraid I wasn’t strong enough for the next move. My forearms were gone after three moves, and I was sure I knew why. I needed stronger fingers.",
      "Когда я только начинал лазать, каждая трасса была боем насмерть. Я вцеплялся в стену и давил каждую зацепку так, будто на матах лава. Боялся соскользнуть, боялся сорваться, боялся, что не хватит сил на следующий перехват. Через три движения предплечья забивались, и я думал, что знаю почему. Нужны пальцы сильнее."),
    P("I didn’t. I needed to stop squeezing so hard. <strong class=\"mark mark--target\">Most holds needed maybe half of what I was giving them</strong>, and the rest was just fear burning energy.",
      "Оказалось, не нужны. Нужно было перестать так давить. <strong class=\"mark mark--target\">Большинству зацепок хватало примерно половины того, что я им отдавал.</strong> Остальное просто сжигал страх."),
    P("That habit has a name: <strong class=\"mark mark--specimen\">overgripping</strong>. It held me back for a long time, and I see it in almost every climber who comes to me stuck at one grade.",
      "У этой привычки есть название: <strong class=\"mark mark--specimen\">пережим (овергрип)</strong>. Она долго держала меня на одном уровне, и я вижу её почти у каждого, кто приходит ко мне, застряв на одной категории."),
    P("One caveat before we start. There’s very little research on overgripping itself. But there’s plenty on the parts around it: how gripping works, why forearms pump out, how experienced climbers hold, and what fear does to your climbing. Put those together and the picture gets pretty clear.",
      "Именно про пережим исследований почти нет. Зато много про всё вокруг: как устроен хват, почему забиваются предплечья, как держат зацепки опытные скалолазы и что с нами делает страх. На это и будем опираться."),
])

SECTIONS += [
    ("anatomy", "Anatomy", "Анатомия", "Your fingers have no muscles", "В пальцах нет мышц", "\n".join([
        P("This surprises people. You feel the squeeze in your fingers, but there are no muscles in them. The power comes mostly from your forearm.",
          "Это многих удивляет. Давишь вроде бы пальцами, но мышц в них нет. Сила идёт в основном из предплечья."),
        P("Two muscles do most of the work:", "Главную работу делают две мышцы:"),
        UL([("<b class=\"mark--target\">FDP</b>, the deep finger flexor. It bends your fingertips.", "<b class=\"mark--target\">FDP</b>, глубокий сгибатель пальцев. Сгибает кончики пальцев."),
            ("<b>FDS</b>, the shallow finger flexor. It bends the middle joints of your fingers.", "<b>FDS</b>, поверхностный сгибатель. Сгибает пальцы в средних суставах.")]),
        P("They sit in your forearm and pull on long tendons, like strings, that run past your wrist and all the way along your fingers. Small rings of tissue called pulleys hold those tendons close to the bone, so the string doesn’t lift off when you pull.",
          "Обе лежат в предплечье и тянут за длинные сухожилия, как за тросы. Тросы идут через запястье и дальше вдоль пальцев. Прижимают их к кости маленькие кольца из плотной ткани, кольцевые связки. Без них трос отходил бы от кости при каждом усилии."),
        VIG(vignettes.forearm(),
            "Fig. 1. The two finger flexors, and where they start.", "Рис. 1. Два сгибателя пальцев и откуда они начинаются.",
            cls="essay__vig--wide",
            alt=("Engraving of the forearm: FDS on top bends the middle joints, FDP underneath bends the fingertips; their tendons pass the carpal tunnel to the fingers, where FDS stops at the middle joint and FDP runs on to the tip; FDS starts at the inner elbow.",
                 "Гравюра предплечья: FDS сверху сгибает средние фаланги, FDP под ним сгибает кончики пальцев; сухожилия идут через запястный канал к пальцам, где FDS заканчивается у средней фаланги, а FDP идёт до кончика; FDS начинается у локтя.")),
        P("So when you grip harder, your fingers don’t work harder. <strong class=\"mark mark--specimen\">Your forearm muscles and your pulleys take the hit.</strong>",
          "Так что, когда ты давишь сильнее, пальцы сильнее не работают. <strong class=\"mark mark--specimen\">Удар принимают мышцы предплечья и кольцевые связки.</strong>"),
    ])),
    ("pump", "The pump", "Забитость", "Why you get pumped", "Почему забиваются руки", "\n".join([
        P("A tense muscle squeezes its own blood vessels. The harder and longer you squeeze, the less blood gets in. Less blood means less oxygen, and the muscle tires fast. That burning, swollen, can’t-open-my-hand feeling is the pump.",
          "Напряжённая мышца пережимает собственные сосуды. Чем сильнее и дольше давишь, тем меньше крови доходит. Меньше крови, меньше кислорода, и мышца быстро устаёт. То самое жжение, когда руки как надутые и пальцы не разжимаются, и есть забитость (памп)."),
        P("Better climbers get pumped too. One thing studies point to is what happens in the short moments when the grip eases. In a test where climbers gripped and released over and over, the elite climbers seemed to get more blood back in and recover faster during the releases.",
          "Сильные скалолазы тоже забиваются. Исследования показывают другое: важно, что происходит в короткие моменты, когда хват ослабевает. В тесте, где скалолазы сжимали и отпускали хват снова и снова, у сильных кровь, судя по всему, возвращалась быстрее, и они быстрее восстанавливались в паузах."),
        P("Now think about what overgripping does. If you squeeze at full power all the time, there are no releases. Your forearm never gets that window. <strong class=\"mark mark--target\">That’s why shaking out and relaxing between moves often matters more than finger strength.</strong>",
          "Теперь посмотри, что делает пережим. Если давишь в полную силу всё время, пауз нет. Предплечью просто некогда восстановиться. <strong class=\"mark mark--target\">Поэтому умение стряхнуть руки и отпустить хват между движениями часто важнее силы пальцев.</strong>"),
        VIG(vignettes.grip_trace(),
            "Fig. 2. One minute on the wall. The overgrip goes up and never lets go; a lighter grip rides just above what the hold needs and opens between moves, when blood gets back in.",
            "Рис. 2. Минута на стене. Пережим поднимается и не отпускает; лёгкий хват идёт чуть выше того, что нужно зацепке, и раскрывается между движениями, когда возвращается кровь."),
    ])),
    ("skill", "The skill", "Навык", "Holding light is a skill", "Разница в опыте", "\n".join([
        P("How much force does a hold actually need? Your body is bad at guessing, and it guesses high.",
          "Сколько силы на самом деле нужно зацепке? Тело угадывает плохо и всегда с запасом."),
        P("In a 2007 study, Frédéric Danion measured how much extra grip people used beyond the minimum needed to stop an object slipping. When the load was heavy, climbers and non-climbers alike squeezed about two and a half times as hard as they needed to. His conclusion was that grip force is poorly tuned under big loads, especially when you plan to hold on for a while, and that this raises the risk of hand injury in climbers.",
          "В 2007 году Фредерик Даньон измерил, насколько люди сжимают сильнее, чем нужно, чтобы предмет не выскользнул. Тяжёлый предмет и скалолазы, и обычные люди сжимали примерно в два с половиной раза сильнее, чем нужно. Его вывод: под большой нагрузкой хват настроен грубо, особенно если собираешься держать долго, и это повышает риск травм кисти у скалолазов."),
        P("A 2020 study in Frontiers in Psychology mentions earlier work showing that experienced climbers press on holds with less force than less experienced ones. Over years on the wall they learn to hold closer to the point where their fingers would actually slip.",
          "В исследовании 2020 года в Frontiers in Psychology упоминаются более ранние работы: опытные скалолазы давят на зацепки слабее, чем новички. С годами на стене они учатся держать ближе к той точке, где пальцы правда начнут соскальзывать."),
        P("So the climber at your gym who looks relaxed on everything is often not stronger than you on that hold. <strong class=\"mark mark--target\">They have just learned to give it less.</strong>",
          "Так что тот, кто в твоём зале висит на всём расслабленно, часто не сильнее тебя на этой зацепке. <strong class=\"mark mark--target\">Он просто научился отдавать ей меньше.</strong>"),
    ])),
    ("fear", "Fear", "Страх", "Fear squeezes harder", "Страх как фактор", "\n".join([
        P("The last ingredient is fear. When you’re scared, your body goes into fight or flight. You stop thinking about the move and start thinking about not falling.",
          "Последний ингредиент: страх. Когда страшно, тело переходит в режим «бей или беги». Ты уже думаешь не про движение, а про то, как бы не сорваться."),
        P("Researchers in the Netherlands had people climb the same easy traverse twice: once low on the wall, once high. Up high, anxious, they climbed slower, made more exploring movements, used more holds, and noticed less around them. Same route, same people. The only thing that changed was fear.",
          "Исследователи из Нидерландов дали людям пролезть один и тот же простой траверс дважды: низко у пола и высоко на стене. Наверху, на нервах, они лезли медленнее, больше щупали зацепки, использовали больше зацепок и хуже замечали, что происходит вокруг. Та же трасса, те же люди. Поменялся только страх."),
        VIG(vignettes.traverse(),
            "Fig. 3. The same traverse, low and high. Near the mats: four holds and one easy line. High up: every hold touched, and reaches into nothing.",
            "Рис. 3. Один и тот же траверс низко и высоко. У матов: четыре зацепки и одна спокойная линия. Наверху: ощупана каждая зацепка, лишние движения в пустоту."),
        P("Those studies didn’t measure grip force. But from the wall, it’s easy to see. A scared climber gives the hold <strong class=\"mark mark--specimen\">120%</strong>. <strong class=\"mark mark--specimen\">That extra 20% doesn’t keep you on.</strong> It just pumps you out faster, or gets you injured.",
          "Силу хвата в этих исследованиях не мерили. Но со стены это видно и так. Напуганный скалолаз отдаёт зацепке <strong class=\"mark mark--specimen\">120%</strong>. <strong class=\"mark mark--specimen\">Лишние 20% не удерживают тебя на стене.</strong> Они просто быстрее забивают руки или приводят к травме."),
    ])),
    ("cost", "The cost", "Цена", "What it costs your fingers", "Проблема для пальцев", "\n".join([
        P("Here’s the part that worries me most as a coach. When climbers are scared, I see them crimp more: fingers bent sharply into a tent, thumb often locked over the top. It feels secure. It’s also the grip that puts the most load on your pulleys.",
          "Вот что меня как тренера беспокоит больше всего. Когда человеку страшно, я вижу, что он чаще берёт зацепки закрытым хватом: пальцы согнуты домиком, большой палец часто сверху. Ощущается надёжно. Но именно этот хват сильнее всего грузит кольцевые связки."),
        VIG(vignettes.crimp_open(),
            "Fig. 4. A crimp and an open hand on the same edge. The finger folded into a tent loads its base, where A2 sits.",
            "Рис. 4. Закрытый и открытый хват на одной зацепке. Палец, согнутый домиком, грузит своё основание, где проходит A2."),
        P("The <strong class=\"mark mark--specimen\">A2</strong> pulley, at the base of your finger, is the one climbers injure most, with the <strong class=\"mark mark--specimen\">A4</strong> next. Crimping, and especially sudden loads like a foot slipping while you hold a crimp, is when those injuries tend to happen.",
          "Чаще всего скалолазы травмируют связку <strong class=\"mark mark--specimen\">A2</strong> у основания пальца, на втором месте <strong class=\"mark mark--specimen\">A4</strong>. И случается это обычно на закрытом хвате, особенно при резкой нагрузке, например когда на мизере вдруг соскальзывает нога."),
        VIG(vignettes.pulleys(),
            "Fig. 5. The pulleys of one finger. A2 and A4 take the most load.", "Рис. 5. Кольцевые связки пальца. Больше всего нагрузки на A2 и A4.",
            cls="essay__vig--wide",
            alt=("Engraving of a finger from the side: the FDP and FDS tendons held to the bone by the pulleys A1 to A5, with A2 and A4 marked as taking the most load, and the thin cruciate pulleys C1 to C3 between them. FDS splits and ends on the middle bone; FDP passes through it and runs on to the fingertip.",
                 "Гравюра пальца сбоку: сухожилия FDP и FDS прижаты к кости кольцевыми связками A1–A5; A2 и A4 выделены как самые нагруженные, между ними тонкие крестообразные связки C1–C3. FDS раздваивается и крепится к средней фаланге, FDP проходит сквозь него до кончика.")),
        P("And it doesn’t stop at the fingers. The shallow flexor and several of its neighbours start at a bony point on the inner side of your elbow. Squeeze everything at 120% for months and that’s where the bill arrives. I learned that one the hard way: rehabbing my own elbows, plus a trigger finger and a bone spur on top of the usual finger pulley trouble.",
          "И всё не заканчивается на пальцах. Поверхностный сгибатель и несколько соседних мышц начинаются от костного выступа на внутренней стороне локтя. Пережимай всё на 120% несколько месяцев, и счёт придёт именно туда. Я это проверил на себе, когда восстанавливал свои локти. Плюс щёлкающий палец и костный шип, помимо обычных проблем со связками пальцев."),
    ])),
    ("habit", "The fix", "Что делать", "How to break the habit", "Как избавиться от пережима", "\n".join([
        UL([("Go a few grades easier and hold everything as lightly as you can. Try to find the point where you almost slip. That’s the real amount of force the hold needs.",
             "Возьми трассы на пару категорий легче и держи каждую зацепку как можно слабее. Найди момент, когда почти соскальзываешь. Вот столько силы зацепке и нужно."),
            ("Read the route from the ground. When you know the next move, there’s less fear, and less fear means a softer grip.",
             "Читай трассу с земли. Когда знаешь следующее движение, страха меньше, а значит, и хват мягче."),
            ("Practise falling. The more normal a fall feels, the less your hands panic.",
             "Тренируй срывы. Чем привычнее срыв, тем меньше паникуют руки."),
            ("Breathe out on the hard moves.",
             "На сложных движениях выдыхай."),
            ("At every good rest, check your grip. Loosen it on purpose, then shake out.",
             "На каждом хорошем отдыхе проверяй хват. Ослабь его специально, потом стряхни руки.")], ordered=True),
        P("Stronger fingers help. But for most climbers stuck at one grade, the fix is not more strength. <strong class=\"mark mark--target\">It’s spending less of the strength they already have.</strong>",
          "Сильные пальцы помогают. Но большинству из тех, кто застрял на одной категории, нужно не больше силы. <strong class=\"mark mark--target\">Нужно тратить меньше той, что уже есть.</strong>"),
        SOURCES,
    ])),
]


def words():
    import re
    text = INTRO + "".join(s[5] for s in SECTIONS)
    en = " ".join(re.findall(r'data-l="en">(.*?)</(?:p|span)>', text, re.S))
    return len(re.sub(r"<[^>]+>", " ", en).split())


NOTE = dict(
    slug="overgrip",
    shelf="climbing",
    longform=True,
    iso="2026-12",
    date_short_en="Dec 2026", date_short_ru="декабрь 2026",
    date_long_en="December 2026", date_long_ru="декабрь 2026",
    from_linkedin=False,
    kind_en="Climbing", kind_ru="Скалолазание",
    title_en="Half the strength would do.", title_ru="Хватит и половины.",
    short_en="Half the strength would do", short_ru="Хватит и половины",
    sub_en="Why you overgrip and what it costs you", sub_ru="Почему ты пережимаешь зацепки и чего это стоит",
    h1_en=["Half the strength", "would do."], h1_ru=["Хватит", "и половины."],
    stand_en="Why you overgrip, and what it costs your forearms, your fingers and your elbows.",
    stand_ru="Почему ты пережимаешь зацепки и чем за это платят предплечья, пальцы и локти.",
    intro=INTRO,
    sections=SECTIONS,
    comment="/notes/overgrip/: overgripping, the first climbing note.",
    title="Overgripping in climbing: why you squeeze too hard and what it costs — Igor Shatsev",
    title_ru_head="Пережим зацепок (овергрип): почему ты давишь сильнее, чем нужно — Игорь Шацев",
    desc_en="Most holds need about half the force you give them. How the finger flexors and pulleys work, why overgripping pumps you out and loads A2 and A4, what fear has to do with it, and five ways to hold lighter.",
    desc_ru="Большинству зацепок хватает половины силы, которую ты им отдаёшь. Как устроены сгибатели и кольцевые связки, почему пережим забивает руки и грузит A2 и A4, при чём тут страх и пять способов держать легче.",
    og_title="Half the strength would do — Igor Shatsev",
    og_desc="Why you overgrip, what it costs your fingers, and five ways to hold lighter.",
    og_alt="Half the strength would do. A climbing note by Igor Shatsev.",
    ld_headline="Half the strength would do: why you overgrip and what it costs you",
    contact_lede_en="Want someone to watch how you hold? Tell me what you climb now and where you get stuck. [[The 30-minute trial session is free]], and if we’re a good fit, we agree on a plan.",
    contact_lede_ru="Хотите, чтобы кто-то посмотрел, как вы держите зацепки? Напишите, что сейчас лазаете и где застреваете. [[Пробное занятие — 30 минут, бесплатно]], а если подойдём друг другу, составим план.",
    tg_en="Hi! I came from your note about overgripping. I’d like to book a free trial climbing session.",
    tg_ru="Здравствуйте! Я с вашей заметки про пережим зацепок. Хочу записаться на бесплатное занятие по скалолазанию.",
)
NOTE["minutes"] = max(1, round(words() / 220))
