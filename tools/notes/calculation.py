"""/notes/calculation/: the first chess note (2026-12-15), long-form like
overgrip. Igor's own text, EN and RU (calculation-ru-en-v2.txt): his article
after the claims pass he asked for on 2026-12-15, set word for word. Shelf:
chess (build.py SHELVES), so its masthead, contact and prefills are the
chess page's.

Fig. 1 asks before the text tells: our own position with the study's idea
in it (a familiar smothered mate in five, a quicker mate in three), proved
by tools/notes/mate.py in tests/test_chess_notes.py. The figures' words
(captions, the question, the notes in the drawings) are ours, not Igor's:
DRAFT. Fig. 2 counts the replies in Fig. 1's position, Fig. 3 is to scale.
The two studies' references are checked against their DOI records.
PLACEHOLDER: which Aagaard book."""
from urllib.parse import quote

import vignettes
from overgrip import P, UL, VIG

SECTIONS = []   # (id, label_en, label_ru, h_en, h_ru, html)


def hot(t): return f'<strong class="mark mark--specimen">{t}</strong>'
def fix(t): return f'<strong class="mark mark--target">{t}</strong>'


# The two lines as printed. RU uses the Russian piece letters (Кр Ф Л С К).
FIVE = ["1. Qe6+ Kh8", "2. Nf7+ Kg8", "3. Nh6+ Kh8", "4. Qg8+ Rxg8", "5. Nf7#"]
THREE = ["1. Qe6+ Kh8", "2. Qh6 Rd7", "3. Qxh7#"]


def ru_moves(line):
    return [m.translate(str.maketrans({"K": "Кр", "Q": "Ф", "R": "Л", "B": "С", "N": "К"})) for m in line]


def moves(line):
    row = lambda ms: " ".join(f"<span>{m.replace(' ', '&nbsp;')}</span>" for m in ms)
    return (f'<span class="puzzle__moves" data-l="en">{row(line)}</span>'
            f'<span class="puzzle__moves" data-l="ru">{row(ru_moves(line))}</span>')


def mate_fig(svg, name_en, name_ru, line, why_en, why_ru, alt):
    return f"""        <figure class="essay__vig vig reveal">
          <span class="vh" data-l="en">{alt[0]}</span><span class="vh" data-l="ru">{alt[1]}</span>
          {svg}
          <figcaption><span class="puzzle__name" data-en="{name_en}" data-ru="{name_ru}">{name_en}</span>{moves(line)}<span class="puzzle__why" data-en="{why_en}" data-ru="{why_ru}">{why_en}</span></figcaption>
        </figure>"""


# the same position on Lichess's analysis board: nothing loads from there
LICHESS = "https://lichess.org/analysis/standard/" + quote(vignettes.TRAP.replace(" ", "_") + "_-_-_0_1", safe="/")


PUZZLE = f"""  <div class="puzzle">
    <div class="puzzle__ask">
      <figure class="essay__vig vig reveal">
        <span class="vh" data-l="en">Chess diagram. White: king g1, queen e2, bishop b2, knight g5, pawns a2, b3, d3, f2, g2, h2. Black: king g8, queen b5, rook d8, knight a6, pawns a7, b7, d5, g7, h7.</span><span class="vh" data-l="ru">Шахматная диаграмма. Белые: король g1, ферзь e2, слон b2, конь g5, пешки a2, b3, d3, f2, g2, h2. Чёрные: король g8, ферзь b5, ладья d8, конь a6, пешки a7, b7, d5, g7, h7.</span>
        {vignettes.trap()}
        <figcaption><span data-l="en">Fig. 1. A position like the one in the study below.</span><span data-l="ru">Рис. 1. Позиция, похожая на ту, что в исследовании ниже.</span></figcaption>
      </figure>
      <div class="puzzle__text">
        <p class="puzzle__q" data-l="en">White to play.<br>Find the mate.</p>
        <p class="puzzle__q" data-l="ru">Ход белых.<br>Найди мат.</p>
        <p class="puzzle__hint" data-l="en">Found it? Look once more, then open the answer.</p>
        <p class="puzzle__hint" data-l="ru">Нашёл? Посмотри ещё раз и только потом открывай ответ.</p>
      </div>
    </div>
    <details class="puzzle__answer">
      <summary><span class="puzzle__show" data-en="Show the answer" data-ru="Показать ответ">Show the answer</span><span class="puzzle__hide" data-en="Hide the answer" data-ru="Скрыть ответ">Hide the answer</span><svg class="puzzle__sign" viewBox="0 0 16 16" aria-hidden="true"><path d="M1 8H15"/><path class="puzzle__sign-v" d="M8 1V15"/></svg></summary>
      <div class="puzzle__pair">
{mate_fig(vignettes.trap_five(), "The familiar one: mate in five", "Знакомый: мат в пять ходов", FIVE,
          "The knight mates a king walled in by its own pieces.", "Конь матует короля, запертого своими же фигурами.",
          ("The final position of the smothered mate: the white knight on f7, the black king on h8 shut in by its rook on g8 and pawns on g7 and h7.",
           "Итоговая позиция спёртого мата: белый конь на f7, чёрный король на h8 заперт своей ладьёй g8 и пешками g7 и h7."))}
{mate_fig(vignettes.trap_three(), "The quicker one: mate in three", "Быстрый: мат в три хода", THREE,
          "The g7 pawn can’t take the queen: the bishop on b2 pins it. Whatever Black plays, it’s mate next move.", "Пешка g7 не может взять ферзя: её связывает слон b2. Что бы ни сыграли чёрные, следующим ходом мат.",
          ("The final position of the mate in three: the white queen on h7, protected by the knight on g5.",
           "Итоговая позиция мата в три хода: белый ферзь на h7 под защитой коня g5."))}
      </div>
      <p class="puzzle__check"><a href="{LICHESS}" target="_blank" rel="noopener"><span data-en="Check it with an engine on Lichess" data-ru="Проверить с движком на Lichess">Check it with an engine on Lichess</span></a></p>
    </details>
  </div>"""


def source(text, doi):
    return f'<li><span lang="en">{text}</span> <a href="https://doi.org/{doi}" target="_blank" rel="noopener">doi.org/{doi}</a></li>'


SOURCES = """  <div class="essay__src">
    <p class="label"><span data-en="The studies" data-ru="Исследования">The studies</span></p>
    <ul>
      """ + "\n      ".join([
    source("Bilalić, McLeod, Gobet. Why good thoughts block better ones: the mechanism of the pernicious Einstellung (set) effect. <i>Cognition</i> 108, 2008.", "10.1016/j.cognition.2008.05.005"),
    source("Moxley, Ericsson, Charness, Krampe. The role of intuition and deliberative thinking in experts’ superior tactical decision-making. <i>Cognition</i> 124, 2012.", "10.1016/j.cognition.2012.03.005"),
]) + """
    </ul>
  </div>"""


INTRO = "\n".join([
    P("For most of my chess life I’ve been bad at calculating. Moves, sequences, anything longer than two steps.",
      "Почти всю свою шахматную жизнь я плохо считал варианты. Ходы, цепочки, всё, что длиннее двух шагов."),
    P("I can think of a few reasons. I started late, at 24. Until 1600 I played rapid, and I had neither the interest nor the patience to calculate anything seriously. Then I switched to 3+0 blitz, and blitz punishes you for thinking deep. So I got by on cheap tricks and pattern recognition. This looks fine. This looks off. Something’s wrong here, let’s try this and hope it works.",
      "Причин могу назвать несколько. Я поздно начал, в 24. До 1600 играл рапид, и тогда у меня не было ни интереса, ни терпения что-то серьёзно считать. Потом перешёл на блиц 3+0, а блиц глубоких раздумий не прощает. Так что я жил на голых трюках и узнавании паттернов. Тут нормально. Тут что-то не то. Что-то здесь не так, давай попробую вот это, авось прокатит."),
    P("It worked until 2100. Then I hit a wall.", "До 2100 прокатывало. Потом я упёрся в стену."),
    P("And that’s what’s holding me back now. Easy to say, hard to fix: " + hot("I can’t reliably predict what will happen 3 to 10 moves from now."),
      "Сейчас меня это и сдерживает. Сказать просто, исправить сложно: " + hot("я не могу стабильно предсказывать, что будет через 3–10 ходов.")),
    P("If you also learned chess online and have never played a classical game in your life, you probably have the same problem. This article is for you. I went through what coaches and strong amateurs say about calculation, and read a few of the studies. Here’s where it all leads.",
      "Если ты тоже учился шахматам онлайн и ни разу в жизни не играл классику, у тебя, скорее всего, та же беда. Эта статья для тебя. Я разобрал, что про расчёт говорят тренеры и сильные любители, и прочитал несколько исследований. И вот куда всё это ведёт."),
])

SECTIONS += [
    ("first-idea", "The trap", "Ловушка", "Your first idea is lying to you", "Первая идея тебе врёт", "\n".join([
        PUZZLE,
        P("This study changed the way I calculate.", "Это исследование поменяло то, как я считаю позиции."),
        P("Merim Bilalić and his colleagues showed strong players a position with a well-known trick in it: a smothered mate in five. But there was also a mate in three. Less familiar, but faster.",
          "Мерим Билалич с коллегами показывал сильным шахматистам позицию с известным приёмом: спёртый мат в пять ходов. Но там был и мат в три. Менее знакомый, зато быстрее."),
        P("They found the smothered mate and got stuck on it. They said they’d looked for something better. The eye tracker said otherwise. Their eyes kept going back to the squares of the mate they’d already found. They thought they were looking for something new, but they were going in circles.",
          "Они нашли спёртый мат и застряли на нём. Говорили, что искали что-то получше. Детектор движения глаз говорил об обратном. Глаза снова и снова возвращались к полям уже найденного мата. Им казалось, что они ищут новое, а они ходили по кругу."),
        P("Psychologists call this the Einstellung effect. A familiar idea comes to mind first, grabs your attention and makes a better one harder to see.",
          "В психологии это называют эффектом установки. Знакомая идея приходит в голову первой, забирает внимание и мешает увидеть идею получше."),
        P("Dan Heisman has a name for how many club players play: " + hot("hope chess") + ". You make a move without checking whether you can handle your opponent’s most dangerous reply, and you hope for the best. When I read that, I recognized my entire style. “Let’s try it, maybe it’ll work.”",
          "Дэн Хейсман называет то, как играют многие клубные игроки, " + hot("hope chess") + ". По-нашему, шахматы с надеждой: делаешь ход, не проверив, справишься ли ты с самым опасным ответом соперника, и надеешься на лучшее. Когда я это прочитал, узнал весь свой стиль. «Давай попробую, вдруг прокатит»."),
        P("So what do you do about it?", "Как с этим работать?"),
        UL([("Found a good move? " + fix("Look for a better one.") + " (Usually credited to Lasker, but the idea is older.)",
             "Нашёл хороший ход, " + fix("ищи лучше.") + " (Обычно это приписывают Ласкеру, но мысль старше.)"),
            ("Before you touch a piece, ask yourself: " + fix("what’s my opponent’s best reply?") + " Find the one that scares you most.",
             "Прежде чем взяться за фигуру, спроси себя: " + fix("какой у соперника лучший ответ?") + " Найди тот, который больше всего тебя пугает.")]),
    ])),
    ("calculate", "The method", "Метод", "How to calculate without drowning", "Как считать и не утонуть", "\n".join([
        P("Here’s what I took from grandmaster Jacob Aagaard and other coaches:", "Вот что я взял у гроссмейстера Якоба Огора и других тренеров:"),
        UL([("Forcing moves first. Checks, captures, threats. A check usually leaves your opponent only a few replies. A quiet move can leave thirty or more. " + fix("Start where the tree is small."),
             "Сначала форсирующие ходы. Шахи, взятия, угрозы. На шах у соперника обычно всего несколько ответов. На тихий ход может быть тридцать и больше. " + fix("Начинай там, где дерево маленькое.")),
            ("Compare your lines. You don’t have to see a line through to the end. Just go far enough to know it’s worse than another one. Then drop it.",
             "Сравнивай свои цепочки. Не обязательно видеть вариант до конца. Нужно досчитать его до момента, когда ясно, что он хуже другого. И выкинуть."),
            ("Stop when things cool down. In the middle of a trade, with a piece hanging, the position is noisy and hard to judge. Once nothing is forced, stop and ask yourself: who’s better? Engines do something similar: they play out the captures before they judge a position.",
             "Остановись, когда ситуация остыла. Посреди размена, когда висит фигура, ситуация считается шумной, и её сложно оценить. Когда ничего не форсировано, остановись и спроси себя: у кого лучше? Движки делают похоже: сначала досчитывают взятия, потом оценивают позицию.")]),
        VIG(vignettes.tree(),
            "Fig. 2. The position from Fig. 1, counted. A check on e6 leaves Black two replies. A quiet knight move to f3 leaves thirty-one.",
            "Рис. 2. Позиция с рис. 1. На шах с e6 у чёрных два ответа. На тихий ход конём на f3 — тридцать один.",
            alt=("Two trees of replies. After the check there are two: one is dropped because it is already worse, one is followed until the position is quiet. After the quiet move there are thirty-one.",
                 "Два дерева ответов. После шаха их два: один отброшен, потому что уже хуже, другой досчитан до тихой позиции. После тихого хода их тридцать один.")),
    ])),
    ("puzzles", "Training", "Тренировка", "About puzzles", "Касательно пазлов", "\n".join([
        P("Puzzles teach you both to calculate and to notice. That’s useful, but how do you get the most out of them?",
          "Пазлы учат и считать, и замечать. Это полезно, но как оптимизировать свой рост?"),
        P("To get better at noticing, do lots of easy and medium puzzles. Take a set of 50, say, and go through it three times, trying to spot the pattern faster each time. This is a small version of the Woodpecker Method: the book has over 1,100 positions.",
          "Для работы над способностью замечать делаем много лёгких и средних задач. Например, список из 50 по кругу 3 раза, каждый раз стараясь быстрее увидеть нужный паттерн решения. Это мини-версия метода дятла (Woodpecker): в самой книге больше 1100 позиций."),
        P("To get better at calculating, pick a couple of hard positions with lots of lines to work through, where everything is hanging, nothing makes sense and five different moves look great. Don’t move the pieces. Keep it all in your head. Sit there for 5, 10, 20 minutes and look for the answer. Then check it with an engine.",
          "Для работы над расчётом выбираем пару сложных позиций, где нужно просчитать много вариантов, где всё висит, где ничего не понятно, где 5 ходов выглядят отлично. Фигуры не двигаем, всё в голове. Сидим 5, 10, 20 минут и ищем ответ. Потом сравниваем с движком."),
        P(fix("Write down your thinking.") + " If you don’t, you’ll tell yourself " + hot("“yeah, I saw that”") + " and walk away thinking you did great :)",
          fix("Важно записывать ход своих мыслей.") + " Если не сделаешь, то подумаешь " + hot("«я так и видел»") + " и создашь иллюзию того, что ты молодец)"),
        P("Every strong player I’ve read recommends this. Almost every amateur I know skips it. I skipped it for years.",
          "Это советует каждый сильный игрок, которого я читал. И это пропускает почти каждый любитель, которого я знаю. Я сам пропускал годами."),
    ])),
    ("time", "Time", "Время", "Calculation takes time", "На расчёт нужно много времени", "\n".join([
        P("Moxley, Ericsson and their colleagues gave players tactical positions and compared their first idea with the move they chose after more thought. " + fix("The extra thinking led to better moves.") + " For experts and weaker players alike. In easy positions and hard ones.",
          "Моксли, Эрикссон и коллеги давали игрокам тактические позиции и сравнивали первую идею с ходом, который они выбирали, подумав подольше. " + fix("После раздумий ходы были лучше.") + " И у экспертов, и у игроков послабее. И в лёгких позициях, и в сложных."),
        P("3+0 gives you three minutes for the whole game. Over 40 moves, that’s about " + hot("four and a half seconds a move") + ". You can’t build a habit of calculating 3 to 10 moves ahead in that time.",
          "3+0 даёт три минуты на всю партию. Если в ней 40 ходов, это примерно " + hot("четыре с половиной секунды на ход") + ". За это время привычку считать на 3–10 ходов не построишь."),
        VIG(vignettes.think_time(),
            "Fig. 3. One scale for both. Twenty minutes is about 267 blitz moves.", "Рис. 3. Масштаб один. Двадцать минут — это примерно 267 ходов в блице.",
            alt=("Two spans of time at one scale: a blitz move of 4.5 seconds is a sliver, 20 minutes on one hard position is the full width.",
                 "Два отрезка времени в одном масштабе: ход в блице, 4,5 секунды, — тонкая чёрточка; 20 минут на одну сложную позицию — вся ширина.")),
        P("For me, this is the uncomfortable part. I need to play longer games, which I have no experience with at all. And I need to build new skills.",
          "Для меня это самая неприятная часть. Нужно играть партии подлиннее, то, в чём у меня совсем нет опыта. И вырабатывать новые навыки."),
        P("One last thing. All of this works great if you find it interesting and enjoy it. If you have to force yourself, the results will probably be modest. Maybe it’s just not the time yet.",
          "В довершение статьи хочу напомнить, что всё это отлично работает, если тебе это интересно и нравится. Если пушить себя через «не хочу», то результат, скорее всего, будет весьма скромным. Возможно, тогда ещё не пришло время."),
        SOURCES,
    ])),
]


def words():
    import re
    text = INTRO + "".join(s[5] for s in SECTIONS)
    en = " ".join(re.findall(r'data-l="en">(.*?)</(?:p|span)>', text, re.S))
    return len(re.sub(r"<[^>]+>", " ", en).split())


NOTE = dict(
    slug="calculation",
    shelf="chess",
    longform=True,
    iso="2026-12",
    date_short_en="Dec 2026", date_short_ru="декабрь 2026",
    date_long_en="December 2026", date_long_ru="декабрь 2026",
    from_linkedin=False,
    kind_en="Chess", kind_ru="Шахматы",
    title_en="Blitz taught me to guess.", title_ru="Блиц научил меня угадывать.",
    short_en="Blitz taught me to guess", short_ru="Блиц научил меня угадывать",
    sub_en="Time to learn to calculate", sub_ru="Теперь пора учиться считать",
    thumb=vignettes.trap_corner,
    h1_en=["Blitz taught me", "to guess."], h1_ru=["Блиц научил меня", "угадывать."],
    stand_en="Time to learn to calculate.", stand_ru="Теперь пора учиться считать.",
    intro=INTRO,
    sections=SECTIONS,
    comment="/notes/calculation/: calculating instead of guessing, the first chess note.",
    title="How to calculate in chess when blitz taught you to guess — Igor Shatsev",
    title_ru_head="Как научиться считать варианты в шахматах, если привык к блицу — Игорь Шацев",
    desc_en="Why your first idea hides a better one, how to calculate without drowning, how to use puzzles, and why 3+0 blitz can’t teach it. With a position to solve. By Igor Shatsev, chess coach in Yerevan.",
    desc_ru="Почему первая идея прячет лучшую, как считать варианты и не утонуть, как решать задачи и почему блиц 3+0 этому не научит. С позицией, которую можно решить. Игорь Шацев, тренер по шахматам в Ереване.",
    og_title="Blitz taught me to guess — Igor Shatsev",
    og_desc="Time to learn to calculate. Why your first idea hides a better one, and how to look past it.",
    og_alt="A chess diagram. White to play, find the mate. Blitz taught me to guess, a chess note by Igor Shatsev.",
    ld_headline="Blitz taught me to guess. Time to learn to calculate.",
    card_en="White to play. <em>Find the mate.</em>", card_ru="Ход белых. <em>Найди мат.</em>",
    card_spec_en="Blitz taught me to guess.", card_spec_ru="Блиц научил меня угадывать.",
    card_figure=vignettes.trap,
    contact_lede_en="Want to see where your own calculation stops? Tell me your rating and what you play. [[The 30-minute trial lesson is free]], and if we’re a good fit, we agree on a plan.",
    contact_lede_ru="Хотите увидеть, где обрывается ваш расчёт? Напишите свой рейтинг и во что играете. [[Пробное занятие — 30 минут, бесплатно]], а если подойдём друг другу, составим план.",
    tg_en="Hi! I came from your note about calculation. I’d like to book a free trial chess lesson.",
    tg_ru="Здравствуйте! Я с вашей заметки про расчёт вариантов. Хочу записаться на бесплатное пробное занятие по шахматам.",
)
NOTE["minutes"] = max(1, round(words() / 220))
