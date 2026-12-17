"""/notes/talon-grip/: the third climbing note (2026-12-17), long-form.
Igor's own text, EN and RU (talon-grip-ru-en.txt of 17 December), with the
fixes from the review he asked to have built: Hooper's first step is back
(from his own draft 3; Hooper says to start there), part 01 no longer says a
crimp underloads the muscle, the sore-finger line is back, Hamish's reason
(pulling in) and Daniel Woods are in, the "talon" slip joke is Russian only.

Sources read on 2026-12-17: Hooper's page; the abstract of Vigouroux 2006;
the passages on this grip in the transcripts of the Hamish McArthur, Tyler
Nelson and Evgeny Zazulin videos. The flat edge and the feet on the ground
are Igor's, not Hooper's, and the text says so. The captions and the notes
in the drawings are ours: DRAFT."""
import vignettes
from overgrip import P, UL, VIG
from rest_alone import H, SPEC, fix, hot, source

SECTIONS = []   # (id, label_en, label_ru, h_en, h_ru, html)

PULLEYS = "/notes/overgrip/#cost"       # the pulleys, drawn (overgrip's Fig. 5)
REST = "/notes/rest-alone/"

SOURCES = """  <div class="essay__src">
    <p class="label"><span data-en="Sources" data-ru="Источники">Sources</span></p>
    <ul>
      """ + "\n      ".join([
    source("Jason Hooper. Why Is Everyone Talking About This New Grip Training Method?", None,
           "https://www.hoopersbeta.com/library/new-grip-training-talon-crimp", "hoopersbeta.com"),
    source("Hamish McArthur. The Grip That Changed Climbing Forever (video).", "Hamish McArthur. The Grip That Changed Climbing Forever (видео).",
           "https://www.youtube.com/watch?v=qj-_IKV3iYc", "youtube.com"),
    source("Tyler Nelson on The Struggle Climbing Show (video, from 1:09:26).", "Tyler Nelson, The Struggle Climbing Show (видео, с 1:09:26).",
           "https://www.youtube.com/watch?v=66iYzf74TTQ&amp;t=4166s", "youtube.com"),
    source("Vigouroux, Quaine, Labarre-Vila, Moutet. Estimation of finger muscle tendon tensions and pulley forces during specific sport-climbing grip techniques. <i>Journal of Biomechanics</i> 39, 2006.", None,
           "https://doi.org/10.1016/j.jbiomech.2005.08.027", "doi.org/10.1016/j.jbiomech.2005.08.027"),
    source("Evgeny Zazulin. Finger training for climbers (video, in Russian).", "Евгений Зазулин. Тренировка пальцев скалолазов (видео).",
           "https://www.youtube.com/watch?v=UAQink60RH4", "youtube.com"),
]) + """
    </ul>
  </div>"""


INTRO = "\n".join([
    P("Get on a hangboard in a half crimp or a full crimp, load it and look at your fingertips. Most likely they’ve bent back under the pressure and the pads are squashed flat. We all know this grip, and a lot of us have been using it and training it for years.",
      "Возьмись за фингерборд полузакрытым или закрытым хватом, нагрузи и посмотри на кончики пальцев. Скорее всего, они прогнулись под давлением, а подушечки расплющило. Это всем знакомый хват, который многие из нас использовали и тренировали годами."),
    P("Now curl those fingertips and dig into the edge like you’ve got claws. It gets heavy right away, and you have to take weight off, quite a lot of it.",
      "А теперь согни кончики и вцепись в планку, как когтями. Сразу стало тяжело, и вес приходится сбрасывать, причём прилично."),
    VIG(vignettes.two_tips(),
        "Fig. 1. The same finger on the same edge.", "Рис. 1. Тот же палец на той же планке.",
        alt=("Engraving: one finger side-on on a small edge, drawn twice. On the left the last joint is bent back and the pad lies flat: ligaments and skin help to hold. On the right the last joint is curled and the tip digs in like a claw: the muscle holds it.",
             "Гравюра: один палец сбоку на небольшой планке, нарисован дважды. Слева последний сустав выгнут назад, подушечка лежит плоско: держать помогают связки и кожа. Справа последний сустав согнут, кончик впивается как коготь: держит мышца.")),
    P("That’s the talon grip. A talon is the claw on a bird of prey.",
      "Вот это и есть talon grip. Talon это коготь хищной птицы. С талоном к травматологу не путать, хотя, если увлечься, одно легко приведёт к другому)"),
    P("I came across it through Jason Hooper, the physical therapist behind Hooper’s Beta, who made a big breakdown of it this year. Then I started digging on my own. The first few tries surprised me: it works the finger flexors really hard. A couple of weeks in, I’d collected some puzzled looks from friends at the gym, and different grips were getting more and more comfortable.",
      "Я наткнулся на него у Джейсона Хупера, физиотерапевта с канала Hooper’s Beta, он в этом году сделал большой разбор. А дальше начал копать сам. С первых попыток удивился, как сильно он нагружает сгибатели. За пару недель собрал в зале коллекцию недоумённых взглядов и заметил, что в разных хватах стало комфортнее."),
])

SECTIONS += [
    ("help", "The tip", "Кончик", "Your fingertips have been getting help", "Кончикам пальцев всё это время помогали", "\n".join([
        P("Only one muscle can bend the last joint of your finger, the deep flexor. But when that joint folds back in a crimp, the muscle isn’t working alone anymore. The ligaments go tight and hold some of the weight. A French team worked it out in 2006 and got " + hot("about a quarter of the load on that joint") + ". Then there’s the skin, which bunches up and catches on the edge like a little hook.",
          "Последнюю фалангу сгибает одна-единственная мышца, глубокий сгибатель. Но когда в кримпе кончик выгибается назад, она уже работает не одна. Связки натягиваются и держат часть веса. Французы в 2006 году посчитали, сколько: " + hot("примерно четверть нагрузки на этот сустав") + ". Плюс кожа, она собирается в складку и цепляется за край, как маленький крючок."),
        P("That’s great when you’re trying to send a project. On the wall, any help is welcome. But when we train off the wall, we want to know what our muscles can hold on their own. The hangboard can flatter you on 20 mm because of that bend, and on smaller holds you may turn out weaker than you thought.",
          "Это классно, когда тебе надо пролезть проект. На стене любая помощь приветствуется. Но на тренировке вне стены мы хотим понять, сколько мышцы держат сами. На 20 мм фингерборд может тебе льстить из-за этого прогиба, а на зацепках поменьше ты вдруг окажешься слабее, чем думал."),
        P("It doesn’t mean you’ve been training wrong all these years. In a normal crimp the deep flexor works hard too, the same French team called it the main finger flexor there. " + fix("The claw just takes the help away") + " and leaves the tip to the muscle.",
          "Это не значит, что ты все эти годы тренировался неправильно. В обычном кримпе глубокий сгибатель тоже пашет, те же французы называют его там главным сгибателем пальца. " + fix("Коготь просто убирает помощь") + " и оставляет кончик на одной мышце."),
    ])),
    ("hamish", "Hamish", "Хэмиш", "It worked for Hamish. Then again, he’s Hamish", "Хэмишу помогло. Но это Хэмиш", "\n".join([
        P("Hamish McArthur has climbed V17, and his fingertips used to fold back like everyone else’s. He got the idea from watching Daniel Woods, who he says has climbed this way for a long time. When Hamish first tried it, he couldn’t hold his own bodyweight. Two hands, a big edge, one of the strongest boulderers in the world, and nothing.",
          "Хэмиш Макартур пролез V17, и кончики у него раньше выгибались так же, как у всех. Идею он подсмотрел у Дэниела Вудса, который, по его словам, лазает так уже давно. Когда Хэмиш впервые попробовал сам, он не смог удержать даже собственный вес. Две руки, большая планка, один из сильнейших боулдеристов мира, и ничего."),
        P("So he played with it in his warm-ups, climbed V0s and V1s using only that grip, and slowly built it up. Now he says it changed his climbing. He still crimps the normal way too, the claw is just one more thing he can do.",
          "Тогда он начал играться с этим хватом на разминке, лазать V0 и V1, держась только так, и потихоньку его накачал. Теперь говорит, что это изменило его лазание. Обычный кримп он при этом не бросил, просто в арсенале стало на один хват больше."),
        P("Great, where do we sign up?", "Отлично, где записаться?"),
        P("Well, Tyler Nelson, a coach and researcher, got a question about Hamish’s grip on a podcast, and his answer was: “the secret weapon for Hamish McArthur is literally Hamish McArthur”. He says " + hot("it’s no stronger than a full crimp and it won’t build new strength") + ", you’ll just get better at that one position. If you want it, learn it on the wall and give it months. (The listener described the grip a bit differently though, without the curl, so they may not have been picturing the same thing.)",
          "Но вот Тайлера Нельсона, тренера и исследователя, спросили в подкасте про хват Хэмиша, и он ответил примерно так: секретное оружие Хэмиша Макартура это сам Хэмиш Макартур. По его словам, " + hot("этот хват не сильнее закрытого и новой силы не даст") + ", ты просто лучше освоишь одно положение. Хочешь его, учи на стене и закладывай на это месяцы. (Правда, слушатель описал хват немного иначе, без согнутого кончика, так что они могли представлять себе разное.)"),
        P("So who’s right? Nobody knows yet. I looked for studies on this grip and found exactly zero.",
          "И кто прав? Пока никто не знает. Я искал исследования про этот хват и нашёл ровно ноль."),
    ])),
    ("need", "Who it’s for", "Кому", "Do I need it?", "Нужен ли он мне?", "\n".join([
        P("Most people don’t. If you’re in your first year, close this tab and go climb, your fingers are getting plenty already. And if a finger hurts right now, <a href=\"" + REST + "\">deal with that first</a>.",
          "Большинству нет. Если лазаешь первый год, закрывай вкладку и иди лазать, пальцам и так хватает. А если палец сейчас болит, <a href=\"" + REST + "\">сначала разберись с ним</a>."),
        P("Fingertips that fold back aren’t a disaster in themselves. Evgeny Zazulin says in a video for the Russian climbing federation that on really small edges it’s normal, as long as you don’t overdo it.",
          "Выгнутые назад кончики сами по себе не катастрофа. Евгений Зазулин в ролике Федерации скалолазания России говорит, что на совсем мелких планках это нормально, главное не перебарщивать."),
        P("I’d look at the claw if:", "Я бы присмотрелся к когтю, если:"),
        UL([("Your fingertips fold back on absolutely everything, even the big comfy edges. That can be a sign of a hypermobile joint.",
             "Кончики выгибаются вообще на всём, даже на больших удобных планках. Это бывает признаком гипермобильного сустава."),
            ("You climb open-handed all the time and small crimps keep spitting you off.",
             "Ты вечно лазаешь открытым, а с мелких кримпов тебя сдувает."),
            ("You climb steep boards. " + fix("A curled fingertip lets you pull in, not only down") + ", and that keeps your body close to the wall. Hamish says it’s one of the places the grip helps him most.",
             "Ты лазаешь на крутых тренировочных досках. " + fix("Согнутым кончиком можно тянуть не только вниз, но и на себя") + ", и тело остаётся ближе к стене. Хэмиш говорит, что там этот хват помогает ему чуть ли не больше всего."),
            ("You climb on granite, where there’s often some little crystal to hook a fingertip behind.",
             "Ты лазаешь по граниту, где часто есть какой-нибудь кристаллик, за который можно зацепиться кончиком."),
            ("You’ve been training fingers for years and you’re just bored. That’s a reason too.",
             "Ты качаешь пальцы уже много лет и тебе просто скучно. Тоже причина.")]),
    ])),
    ("try", "How", "Как", "How to try it", "Как попробовать", "\n".join([
        P("Both steps are Hooper’s. Warm up your fingers first, and " + fix("stay on step 1 until it feels comfortable") + ". One thing from me: keep your feet on the ground, so you can take off as much weight as you need.",
          "Оба шага взял у Хупера. Сначала разогрей пальцы и " + fix("не уходи с первого шага, пока он не станет привычным") + ". От себя добавлю одно: ноги держи на полу, так ты сможешь снять столько веса, сколько нужно."),
        H("Step 1. The dig", "Шаг 1. Вдавливание"),
        P("Find a 10 to 15 mm edge, or a 20 mm one if it’s incut. Take a couple of seconds to build up, then dig your fingertips in as hard as you can. Keep your attention on the last joint, because the middle one will try to do the job for it.",
          "Найди планку 10–15 мм или 20 мм, но с бортиком, за который можно зацепиться (по-английски incut). Пару секунд набираешь усилие, потом вдавливаешь кончики изо всех сил. Следи за последним суставом, потому что средний постарается всё сделать за него."),
        P("5 seconds on, 2 minutes off, 4 to 5 sets, two or three times a week.",
          "5 секунд работаешь, 2 минуты отдыхаешь, 4–5 подходов, два-три раза в неделю."),
        H("Step 2. The claw", "Шаг 2. Коготь"),
        P("Here you want an incut edge, one that slopes in towards the wall so your fingertips can hook behind the lip. I think a flat one works too, if you can take the discomfort. Bend all three joints of your fingers, so your hand looks like a claw. Then pull at about 7 or 8 out of 10 without letting the fingertips open up.",
          "Тут нужна планка с наклоном внутрь, к стене, чтобы кончики могли зацепиться за край. По-моему, обычная плоская тоже сойдёт, если готов потерпеть дискомфорт. Согни пальцы во всех трёх суставах, чтобы рука стала похожа на коготь. Дальше тянешь где-то на 7–8 из 10 и не даёшь кончикам разогнуться."),
        VIG(vignettes.incut(),
            "Fig. 2. The same claw on a flat edge and on an incut one.", "Рис. 2. Один и тот же коготь на плоской планке и на планке с бортиком.",
            alt=("Engraving: a curled finger on two edges, side-on. On the flat edge it stands on the very tip. The top of the incut edge slopes in towards the wall, and the tip hooks behind its lip.",
                 "Гравюра: согнутый палец на двух планках, вид сбоку. На плоской он стоит на самом кончике. У второй верх наклонён внутрь, к стене, и кончик цепляется за бортик.")),
        P("10 seconds on, 3 minutes off, 3 to 4 sets, two or three times a week.",
          "10 секунд работаешь, 3 минуты отдыхаешь, 3–4 подхода, два-три раза в неделю."),
        SPEC([("Step 1. The dig", "Шаг 1. Вдавливание"), ("Step 2. The claw", "Шаг 2. Коготь")],
             [(("On", "Работа"), [("5", ("seconds", "секунд")), ("10", ("seconds", "секунд"))]),
              (("Off", "Отдых"), [("2", ("minutes", "минуты")), ("3", ("minutes", "минуты"))]),
              (("Sets", "Подходы"), [("4–5", ("", "")), ("3–4", ("", ""))]),
              (("Effort", "Усилие"), [("10", ("out of 10", "из 10")), ("7–8", ("out of 10", "из 10"))])]),
        P("The weight will look embarrassing next to your half crimp. Leave it like that for a few weeks, then add a little weight, or a few seconds, or one more set. " + hot("If the last joint starts to complain, back off."),
          "Рядом с твоим полузакрытым вес будет смешной. Пусть таким и побудет несколько недель, потом добавь чуть-чуть веса, или пару секунд, или ещё один подход. " + hot("Если последний сустав начал ныть, сбавь.")),
    ])),
    ("hangs", "Keep", "Оставь", "Don’t quit your normal hangs", "Обычные висы не бросай", "\n".join([
        P(f"You can’t go heavy in the claw, and your <a href=\"{PULLEYS}\">pulleys</a> notice. The A2, the one at the base of the finger that climbers injure most, gets less work than it does in normal hangs. Train nothing but the claw, then jump on a nasty crimp, and " + hot("it may not be ready for you") + ". The A4, closer to the fingertip, gets more stress than it’s used to. And if a curled fingertip suddenly pops open under load, you can hurt the joint.",
          f"Много веса в когте не повесишь, и <a href=\"{PULLEYS}\">кольцевые связки</a> это чувствуют. A2, та самая у основания пальца, которую скалолазы травмируют чаще всего, получает меньше работы, чем в обычных висах. Покачаешь один коготь, потом прыгнешь на злой кримп, а " + hot("она может быть к нему не готова") + ". A4, которая ближе к кончику, наоборот, получает больше, чем привыкла. А если согнутый кончик под нагрузкой резко разогнётся, можно травмировать сустав."),
        P("So " + fix("the claw goes on top of your normal hangs, a little at a time") + ", and something else comes out to make room. Your fingers don’t know it’s a cool new grip. For them it’s just more work.",
          "Поэтому " + fix("коготь идёт сверху к обычным висам, понемногу") + ", а что-то другое придётся убрать. Пальцы ведь не знают, что это модный новый хват. Для них это просто ещё работа."),
        SOURCES,
    ])),
]


def words():
    import re
    text = INTRO + "".join(s[5] for s in SECTIONS)
    en = " ".join(re.findall(r'data-l="en">(.*?)</(?:p|span|h3)>', text, re.S))
    return len(re.sub(r"<[^>]+>", " ", en).split())


NOTE = dict(
    slug="talon-grip",
    card_v=2,  # the first card said "How to hold on like an angry eagle."
    shelf="climbing",
    longform=True,
    iso="2026-12",
    date_short_en="Dec 2026", date_short_ru="декабрь 2026",
    date_long_en="December 2026", date_long_ru="декабрь 2026",
    from_linkedin=False,
    kind_en="Climbing", kind_ru="Скалолазание",
    title_en="A new grip from one of the best.", title_ru="Новый хват от одного из лучших.",
    short_en="The talon grip", short_ru="Talon grip, или хват когтем",
    sub_en="The talon grip, and whether you should bother", sub_ru="Talon grip, или хват когтем, и надо ли оно тебе",
    thumb=vignettes.two_tips,
    h1_en=["A new grip", "from one of the best."], h1_ru=["Новый хват", "от одного из лучших."],
    stand_en="The talon grip: how to hold on like an angry eagle, and whether you should bother.",
    stand_ru="Talon grip, или хват когтем: как вцепиться в планку по-орлиному и надо ли оно тебе.",
    intro=INTRO,
    sections=SECTIONS,
    comment="/notes/talon-grip/: the talon grip, the third climbing note.",
    title="Talon grip for climbing: what it trains and how to try it — Igor Shatsev",
    title_ru_head="Talon grip, хват когтем: что тренирует и как попробовать — Igor Shatsev",
    desc_en="Curl your fingertips on a hangboard and the weight drops fast. What the talon grip trains, what Hamish McArthur and Tyler Nelson say about it, two steps to try it, and who can skip it. By Igor Shatsev, climbing coach in Yerevan.",
    desc_ru="Согни кончики пальцев на фингерборде, и вес сразу придётся сбросить. Что тренирует хват когтем, что о нём говорят Хэмиш Макартур и Тайлер Нельсон, как его попробовать в два шага и кому он не нужен. Igor Shatsev, тренер по скалолазанию в Ереване.",
    og_title="A new grip from one of the best — Igor Shatsev",
    og_desc="The talon grip: what it trains, how to try it, and whether you should bother.",
    og_alt="A finger side-on on a small edge, its tip curled in like a claw. A new grip from one of the best, a climbing note by Igor Shatsev.",
    ld_headline="A new grip from one of the best: the talon grip",
    card_en="A new grip <em>from one of the best.</em>", card_ru="Новый хват <em>от одного из лучших.</em>",
    card_spec_en="The talon grip, and whether you should bother.", card_spec_ru="Хват когтем, и надо ли оно тебе.",
    card_figure=vignettes.talon_card,
    contact_lede_en="Training your fingers and still stuck at one grade? Tell me what you climb now and what’s in the way. [[The 30-minute trial session is free]], and if we’re a good fit, we agree on a plan.",
    contact_lede_ru="Тренируете пальцы, а категория стоит на месте? Напишите, что сейчас лазаете и что мешает. [[Пробное занятие — 30 минут, бесплатно]], а если подойдём друг другу, составим план.",
    tg_en="Hi! I came from your note about the talon grip. I’d like to book a free trial climbing session.",
    tg_ru="Здравствуйте! Я с вашей заметки про хват когтем. Хочу записаться на бесплатное занятие по скалолазанию.",
)
NOTE["minutes"] = max(1, round(words() / 220))
