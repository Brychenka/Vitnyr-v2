"""The copy for the chess and climbing mistakes sections (2026-12-21, from the
handoff's texts.py). The wrong/right/why sentences are the pages' existing
copy, word for word; DEC, the captions in mistakes_r5.py and RES are new
wording awaiting Igor's approval."""
D=lambda t:t.replace('[[','<del class="mark--specimen">').replace(']]','</del>')
I=lambda t:t.replace('[[','<ins class="mark--target">').replace(']]','</ins>')
CHESS=[
 dict(id='specimen-chess-calculation',
  name=('Celebrating the tactic too early','Рано радуетесь найденной тактике'),
  wrong=(D('You see the fork, don’t calculate, and play it — and [[lose, missing that your opponent has a saving resource]].'),D('Видите вилку и сразу её ставите — [[а у соперника находится ответ, и партия проиграна]].')),
  right=(I('You spot the fork, [[check the opponent’s best replies]] — and play it only if it works.'),I('Видите вилку, [[проверяете, чем ответит соперник]], — и ставите, только если она проходит.')),
  why=('Finding the tactic feels like the hardest part, so the move gets played the moment it’s spotted. The position is often decided by checking whether the opponent has a counter-shot.','Кажется, что главное — найти удар, и его делают сразу, как только увидели. А решает чаще другое: есть ли ответный удар у соперника.')),
 dict(id='specimen-chess-memory',
  name=('Trusting the picture, not the position','Верите картинке, а не позиции'),
  wrong=(D('You play the memorised line [[on autopilot, not noticing that the position differs from the line you remember]].'),D('Узнаёте знакомую картинку, жертвуете на автомате — [[и не замечаете, что позиция чуть другая]].')),
  right=(I('You play the memorised line, paying attention to every change in the position, and [[switch your brain on as soon as you notice one]].'),I('Узнаёте картинку, но [[сначала сверяете её с доской: всё ли стоит на своих местах]].')),
  why=('A line or a picture you know feels like understanding, so you play it before you’ve really looked at the board. But the position in front of you is a new one: it needs calculating, not remembering.','Со знакомой картинкой кажется, что всё уже ясно, и ход делают, толком не посмотрев на доску. Но позиция перед вами новая: её надо считать, а не вспоминать.')),
 dict(id='specimen-chess-tilt',
  name=('Playing passively after a mistake','Уходите в глухую защиту после ошибки'),
  wrong=(D('You blunder a pawn — and for the next twenty moves [[you only defend]].'),D('Зеваете пешку — и следующие двадцать ходов [[только защищаетесь]].')),
  right=(I('You blunder a pawn, [[reassess the position, look for compensation and set your opponent problems]].'),I('Зеваете пешку, [[оцениваете позицию заново, ищете компенсацию и ставите сопернику задачи]].')),
  why=('A pawn down, a quiet game drifts into a lost endgame. Instead of closing up and hoping your opponent slips, keep the pressure on until they crack.','Без пешки тихая игра обычно сползает в проигранный эндшпиль. Поэтому не закрывайтесь в ожидании ошибки, а давите сами.')),
]
CLIMB=[
 dict(id='specimen-climbing-grip',
  name=('Overgripping out of fear','Пережимаете зацепки'),
  wrong=(D('You overgrip the holds [[out of fear of falling, losing strength with every move]].'),D('От страха сорваться [[держитесь изо всех сил — и теряете их на каждом движении]].')),
  right=(I('You grip the hold [[with just the right amount of force, saving energy with every move]].'),I('Держите зацепку [[ровно с тем усилием, какое нужно, и бережёте силы]].')),
  why=('Overgripping keeps your forearms clenched, which cuts off blood flow and gets you pumped fast. You also burn grip strength on holds that don’t need it, tense up your biceps and shoulders, and put extra strain on your fingers and elbows.','Пережим держит предплечья в постоянном напряжении: кровь не доходит, и забиваетесь уже через пару движений. Заодно вы сжигаете силу хвата там, где она не нужна, закрепощаете бицепсы и плечи, а пальцы с локтями получают лишнюю нагрузку.')),
 dict(id='specimen-climbing-legs',
  name=('Arms doing the legs’ work','Лезете на руках, а не на ногах'),
  wrong=(D('You pull yourself up [[on bent arms, hips away from the wall]].'),D('Тянетесь [[на согнутых руках, таз далеко от стены]].')),
  right=(I('You push [[with your legs, hips to the wall, arms almost straight and just there for balance]].'),I('Толкаетесь [[ногами, таз у стены, руки почти прямые и нужны только для баланса]].')),
  why=('Your arms take the most strain. That doesn’t mean they should be doing the most work. They need help from the rest of your body — neck, back, legs, hips, feet all play a part.','Первыми устают руки, но это не повод работать только ими. Помогайте им всем телом: ногами, тазом, спиной, стопами, даже шеей.')),
 dict(id='specimen-climbing-beta',
  name=('Improvising the sequence mid-route','Придумываете связку на ходу'),
  wrong=(D('You waste [[precious seconds figuring out the move on the wall]].'),D('Висите на стене [[и придумываете следующее движение, пока уходят силы]].')),
  right=(I('You read the route from the ground [[and rehearse the sequence in your head and body before touching the wall]].'),I('Читаете трассу с земли [[и прогоняете связку в голове и руками ещё до первой зацепки]].')),
  why=('Improvising has its place in climbing. But it takes away your chance to catch a bad sequence before you leave the ground, and fixing it up there costs far more.','Импровизировать на трассе тоже надо уметь. Но если не прочитать трассу заранее, неудачную связку вы заметите уже наверху, а исправлять её там куда дороже.')),
]

# Round 4: what happens in the body or the head, with sources (new wording for approval)
HEAD=('In your head','Что происходит в голове'); BODY=('In the body','Что происходит в теле')
RES={
'specimen-chess-calculation':(HEAD,('Blunders often come from never looking at the opponent’s forcing moves. Coaches teach a quick check of their checks, captures and threats before every move.',
  'Зевки часто случаются, когда не смотрят на форсирующие ходы соперника. Тренеры учат перед каждым ходом коротко проверять его шахи, взятия и угрозы.'),
  [(('Wikipedia: Blunder (chess), on Dan Heisman’s rule','Википедия: Blunder (chess), о правиле Дэна Хейсмана'),'https://en.wikipedia.org/wiki/Blunder_(chess)')]),
'specimen-chess-memory':(HEAD,('Psychologists call it the Einstellung effect. In an eye-tracking study, experts who recognised a familiar five-move mate kept looking at its squares and missed a three-move mate, while saying they were searching for something better.',
  'Психологи называют это эффектом установки. В исследовании с отслеживанием взгляда сильные шахматисты, узнав знакомый мат в пять ходов, продолжали смотреть на его поля и не находили мат в три хода, хотя сами говорили, что ищут решение получше.'),
  [(('Bilalić, McLeod and Gobet, Cognition, 2008','Билалич, Маклауд и Гобе, Cognition, 2008'),'https://pubmed.ncbi.nlm.nih.gov/18565505/')]),
'specimen-chess-tilt':(HEAD,('After an error, players tend to slow down, yet their next move is less accurate. In over a million online games, weaker players were hit hardest, while strong ones did nearly as well as usual. But a separate study of top players found that small inaccuracies still led to weaker moves.',
  'После ошибки обычно думают дольше, но следующий ход всё равно получается хуже. Судя по миллиону с лишним онлайн-партий, больше всего страдают игроки послабее, а сильные играют почти как обычно. Но и у ведущих шахматистов, по данным другого исследования, мелкие неточности тянут за собой слабые ходы.'),
  [(('Lesche and Hagemann, preprint, 2026','Леше и Хагеманн, препринт, 2026'),'https://sciety.org/articles/activity/10.31234/osf.io/cdk59_v1'),
   (('Adhikari, Anatolyev and Dagaev, IEEE Transactions on Games, 2023','Адхикари, Анатольев и Дагаев, IEEE Transactions on Games, 2023'),'https://pages.nes.ru/sanatoly/Papers/TiltChess.htm')]),
'specimen-climbing-grip':(BODY,('Your fingers are pulled by the deep finger flexor (FDP) in your forearm. In a lab test, climbers held a steady squeeze until they gave out, and this muscle ran lower and lower on oxygen. Fear adds time: on a high traverse, novices stood still and held on almost twice as long as on the same traverse near the ground.',
  'Пальцы сгибает глубокий сгибатель пальцев (FDP) в предплечье. В лабораторном тесте скалолазы держали постоянное усилие до отказа, и кислорода этой мышце доставалось всё меньше. А страх только затягивает: на высоком траверсе новички стояли на месте и держались почти вдвое дольше, чем на таком же у земли.'),
  [(('Fryer et al., Journal of Sports Sciences, 2015','Фрайер и др., Journal of Sports Sciences, 2015'),'https://eprints.glos.ac.uk/2468/'),
   (('Nieuwenhuys et al., Journal of Sport & Exercise Psychology, 2008','Ньювенхёйс и др., Journal of Sport & Exercise Psychology, 2008'),'https://research.vu.nl/ws/files/2397238/214718.pdf')]),
'specimen-climbing-legs':(BODY,('Your legs carry the biggest, strongest muscles in your body. Bend your arms and the biceps hold you up; bring your hips in and more of your weight sits over your feet, so the arms do less. “Almost”, because hanging on fully locked elbows strains the shoulders.',
  'Самые большие и сильные мышцы тела — в ногах. Согните руки, и вас держат бицепсы; придвиньте таз к стене, и больше веса окажется над стопами, а руки будут работать меньше. «Почти» — потому что вис на полностью выпрямленных руках нагружает плечи.'),
  [(('Science Behind the Sport, West Virginia University: rock climbing anatomy','Science Behind the Sport, Университет Западной Виргинии: анатомия скалолазания'),'https://sciencebehindthesport.wvu.edu/rock-climbing/anatomy'),
   (('Dech and Kittel, Journal of Functional Morphology and Kinesiology, 2026','Дех и Киттель, Journal of Functional Morphology and Kinesiology, 2026'),'https://doi.org/10.3390/jfmk11010103'),
   (('Gresham and Tappin, Posture in Climbing, UKClimbing','Грешэм и Таппин, Posture in Climbing, UKClimbing'),'https://www.ukclimbing.com/articles/page.php?id=12297')]),
'specimen-climbing-beta':(BODY,('Every stop to think is more time hanging on your forearms. In a study of indoor sport climbers, looking the route over first meant fewer stops, and experts also made shorter ones. It didn’t change who finished the route: reading makes the climb flow, it doesn’t replace strength.',
  'Каждая остановка, чтобы подумать, — это лишнее время на предплечьях. В исследовании на скалодроме те, кто сначала осматривал трассу, останавливались реже, а опытные ещё и короче. А вот кто долез до топа, от этого не зависело: чтение трассы делает лазание плавнее, но силу не заменяет.'),
  [(('Sanchez et al., Scandinavian Journal of Medicine & Science in Sports, 2012','Санчес и др., Scandinavian Journal of Medicine & Science in Sports, 2012'),'https://coachsci.sdsu.edu/csa/vol185/sanchez1.htm')]),
}

# Chess A: the question, answers, concrete results and the board described in words
DEC=[
 dict(fig='quiz', q=('White to move. The knight can fork king and queen. Do you play it?','Ход белых. Конь может дать вилку королю и ферзю. Играете?'),
      a=(('Play the fork','Играю вилку'),('Check the reply first','Сначала проверю ответ')),
      r=(('You win the queen and get mated on d1.','Ферзь ваш, а на d1 вам мат.'),
         ('You see the mate on d1, so you don’t grab the queen. First h3, and the king has a way out.','Вы видите мат на d1 и не хватаете ферзя. Сначала h3, и у короля есть форточка.')),
      alt=('Board: White king g1, queen a7, knight d5, pawns b3, c4, f2, g2, h2. Black king g8, queen c8, rook d8, pawns f7, g7, h7.','Доска: у белых король g1, ферзь a7, конь d5, пешки b3, c4, f2, g2, h2. У чёрных король g8, ферзь c8, ладья d8, пешки f7, g7, h7.')),
 dict(fig='mem', q=('White to move. You know this picture: queen to g8, rook takes, knight mates on f7. Do you play it?','Ход белых. Знакомая картинка: ферзь на g8, ладья бьёт, конь ставит мат на f7. Играете?'),
      a=(('Sacrifice on g8','Жертвую на g8'),('Look again first','Сначала присмотрюсь')),
      r=(('Qg8+ Rxg8 Nf7+, and the king walks out to g7. In the picture you remember the pawn stood on g7; here it’s on g6. You’re a queen down.','Фg8+ Лxg8 Кf7+, и король уходит на g7. В знакомой картинке пешка стояла на g7, а здесь — на g6. Вы без ферзя.'),
         ('You spot the pawn on g6: the king has g7, so there’s no mate. The same knight check still forks king and rook: Nf7+ Kg7 Nxd8. The second look takes a few seconds, the very ones you want to save when your clock is low.','Вы замечаете пешку на g6: у короля есть g7, и мата нет. Но тот же шах конём — вилка королю и ладье: Кf7+ Крg7 Кxd8. Второй взгляд — это пара секунд. Те самые, которые в цейтноте так хочется сэкономить.')),
      alt=('Board: White king g1, queen c4, knight h6, pawns a2, b2, f2, g2, h2. Black king h8, queen a5, rook d8, pawns a7, b7, g6, h7.','Доска: у белых король g1, ферзь c4, конь h6, пешки a2, b2, f2, g2, h2. У чёрных король h8, ферзь a5, ладья d8, пешки a7, b7, g6, h7.')),
 dict(fig='tilt', q=('You’ve just dropped a pawn. What next?','Вы только что зевнули пешку. Что дальше?'),
      a=(('Close up and defend','Уйти в защиту'),('Look for compensation','Искать компенсацию')),
      r=None, alt=('Graph: how the game goes after the lost pawn, under each answer.','График: как идёт партия после потерянной пешки, при каждом ответе.')),
]
