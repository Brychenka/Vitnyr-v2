"""The copy for the chess and climbing mistakes sections (2026-12-21, from the
handoff's texts.py). The wrong/right/why sentences are the pages' existing
copy, word for word; DEC, the captions in mistakes_r5.py and RES are new
wording awaiting Igor's approval."""
D=lambda t:t.replace('[[','<del class="mark--specimen">').replace(']]','</del>')
I=lambda t:t.replace('[[','<ins class="mark--target">').replace(']]','</ins>')
CHESS=[
 dict(id='specimen-chess-calculation',
  name=('Celebrating the tactic too early','Рано радуетесь найденной тактике'),
  wrong=(D('You see the fork, don’t calculate, and play it — and [[lose, missing that your opponent has a saving resource]].'),D('Видите вилку, не посчитав, ставите её — и [[проигрываете, не увидев, что у соперника есть спасающий ресурс]].')),
  right=(I('You spot the fork, [[check the opponent’s best replies]] — and play it only if it works.'),I('Замечаете вилку, [[проверяете лучшие ответы соперника]] — и ставите её, только если она работает.')),
  why=('Finding the tactic feels like the hardest part, so the move gets played the moment it’s spotted. The position is often decided by checking whether the opponent has a counter-shot.','Найти тактику кажется самым трудным, поэтому ход играют сразу, как только его увидели. Позицию часто решает проверка, есть ли у соперника ответный удар.')),
 dict(id='specimen-chess-memory',
  name=('Trusting pattern recognition and ignoring the details','Доверяете насмотренности, игнорируя тонкости'),
  wrong=(D('You play the memorised line [[on autopilot, not noticing that the position differs from the line you remember]].'),D('Играете заученный вариант на автомате, [[не замечая, что позиция отличается от линии, которую помните]].')),
  right=(I('You play the memorised line, paying attention to every change in the position, and [[switch your brain on as soon as you notice one]].'),I('Играете заученный вариант, обращая внимание на каждое изменение позиции, и [[включаете голову, как только замечаете изменение]].')),
  why=('A memorised sequence feels like understanding, so it keeps running past the point either side prepared. The position a few moves later isn’t the book’s problem to solve anymore — it’s a new one, and it needs fresh calculation, not more recall.','Заученная последовательность создаёт ощущение понимания, поэтому её продолжают играть и за пределами домашней подготовки. Позиция через несколько ходов — это уже не задача из книги, а новая, и её нужно считать заново, а не вспоминать.')),
 dict(id='specimen-chess-tilt',
  name=('Playing passively after a mistake','Играете пассивно после ошибки'),
  wrong=(D('You blunder a pawn — and for the next twenty moves [[you only defend]].'),D('Зеваете пешку — и следующие двадцать ходов [[только защищаетесь]].')),
  right=(I('You blunder a pawn, [[reassess the position, look for compensation and set your opponent problems]].'),I('Зеваете пешку, [[оцениваете позицию заново, ищете компенсацию и ставите сопернику задачи]].')),
  why=('A pawn down, a quiet game drifts into a lost endgame. Instead of closing up and hoping your opponent slips, keep the pressure on until they crack.','Без пешки тихая игра сползает в проигранный эндшпиль. Вместо того чтобы закрыться и ждать ошибки соперника, лучше усиливать давление, пока он не сломается.')),
]
CLIMB=[
 dict(id='specimen-climbing-grip',
  name=('Overgripping out of fear','Пережим из страха'),
  wrong=(D('You overgrip the holds [[out of fear of falling, losing strength with every move]].'),D('Пережимаете зацепки [[из-за страха срыва, теряя силы на каждом движении]].')),
  right=(I('You grip the hold [[with just the right amount of force, saving energy with every move]].'),I('Держите зацепку [[ровно с той силой, которая нужна, и экономите энергию на каждом движении]].')),
  why=('Overgripping keeps your forearms clenched, which cuts off blood flow and gets you pumped fast. You also burn grip strength on holds that don’t need it, tense up your biceps and shoulders, and put extra strain on your fingers and elbows.','Пережим держит предплечья в постоянном напряжении: кровь не доходит, и забиваетесь уже через пару движений. Заодно вы сжигаете силу хвата там, где она не нужна, закрепощаете бицепсы и плечи, а пальцы с локтями получают лишнюю нагрузку.')),
 dict(id='specimen-climbing-legs',
  name=('Arms doing the legs’ work','Руки делают работу ног'),
  wrong=(D('You pull yourself up [[on bent arms, hips away from the wall]].'),D('Тянете себя [[на согнутых руках, таз отходит от стены]].')),
  right=(I('You push [[with your legs, hips to the wall, arms straight and just there for balance]].'),I('Толкаетесь [[ногами, таз прижат к стене, руки прямые и нужны только для баланса]].')),
  why=('Your arms take the most strain. That doesn’t mean they should be doing the most work. They need help from the rest of your body — neck, back, legs, hips, feet all play a part.','Руки напрягаются больше всего. Это не значит, что надо работать именно ими. Нужно помогать рукам всеми остальными частями тела. Шея, спина, ноги, таз, ступни — всё играет роль.')),
 dict(id='specimen-climbing-beta',
  name=('Improvising the sequence mid-route','Импровизируете связку на трассе'),
  wrong=(D('You waste [[precious seconds figuring out the move on the wall]].'),D('Тратите [[драгоценные секунды, думая над движением на стене]].')),
  right=(I('You read the route from the ground [[and rehearse the sequence in your head and body before touching the wall]].'),I('Читаете трассу с земли [[и имитируете связку в голове и телом, прежде чем коснуться стены]].')),
  why=('Improvising has its place in climbing. But it takes away your chance to catch a bad sequence before you leave the ground, and fixing it up there costs far more.','Импровизация в скалолазании важна. Но она лишает вас шанса заметить неудачную связку, пока вы ещё на земле, — а исправлять её наверху обходится куда дороже.')),
]

# Round 4: what happens in the body or the head, with sources (new wording for approval)
HEAD=('In your head','Что происходит в голове'); BODY=('In the body','Что происходит в теле')
RES={
'specimen-chess-calculation':(HEAD,('Blunders often come from never looking at the opponent’s forcing moves. Coaches teach a quick check of their checks, captures and threats before every move.',
  'Зевки часто случаются, когда не смотрят на форсирующие ходы соперника. Тренеры учат перед каждым ходом коротко проверять его шахи, взятия и угрозы.'),
  [(('Wikipedia: Blunder (chess), on Dan Heisman’s rule','Википедия: Blunder (chess), о правиле Дэна Хейсмана'),'https://en.wikipedia.org/wiki/Blunder_(chess)')]),
'specimen-chess-memory':(HEAD,('Psychologists call it the Einstellung effect. In an eye-tracking study, experts who recognised a familiar five-move mate kept looking at its squares and missed a three-move mate, while saying they were searching for something better.',
  'Психологи называют это эффектом установки. В исследовании с отслеживанием взгляда сильные шахматисты, узнав знакомый мат в пять ходов, продолжали смотреть на его поля и не находили мат в три хода, хотя говорили, что ищут решение лучше.'),
  [(('Bilalić, McLeod and Gobet, Cognition, 2008','Билалич, Маклауд и Гобе, Cognition, 2008'),'https://pubmed.ncbi.nlm.nih.gov/18565505/')]),
'specimen-chess-tilt':(HEAD,('After an error, players tend to slow down and play less accurately for a while. In over a million online games, novices were hit hardest, but even top players followed small inaccuracies with weaker moves.',
  'После ошибки игроки обычно замедляются и какое-то время играют менее точно. В более чем миллионе онлайн-партий сильнее всего это било по новичкам, но и у сильнейших даже мелкая неточность тянула за собой слабые ходы.'),
  [(('Lesche and Hagemann, preprint, 2026','Леше и Хагеманн, препринт, 2026'),'https://sciety.org/articles/activity/10.31234/osf.io/cdk59_v1'),
   (('Adhikari, Anatolyev and Dagaev, IEEE Transactions on Games, 2023','Адхикари, Анатольев и Дагаев, IEEE Transactions on Games, 2023'),'https://pages.nes.ru/sanatoly/Papers/TiltChess.htm')]),
'specimen-climbing-grip':(BODY,('Your fingers are pulled by the deep finger flexor (FDP) in your forearm. In a lab test, climbers held a steady squeeze until they gave out, and this muscle ran lower and lower on oxygen. Fear adds time: on a high traverse, novices stood still and held on almost twice as long as on the same traverse near the ground.',
  'Пальцы сгибает глубокий сгибатель пальцев (FDP) в предплечье. В лабораторном тесте скалолазы держали постоянное усилие до отказа, и этой мышце становилось всё меньше кислорода. Страх добавляет времени: на высоком траверсе новички стояли на месте и держались почти вдвое дольше, чем на таком же траверсе у земли.'),
  [(('Fryer et al., Journal of Sports Sciences, 2015','Фрайер и др., Journal of Sports Sciences, 2015'),'https://eprints.glos.ac.uk/2468/'),
   (('Nieuwenhuys et al., Journal of Sport & Exercise Psychology, 2008','Ньювенхёйс и др., Journal of Sport & Exercise Psychology, 2008'),'https://research.vu.nl/ws/files/2397238/214718.pdf')]),
'specimen-climbing-legs':(BODY,('Your legs carry the biggest, strongest muscles in your body. Bend your arms and the biceps hold you up; bring your hips in and more of your weight sits over your feet, so the arms do less. Many coaches add one detail: keep a few degrees of bend in the elbows rather than sagging onto locked arms, which strains the shoulders.',
  'Самые большие и сильные мышцы тела — в ногах. Согните руки, и вас держат бицепсы; придвиньте таз к стене, и больше веса окажется над стопами, а руки будут работать меньше. Многие тренеры уточняют: оставляйте в локтях небольшой изгиб и не провисайте на полностью выпрямленных руках, это нагружает плечи.'),
  [(('Science Behind the Sport, West Virginia University: rock climbing anatomy','Science Behind the Sport, Университет Западной Виргинии: анатомия скалолазания'),'https://sciencebehindthesport.wvu.edu/rock-climbing/anatomy'),
   (('Biomechanics in the Wild, University of Notre Dame','Biomechanics in the Wild, Университет Нотр-Дам'),'https://sites.nd.edu/biomechanics-in-the-wild/2022/10/30/__trashed/'),
   (('Gresham and Tappin, Posture in Climbing, UKClimbing','Грешэм и Таппин, Posture in Climbing, UKClimbing'),'https://www.ukclimbing.com/articles/page.php?id=12297')]),
'specimen-climbing-beta':(BODY,('Every stop to think is more time hanging on your forearms. In a study of indoor sport climbers, looking the route over first meant fewer stops, and experts also made shorter ones. It didn’t change who finished the route: reading makes the climb flow, it doesn’t replace strength.',
  'Каждая остановка, чтобы подумать, — это лишнее время на предплечьях. В исследовании на скалодроме те, кто сначала осматривал трассу, останавливались реже, а опытные ещё и короче. На то, кто долез до топа, это не повлияло: чтение трассы делает лазание плавнее, но не заменяет силу.'),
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
         ('You spot the pawn on g6: the king has g7, so there’s no mate. The same knight check still forks king and rook: Nf7+ Kg7 Nxd8. The second look takes a few seconds, the very ones you want to save when your clock is low.','Вы замечаете пешку на g6: у короля есть g7, и мата нет. Но тот же шах конём — вилка королю и ладье: Кf7+ Крg7 Кxd8. Второй взгляд стоит нескольких секунд — как раз тех, которые хочется сэкономить в цейтноте.')),
      alt=('Board: White king g1, queen c4, knight h6, pawns a2, b2, f2, g2, h2. Black king h8, queen a5, rook d8, pawns a7, b7, g6, h7.','Доска: у белых король g1, ферзь c4, конь h6, пешки a2, b2, f2, g2, h2. У чёрных король h8, ферзь a5, ладья d8, пешки a7, b7, g6, h7.')),
 dict(fig='tilt', q=('You’ve just dropped a pawn. What next?','Вы только что зевнули пешку. Что дальше?'),
      a=(('Close up and defend','Закрыться и защищаться'),('Look for compensation','Искать компенсацию')),
      r=None, alt=('Graph: how the game goes after the lost pawn, under each answer.','График: как идёт партия после потерянной пешки, при каждом ответе.')),
]
