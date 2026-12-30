"""/notes/analysis/: the second chess note (2026-12-23), long-form. Igor's own
text, EN and RU, from his doc "Play vs study" as he left it on 23 December,
with the four fixes he agreed to that day: "10,000+ games" for a leftover 5k,
the Russian week in both languages (an hour of going over the games, half an
hour for the lesson), and "resources" for "checks" in the English rule.

The doc's two tables are drawn here (Figs 1, 2), with every number in them.
Numbers checked on 2026-12-23: Fig. 2 against Table 2 of Burgoyne et al.
2019 (the paper itself; 409 players asked, 377 in the table). Fig. 1 against
the study's reported results (4.41, 5.21, 0.73) and the BPS digest, which
gives games 0.86 an hour, so the drawing says 0.9 where the doc said 0.8.
Not seen in anything we could open: "March 2024" and "rapid".

The chess is proved in tests/test_chess_notes.py. The captions, the notes in
the drawings, the answer's two titles and the contact line are ours: DRAFT."""
from urllib.parse import quote

import analysis_scenes as scenes
import vignettes
from calculation import fix, hot, mate_fig, moves
from overgrip import P, VIG
from rest_alone import source


def SCENE(svg, en, ru, cls=""):
    """An engraved scene (tools/engraving/analysis_scenes.py): no caption."""
    return f"""  <figure class="essay__scene vig reveal{cls and ' ' + cls}">
    <span class="vh" data-l="en">{en}</span><span class="vh" data-l="ru">{ru}</span>
    {svg}
  </figure>"""


SECTIONS = []   # (id, label_en, label_ru, h_en, h_ru, html)

OPENING = ["1. e4 e5", "2. Nf3 d6", "3. Bc4 Bg4", "4. Nc3 g6", "5. Nxe5"]
TAKE = ["5… Bxd1", "6. Bxf7+ Ke7", "7. Nd5#"]
RIGHT = ["5… dxe5", "6. Qxg4"]

# the same position on Lichess's analysis board, from Black's side: nothing loads from there
LICHESS = "https://lichess.org/analysis/standard/" + quote(vignettes.FREE.replace(" ", "_") + "_KQkq_-_0_5", safe="/") + "?color=black"

BOARD_EN = "Chess diagram, seen from Black’s side, Black to move. White: king e1, queen d1, rooks a1 and h1, bishops c1 and c4, knights c3 and e5, pawns a2, b2, c2, d2, e4, f2, g2, h2. Black: king e8, queen d8, rooks a8 and h8, bishops f8 and g4, knights b8 and g8, pawns a7, b7, c7, d6, f7, g6, h7."
BOARD_RU = "Шахматная диаграмма со стороны чёрных, ход чёрных. Белые: король e1, ферзь d1, ладьи a1 и h1, слоны c1 и c4, кони c3 и e5, пешки a2, b2, c2, d2, e4, f2, g2, h2. Чёрные: король e8, ферзь d8, ладьи a8 и h8, слоны f8 и g4, кони b8 и g8, пешки a7, b7, c7, d6, f7, g6, h7."

PUZZLE = f"""  <div class="puzzle">
    <div class="puzzle__ask">
      <figure class="essay__vig vig reveal">
        <span class="vh" data-l="en">{BOARD_EN}</span><span class="vh" data-l="ru">{BOARD_RU}</span>
        {vignettes.free()}
        <figcaption><span data-l="en">Fig. 3. Black to move after 5. Nxe5.</span><span data-l="ru">Рис. 3. Ход чёрных после 5. Кxe5.</span></figcaption>
      </figure>
      <div class="puzzle__text">
        <p class="puzzle__q" data-l="en">What do you play?</p>
        <p class="puzzle__q" data-l="ru">Что сыграешь?</p>
        <p class="puzzle__hint" data-l="en">White has just moved a pinned knight and left the queen on d1 hanging.</p>
        <p class="puzzle__hint" data-l="ru">Белые только что пошли связанным конём и оставили ферзя на d1 под боем.</p>
        <p class="puzzle__score">{moves(OPENING)}</p>
      </div>
    </div>
    <details class="puzzle__answer">
      <summary><span class="puzzle__show" data-en="Show the answer" data-ru="Показать ответ">Show the answer</span><span class="puzzle__hide" data-en="Hide the answer" data-ru="Скрыть ответ">Hide the answer</span><svg class="puzzle__sign" viewBox="0 0 16 16" aria-hidden="true"><path d="M1 8H15"/><path class="puzzle__sign-v" d="M8 1V15"/></svg></summary>
      <div class="puzzle__pair">
{mate_fig(vignettes.free_take(), "Take the queen", "Взять ферзя", TAKE,
          "You get mated.", "Получишь мат.",
          ("The board after the queen is taken: the white bishop on f7 and the knights on d5 and e5 mate the black king on e7.",
           "Доска после взятия ферзя: белый слон на f7 и кони на d5 и e5 ставят мат чёрному королю на e7."))}
{mate_fig(vignettes.free_right(), "The right move", "Правильный ход", RIGHT,
          "You’re a pawn down and your position is worse, but you can still play.", "Ты без пешки и позиция похуже, но играть ещё можно.",
          ("The board after the pawn takes the knight on e5 and the white queen takes the bishop on g4.",
           "Доска после того, как пешка взяла коня на e5, а белый ферзь взял слона на g4."))}
      </div>
      <p class="puzzle__check"><a href="{LICHESS}" target="_blank" rel="noopener"><span data-en="Check it with an engine on Lichess" data-ru="Проверить с движком на Lichess">Check it with an engine on Lichess</span></a></p>
    </details>
  </div>"""


SOURCES = """  <div class="essay__src">
    <p class="label"><span data-en="The studies" data-ru="Исследования">The studies</span></p>
    <ul>
      """ + "\n      ".join([
    source("Southwick, Harwell, Wright, Olsen, Ogles. Not all practice is created equal: longitudinal evidence from over 40,000 chess players. <i>Psychological Science</i> 37, 2026.", None,
           "https://doi.org/10.1177/09567976261452568", "doi.org/10.1177/09567976261452568"),
    source("Charness, Tuffiash, Krampe, Reingold, Vasyukova. The role of deliberate practice in chess expertise. <i>Applied Cognitive Psychology</i> 19, 2005.", None,
           "https://doi.org/10.1002/acp.1106", "doi.org/10.1002/acp.1106"),
    source("Burgoyne, Nye, Macnamara, Charness, Hambrick. The impact of domain-specific experience on chess skill: reanalysis of a key study. <i>American Journal of Psychology</i> 132, 2019.", None,
           "https://doi.org/10.5406/amerjpsyc.132.1.0027", "doi.org/10.5406/amerjpsyc.132.1.0027"),
]) + """
    </ul>
  </div>"""


INTRO = "\n".join([
    P("Say you’ve played ten thousand games of 3+0. At about five minutes each, that’s more than 800 hours, or twenty weeks of a full-time job. And " + hot("your rating is where it was a couple of years ago") + ".",
      "Допустим, ты сыграл десять тысяч партий 3+0. Если считать по пять минут на партию, это больше восьмисот часов, двадцать полных рабочих недель. А " + hot("рейтинг какой был пару лет назад, такой и остался") + "."),
    P("I know the feeling. From 1600 on I played 3+0, peaked at 2100 on Lichess and got stuck there.",
      "Мне это знакомо. После 1600 я играл 3+0, дошёл до 2100 на Lichess и там застрял."),
    P("Now I’m at 10,000+ games. Guess how many of them I’ve checked. This might be the biggest problem. Playing is fun, studying is usually boring or hard (for many, both).",
      "Сейчас у меня 10 000+ партий. Попробуй угадать, сколько из них я разобрал. Возможно, в этом и есть главная проблема. Играть весело, а заниматься обычно скучно или тяжело (многим и то и другое)."),
    P("I decided to figure out if analyzing games really makes that much of a difference. Just to persuade myself to do it more often. This is what I found.",
      "Я решил выяснить, правда ли от разбора партий так много толку. Просто чтобы уговорить себя делать это почаще. Вот что я узнал."),
])

SECTIONS += [
    ("hours", "The hours", "Часы", "Nine hours out of ten", "Девять часов из десяти", "\n".join([
        P("A 2026 study followed 44,213 people who signed up on Chess.com in March 2024. For six months the site logged everything they did there: games, puzzles, game reviews, video lessons. As you can imagine, " + hot("more than 90% of the time went into games") + ". Here’s how many rapid rating points came with one extra hour of each thing:",
          "Для исследования 2026 года взяли 44 213 человек, которые зарегистрировались на Chess.com в марте 2024-го. Полгода сайт записывал всё, что они там делали: партии, пазлы, разборы, видеоуроки. Как ты, наверное, догадываешься, " + hot("больше 90% времени ушло на партии") + ". А вот сколько пунктов рейтинга в рапиде приходилось на каждый дополнительный час:"),
        VIG(vignettes.hours_points(),
            "Fig. 1. Where the time went, and what came with one more hour of each thing.",
            "Рис. 1. На что ушло время и сколько пунктов приходилось на ещё один час каждого занятия.",
            alt=("Ten stopwatches, nine of them shaded: games. Under them, rating points per extra hour: games 0.9, puzzles 0.7, reviewing your own games 4.4, video lessons 5.2.",
                 "Десять секундомеров, девять заштрихованы: это партии. Под ними пункты рейтинга за дополнительный час: партии 0,9, пазлы 0,7, разбор своих партий 4,4, видеоуроки 5,2.")),
        P("So an hour of going over your games came with " + fix("more than five times the points") + " of an hour of playing. Video lessons did even better, at least for beginners. This gave me some motivation to do analysis, but I still wasn’t convinced.",
          "Получается, на час разбора приходилось " + fix("в пять с лишним раз больше пунктов") + ", чем на час игры. На час видеоуроков ещё больше, по крайней мере у новичков. Мотивации разбирать партии у меня прибавилось, но до конца меня это не убедило."),
    ])),
    ("alone", "Alone", "В одиночку", "Five thousand hours alone", "Пять тысяч часов в одиночку", "\n".join([
        P("So I looked at another study. Neil Charness and colleagues asked about 400 tournament players how many hours they’d spent studying alone and playing in tournaments, and how many years they’d taken lessons. By studying they meant the hard kind, when you sit by yourself with a book or a database and analyze positions. The grandmasters had done about 5,000 hours of that in their first ten years of serious chess, almost five times as much as intermediate players.",
          "Тогда я взялся за другое исследование. Нил Чарнесс с коллегами опросил около 400 турнирных игроков: сколько часов они занимались сами, сколько часов провели за турнирными партиями и сколько лет брали уроки. Речь о серьёзных занятиях, когда сидишь один с книгой или базой партий и анализируешь позиции. У гроссмейстеров за первые десять лет серьёзных шахмат таких часов набралось около пяти тысяч, почти в пять раз больше, чем у игроков среднего уровня."),
        P("Here’s how closely each thing was linked to a player’s peak rating (0 is no link at all, 1 is a perfect one):",
          "Вот насколько тесно всё это связано с пиком рейтинга (от 0, когда связи нет, до 1, когда она полная):"),
        VIG(vignettes.links(),
            "Fig. 2. The link to peak rating. Numbers from a 2019 reanalysis of the same players.",
            "Рис. 2. Связь с пиком рейтинга. Цифры из повторного анализа 2019 года, игроки те же.",
            alt=("Four rows of ten squares, from no link to a perfect link, a chess piece on each. Hard study alone 0.58, tournament games 0.43, lessons with a coach 0.38, group lessons 0.30.",
                 "Четыре ряда по десять клеток, от отсутствия связи до полной, на каждом шахматная фигура. Серьёзные занятия в одиночку 0,58, турнирные партии 0,43, уроки с тренером 0,38, групповые занятия 0,30.")),
        P("So " + fix("the people who studied more on their own usually had the higher rating") + ", and tournament games came second. The funny part is that the number of chess books a player owned got the same 0.58.",
          "То есть " + fix("у тех, кто больше занимался сам, рейтинг обычно был выше") + ", а турнирные партии оказались на втором месте. Забавно, что у количества шахматных книг на полке связь с рейтингом точно такая же, 0,58."),
        SCENE(scenes.book_king(), "Engraving: a chess king built out of a pile of books.", "Гравюра: шахматный король, сложенный из стопки книг."),
        P("Players had to remember all of this themselves, and maybe strong players study more because they’re already strong. But that’s two very different studies pointing the same way. OK, I’m convinced enough to sit down with a lost game.",
          "Правда, всё это игроки называли по памяти, а сильные, может быть, и занимаются больше как раз потому, что уже сильные. Но это два совсем разных исследования, и оба указывают в одну сторону. Ладно, уговорили, сажусь за проигранную партию."),
    ])),
    ("one-loss", "Try it", "Попробуй", "One loss, five minutes", "Одно поражение, пять минут", "\n".join([
        P("Try it on this game. You’re Black, and the engine is off.", "Попробуй на этой партии. У тебя чёрные, движок выключен."),
        PUZZLE,
        P("Suppose you took the queen. You can call it a trap you didn’t know and press New game, or you can give this one five minutes.",
          "Представь, что ты взял ферзя. Можно сказать «а, ловушка, не знал» и нажать «Новая партия». А можно потратить пять минут и разобраться с этой."),
        P("First, find the move that lost. Here that’s easy: it’s the fifth. Then go back and look for where things started to go wrong. In this game it’s one move earlier: 4…g6 looks normal, but if Black plays 4…Nf6 or 4…Nc6 instead, White’s trick just loses a piece.",
          "Сначала найди ход, на котором ты проиграл. Тут всё просто: пятый. Потом отмотай назад и поищи, где всё пошло не так. Здесь это случилось ходом раньше. 4…g6 выглядит нормально, но после 4…Кf6 или 4…Кc6 этот трюк просто стоил бы белым фигуры."),
        SCENE(scenes.mousetrap(), "Engraving: a queen set as the bait on a mousetrap, and a bishop leaning in to take it.", "Гравюра: ферзь вместо приманки в мышеловке, слон тянется его взять."),
        P("Also write down what you were thinking when you took. Probably something like " + hot("“free queen!”") + " Next to it, write what you’ll do next time. I’d put it like this: " + fix("if something is free, first look at what resources your opponent has.") + " Only then turn the engine on and see what you got right.",
          "И запиши, о чём ты думал, когда брал ферзя. Рядом напиши, что сделаешь в следующий раз. Я бы написал так: " + fix("если что-то отдают даром, сначала посмотри, какие у соперника есть ресурсы.") + " Движок включай в последнюю очередь, чтобы проверить себя."),
        VIG(vignettes.sheet(),
            "Fig. 4. What five minutes leave on paper.", "Рис. 4. Что остаётся на бумаге через пять минут.",
            alt=("A score sheet of the game. Black’s fourth move is underlined: it started here. The fifth, taking the queen, is ringed, with the thought “free queen!” beside it. Below, for next time: if something is free, first look at what resources my opponent has.",
                 "Бланк с записью партии. Четвёртый ход чёрных подчёркнут: началось тут. Пятый, взятие ферзя, обведён, рядом мысль «ферзь даром!». Ниже, на следующий раз: если отдают даром, сначала посмотреть, какие у соперника ресурсы.")),
    ])),
    ("week", "The week", "Неделя", "If you have three hours a week", "Если есть три часа в неделю", "\n".join([
        P("I’d play two games of 15+10, which is about an hour, and " + fix("go over both the same day") + ", which is another hour. Then half an hour of hard puzzles with no timer, the way I described in <a href=\"/notes/calculation/#puzzles\">my note about calculation</a>. The last half hour goes to something a person explains to you: a lesson, a chapter of a book, a video.",
          "Я бы сыграл две партии 15+10, это примерно час, и " + fix("в тот же день обе разобрал") + ", это ещё час. Потом полчаса сложных пазлов без таймера, как в <a href=\"/notes/calculation/#puzzles\">моей заметке про расчёт</a>. Последние полчаса я бы отдал уроку, главе из книги или видео, где тему объясняет живой человек."),
        VIG(vignettes.week(),
            "Fig. 5. Three hours, to scale.", "Рис. 5. Три часа в масштабе.",
            alt=("Three hours as one bar: an hour for two games, an hour for going over both, half an hour of puzzles, half an hour for a lesson.",
                 "Три часа одной полосой: час на две партии, час на разбор обеих, полчаса на пазлы, полчаса на урок.")),
        P("This is just my split, and you can adjust it the way you want. It’d be a total of 3 hours of your time a week, which is manageable, and if you’re an enthusiast, you probably already spend much more just playing.",
          "Это просто мой вариант, подстрой его под себя. Всего выходит три часа в неделю, вполне подъёмно. А если ты увлечён шахматами, на одни только партии у тебя, скорее всего, и так уходит гораздо больше."),
        P("If you only play blitz and you’re not going to change that, fine. After each session, pick one loss and do the same thing with it. With ten thousand games, you won’t run out :)",
          "Если ты играешь только блиц и менять это не собираешься, ладно. Тогда после каждой сессии бери одну проигранную партию и делай с ней то же самое. При десяти тысячах партий материал не кончится)"),
        SCENE(scenes.lamplight(), "Engraving: one person under a lamp, going over a game and writing.", "Гравюра: человек под лампой разбирает партию и записывает.", "essay__scene--wide"),
        SOURCES,
    ])),
]


def words():
    import re
    text = INTRO + "".join(s[5] for s in SECTIONS)
    text = re.sub(r'<span class="vh".*?</span>', "", text, flags=re.S)      # what is drawn isn't read
    en = " ".join(re.findall(r'data-l="en">(.*?)</(?:p|span)>', text, re.S))
    return len(re.sub(r"<[^>]+>", " ", en).split())


NOTE = dict(
    slug="analysis",
    shelf="chess",
    longform=True,
    iso="2026-12",
    date_short_en="Dec 2026", date_short_ru="декабрь 2026",
    date_long_en="December 2026", date_long_ru="декабрь 2026",
    from_linkedin=False,
    kind_en="Chess", kind_ru="Шахматы",
    title_en="Ten thousand games. Same rating.", title_ru="Десять тысяч партий. Рейтинг тот же.",
    short_en="Ten thousand games. Same rating", short_ru="Десять тысяч партий. Рейтинг тот же",
    sub_en="Maybe it’s time to look at some of them", sub_ru="Может, пора хотя бы часть из них разобрать",
    thumb=vignettes.free_corner,
    h1_en=["Ten thousand games.", "Same rating."], h1_ru=["Десять тысяч партий.", "Рейтинг тот же."],
    stand_en="Maybe it’s time to look at some of them.", stand_ru="Может, пора хотя бы часть из них разобрать.",
    intro=INTRO,
    lead_scene=SCENE(scenes.stairs(), "Engraving: pawns climbing a staircase that only goes up and leads back to where it started.",
                     "Гравюра: пешки поднимаются по лестнице, которая ведёт только вверх и возвращает туда же.") + "\n",
    sections=SECTIONS,
    comment="/notes/analysis/: playing against going over your games, the second chess note.",
    title="Does analyzing your chess games help? What two studies say — Igor Shatsev",
    title_ru_head="Нужно ли разбирать свои партии в шахматах: что говорят исследования — Игорь Шацев",
    desc_en="Ten thousand blitz games and the same rating. What two studies say about playing and studying, how to go over a lost game in five minutes, and a three-hour week. By Igor Shatsev, chess coach in Yerevan.",
    desc_ru="Десять тысяч партий в блиц, а рейтинг тот же. Что два исследования говорят об игре и занятиях, как разобрать проигранную партию за пять минут и что делать, если есть три часа в неделю. Игорь Шацев, тренер по шахматам в Ереване.",
    og_title="Ten thousand games. Same rating. — Igor Shatsev",
    og_desc="Maybe it’s time to look at some of them. What two studies say, and what to do with one lost game.",
    og_alt="A chess diagram from Black’s side. Black to move: is the queen free? Ten thousand games, same rating, a chess note by Igor Shatsev.",
    ld_headline="Ten thousand games. Same rating.",
    card_en="Black to move. <em>Is the queen free?</em>", card_ru="Ход чёрных. <em>Ферзь даром?</em>",
    card_spec_en="Ten thousand games. Same rating.", card_spec_ru="Десять тысяч партий. Рейтинг тот же.",
    card_figure=vignettes.free,
    contact_lede_en="Got a loss you can’t explain? Send it to me with your rating. [[The 30-minute trial lesson is free]]: we go over the game together, and if we’re a good fit, we agree on a plan.",
    contact_lede_ru="Есть проигранная партия, в которой непонятно, что случилось? Пришлите её и напишите свой рейтинг. [[Пробное занятие — 30 минут, бесплатно]]: разберём её вместе, а если подойдём друг другу, составим план.",
    tg_en="Hi! I came from your note about going over your games. I’d like to book a free trial chess lesson.",
    tg_ru="Здравствуйте! Я с вашей заметки про разбор партий. Хочу записаться на бесплатное пробное занятие по шахматам.",
)
NOTE["minutes"] = max(1, round(words() / 220))
