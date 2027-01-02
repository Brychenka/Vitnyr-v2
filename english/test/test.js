/* The English level test at /english/test/: its questions, its scoring and its screens.
   Built 2026-12-20 from Igor's test; how it was reworked is in BUILD-NOTES.md.
   The page gives it a frame (masthead, opening screen, footer) and two things
   from theme.js: the theme, and the language (html[data-lang]). The answers
   and the level stay in the browser: they sit in localStorage, and the result
   goes into the Telegram message only when the reader sends it. All main.js is
   told, for the day's count, is that a test was finished (vitnyr:finished). */

/* Vitnyr English test: content. Item text is English; help text is EN + RU.
   b = difficulty on a 1..6 scale (A1=1, A2=2, B1=3, B2=4, C1=5, C2=6). */

/* What the reader does. "it" gets the IT track, everyone else the general one. */
const FIELDS = [
  ['it', 'IT', 'IT'], ['student', 'School or university student', 'Учусь в школе или вузе'],
  ['business', 'Business or management', 'Бизнес или менеджмент'], ['sales', 'Sales or marketing', 'Продажи или маркетинг'],
  ['finance', 'Finance or law', 'Финансы или право'], ['health', 'Medicine or science', 'Медицина или наука'],
  ['edu', 'Education', 'Образование'], ['creative', 'Creative work', 'Творческая работа'],
  ['otherfield', 'Something else', 'Другое']
];

/* Two tracks. "it": people in or moving into IT. "gen": everyone else; no tech content.
   tr on an item: 'it', 'gen' or 'both'. Items without tr are for both. */
const GOALS = [
  ['interview', 'Pass interviews', 'Пройти собеседования', 'it'],
  ['meetings', 'Speak up in meetings', 'Говорить на созвонах', 'it'],
  ['writing', 'Write clearly (Slack, PRs, email)', 'Писать понятно (Slack, PR, почта)', 'it'],
  ['work', 'Use English at work', 'Английский для работы', 'gen'],
  ['travel', 'Travel without stress', 'Спокойно путешествовать', 'gen'],
  ['exam', 'Pass an exam (IELTS, TOEFL, Cambridge)', 'Сдать экзамен (IELTS, TOEFL, Cambridge)', 'gen'],
  ['talk', 'Talk to people easily', 'Свободно общаться с людьми', 'gen'],
  ['move', 'Live and work abroad', 'Жить и работать за границей', 'both'],
  ['confidence', 'Stop freezing when I speak', 'Перестать зависать, когда говорю', 'both'],
  ['own', 'Something else', 'Другое', 'both']
];

/* Self-rating sets the starting difficulty. Values sit on the same 1..6 scale as the items (A1=1 … C2=6). */
const SELF = [
  [1, 'I\'m just starting', 'Я только начинаю'],
  [2, 'I understand a little and rarely speak', 'Понимаю немного и почти не говорю'],
  [3, 'I follow the main points and can say simple things', 'Понимаю главное, могу сказать простые вещи'],
  [4, 'I take part, but I search for words and simplify', 'Говорю, но подбираю слова и упрощаю'],
  [5, 'I speak freely and want to sound more precise', 'Говорю свободно, хочу звучать точнее'],
  [5.8, 'English feels almost like my first language', 'Английский для меня почти как родной']
];

/* Word sprint: learned at the start, typed from the first letter near the end. One set per track and level band. */
const SPRINTS = {
  it: [
    { w: 'a stopgap', d: ['a quick fix that only works for now', 'временное решение, «костыль»'], e: 'The cache is a stopgap until we fix the query.' },
    { w: 'to shelve', d: ['to put a plan aside for later', 'отложить план на потом'], e: 'We shelved the redesign until next year.' },
    { w: 'a hunch', d: ['a feeling you can\'t prove yet', 'догадка, которую пока не доказать'], e: 'My hunch is that the bug is in the parser.' },
    { w: 'to iron out', d: ['to fix the last small problems', 'доработать последние мелочи'], e: 'We need a day to iron out the details.' },
    { w: 'a caveat', d: ['a small warning or limit you mention', 'оговорка, предупреждение'], e: 'One caveat: it only works on Linux.' },
    { w: 'a ballpark', d: ['a rough estimate', 'примерная оценка'], e: 'Can you give me a ballpark for the budget?' }
  ],
  gen: [
    { w: 'a bargain', d: ['something good that costs less than it should', 'выгодная покупка'], e: 'Ten euros for this jacket? What a bargain!' },
    { w: 'to turn up', d: ['to arrive, often late or without warning', 'появиться, прийти (часто неожиданно)'], e: 'He turned up an hour late.' },
    { w: 'a hunch', d: ['a feeling you can\'t prove yet', 'догадка, которую пока не доказать'], e: 'I have a hunch that it will rain.' },
    { w: 'to cope with', d: ['to deal with something difficult', 'справляться с чем-то трудным'], e: 'She copes well with stress.' },
    { w: 'a catch', d: ['a hidden problem in something that looks good', 'подвох'], e: 'Free flights? There must be a catch.' },
    { w: 'to bump into', d: ['to meet someone by chance', 'случайно встретить'], e: 'I bumped into an old friend at the airport.' }
  ]
};
const RECALLS = {
  it: [
    'This patch is only a {s|topgap}. We\'ll do a proper fix next sprint.',
    'We\'ve {s|helved} the mobile app for now. We\'ll come back to it in spring.',
    'I have a {h|unch} that the leak is in the image cache, but I need to check.',
    'The design is approved. We just need to {i|ron} out a few details with the client.',
    'It works, with one {c|aveat}: it doesn\'t support Safari yet.',
    'It doesn\'t need to be exact. Just give me a {b|allpark} figure.'
  ],
  gen: [
    'Only twenty euros for these boots? That\'s a real {b|argain}!',
    'We waited for her all evening, but she never {t|urned} up.',
    'I can\'t prove it, but I have a {h|unch} she\'s going to say no.',
    'It\'s a lot of work, but I\'m sure you\'ll {c|ope} with it.',
    'The flat is cheap, big and in the centre. So what\'s the {c|atch}?',
    'Guess what! I {b|umped} into my old teacher at the supermarket.'
  ]
};

/* Easier and harder sets, by self-rating: low = 1-2, high = 5 and up. The sets above are for the middle. */
Object.assign(SPRINTS, {
  itLow: [
    { w: 'a delay', d: ['when something is late', 'задержка'], e: 'There is a delay. The app is not ready.' },
    { w: 'to share', d: ['to let other people see or use something', 'делиться'], e: 'Please share the file with me.' },
    { w: 'a tool', d: ['something you use to do a job', 'инструмент'], e: 'Slack is a useful tool.' },
    { w: 'to choose', d: ['to take one of two or more things', 'выбирать'], e: 'Choose a colour for the button.' },
    { w: 'a request', d: ['when you ask for something', 'просьба, запрос'], e: 'I have a small request.' },
    { w: 'busy', d: ['having a lot to do, not free', 'занятой'], e: 'I am busy today.' }
  ],
  genLow: [
    { w: 'a gift', d: ['something you give to a person', 'подарок'], e: 'This gift is for my mother.' },
    { w: 'to choose', d: ['to take one of two or more things', 'выбирать'], e: 'Choose a colour for the walls.' },
    { w: 'a neighbour', d: ['a person who lives near you', 'сосед'], e: 'My neighbour has a dog.' },
    { w: 'to hurry', d: ['to do something fast because you are late', 'спешить'], e: 'Hurry! The bus is here.' },
    { w: 'empty', d: ['with nothing inside', 'пустой'], e: 'The bottle is empty.' },
    { w: 'busy', d: ['having a lot to do, not free', 'занятой'], e: 'I am busy today.' }
  ],
  itHigh: [
    { w: 'a snag', d: ['a small, unexpected problem', 'загвоздка'], e: 'We hit a snag with the payment provider.' },
    { w: 'to hash out', d: ['to discuss something until you agree', 'обсудить и договориться'], e: 'They hashed out a plan in an hour.' },
    { w: 'a stalemate', d: ['when neither side can win or move on', 'тупик, патовая ситуация'], e: 'The two teams reached a stalemate.' },
    { w: 'to scupper', d: ['to ruin a plan', 'сорвать (планы)'], e: 'The outage scuppered our launch.' },
    { w: 'a misnomer', d: ['a name that gives the wrong idea', 'неверное название'], e: '"Quick fix" is a misnomer; it took a month.' },
    { w: 'to gloss over', d: ['to mention a problem as little as possible', 'обойти стороной, замять'], e: 'The report glosses over the costs.' }
  ],
  genHigh: [
    { w: 'a misnomer', d: ['a name that gives the wrong idea', 'неверное название'], e: '"Quick chat" was a misnomer; it lasted two hours.' },
    { w: 'to gloss over', d: ['to mention a problem as little as possible', 'обойти стороной, замять'], e: 'He glossed over the problem.' },
    { w: 'a stalemate', d: ['when neither side can win or move on', 'тупик, патовая ситуация'], e: 'The argument ended in a stalemate.' },
    { w: 'to scupper', d: ['to ruin a plan', 'сорвать (планы)'], e: 'The rain scuppered our picnic.' },
    { w: 'to wangle', d: ['to get something by being clever or charming', 'раздобыть хитростью'], e: 'He wangled a free ticket.' },
    { w: 'a smattering', d: ['a very small amount, often of a language', 'чуть-чуть, самые крохи'], e: 'I know a smattering of Italian.' }
  ]
});
Object.assign(RECALLS, {
  itLow: [
    'The app isn\'t ready. Sorry for the {d|elay}.',
    'Can you {s|hare} your screen on the call?',
    'This is a good {t|ool} for tests.',
    'There are two plans. We need to {c|hoose} one.',
    'I have a {r|equest}. Can you help me today?',
    'I can\'t talk now. I\'m very {b|usy}.'
  ],
  genLow: [
    'It\'s her birthday. I need to buy a {g|ift}.',
    'There are two cakes. You can {c|hoose} one.',
    'Our {n|eighbour/eighbor} lives in the next house.',
    'We\'re late. We need to {h|urry}!',
    'There is no food. The fridge is {e|mpty}.',
    'I can\'t talk now. I\'m very {b|usy}.'
  ],
  itHigh: [
    'The launch is on hold. We\'ve hit a {s|nag} with the licence.',
    'Let\'s meet and {h|ash} out the details face to face.',
    'Neither side will give in, so the talks have reached a {s|talemate}.',
    'A last-minute bug nearly {s|cuppered} the release.',
    '"Serverless" is a bit of a {m|isnomer}: there are still servers.',
    'Don\'t {g|loss} over the risks. The client needs to hear them.'
  ],
  genHigh: [
    '"Fun run" is a bit of a {m|isnomer}: it was ten kilometres uphill.',
    'She told us about the trip but {g|lossed} over the part where they got lost.',
    'Neither of them will apologise, so it\'s a {s|talemate}.',
    'The train strike {s|cuppered} our weekend plans.',
    'Somehow she {w|angled} an invitation to the party.',
    'I only speak a {s|mattering} of Greek, enough to order coffee.'
  ]
});

/* Real or fake: own items on the LexTALE idea. Real words carry a difficulty on the 1..6 scale,
   set from the English Vocabulary Profile level where the word appears there. The page picks the words around the person's level. */
const RF = [
  ['kitchen', 1, 0.9], ['cheap', 1, 1.2], ['arrive', 1, 1.5], ['borrow', 1, 1.8], ['healthy', 1, 1.9], ['although', 1, 2.3],
  ['decide', 1, 2.0], ['wander', 1, 2.8], ['thorough', 1, 3.6], ['reluctant', 1, 3.6], ['feasible', 1, 4.0], ['ambiguous', 1, 4.2],
  ['tedious', 1, 4.3], ['hinder', 1, 4.5], ['grumble', 1, 4.5], ['scrutiny', 1, 4.6], ['mundane', 1, 4.7], ['meticulous', 1, 4.8],
  ['cumbersome', 1, 5.0], ['ubiquitous', 1, 5.0], ['conundrum', 1, 5.1], ['ephemeral', 1, 5.3], ['quagmire', 1, 5.5],
  ['perfunctory', 1, 5.8], ['recalcitrant', 1, 6.0],
  ['plontish', 0], ['flumient', 0], ['rendate', 0], ['skelve', 0], ['obsquire', 0], ['carbulate', 0],
  ['trenify', 0], ['gramblet', 0], ['fendolate', 0], ['mastrove', 0], ['gorpish', 0], ['stelf', 0]
];

/* Spot the mistake. [[...]] marks the wrong chunk. b = difficulty on the 1..6 scale, set from the level
   where the British Council/EAQUALS Core Inventory and the English Grammar Profile place the point,
   and where English File teaches it (Elementary A1-A2, Pre-intermediate A2-B1, Intermediate B1,
   Upper-intermediate B2, Advanced C1). An item at level L sits a little below L, so people at L mostly get it right. */
const BUGS = [
  /* A1 */
  { id: 'b2', tr: 'it', b: 1.1, t: 'She [[don\'t]] use Docker at work.', f: 'doesn\'t', x: ['He/she/it takes does: she doesn\'t.', 'С he/she/it нужен does: she doesn\'t.'], k: 'present' },
  { id: 'b23', tr: 'it', b: 1.0, t: 'I [[am work]] in a big IT company.', f: 'work', x: ['Present simple: I work. No am before the verb.', 'Present simple: I work. Без am перед глаголом.'], k: 'present' },
  { id: 'b3', tr: 'it', b: 1.3, t: 'There [[is]] three open tickets in this sprint.', f: 'are', x: ['Three tickets is plural: there are.', 'Три тикета, множественное число: there are.'], k: 'basics' },
  { id: 'b1', tr: 'it', b: 1.4, t: 'Yesterday I [[fix]] two bugs on the login page.', f: 'fixed', x: ['Past action: fixed.', 'Действие в прошлом: fixed.'], k: 'past' },
  { id: 'g1', tr: 'gen', b: 1.0, t: 'My sister [[have]] two children.', f: 'has', x: ['He/she/it takes has: my sister has.', 'С he/she/it нужен has: my sister has.'], k: 'present' },
  { id: 'g5', tr: 'gen', b: 1.0, t: 'He [[is work]] in a bank.', f: 'works', x: ['Present simple: he works. No is before the verb.', 'Present simple: he works. Без is перед глаголом.'], k: 'present' },
  { id: 'g2', tr: 'gen', b: 1.1, t: 'Where [[you live]] now?', f: 'do you live', x: ['Questions in the present simple need do: where do you live?', 'В вопросе в present simple нужен do: where do you live?'], k: 'questions' },
  { id: 'g3', tr: 'gen', b: 1.2, t: 'There [[is]] two cafés on my street.', f: 'are', x: ['Two cafés is plural: there are.', 'Два кафе, множественное число: there are.'], k: 'basics' },
  { id: 'g4', tr: 'gen', b: 1.3, t: 'I can [[to swim]] very well.', f: 'swim', x: ['Can takes the verb without to: I can swim.', 'После can глагол без to: I can swim.'], k: 'modals' },
  { id: 'a1', tr: 'both', b: 1.5, t: 'I [[am agree]] with you.', f: 'agree', x: ['Agree is a verb: I agree. No am.', 'Agree — глагол: I agree. Без am.'], k: 'present' },
  /* A2 */
  { id: 'g6', tr: 'gen', b: 1.6, t: 'Yesterday I [[go]] to the supermarket.', f: 'went', x: ['Past of go: went.', 'Прошедшее от go: went.'], k: 'past' },
  { id: 'g7', tr: 'gen', b: 1.8, t: 'This hotel is [[more cheap]] than the other one.', f: 'cheaper', x: ['Short adjectives take -er: cheaper.', 'Короткие прилагательные: cheaper, а не more cheap.'], k: 'compare' },
  { id: 'b24', tr: 'it', b: 1.8, t: 'Our new laptop is [[more fast]] than the old one.', f: 'faster', x: ['Short adjectives take -er: faster.', 'Короткие прилагательные: faster, а не more fast.'], k: 'compare' },
  { id: 'g8', tr: 'gen', b: 2.0, t: 'How [[much]] people came to the party?', f: 'many', x: ['People can be counted: how many.', 'Людей можно посчитать: how many.'], k: 'nouns' },
  { id: 'g9', tr: 'gen', b: 2.0, t: 'You [[should to]] see a doctor.', f: 'should', x: ['Should takes the verb without to: you should see.', 'После should глагол без to: you should see.'], k: 'modals' },
  { id: 'b25', tr: 'it', b: 2.0, t: 'You [[should to]] restart the server first.', f: 'should', x: ['Should takes the verb without to: you should restart.', 'После should глагол без to: you should restart.'], k: 'modals' },
  { id: 'g10', tr: 'gen', b: 2.2, t: 'I\'m very interested [[on]] art.', f: 'in', x: ['Interested in something.', 'Interested in, не on.'], k: 'prep' },
  { id: 'g11', tr: 'gen', b: 2.3, t: 'If it [[will rain]] tomorrow, we\'ll stay at home.', f: 'rains', x: ['No will after if: if it rains.', 'После if не ставим will: if it rains.'], k: 'conditionals' },
  { id: 'b9', tr: 'it', b: 2.3, t: 'If the build [[will fail]], the deploy stops automatically.', f: 'fails', x: ['No will after if: if the build fails.', 'После if не ставим will: if the build fails.'], k: 'conditionals' },
  { id: 'g36', tr: 'gen', b: 2.4, t: 'Can you give me some [[advices]]?', f: 'advice', x: ['Advice has no plural: some advice.', 'У advice нет множественного числа: some advice.'], k: 'nouns' },
  { id: 'g12', tr: 'gen', b: 2.5, t: 'I [[have seen]] that film last week.', f: 'saw', also: ['last', 'week'], x: ['Last week is finished time: past simple.', 'Last week — законченное время: past simple.'], k: 'perfect' },
  { id: 'b7', tr: 'it', b: 2.5, t: 'I [[have finished]] the task yesterday, so it\'s ready.', f: 'finished', also: ['yesterday'], x: ['Yesterday is finished time: past simple.', 'Yesterday — законченное время: past simple.'], k: 'perfect' },
  /* B1 */
  { id: 'g13', tr: 'gen', b: 2.6, t: 'Can I [[make]] a photo of you?', f: 'take', x: ['You take a photo.', 'Фото take, а не make.'], k: 'vocab' },
  { id: 'g14', tr: 'gen', b: 2.6, t: 'I\'ve lived in this city [[since]] five years.', f: 'for', x: ['For + a period (five years), since + a point (2020).', 'For + период (five years), since + точка (2020).'], k: 'perfect' },
  { id: 'b5', tr: 'it', b: 2.6, t: 'I\'ve been working here [[since]] two years.', f: 'for', x: ['For + a period (two years), since + a point (2023).', 'For + период (two years), since + точка (2023).'], k: 'perfect' },
  { id: 'b10', tr: 'it', b: 2.6, t: 'We need more [[informations]] about the error.', f: 'information', x: ['Information has no plural.', 'У information нет множественного числа.'], k: 'nouns' },
  { id: 'b4', tr: 'both', b: 2.7, t: 'Can you [[explain me]] how this works?', f: 'explain to me', x: ['Explain something to someone. Never "explain me".', 'Explain something to someone. Не «explain me».'], k: 'patterns' },
  { id: 'g15', tr: 'gen', b: 2.8, t: 'When I was a child, I [[was used to]] play football every day.', f: 'used to', also: ['play'], x: ['Past habit: I used to play.', 'Привычка в прошлом: I used to play.'], k: 'usedto' },
  { id: 'g16', tr: 'gen', b: 2.8, t: 'My flat is [[enough big]] for two people.', f: 'big enough', x: ['Enough goes after an adjective: big enough.', 'Enough ставится после прилагательного: big enough.'], k: 'basics' },
  { id: 'b26', tr: 'it', b: 2.9, t: 'If I [[would have]] more time, I\'d learn Rust.', f: 'had', x: ['Unreal present: if + past, would + verb. If I had…', 'Нереальное настоящее: if + past, would + глагол. If I had…'], k: 'conditionals' },
  { id: 'g17', tr: 'gen', b: 2.9, t: 'If I [[would have]] more money, I\'d travel more.', f: 'had', x: ['Unreal present: if + past, would + verb. If I had…', 'Нереальное настоящее: if + past, would + глагол. If I had…'], k: 'conditionals' },
  { id: 'b6', tr: 'it', b: 3.0, t: 'Let\'s [[discuss about]] the roadmap tomorrow.', f: 'discuss', x: ['Discuss takes no preposition: discuss the roadmap.', 'После discuss предлог не нужен: discuss the roadmap.'], k: 'patterns' },
  { id: 'g21', tr: 'gen', b: 3.0, t: 'Let\'s [[discuss about]] our holiday plans tonight.', f: 'discuss', x: ['Discuss takes no preposition: discuss our plans.', 'После discuss предлог не нужен: discuss our plans.'], k: 'patterns' },
  { id: 'g18', tr: 'gen', b: 3.1, t: 'This bridge [[built]] in 1890.', f: 'was built', x: ['Someone built it: passive, was built.', 'Мост построили: пассив, was built.'], k: 'passive' },
  { id: 'b8', tr: 'it', b: 3.2, t: 'Please [[control]] the logs before you deploy.', f: 'check', x: ['To check is to look at something. To control means to manage it.', 'Проверить — check. Control — управлять.'], k: 'falsefriends' },
  { id: 'g19', tr: 'gen', b: 3.2, t: 'I\'ll call you when I [[will arrive]].', f: 'arrive', x: ['No will after when about the future: when I arrive.', 'После when о будущем не ставим will: when I arrive.'], k: 'future' },
  { id: 'g37', tr: 'gen', b: 3.3, t: 'I [[passed]] an English exam yesterday, but I don\'t know the result yet.', f: 'took', x: ['You take an exam, then you pass or fail it.', 'Сдавать экзамен — take, сдать успешно — pass.'], k: 'falsefriends' },
  { id: 'b12', tr: 'it', b: 3.3, t: 'I [[passed]] the AWS exam yesterday, but I don\'t have the result yet.', f: 'took', x: ['You take an exam, then you pass or fail it.', 'Сдавать экзамен — take, сдать успешно — pass.'], k: 'falsefriends' },
  { id: 'g20', tr: 'gen', b: 3.4, t: 'He asked me where [[did I live]].', f: 'I lived', x: ['Reported questions use normal word order: where I lived.', 'В косвенном вопросе прямой порядок слов: where I lived.'], k: 'reported' },
  { id: 'b11', tr: 'it', b: 3.5, t: 'This bug is very [[actual]] for our users right now.', f: 'relevant (or urgent)', x: ['Actual means real, not «актуальный». Say relevant or urgent.', 'Actual значит «настоящий», не «актуальный». Скажите relevant или urgent.'], k: 'falsefriends' },
  /* B2 */
  { id: 'b14', tr: 'it', b: 3.6, t: 'The bug [[was appeared]] after the last release.', f: 'appeared', x: ['Appear can\'t be passive: the bug appeared.', 'Appear не бывает в пассиве: the bug appeared.'], k: 'passive' },
  { id: 'g38', tr: 'gen', b: 3.6, t: 'Despite [[of]] the rain, we went for a walk.', f: 'Despite the rain', also: ['Despite'], x: ['Despite takes no of. Or: in spite of the rain.', 'После despite не нужен of. Или: in spite of the rain.'], k: 'linking' },
  { id: 'b16', tr: 'it', b: 3.7, t: 'Despite [[of]] the outage, we hit the deadline.', f: 'Despite the outage', also: ['Despite'], x: ['Despite takes no of. Or: in spite of the outage.', 'После despite не нужен of. Или: in spite of the outage.'], k: 'linking' },
  { id: 'g22', tr: 'gen', b: 3.7, t: 'I [[have been knowing]] him for ten years.', f: 'have known', x: ['Know is a state verb: no -ing. I have known him.', 'Know — глагол состояния, без -ing: I have known him.'], k: 'stative' },
  { id: 'b27', tr: 'it', b: 3.7, t: 'If we [[would have tested]] it, the bug wouldn\'t have reached production.', f: 'had tested', x: ['Unreal past: if + had + past participle.', 'Нереальное прошлое: if + had + V3.'], k: 'conditionals' },
  { id: 'g25', tr: 'gen', b: 3.8, t: 'If I [[would have known]] about the strike, I\'d have taken a taxi.', f: 'had known', x: ['Unreal past: if + had + past participle.', 'Нереальное прошлое: if + had + V3.'], k: 'conditionals' },
  { id: 'g23', tr: 'gen', b: 3.8, t: 'I wish I [[can]] speak French.', f: 'could', x: ['Wish about the present takes a past form: I wish I could.', 'Wish о настоящем — прошедшая форма: I wish I could.'], k: 'wish' },
  { id: 'b13', tr: 'both', b: 3.8, t: 'I look forward to [[hear]] from you.', f: 'hearing', x: ['Look forward to + -ing: hearing.', 'Look forward to + -ing: hearing.'], k: 'patterns' },
  { id: 'g24', tr: 'gen', b: 3.9, t: 'I\'m not used to [[drive]] on the left.', f: 'driving', x: ['Be used to + -ing: used to driving.', 'Be used to + -ing: used to driving.'], k: 'usedto' },
  { id: 'b15', tr: 'it', b: 3.9, t: 'Every one of our services [[have]] its own database.', f: 'has', x: ['Every one takes a singular verb: has.', 'После every one глагол в единственном числе: has.'], k: 'basics' },
  { id: 'g39', tr: 'gen', b: 3.9, t: 'Every one of my friends [[have]] a car.', f: 'has', x: ['Every one takes a singular verb: has.', 'После every one глагол в единственном числе: has.'], k: 'basics' },
  { id: 'b17', tr: 'it', b: 4.0, t: 'She suggested [[to use]] a feature flag.', f: 'using', x: ['Suggest + -ing: suggested using.', 'Suggest + -ing: suggested using.'], k: 'patterns' },
  { id: 'g26', tr: 'gen', b: 4.0, t: 'We had our car [[repair]] last week.', f: 'repaired', x: ['Have something done: had our car repaired.', 'Have something done: had our car repaired.'], k: 'causative' },
  { id: 'b28', tr: 'it', b: 4.1, t: 'The server [[must be]] down last night; nobody could log in.', f: 'must have been', x: ['Sure about the past: must have + past participle.', 'Уверены насчёт прошлого: must have + V3.'], k: 'deduction' },
  { id: 'g27', tr: 'gen', b: 4.1, t: 'She [[must be]] at home last night; her lights were on.', f: 'must have been', x: ['Sure about the past: must have + past participle.', 'Уверены насчёт прошлого: must have + V3.'], k: 'deduction' },
  { id: 'g28', tr: 'gen', b: 4.2, t: 'He suggested [[to go]] to the cinema.', f: 'going', x: ['Suggest + -ing: suggested going.', 'Suggest + -ing: suggested going.'], k: 'patterns' },
  { id: 'b18', tr: 'it', b: 4.2, t: 'It\'s the first time I [[see]] such a clean codebase.', f: '\'ve seen', x: ['It\'s the first time + present perfect: I\'ve seen.', 'It\'s the first time + present perfect: I\'ve seen.'], k: 'perfect' },
  /* C1 */
  { id: 'g29', tr: 'gen', b: 4.5, t: 'He is said [[that he is]] very rich.', f: 'to be', also: ['He'], x: ['He is said to be rich. Or: it is said that he is rich.', 'He is said to be rich. Или: it is said that he is rich.'], k: 'passive' },
  { id: 'b29', tr: 'it', b: 4.6, t: 'It\'s high time we [[update]] this library.', f: 'updated', x: ['It\'s high time + past form: we updated.', 'It\'s high time + прошедшая форма: we updated.'], k: 'advanced' },
  { id: 'g30', tr: 'gen', b: 4.6, t: 'If I had taken that job, I [[would have been]] rich now.', f: 'would be', also: ['now'], x: ['Past condition, present result: would be … now.', 'Условие в прошлом, результат сейчас: would be … now.'], k: 'conditionals' },
  { id: 'b20', tr: 'it', b: 4.7, t: 'I\'d rather you [[don\'t push]] to main on Fridays.', f: 'didn\'t push', x: ['I\'d rather you + past form: didn\'t push.', 'I\'d rather you + прошедшая форма: didn\'t push.'], k: 'advanced' },
  { id: 'g40', tr: 'gen', b: 4.7, t: 'I\'d rather you [[don\'t tell]] anyone about this.', f: 'didn\'t tell', x: ['I\'d rather you + past form: didn\'t tell.', 'I\'d rather you + прошедшая форма: didn\'t tell.'], k: 'advanced' },
  { id: 'g31', tr: 'gen', b: 4.8, t: 'It\'s high time we [[go]] home.', f: 'went', x: ['It\'s high time + past form: we went.', 'It\'s high time + прошедшая форма: we went.'], k: 'advanced' },
  { id: 'b19', tr: 'it', b: 4.8, t: 'Had I known about the code freeze, I [[would postpone]] the release.', f: 'would have postponed', x: ['Past regret: would have + past participle.', 'Жалеем о прошлом: would have + V3.'], k: 'conditionals' },
  { id: 'g32', tr: 'gen', b: 4.8, t: 'Had I known it was your birthday, I [[would buy]] you a present.', f: 'would have bought', x: ['Past regret: would have + past participle.', 'Жалеем о прошлом: would have + V3.'], k: 'conditionals' },
  { id: 'b21', tr: 'it', b: 5.0, t: 'Hardly [[we had]] merged the fix when a new alert came in.', f: 'had we', x: ['Hardly at the start flips the order: hardly had we.', 'Hardly в начале меняет порядок: hardly had we.'], k: 'inversion' },
  { id: 'g41', tr: 'gen', b: 5.0, t: 'Hardly [[we had]] left the house when it started to rain.', f: 'had we', x: ['Hardly at the start flips the order: hardly had we.', 'Hardly в начале меняет порядок: hardly had we.'], k: 'inversion' },
  { id: 'a2', tr: 'both', b: 5.1, t: 'No sooner had we sat down [[when]] the phone rang.', f: 'than', also: ['No', 'sooner'], x: ['No sooner … than. Or: hardly … when.', 'No sooner … than. Или: hardly … when.'], k: 'inversion' },
  /* C2 */
  { id: 'b22', tr: 'it', b: 5.3, t: 'Not until the hotfix was live [[the alerts stopped]] firing.', f: 'did the alerts stop', x: ['"Not until…" at the start flips the order: not until X did Y happen.', '«Not until…» в начале меняет порядок слов: not until X did Y happen.'], k: 'inversion' },
  { id: 'g34', tr: 'gen', b: 5.3, t: 'Not until the next morning [[I realised]] my mistake.', f: 'did I realise', x: ['"Not until…" at the start flips the order: did I realise.', '«Not until…» в начале меняет порядок слов: did I realise.'], k: 'inversion' },
  { id: 'b30', tr: 'it', b: 5.5, t: 'Little [[we knew]] that the bug was in our own code.', f: 'did we know', x: ['Little at the start flips the order: little did we know.', 'Little в начале меняет порядок: little did we know.'], k: 'inversion' },
  { id: 'g35', tr: 'gen', b: 5.6, t: 'So [[the storm was strong]] that all flights were cancelled.', f: 'strong was the storm', also: ['So'], x: ['So + adjective at the start flips the order: so strong was the storm that…', 'So + прилагательное в начале меняет порядок: so strong was the storm that…'], k: 'inversion' }
];

/* Corrupted message (C-test). {pre|rest/alt} is a gap: the visitor types the rest. bs: difficulty per gap. One passage is chosen by the estimate so far. */
const LOGS = [
  { id: 'p0', tr: 'it', b: 1.5, t: 'Hi, I\'m Anna. I work in a small IT company. I {wr|ite} code for our {web|site/page}. Every {mor|ning} I have a short meeting {wi|th} my team. We {ta|lk} about our tasks. I {li|ke} my job {bec|ause} my colleagues {ar|e} very nice.',
    bs: [1.4, 1.6, 1.4, 1.1, 1.3, 1.0, 2.0, 1.1] },
  { id: 'p1', tr: 'it', b: 2.4, t: 'Hi team! Our new app is {alm|ost} ready. We {tes|ted} it last week and {fou|nd} three small bugs. Two of them are {alre|ady} fixed. The last one is on the {lo|gin} page. Could you {ch|eck/ase} it {be|fore} Friday? {Tha|nks}!',
    bs: [2.0, 2.1, 2.3, 2.6, 2.2, 2.3, 2.4, 1.8] },
  { id: 'p2', tr: 'it', b: 3.5, t: 'Yesterday\'s release went {smoo|thly}, {alth|ough} we had to roll back one feature {beca|use} it slowed down the search page. The team is {inves|tigating} the cause, and we {expe|ct} to ship a fix by Thursday. {Unt|il} then, the old search {wi|ll} stay in {pla|ce}.',
    bs: [3.4, 3.6, 3.1, 3.8, 3.3, 3.5, 3.0, 3.4] },
  { id: 'p3', tr: 'it', b: 4.6, t: 'The migration was {postp|oned} twice, {main|ly} because the vendor could not {guar|antee} backward {compat|ibility}. {Rat|her} than wait {indef|initely}, we decided to build a thin {adap|ter/tor} layer, which allows both systems to {coe|xist} until the legacy one is fully {decomm|issioned}.',
    bs: [4.3, 4.1, 4.6, 4.7, 4.4, 4.9, 4.5, 5.0, 5.2] },
  { id: 'q0', tr: 'gen', b: 1.5, t: 'Hi Sam! I\'m in London now. The {wea|ther} is cold, but the city {i|s} beautiful. Yesterday I {vis|ited} a big museum {an|d} walked by the river. Food here is {expe|nsive}, so I {us|ually} cook at home. I {mi|ss} you all. See you {ne|xt} week!',
    bs: [1.6, 0.9, 1.8, 0.9, 2.0, 2.0, 1.6, 1.2] },
  { id: 'q1', tr: 'gen', b: 2.6, t: 'Last summer my friend and I {deci|ded} to travel around Georgia by train. It was {chea|per} than flying, and we {wan|ted} to see the countryside. The trains were {sl|ow}, but nobody {comp|lained} because the views were {amaz|ing}. If you {ev|er} go there, try the bread {ba|ked} in clay ovens.',
    bs: [2.2, 2.6, 2.0, 2.2, 3.0, 2.5, 2.7, 3.2] },
  { id: 'q2', tr: 'gen', b: 3.7, t: 'Although working from home {sou|nds} ideal, many people find it {sur|prisingly} hard. Without a clear {bound|ary} between work and rest, the {work|ing} day tends to {stre|tch} into the evening. {Exp|erts} suggest keeping a {sep|arate} space for work and taking {reg|ular} breaks, ideally {outd|oors}.',
    bs: [3.3, 3.9, 4.1, 3.3, 4.0, 3.5, 3.6, 3.4, 4.2] },
  { id: 'q3', tr: 'gen', b: 4.7, t: 'Contrary to popular {bel|ief}, the brain does not {sim|ply} store memories like files on a {dis|k/c}. Each time we recall an {eve|nt}, we {rec|onstruct} it, which {expl|ains} why vivid memories can be {stri|kingly} inaccurate. This has {prof|ound} implications for the {relia|bility} of eyewitness testimony.',
    bs: [4.2, 4.0, 4.3, 3.8, 5.0, 4.4, 5.4, 5.0, 5.1] }
];

/* What would a fluent speaker say? The first option is the natural one; the page shuffles them. */
const SENIOR = [
  { id: 's1', tr: 'both', b: 1.0, c: 'Someone writes: "Thanks a lot for your help!" You reply:', o: ['You\'re welcome!', 'Please!', 'Nothing.', 'Nothing to thank.'], k: 'tone' },
  { id: 's12', tr: 'it', b: 1.4, c: 'At the stand-up the lead asks: "Any blockers?" You have none. You say:', o: ['No, all good.', 'No, I have not blocks.', 'Nothing blocks.', 'Not have.'], k: 'tone' },
  { id: 's2', tr: 'it', b: 1.6, c: 'Someone asks in Slack: "Can you join the call now?"', o: ['Sure, joining now.', 'Yes, I can to join.', 'Sure, I join now.', 'Yes, I am joining to the call.'], k: 'tone' },
  { id: 'gs1', tr: 'gen', b: 1.0, c: 'Someone asks: "How are you?" You answer:', o: ['Fine, thanks. And you?', 'Thank you, I am good health.', 'Yes, I am.', 'Normal.'], k: 'tone' },
  { id: 'gs2', tr: 'gen', b: 1.6, c: 'In a café, you order:', o: ['Could I have a coffee, please?', 'I want that you bring me a coffee.', 'Can you to make me a coffee, please?', 'Give me coffee.'], k: 'tone' },
  { id: 'gs3', tr: 'gen', b: 2.2, c: 'Your friend says: "I passed my driving test!" You say:', o: ['Congratulations! Well done!', 'Congratulate!', 'Good for him.', 'It\'s normal.'], k: 'tone' },
  { id: 's3', tr: 'both', b: 2.3, c: 'You didn\'t catch what someone said. Most natural:', o: ['Sorry, could you say that again?', 'Could you repeat me that one more time?', 'Sorry, what you said just now?', 'Say me again, please.'], k: 'tone' },
  { id: 'gs4', tr: 'gen', b: 2.8, c: 'You\'re late to meet a friend. You text:', o: ['Sorry, running ten minutes late. See you soon!', 'I will be late for ten minutes, please wait me there.', 'Sorry for lateness, I come after ten minutes.', 'Sorry, I am late on ten minutes.'], k: 'tone' },
  { id: 'gs8', tr: 'gen', b: 2.9, c: 'Which sentence sounds most natural?', o: ['She made a mistake in the form.', 'She did a mistake in the form.', 'She wrote a mistake in the form.', 'She took a mistake in the form.'], k: 'vocab' },
  { id: 's4', tr: 'it', b: 3.0, c: 'Interviewer: "Tell me about a time you disagreed with a teammate."', o: ['On my last project, a colleague and I disagreed about the database, so we compared both options and…', 'On my last project, I was disagree with a colleague about the database, so we have compared both options and…', 'In last project I and my colleague had different opinions for the database, and we compared both and…', 'Yes, I can tell about this situation. It was one disagreement with colleague about the database…'], k: 'interview' },
  { id: 'gs5', tr: 'gen', b: 3.3, c: 'Your landlord hasn\'t fixed the heating for a week. Most polite and clear:', o: ['Hi, just following up on the heating. Could someone come and fix it this week?', 'I am writing to inform you that heating is not working since one week. I wait for your answer.', 'Hello, why you didn\'t fix the heating? It is already one week and we are cold here.', 'The heating is still broken. Repair it.'], k: 'tone' },
  { id: 's5', tr: 'it', b: 3.4, c: 'You tell a client the release is late. Most professional:', o: ['Unfortunately, the release will be two days late. I\'ll send an update on Wednesday.', 'Unfortunately, the release delays for two days because of some problems. We will inform you later.', 'Sorry sorry, we are late again. I will write you when it will be ready, maybe on Wednesday.', 'The release is late. Wait two days.'], k: 'tone' },
  { id: 'gs6', tr: 'gen', b: 3.7, c: 'You want to turn down an invitation politely:', o: ['Thanks so much for inviting me! I\'m afraid I can\'t make it this time.', 'Thanks, but I don\'t want.', 'Sorry, I can\'t to come.', 'I refuse your invitation, thank you.'], k: 'tone' },
  { id: 's6', tr: 'it', b: 3.8, c: 'Your call clashes with something urgent. You write:', o: ['Something came up. Could we put our call off until Thursday?', 'Something came up. Could we put our call up until Thursday?', 'Something came up. Could we put our call on until Thursday?', 'Something came up. Could we put our call out until Thursday?'], k: 'vocab' },
  { id: 'gs7', tr: 'gen', b: 3.9, c: 'Something came up. You write to a friend:', o: ['Could we put our dinner off until Saturday?', 'Could we put our dinner up until Saturday?', 'Could we put our dinner on until Saturday?', 'Could we put our dinner out until Saturday?'], k: 'vocab' },
  { id: 's8', tr: 'it', b: 4.0, c: 'Which sentence sounds most natural?', o: ['We managed to meet the deadline despite the outage.', 'We managed to respect the deadline despite the outage.', 'We managed to achieve the deadline despite the outage.', 'We managed to complete the deadline despite the outage.'], k: 'vocab' },
  { id: 'gs9', tr: 'gen', b: 4.2, c: 'Which sentence sounds most natural?', o: ['I have a strong feeling that we\'re lost.', 'I have a big feeling that we\'re lost.', 'I have a heavy feeling that we\'re lost.', 'I have a tall feeling that we\'re lost.'], k: 'vocab' },
  { id: 's7', tr: 'it', b: 4.2, c: 'Your PR has waited three days for a review. You write to Sam:', o: ['Hi Sam, a gentle nudge on this PR when you have a moment. Happy to walk you through it.', 'Dear Sam, I am writing to remind you that you must review my PR, which is waiting already three days.', 'Sam, why you didn\'t review my PR?', 'Please review ASAP!!!'], k: 'tone' },
  { id: 's9', tr: 'it', b: 4.6, c: 'A stakeholder wants a new feature added this week. Most effective:', o: ['I see why it matters. That said, adding it now would put the release at risk. Could we plan it for the next sprint?', 'No, this is impossible, we don\'t have time.', 'I would like to inform you that your request cannot be done.', 'Maybe, I don\'t know, we will try, but probably no.'], k: 'tone' },
  { id: 'gs10', tr: 'gen', b: 4.6, c: 'A friend asks for honest feedback on a business idea with one big problem. Most tactful:', o: ['I really like the concept. The one thing I\'d look at closely is how you\'ll cover delivery costs.', 'Your idea is good but has big problem, which is costs, so I think it is better to not start it at all, sorry.', 'It\'s a bad idea, sorry.', 'Honestly, I think nobody will buy it.'], k: 'tone' },
  { id: 'gs11', tr: 'gen', b: 4.8, c: 'Which word fits? "Her apology seemed ___; she didn\'t really mean it."', o: ['insincere', 'unsincere', 'disincere', 'nonsincere'], k: 'vocab' },
  { id: 's10', tr: 'both', b: 5.0, c: 'Which word fits? "Her argument was so ___ that everyone agreed without changes."', o: ['compelling', 'compulsive', 'compulsory', 'complacent'], k: 'vocab' },
  { id: 's11', tr: 'both', b: 5.4, c: 'Which word fits? "His explanation was so ___ that nobody in the room could follow it."', o: ['convoluted', 'concise', 'candid', 'cogent'], k: 'vocab' }
];

/* Glorp: a made-up language. Tests how fast you find a pattern, not English. Same grammar in both tracks, different words. */
const GLORPS = {
  it: {
    ex: [['zun tolp', 'I fix'], ['vel sarpek', 'We found'], ['zun brak tolp', 'I fix the bug'], ['vel mabrak sarp', 'We find the bugs'], ['zun madosh tolpek', 'I fixed the tests']],
    q: [
      { p: ['How do you say "We fixed the bug"?', 'Как сказать «We fixed the bug»?'], o: ['vel brak tolpek', 'vel tolpek brak', 'vel mabrak tolpek', 'vel brak tolp'] },
      { p: ['How do you say "I found the tests"?', 'Как сказать «I found the tests»?'], o: ['zun madosh sarpek', 'zun sarpek madosh', 'zun dosh sarpek', 'zun madosh sarp'] },
      { p: ['What does "vel madosh sarp" mean?', 'Что значит «vel madosh sarp»?'], o: ['We find the tests', 'We found the tests', 'We find the test', 'The tests find us'] },
      { p: ['New word: "kesh" means "review". How do you say "I reviewed the bugs"?', 'Новое слово: «kesh» значит «review». Как сказать «I reviewed the bugs»?'], o: ['zun mabrak keshek', 'zun keshek mabrak', 'zun brak keshek', 'zun mabrak kesh'] }
    ]
  },
  gen: {
    ex: [['zun tolp', 'I send'], ['vel sarpek', 'We found'], ['zun brak tolp', 'I send the letter'], ['vel mabrak sarp', 'We find the letters'], ['zun madosh tolpek', 'I sent the photos']],
    q: [
      { p: ['How do you say "We sent the letter"?', 'Как сказать «We sent the letter»?'], o: ['vel brak tolpek', 'vel tolpek brak', 'vel mabrak tolpek', 'vel brak tolp'] },
      { p: ['How do you say "I found the photos"?', 'Как сказать «I found the photos»?'], o: ['zun madosh sarpek', 'zun sarpek madosh', 'zun dosh sarpek', 'zun madosh sarp'] },
      { p: ['What does "vel madosh sarp" mean?', 'Что значит «vel madosh sarp»?'], o: ['We find the photos', 'We found the photos', 'We find the photo', 'The photos find us'] },
      { p: ['New word: "kesh" means "write". How do you say "I wrote the letters"?', 'Новое слово: «kesh» значит «write». Как сказать «I wrote the letters»?'], o: ['zun mabrak keshek', 'zun keshek mabrak', 'zun brak keshek', 'zun mabrak kesh'] }
    ]
  }
};

/* Learning habits. g: good habit key, h: habit that holds people back. */
const HABITS = [
  { q: ['How do you review new words?', 'Как вы повторяете новые слова?'], o: [
    [['I reread my notes or the list', 'Перечитываю записи или список'], 'h', 'reread'],
    [['I cover the translation and try to recall', 'Закрываю перевод и вспоминаю'], 'g', 'retrieval'],
    [['Flashcards in an app', 'Карточки в приложении'], 'g', 'retrieval'],
    [['I don\'t really review', 'Особо не повторяю'], 'h', 'norevisit']] },
  { q: ['When do you practise English?', 'Когда вы занимаетесь английским?'], o: [
    [['A little, most days', 'Понемногу почти каждый день'], 'g', 'spacing'],
    [['One or two long sessions a week', 'Один-два раза в неделю, зато долго'], '', ''],
    [['Mostly right before I need it: a lesson, a call, a trip', 'В основном перед чем-то важным: уроком, созвоном, поездкой'], 'h', 'cram'],
    [['Only in lessons, or not at all', 'Только на уроках или вообще никак'], 'h', 'noreview']] },
  { q: ['On a call, you\'re not sure your sentence is right. You…', 'На созвоне вы не уверены, что фраза правильная. Вы…'], qg: ['In a conversation, you\'re not sure your sentence is right. You…', 'В разговоре вы не уверены, что фраза правильная. Вы…'], o: [
    [['Say it anyway and fix it if needed', 'Говорю как есть и поправляюсь по ходу'], 'g', 'output'],
    [['Stay quiet and let someone else talk', 'Молчу, пусть скажет кто-то другой'], 'h', 'avoid'],
    [['Write it in the chat instead', 'Пишу это в чат'], '', ''],
    [['Build it in Russian first, then translate', 'Сначала строю по-русски, потом перевожу'], 'h', 'translate']] },
  { q: ['Someone corrects your English. Afterwards you…', 'Вас поправили. Что дальше?'], o: [
    [['Note it and use the right form soon', 'Записываю и стараюсь поскорее использовать'], 'g', 'errorlog'],
    [['Feel awkward and avoid that phrase', 'Мне неловко, и я избегаю этой фразы'], 'h', 'avoid'],
    [['Say thanks and move on', 'Говорю спасибо и иду дальше'], 'h', 'forget'],
    [['Ask why it was wrong', 'Спрашиваю, почему так неправильно'], 'g', 'errorlog']] },
  { q: ['You see a useful new phrase at work. You…', 'На работе вам попалась полезная новая фраза. Вы…'], qg: ['You hear a useful new phrase in a series or a conversation. You…', 'В сериале или в разговоре вам попалась полезная фраза. Вы…'], o: [
    [['Save the whole phrase with its example', 'Сохраняю всю фразу с примером'], 'g', 'chunks'],
    [['Save the word and its translation', 'Сохраняю слово и перевод'], 'h', 'words'],
    [['Look it up and move on', 'Смотрю перевод и иду дальше'], 'h', 'nocapture'],
    [['Use it in a message the same day', 'Использую в сообщении в тот же день'], 'g', 'chunks']] },
  { q: ['Most of your English these days is…', 'Что вы сейчас в основном делаете на английском?'], o: [
    [['Watching or reading, and that\'s it', 'Смотрю или читаю, и всё'], 'h', 'passive'],
    [['Watching or reading, and saving phrases to reuse', 'Смотрю или читаю и сохраняю фразы, чтобы использовать'], 'g', 'noticing'],
    [['Talking or writing', 'Говорю или пишу'], 'g', 'output'],
    [['Not much, honestly', 'Честно, почти ничего'], 'h', 'noreview']] },
  { q: ['You need to write a tricky message in English. You…', 'Нужно написать непростое сообщение на английском. Вы…'], o: [
    [['Write it in Russian and paste it into a translator or AI', 'Пишу по-русски и вставляю в переводчик или ИИ'], 'h', 'offload'],
    [['Write it myself, then let AI check it and read the changes', 'Сначала пишу без подсказок, потом ИИ проверяет, и я читаю правки'], 'g', 'generate'],
    [['Write it myself and send it', 'Пишу без подсказок и отправляю'], '', ''],
    [['Ask someone else to write it', 'Прошу кого-то другого написать'], 'h', 'offload']] },
  { q: ['Do you know what exactly you\'re working on in English right now?', 'Вы знаете, над чем конкретно сейчас работаете в английском?'], o: [
    [['Yes, one or two specific things', 'Да, над одной-двумя конкретными вещами'], 'g', 'target'],
    [['Sort of: "improve my speaking"', 'Ну, в общем, «подтянуть разговорный»'], 'h', 'vague'],
    [['I follow the course or textbook', 'Иду по курсу или учебнику'], '', ''],
    [['Not really', 'Не особо'], 'h', 'vague']] },
  { q: ['On a call, someone talks fast and you lose the thread. You…', 'На созвоне кто-то говорит быстро, и вы теряете нить. Вы…'], qg: ['In a conversation, someone talks fast and you lose the thread. You…', 'В разговоре кто-то говорит быстро, и вы теряете нить. Вы…'], o: [
    [['Ask them to repeat or check what they meant', 'Прошу повторить или уточняю, что имелось в виду'], 'g', 'clarify'],
    [['Nod and hope it becomes clear', 'Киваю и надеюсь, что станет понятно'], 'h', 'pretend'],
    [['Ask someone privately afterwards', 'Потом спрашиваю кого-то наедине'], '', ''],
    [['Wait and hope it gets clearer later', 'Жду, вдруг потом станет понятнее'], 'h', 'pretend']] },
  { q: ['There\'s a chance to present your work to the whole team in English. You…', 'Можно рассказать о своей работе всей команде на английском. Вы…'], qg: ['There\'s a chance to speak English with a group, like a speaking club or a tour. You…', 'Можно поговорить по-английски в группе: в разговорном клубе или на экскурсии. Вы…'], o: [
    [['Volunteer, even if it\'s scary', 'Вызываюсь, даже если страшно'], 'g', 'wtc'],
    [['Do it only if someone asks me', 'Только если меня попросят'], '', ''],
    [['Let someone else do the talking', 'Пусть говорит кто-то другой'], 'h', 'avoid'],
    [['Find a reason not to go', 'Нахожу причину не идти'], 'h', 'avoid']] }
];

/* What each habit means. why: the evidence in one line. fix: one small change. */
const HABIT_INFO = {
  reread: { n: ['Rereading instead of remembering', 'Перечитываете, а не вспоминаете'], w: ['Rereading feels like work, but you remember far more when you try to recall (Roediger & Karpicke, 2006).', 'Кажется, что перечитывать полезно, но лучше запоминается то, что вы пытались вспомнить сами (Roediger & Karpicke, 2006).'], f: ['Cover the translation, say the phrase, then check.', 'Закройте перевод, скажите фразу, потом проверьте.'] },
  noreview: { n: ['No regular practice', 'Занимаетесь нерегулярно'], w: ['If you don\'t go back to new words, most are gone in a few days. One lesson a week won\'t save them.', 'Если к новым словам не возвращаться, большинство забудется за несколько дней. Одним уроком в неделю их не спасти.'], f: ['Ten minutes four days a week is better than one long evening.', 'Десять минут четыре раза в неделю лучше, чем один длинный вечер.'] },
  norevisit: { n: ['You don\'t go back to new words', 'Не возвращаетесь к новым словам'], w: ['Without review, most new words are gone in a few days.', 'Без повторения большинство новых слов забудется за несколько дней.'], f: ['Go back to a new word the next day, then once more a few days later.', 'Вернитесь к новому слову на следующий день, а потом ещё раз через несколько дней.'] },
  cram: { n: ['Cramming at the last minute', 'Зубрите в последний момент'], w: ['The same amount of practice stays with you longer if you spread it over several days (Cepeda et al., 2006).', 'Выученное держится дольше, если растянуть занятия на несколько дней (Cepeda et al., 2006).'], f: ['Take the time you already spend and split it into short daily sessions.', 'Возьмите то же время и разбейте его на короткие занятия каждый день.'] },
  avoid: { n: ['Going quiet when you\'re not sure', 'Молчите, когда не уверены'], w: ['You learn to speak by speaking and correcting yourself (Swain, 1985). Staying quiet feels safer, but then you don\'t practise.', 'Говорить учатся, когда говорят и поправляют себя (Swain, 1985). Молчать спокойнее, только практики тогда нет.'], f: ['Say it wrong, then correct yourself. That sounds natural.', 'Скажите как получится, потом поправьтесь. Это звучит естественно.'] },
  translate: { n: ['Building sentences in Russian first', 'Сначала строите фразу по-русски'], w: ['You do the work twice, and Russian grammar ends up in your English.', 'Работы вдвое больше, а русская грамматика переезжает в английский.'], f: ['Start from short English phrases you already know.', 'Начинайте с коротких английских фраз, которые уже знаете.'] },
  forget: { n: ['Corrections you don\'t keep', 'Пропускаете исправления мимо ушей'], w: ['A correction you never go back to is easy to lose. Use the right form soon and it has a chance to stick.', 'Если к исправлению не вернуться, его легко забыть. Используйте правильный вариант поскорее, тогда он закрепится.'], f: ['Write your mistakes down and use each fix within a day.', 'Записывайте свои ошибки и в течение дня используйте правильный вариант.'] },
  words: { n: ['Single words instead of phrases', 'Учите слова, а не фразы'], w: ['People who speak fluently use a lot of ready-made phrases (Boers & Lindstromberg, 2009).', 'Кто говорит свободно, тот во многом говорит готовыми фразами (Boers & Lindstromberg, 2009).'], f: ['Save "meet a deadline", not "deadline".', 'Сохраняйте «meet a deadline», а не «deadline».'] },
  nocapture: { n: ['Looking it up and moving on', 'Посмотрели перевод и забыли'], w: ['Look a word up once, and by tomorrow it\'s usually gone.', 'Слово, которое вы один раз посмотрели, к завтрашнему дню обычно забывается.'], f: ['Save one phrase a day, with the sentence you found it in.', 'Сохраняйте одну фразу в день вместе с предложением, где она встретилась.'] },
  passive: { n: ['Mostly watching and reading', 'В основном смотрите и читаете'], w: ['That teaches you to understand, but not to speak. It\'s how you end up with "I understand but can\'t say it".', 'Так вы учитесь понимать, но не говорить. Отсюда и «всё понимаю, а сказать не могу».'], f: ['Take three phrases from whatever you watch or read, and use them.', 'Берите по три фразы из того, что смотрите или читаете, и используйте их.'] },
  offload: { n: ['Someone else writes for you', 'За вас пишет кто-то другой'], w: ['What you come up with yourself stays with you better than what you\'re handed (Slamecka & Graf, 1978).', 'То, что придумали сами, запоминается лучше, чем то, что дали готовым (Slamecka & Graf, 1978).'], f: ['Write it yourself first. Then let AI check it, and read what it changed.', 'Сначала напишите сами. Потом дайте проверить ИИ и прочитайте, что он поменял.'] },
  pretend: { n: ['Nodding along when you\'re lost', 'Киваете, когда потеряли нить'], w: ['Asking again is a speaking skill too (Canale & Swain, 1980). If you just nod, nobody explains and you don\'t learn anything from it.', 'Переспросить — тоже навык (Canale & Swain, 1980). Если просто кивать, никто не объяснит, и вы ничему не научитесь.'], f: ['Learn three phrases: "Sorry, could you say that again?", "So you mean…?", "Just to check…"', 'Выучите три фразы: «Sorry, could you say that again?», «So you mean…?», «Just to check…»'] },
  vague: { n: ['Nothing specific to work on', 'Не выбрали, над чем работать'], w: ['People improve when they work on one narrow thing and get feedback (Ericsson et al., 1993). "More practice" is too vague.', 'Быстрее растут те, кто берёт одну узкую задачу и разбирается, что именно не так (Ericsson et al., 1993). «Больше практиковаться» — слишком размыто.'], f: ['Pick one thing for two weeks, like past simple vs present perfect.', 'Выберите что-то одно на две недели: например, разницу между past simple и present perfect.'] }
};
const GOOD_INFO = {
  retrieval: ['You test yourself instead of rereading', 'Вы вспоминаете, а не перечитываете'],
  spacing: ['You practise a little, often', 'Вы занимаетесь понемногу, но часто'],
  output: ['You speak even when you\'re not sure', 'Вы говорите, даже когда не уверены'],
  errorlog: ['You use your corrections', 'Вы не пропускаете исправления мимо ушей'],
  chunks: ['You learn whole phrases', 'Вы учите фразы целиком'],
  noticing: ['You notice phrases and save them', 'Вы замечаете фразы и сохраняете их'],
  generate: ['You write first, then check', 'Вы сначала пишете сами, потом проверяете'],
  target: ['You know what you\'re working on', 'Вы знаете, над чем работаете'],
  clarify: ['You ask when you lose the thread', 'Вы переспрашиваете, когда теряете нить'],
  wtc: ['You speak when you get the chance', 'Вы говорите, когда есть возможность']
};
const KIND = {
  past: ['Past simple', 'Past simple'], present: ['Present simple', 'Present simple'], basics: ['Agreement and word order', 'Согласование и порядок слов'],
  questions: ['Questions', 'Вопросы'], modals: ['Modal verbs (can, should)', 'Модальные глаголы (can, should)'], compare: ['Comparatives', 'Сравнительная степень'],
  prep: ['Prepositions', 'Предлоги'], usedto: ['Used to and be used to', 'Used to и be used to'], future: ['Future time clauses (when, if)', 'Придаточные времени (when, if)'],
  stative: ['State verbs (know, like)', 'Глаголы состояния (know, like)'], wish: ['Wish', 'Wish'], causative: ['Have something done', 'Have something done'],
  deduction: ['Must have, can\'t have', 'Must have, can\'t have'], reported: ['Reported questions', 'Косвенные вопросы'], inversion: ['Inversion (hardly, not until)', 'Инверсия (hardly, not until)'],
  patterns: ['Verb patterns (explain to, discuss, suggest -ing)', 'Управление глаголов (explain to, discuss, suggest -ing)'],
  perfect: ['Present perfect vs past simple', 'Present perfect и past simple'], falsefriends: ['False friends (actual, control, pass)', 'Ложные друзья (actual, control, pass)'],
  conditionals: ['Conditionals (if)', 'Условные предложения (if)'], nouns: ['Countable and uncountable nouns', 'Исчисляемые и неисчисляемые существительные'], passive: ['Passive voice', 'Пассивный залог'],
  linking: ['Linking words', 'Связки'], advanced: ['Advanced structures', 'Сложные конструкции'], tone: ['Tone and politeness', 'Тон и вежливость'],
  interview: ['Interview answers', 'Ответы на собеседовании'], vocab: ['Word choice and collocations', 'Выбор слов и сочетаемость'], spelling: ['Word building and spelling', 'Словообразование и написание']
};

/* No C2 here: the scale stops at C1 (see L). */
/* What each level means, after the CEFR global scale and self-assessment grid (Council of Europe), in everyday words.
   can: three things a person at this level can typically do. next: what the next level adds. */
const CANDOS = {
  it: {
    A1: { can: [['Introduce yourself and your role in a few words', 'Представиться и назвать свою роль парой фраз'], ['Understand short, familiar words in tickets and UI', 'Понимать короткие знакомые слова в тикетах и интерфейсе'], ['Write a very short status like "Done" or "In progress"', 'Написать очень короткий статус вроде «Done» или «In progress»']],
          next: ['Simple sentences about your day, your tasks and what you did yesterday', 'Простые предложения о своём дне, задачах и о том, что вы делали вчера'] },
    A2: { can: [['Write a simple Slack update about what you did', 'Написать простой апдейт в Slack о том, что сделали'], ['Follow a slow, clear explanation of a familiar task', 'Понять медленное и чёткое объяснение знакомой задачи'], ['Ask for help or ask someone to repeat', 'Попросить о помощи или переспросить']],
          next: ['Following a normal-speed stand-up and answering in full sentences', 'Понимать стендап в обычном темпе и отвечать полными фразами'] },
    B1: { can: [['Give a stand-up update and answer simple follow-ups', 'Рассказать на стендапе, что сделано, и ответить на простые вопросы'], ['Read documentation on familiar topics, with some lookups', 'Читать документацию по знакомым темам, иногда сверяясь со словарём'], ['Describe a bug, how to reproduce it and why it matters', 'Описать баг, как его воспроизвести и почему он важен']],
          next: ['Joining fast discussions and explaining your decisions in an interview', 'Участвовать в быстрых обсуждениях и объяснять свои решения на собеседовании'] },
    B2: { can: [['Take part in technical discussions and defend your view', 'Участвовать в технических обсуждениях и отстаивать свою позицию'], ['Pass most interview questions, though you simplify', 'Пройти большую часть собеседования, хоть и простыми словами'], ['Write clear PR descriptions and emails', 'Писать понятные описания PR и письма']],
          next: ['Speaking without simplifying or stopping to translate', 'Говорить, не упрощая и не переводя в уме'] },
    C1: { can: [['Lead meetings and handle disagreement diplomatically', 'Вести встречи и дипломатично спорить'], ['Explain complex trade-offs to non-technical people', 'Объяснять сложные технические решения людям не из IT'], ['Write persuasive proposals and reviews', 'Писать убедительные предложения и ревью']],
          next: ['Negotiating, joking and sounding like yourself, even under pressure', 'Вести переговоры, шутить и оставаться собой, даже когда нервничаете'] }
  },
  gen: {
    A1: { can: [['Introduce yourself and ask simple questions like "Where do you live?"', 'Представиться и задать простые вопросы вроде «Where do you live?»'], ['Understand familiar words and very simple sentences on signs and menus', 'Понимать знакомые слова и очень простые фразы на вывесках и в меню'], ['Fill in a simple form with your name, address and job', 'Заполнить простую анкету: имя, адрес, работа']],
          next: ['Talking about your day, your past and your plans in simple sentences', 'Рассказывать о своём дне, прошлом и планах простыми предложениями'] },
    A2: { can: [['Handle shops, cafés, hotels and transport', 'Справляться в магазине, кафе, отеле и транспорте'], ['Describe your family, your job and what you did last weekend', 'Рассказать о семье, работе и о том, как прошли выходные'], ['Write a short, simple message or note', 'Написать короткое простое сообщение или записку']],
          next: ['Keeping a conversation going on familiar topics without preparing', 'Поддерживать разговор на знакомые темы без подготовки'] },
    B1: { can: [['Deal with most situations when travelling', 'Справиться с большинством ситуаций в поездке'], ['Describe experiences, hopes and plans, and give reasons', 'Рассказать об опыте, планах и мечтах и объяснить причины'], ['Follow the main points of clear speech on familiar topics', 'Понимать главное в чёткой речи на знакомые темы']],
          next: ['Talking with native speakers easily and following films and the news', 'Свободно говорить с носителями и понимать фильмы и новости'] },
    B2: { can: [['Talk with native speakers so that it\'s easy for you and for them', 'Свободно общаться с носителями, чтобы было легко и вам, и им'], ['Explain your view on a topic, with the pros and cons', 'Объяснить свою точку зрения, с плюсами и минусами'], ['Follow most films, series and the news', 'Понимать большинство фильмов, сериалов и новостей']],
          next: ['Saying exactly what you mean without searching for words, and hearing what people don\'t say', 'Говорить ровно то, что хотите, не подбирая слова, и слышать подтекст'] },
    C1: { can: [['Speak fluently, hardly ever searching for a word', 'Говорить свободно, почти не подбирая слова'], ['Use English easily with friends, in your studies and at work', 'Свободно пользоваться английским с друзьями, в учёбе и на работе'], ['Understand long, difficult texts and read between the lines', 'Понимать длинные сложные тексты и читать между строк']],
          next: ['Small differences in meaning, without having to think about them', 'Чувствовать мелкие оттенки смысла, не задумываясь'] }
  }
};

/* Added Dec 19 after checking English File (Intermediate B1 puts articles, question tags and the third conditional
   in its syllabus) and Outcomes (Upper-Intermediate B2: should have, mixed and past conditionals, future perfect). */
BUGS.push(
  { id: 'g42', tr: 'gen', b: 2.0, t: 'I\'d like to be [[doctor]] one day.', f: 'a doctor', x: ['Jobs take a/an: be a doctor.', 'С профессией нужен артикль: be a doctor.'], k: 'articles' },
  { id: 'b31', tr: 'it', b: 2.0, t: 'She works as [[developer]] at a bank.', f: 'a developer', x: ['Jobs take a/an: as a developer.', 'С профессией нужен артикль: as a developer.'], k: 'articles' },
  { id: 'b32', tr: 'it', b: 2.8, t: 'We write most of our scripts in [[the Python]].', f: 'Python', x: ['Names of languages take no article: in Python.', 'Названия языков без артикля: in Python.'], k: 'articles' },
  { id: 'g43', tr: 'gen', b: 3.0, t: '[[The life]] is too short to worry about small things.', f: 'Life', x: ['Life in general takes no article.', 'Про жизнь в целом говорим без артикля: Life is…'], k: 'articles' },
  { id: 'g44', tr: 'gen', b: 3.1, t: 'You\'re coming tonight, [[isn\'t it]]?', f: 'aren\'t you', x: ['The tag repeats the subject and verb: you\'re … aren\'t you?', 'Хвостик повторяет подлежащее и глагол: you\'re … aren\'t you?'], k: 'tags' },
  { id: 'b33', tr: 'it', b: 3.1, t: 'You\'ve pushed the fix, [[isn\'t it]]?', f: 'haven\'t you', x: ['The tag repeats the subject and verb: you\'ve … haven\'t you?', 'Хвостик повторяет подлежащее и глагол: you\'ve … haven\'t you?'], k: 'tags' },
  { id: 'g45', tr: 'gen', b: 3.6, t: 'You [[should told]] me earlier!', f: 'should have told', x: ['Criticising the past: should have + past participle.', 'Упрекаем за прошлое: should have + V3.'], k: 'deduction' },
  /* Top level beyond inversion. Difficulty set by judgement, to be checked on real answers. */
  { id: 'a3', tr: 'both', b: 5.0, t: 'You needn\'t [[to have worried]]: it all went well.', f: 'have worried', also: ['needn\'t'], x: ['Needn\'t takes no to: needn\'t have worried.', 'После needn\'t нет to: needn\'t have worried.'], k: 'modals' },
  { id: 'b35', tr: 'it', b: 5.1, t: 'We were on the verge [[to roll]] back the release.', f: 'of rolling', x: ['On the verge of + -ing.', 'On the verge of + -ing.'], k: 'patterns' },
  { id: 'g46', tr: 'gen', b: 5.1, t: 'She was on the verge [[to cry]] when I called.', f: 'of crying', x: ['On the verge of + -ing.', 'On the verge of + -ing.'], k: 'patterns' },
  { id: 'b36', tr: 'it', b: 5.3, t: 'The team isn\'t averse [[of]] trying new tools.', f: 'to', x: ['Averse to something.', 'Averse to, а не of.'], k: 'prep' },
  { id: 'g47', tr: 'gen', b: 5.3, t: 'He isn\'t averse [[of]] taking risks.', f: 'to', x: ['Averse to something.', 'Averse to, а не of.'], k: 'prep' },
  { id: 'b37', tr: 'it', b: 5.5, t: 'Skipping the tests is tantamount [[with]] asking for an outage.', f: 'to', x: ['Tantamount to something.', 'Tantamount to, а не with.'], k: 'vocab' },
  { id: 'g48', tr: 'gen', b: 5.5, t: 'Staying silent was tantamount [[with]] lying.', f: 'to', x: ['Tantamount to something.', 'Tantamount to, а не with.'], k: 'vocab' },
  { id: 'b34', tr: 'it', b: 3.6, t: 'You [[should tested]] it before the release.', f: 'should have tested', x: ['Criticising the past: should have + past participle.', 'Упрекаем за прошлое: should have + V3.'], k: 'deduction' },
  /* Field questions for people outside IT: a few per field, mixed into the general set. */
  { id: 'fb1', tr: 'gen', fld: 'business', b: 2.0, t: 'Our team meeting [[start]] at ten every Monday.', f: 'starts', x: ['It takes -s in the present simple: the meeting starts.', 'В present simple с it нужно -s: the meeting starts.'], k: 'present' },
  { id: 'fb2', tr: 'gen', fld: 'business', b: 2.8, t: 'I\'m responsible [[of]] three teams.', f: 'for', x: ['Responsible for something.', 'Responsible for, а не of.'], k: 'prep' },
  { id: 'fb3', tr: 'gen', fld: 'business', b: 3.7, t: 'The report [[must finish]] by Friday.', f: 'must be finished', x: ['The report doesn\'t finish itself: passive, must be finished.', 'Отчёт сам себя не закончит: пассив, must be finished.'], k: 'passive' },
  { id: 'fb4', tr: 'gen', fld: 'business', b: 4.9, t: 'Not only [[we missed]] the target, but we also went over budget.', f: 'did we miss', x: ['Not only at the start flips the order: not only did we miss.', 'Not only в начале меняет порядок: not only did we miss.'], k: 'inversion' },
  { id: 'fs1', tr: 'gen', fld: 'sales', b: 1.9, t: 'This model is [[the most cheap]] in our range.', f: 'the cheapest', x: ['Short adjectives take -est: the cheapest.', 'Короткие прилагательные: the cheapest.'], k: 'compare' },
  { id: 'fs2', tr: 'gen', fld: 'sales', b: 2.9, t: 'The client [[said me]] the price was too high.', f: 'told me', x: ['Tell someone, say something: the client told me.', 'Tell someone, say something: the client told me.'], k: 'patterns' },
  { id: 'fs3', tr: 'gen', fld: 'sales', b: 4.0, t: 'By next June, I [[will work]] in sales for ten years.', f: 'will have worked (or will have been working)', x: ['Counting up to a future point: will have + past participle.', 'Считаем до момента в будущем: will have + V3.'], k: 'future' },
  { id: 'fs4', tr: 'gen', fld: 'sales', b: 5.0, t: 'Only after the demo [[the client agreed]] to sign.', f: 'did the client agree', x: ['Only after … at the start flips the order: did the client agree.', 'Only after … в начале меняет порядок: did the client agree.'], k: 'inversion' },
  { id: 'ff1', tr: 'gen', fld: 'finance', b: 2.1, t: 'How [[many]] money is left in the budget?', f: 'much', x: ['Money is uncountable: how much.', 'Money неисчисляемое: how much.'], k: 'nouns' },
  { id: 'ff2', tr: 'gen', fld: 'finance', b: 2.9, t: 'The invoice [[has been paid]] last week.', f: 'was paid', also: ['last', 'week'], x: ['Last week is finished time: past simple, was paid.', 'Last week — законченное время: was paid.'], k: 'perfect' },
  { id: 'ff3', tr: 'gen', fld: 'finance', b: 3.6, t: 'The contract [[should sign]] by both parties.', f: 'should be signed', x: ['The contract is signed by people: passive, should be signed.', 'Договор подписывают люди: пассив, should be signed.'], k: 'passive' },
  { id: 'ff4', tr: 'gen', fld: 'finance', b: 4.9, t: 'Under no circumstances [[you should share]] your password.', f: 'should you share', x: ['Under no circumstances at the start flips the order: should you share.', 'Under no circumstances в начале меняет порядок: should you share.'], k: 'inversion' },
  { id: 'fh1', tr: 'gen', fld: 'health', b: 1.2, t: 'The patient [[don\'t]] have a fever.', f: 'doesn\'t', x: ['He/she takes does: the patient doesn\'t.', 'С he/she нужен does: the patient doesn\'t.'], k: 'present' },
  { id: 'fh2', tr: 'gen', fld: 'health', b: 3.0, t: 'My back [[hurts]] since Monday.', f: 'has been hurting (or has hurt)', x: ['From a past point until now: present perfect.', 'С момента в прошлом до сейчас: present perfect.'], k: 'perfect' },
  { id: 'fh3', tr: 'gen', fld: 'health', b: 3.3, t: 'You\'d better [[to rest]] for a few days.', f: 'rest', x: ['Had better + verb without to.', 'Had better + глагол без to.'], k: 'modals' },
  { id: 'fh4', tr: 'gen', fld: 'health', b: 4.9, t: 'Rarely [[we see]] such a fast recovery.', f: 'do we see', x: ['Rarely at the start flips the order: rarely do we see.', 'Rarely в начале меняет порядок: rarely do we see.'], k: 'inversion' },
  { id: 'fe1', tr: 'gen', fld: 'edu', b: 1.8, t: 'The students [[was]] late again today.', f: 'were', x: ['Students is plural: were.', 'Students — множественное число: were.'], k: 'past' },
  { id: 'fe2', tr: 'gen', fld: 'edu', b: 2.6, t: 'Please [[make]] your homework for Monday.', f: 'do', x: ['You do homework.', 'Homework — do, а не make.'], k: 'vocab' },
  { id: 'fe3', tr: 'gen', fld: 'edu', b: 3.9, t: 'These essays need [[to mark]] by Friday.', f: 'to be marked (or marking)', x: ['The essays don\'t mark themselves: need to be marked.', 'Эссе сами себя не проверят: need to be marked.'], k: 'passive' },
  { id: 'fe4', tr: 'gen', fld: 'edu', b: 4.8, t: 'Were the class smaller, I [[can]] give more feedback.', f: 'could', x: ['Unreal present: were … , I could.', 'Нереальное настоящее: were … , I could.'], k: 'conditionals' },
  { id: 'fc1', tr: 'gen', fld: 'creative', b: 2.0, t: 'She took [[much]] photos at the wedding.', f: 'a lot of (or many)', x: ['Photos can be counted: many or a lot of.', 'Фото можно посчитать: many или a lot of.'], k: 'nouns' },
  { id: 'fc2', tr: 'gen', fld: 'creative', b: 2.9, t: 'I [[am drawing]] since I was a child.', f: 'have been drawing', x: ['From a past point until now: have been drawing.', 'С момента в прошлом до сейчас: have been drawing.'], k: 'perfect' },
  { id: 'fc3', tr: 'gen', fld: 'creative', b: 3.9, t: 'She had her website [[rebuild]] by a professional last year.', f: 'rebuilt', x: ['Have something done: had her website rebuilt.', 'Have something done: had her website rebuilt.'], k: 'causative' },
  { id: 'fc4', tr: 'gen', fld: 'creative', b: 5.2, t: 'Little [[she knew]] that the photo would go viral.', f: 'did she know', x: ['Little at the start flips the order: little did she know.', 'Little в начале меняет порядок: little did she know.'], k: 'inversion' },
  { id: 'ft1', tr: 'gen', fld: 'student', b: 1.2, t: 'I [[have]] twenty years old.', f: 'am', x: ['Age uses be: I am twenty.', 'Возраст — с be: I am twenty.'], k: 'basics' },
  { id: 'ft2', tr: 'gen', fld: 'student', b: 2.4, t: 'I\'m good [[in]] maths.', f: 'at', x: ['Good at something.', 'Good at, а не in.'], k: 'prep' },
  { id: 'ft3', tr: 'gen', fld: 'student', b: 3.3, t: 'I\'m thinking [[to apply]] for a master\'s.', f: 'about applying (or of applying)', x: ['Think about/of + -ing.', 'Think about/of + -ing.'], k: 'patterns' },
  { id: 'ft4', tr: 'gen', fld: 'student', b: 4.1, t: 'By the time I graduate, I [[will study]] English for ten years.', f: 'will have studied', x: ['Up to a future point: will have + past participle.', 'До момента в будущем: will have + V3.'], k: 'future' }
);
SENIOR.push(
  { id: 'fbs1', tr: 'gen', fld: 'business', b: 3.0, c: 'A meeting is running late. You say:', o: ['Let\'s wrap up here and pick this up tomorrow.', 'Let\'s finish the meeting now, because the time is out.', 'We must stop now, because the time is ended.', 'Close the meeting, please.'], k: 'tone' },
  { id: 'fbs2', tr: 'gen', fld: 'business', b: 4.4, c: 'A client complains about a delay. Most professional:', o: ['I completely understand your frustration. Here\'s what we\'re doing to fix it, and when you\'ll hear from us.', 'Sorry for the inconvenients. We will try to do better in the next time, and we hope on your understanding.', 'It is not our fault, the supplier was late.', 'Delays happen in every business.'], k: 'tone' },
  { id: 'fss1', tr: 'gen', fld: 'sales', b: 3.1, c: 'A customer asks for a discount you can\'t give. You say:', o: ['I\'m afraid I can\'t go lower on price, but I can include free delivery.', 'Unfortunately, I can\'t to give you a discount, but the delivery will be free for you.', 'No discount. Sorry.', 'Discount is impossible for you.'], k: 'tone' },
  { id: 'fss2', tr: 'gen', fld: 'sales', b: 4.5, c: 'Which line is most persuasive in a sales email?', o: ['Teams like yours usually cut their reporting time in half within a month.', 'Our product is very, very good and cheap.', 'You must buy our product because it is the best.', 'Maybe our product can be a little bit useful for you.'], k: 'tone' },
  { id: 'ffs1', tr: 'gen', fld: 'finance', b: 3.8, c: 'You need to say a figure is only a guess. Most natural:', o: ['This is only a rough estimate, so please treat it with caution.', 'This number is not exact, it is maybe wrong, so please don\'t trust to it so much.', 'This is approximately estimation.', 'Please don\'t believe this number.'], k: 'tone' },
  { id: 'ffs2', tr: 'gen', fld: 'finance', b: 4.2, c: 'Which word fits? "Please pay the ___ invoice by Friday."', o: ['outstanding', 'outgoing', 'outlying', 'outspoken'], k: 'vocab' },
  { id: 'fhs1', tr: 'gen', fld: 'health', b: 2.8, c: 'A patient looks worried before a test. You say:', o: ['Don\'t worry, it won\'t take long and it won\'t hurt.', 'Don\'t worry, it is not long and will be not painful.', 'Be calm, nothing bad.', 'You must not to worry.'], k: 'tone' },
  { id: 'fhs2', tr: 'gen', fld: 'health', b: 4.3, c: 'You need to share bad news gently. Most natural:', o: ['I\'m afraid the results aren\'t what we hoped for. Let\'s talk about the next steps together.', 'I must inform you that the results of your analysis are negative and bad, so you should prepare yourself.', 'Unfortunately you have bad results, sorry.', 'Your results are bad.'], k: 'tone' },
  { id: 'fes1', tr: 'gen', fld: 'edu', b: 3.0, c: 'A student gives a wrong answer. Most encouraging:', o: ['Good try! You\'re close. What about the second part?', 'No, wrong. Next.', 'This is mistake.', 'Not correct answer, think better.'], k: 'tone' },
  { id: 'fes2', tr: 'gen', fld: 'edu', b: 4.2, c: 'Which word fits? "Her feedback was ___: clear, specific and kind."', o: ['constructive', 'constrictive', 'construable', 'constructional'], k: 'vocab' },
  { id: 'fcs1', tr: 'gen', fld: 'creative', b: 3.0, c: 'A client asks for a change you think looks worse. Most professional:', o: ['Happy to try it. Can I also show you an option I think works better?', 'No, this will look ugly.', 'You don\'t understand design.', 'OK, but it\'s your fault if it looks bad.'], k: 'tone' },
  { id: 'fcs2', tr: 'gen', fld: 'creative', b: 5.0, c: 'Which word fits? "The colours are bold but never ___."', o: ['garish', 'gracious', 'grievous', 'garnished'], k: 'vocab' },
  { id: 'fts1', tr: 'gen', fld: 'student', b: 2.9, c: 'You email a teacher to ask for more time. Most appropriate:', o: ['Dear Dr Lee, could I possibly have two more days for the essay? I\'ve been ill this week.', 'Dear teacher, I need two more days for the essay because of reasons, so please wait me and don\'t be angry.', 'Hi! Give me two more days please.', 'I will send the essay later.'], k: 'tone' },
  { id: 'fts2', tr: 'gen', fld: 'student', b: 3.4, c: 'In a speaking exam, you need a moment to think. Most natural:', o: ['That\'s an interesting question. Let me think for a second.', 'It is interesting question, I must to think some seconds about it.', 'Hmm, one moment, ok, so, I will say now, wait a little please.', 'Wait. I think.'], k: 'tone' }
);
/* Re-levelled after the coursebook check: English File Intermediate (B1) and the Core Inventory teach the third conditional at B1;
   Outcomes Upper-Intermediate (B2) teaches mixed and past conditionals; suggest + -ing sits at B1+. */
[['g25', 3.4], ['b27', 3.4], ['g30', 4.3], ['b17', 3.6], ['g28', 3.6]].forEach(([id, b]) => { BUGS.find(x => x.id === id).b = b; });
/* Re-levelled 2026-12-22: in these the other three options have B1 mistakes in them or are plainly rude, so they can be
   ruled out at B1-B2 however polished the right one is. As C1 questions they lifted people who hadn't shown C1. */
[['s7', 3.6], ['s9', 3.8], ['gs6', 3.2], ['gs10', 3.9], ['fbs2', 3.7], ['fss2', 3.7], ['ffs1', 3.4], ['fhs2', 3.6]].forEach(([id, b]) => { SENIOR.find(x => x.id === id).b = b; });
GOALS.splice(3, 0, ['life', 'Everyday life and travel', 'Повседневная жизнь и путешествия', 'it']);
Object.assign(KIND, { articles: ['Articles (a, the, no article)', 'Артикли (a, the, без артикля)'], tags: ['Question tags', 'Разделительные вопросы'] });

{
const TELEGRAM = 'vitnyr', EMAIL = 'igor@vitnyrcoach.com';
const ROOT = document.documentElement;
/* ---------- text ---------- */
const T = {
  en: {
    next: 'Next', check: 'Check', kb: 'Your keyboard seems to be in Russian. Switch it to English.', skip: 'Not sure', prev: 'Back', back: 'Start again',
    s: { it: ['Warm-up', 'Word sprint', 'Real or fake?', 'Spot the bug', 'Corrupted message', 'Senior colleague', 'Glorp', 'Word sprint, check', 'Habits'],
         gen: ['Warm-up', 'Word sprint', 'Real or fake?', 'Spot the mistake', 'Corrupted message', 'Say it naturally', 'Glorp', 'Word sprint, check', 'Habits'] },
    of: 'of',
    ownL: 'Your goal, in a few words', ownPh: 'e.g. read research papers, talk to my partner\'s family', ownPlan: 'Lessons around your own goal: "{g}".',
    field: 'What do you do?', goal: 'What do you need English for?', goalP: 'Pick up to three.',
    self: 'When you need to use English, you…',
    studyH: 'Learn these six words. I\'ll check them later, without warning.',
    studyP: 'Tick any you already knew and I won\'t count them. A minute is enough.',
    knew: 'I knew this', studied: 'Got them',
    rfH: 'Is this a real English word?', rfP: 'Some of them are made up. Go with your gut, but calling everything real won\'t help your score.', yes: 'Real', no: 'Fake',
    predBH: { it: 'Next come six work messages with one mistake in each. How many will you catch?', gen: 'Next come six short sentences with one mistake in each. How many will you catch?' },
    predCH: 'Now one message with some letters missing. How many words will you get back?',
    bugH: 'Tap the mistake.', found: 'Found it.', missed: { it: 'The bug was here.', gen: 'The mistake was here.' }, fix: 'Fix',
    logH: 'Some letters got lost on the way. Type the missing ends.', logP: 'One dot is one missing letter.',
    senH: { it: 'What would a senior colleague say?', gen: 'What would a fluent speaker say?' },
    glH: 'A new team writes its notes in Glorp. Can you work it out?', glP: { it: 'Glorp isn\'t a real language. You just have to spot the pattern. The only English you need is "found", the past of "find".', gen: 'Glorp isn\'t a real language. You just have to spot the pattern. The only English you need is "found", "sent" and "wrote", the past of "find", "send" and "write".' },
    recH: 'Remember the six words from the start?', recP: 'Type the rest of each word. You get the first letter for free.',
    habH: 'Last part, how you learn. Pick what you really do, even if you know you shouldn\'t.',
    rLevel: 'Your English, roughly', sureH: 'How sure is this?',
    bar: 'The bar shows where you most likely are.',
    sureLow: 'It\'s a rough estimate from 12 minutes. A full exam could put you a level higher.',
    sureMid: 'It\'s a rough estimate from 12 minutes. A full exam could put you a level higher or lower.',
    sureTop: 'This is as high as the test goes, and it\'s still a rough estimate. It can\'t tell C1 from C2.',
    sureAll: ['It didn\'t hear you speak or check your listening. Those can be at a different level.', 'Use it to decide what to work on. For a CV or a visa you need a real exam.'],
    rMap: 'Your skills, side by side', rel: ['Looks weaker', 'About the same', 'Looks stronger'], rMapP: 'Each one is compared with your own overall result, not with other people. Some rest on just four questions, so take it as a hint.',
    even: { it: 'No clear gaps. Your vocabulary, accuracy, reading and tone at work all came out about the same.', gen: 'No clear gaps. Your vocabulary, accuracy, reading and phrasing all came out about the same.' }, evenP: 'It\'s a short test, so a small gap wouldn\'t show.', skills: { it: ['Vocabulary range', 'Accuracy', 'Reading flow', 'Tone at work'], gen: ['Vocabulary range', 'Accuracy', 'Reading flow', 'Natural phrasing'] },
    rPlateau: 'Your plateau habit', rStart: 'Where you are now', vocabNo: 'Couldn\'t measure it: you called too many made-up words real.',
    sticks: 'New words', pattern: 'Spotting patterns', calib: 'Guessing your score',
    rHold: 'What holds you back', rWork: 'What already works', fixIt: 'Try this',
    rBugs: 'Your mistakes, fixed', right: 'Right',
    rPlan: 'Where I\'d start', cta: 'Book a free 30-minute trial lesson',
    via: 'Opens Telegram', byMail: 'or by email', mailS: 'Free trial English lesson',
    ctaP: 'I\'ll listen to how you speak, which this test can\'t do, and we\'ll make a plan from there.',
    alt: ['Not ready for a lesson?', 'Send me a 60-second voice message in English', ', about your work or your day. I\'ll reply with the one habit I hear.'],
    tg: 'Message me on Telegram',                     again: 'Take the test again',
    how: 'How this test works',
    lv: { it: { A1: 'A1 is the very start. Begin with simple sentences about your work.', A2: 'At A2 you can manage short, familiar exchanges. Meetings and interviews in English are still hard.', B1: 'At B1 you follow work topics you know and get your point across, but it takes effort. Fast meetings and interviews come next.', B2: 'At B2 you can work in English on most topics. Next you get faster and more exact, and sound natural.', C1: 'From C1 up, English at work is comfortable. What\'s left is the fine stuff: tone, and talking under pressure.' },
         gen: { A1: 'A1 is the very start. Begin with simple sentences about your life.', A2: 'At A2 you can manage simple, familiar situations. Longer conversations are still hard.', B1: 'At B1 you get by in most everyday situations, but it takes effort. Talking faster and more freely comes next.', B2: 'At B2 you can talk about most things. Next you get more exact and sound natural.', C1: 'From C1 up, English is comfortable. What\'s left is the fine stuff: tone, idioms, and staying relaxed under pressure.' } },
    sub: { near: 'or close to it', pair: 'could be either', top: 'or above', about: 'about' },
    stick: ['Most of them stuck', 'Some of them stuck', 'Most of them slipped away', 'You knew most of the words, so I couldn\'t measure this'],
    patt: ['You got the whole pattern', 'You got most of it', 'This one was hard. More examples would help.'],
    cal: ['You guessed about right', 'You did better than you expected', 'You did worse than you expected'],
    selfHi: 'The test puts you lower than you put yourself. Maybe your speaking is ahead of your grammar, and the test can\'t hear you speak. We\'ll find out in the trial lesson.',
    selfLo: 'You may know more than you think: the test puts you higher than you put yourself. If speaking still feels hard, we\'ll find out why in the trial lesson.',
    noBugs: 'No mistakes. Nothing for me to fix.',
    left: 'about {m} min left', sure: 'Start again? You\'ll lose your answers so far.', share: 'Share my result', copied: 'Copied.',     nofind: 'I can\'t find it', stickD: 'You remembered {n} of {m} after {t} min. You studied them for {s} seconds.', pattD: '{n} of {m} right, and nobody told you the rules', rCan: { it: 'At work, people around {l} can usually', gen: 'People around {l} can usually' }, rAlso: 'People around {l} can also',
    both: 'Your answers fit both {a} and {b}, and the test can\'t pick one. Read the two lists and see which sounds more like you.', rNext: 'What comes next',
  },
  ru: {
    next: 'Дальше', check: 'Проверить', kb: 'Похоже, у вас русская раскладка. Переключите на английскую.', skip: 'Не знаю', prev: 'Назад', back: 'Начать заново',
    s: { it: ['Разминка', 'Словесный спринт', 'Есть такое слово?', 'Найдите баг', 'Битое сообщение', 'Ответ сеньора', 'Глорп', 'Словесный спринт: проверка', 'Привычки'],
         gen: ['Разминка', 'Словесный спринт', 'Есть такое слово?', 'Найдите ошибку', 'Битое сообщение', 'Естественные фразы', 'Глорп', 'Словесный спринт: проверка', 'Привычки'] },
    of: 'из',
    ownL: 'Ваша цель в двух словах', ownPh: 'например, читать научные статьи, общаться с семьёй партнёра', ownPlan: 'Занятия под вашу цель: «{g}».',
    field: 'Чем вы занимаетесь?', goal: 'Зачем вам английский?', goalP: 'Можно выбрать до трёх.',
    self: 'Когда нужно говорить по-английски, вы…',
    studyH: 'Запомните шесть слов. Проверю позже, без предупреждения.',
    studyP: 'Те, что уже знаете, отметьте — их я считать не буду. Хватит минуты.',
    knew: 'Уже знаю', studied: 'Готово',
    rfH: 'Есть такое слово в английском?', rfP: 'Часть слов выдумана. Доверьтесь чутью, но не отвечайте «Есть такое» на всё подряд: тест это заметит.', yes: 'Есть такое', no: 'Нет такого',
    predBH: { it: 'Дальше шесть рабочих сообщений, в каждом одна ошибка. Сколько найдёте?', gen: 'Дальше шесть коротких предложений, в каждом одна ошибка. Сколько найдёте?' },
    predCH: 'Теперь одно сообщение, где пропали буквы. Сколько слов восстановите?',
    bugH: 'Нажмите на ошибку.', found: 'Нашли.', missed: { it: 'Ошибка была здесь.', gen: 'Ошибка была здесь.' }, fix: 'Как правильно',
    logH: 'Часть букв потерялась по дороге. Допишите слова.', logP: 'Одна точка — одна пропущенная буква.',
    senH: { it: 'Как ответил бы сеньор?', gen: 'Как сказал бы тот, кто свободно говорит по-английски?' },
    glH: 'Новая команда ведёт заметки на глорпе. Разберётесь, как он устроен?', glP: { it: 'Глорп — выдуманный язык, тут главное — уловить закономерность. Из английского понадобится только found, прошедшее время от find.', gen: 'Глорп — выдуманный язык, тут главное — уловить закономерность. Из английского понадобятся только found, sent и wrote, прошедшее время от find, send и write.' },
    recH: 'Помните шесть слов из начала?', recP: 'Допишите каждое. Первую букву дарю.',
    habH: 'Последняя часть: как вы учитесь. Отвечайте как есть, а не как надо.',
    rLevel: 'Ваш английский, примерно', sureH: 'Насколько это точно?',
    bar: 'Полоса показывает, где вы скорее всего.',
    sureLow: 'Это грубая прикидка за 12 минут. Полноценный экзамен может показать на уровень выше.',
    sureMid: 'Это грубая прикидка за 12 минут. Полноценный экзамен может показать на уровень выше или ниже.',
    sureTop: 'Выше этот тест не измеряет, да и это лишь грубая прикидка. Отличить C1 от C2 он не может.',
    sureAll: ['Тест не слышал, как вы говорите, и не проверял понимание на слух. Там уровень может быть другим.', 'По результату удобно решать, над чем работать. Для резюме или визы нужен настоящий экзамен.'],
    rMap: 'Ваши навыки в сравнении', rel: ['Похоже, слабее', 'Примерно наравне', 'Похоже, сильнее'], rMapP: 'Каждый навык сравнивается с вашим же общим результатом, а не с другими людьми. На некоторые приходится всего четыре вопроса, так что это только подсказка.',
    even: { it: 'Явных перекосов нет. Словарный запас, точность, чтение и тон на работе примерно на одном уровне.', gen: 'Явных перекосов нет. Словарный запас, точность, чтение и естественность речи примерно на одном уровне.' }, evenP: 'Тест короткий, небольшую разницу он бы не заметил.', skills: { it: ['Словарный запас', 'Точность', 'Чтение', 'Тон на работе'], gen: ['Словарный запас', 'Точность', 'Чтение', 'Естественность'] },
    rPlateau: 'Почему вы застряли на плато', rStart: 'Где вы сейчас', vocabNo: 'Посчитать не получилось: вы приняли за настоящие слишком много выдуманных слов.',
    sticks: 'Новые слова', pattern: 'Закономерности', calib: 'Ваш прогноз',
    rHold: 'Что вас тормозит', rWork: 'Что уже получается', fixIt: 'Попробуйте',
    rBugs: 'Разбор ваших ошибок', right: 'Верно',
    rPlan: 'С чего бы я начал', cta: 'Бесплатное пробное занятие, 30 минут',
    via: 'Откроется Telegram', byMail: 'или по почте', mailS: 'Бесплатное пробное занятие по английскому',
    ctaP: 'Послушаю, как вы говорите (тест этого не умеет), и составим план.',
    alt: ['Не готовы к занятию?', 'Пришлите голосовое на минуту', ' — по-английски, о работе или о своём дне. Я скажу, какую привычку в нём слышу.'],
    tg: 'Написать мне в Telegram',                     again: 'Пройти тест ещё раз',
    how: 'Как устроен тест',
    lv: { it: { A1: 'A1 — это самое начало. Первым делом — простые фразы о своей работе.', A2: 'На A2 по силам короткий разговор на знакомую тему. Созвоны и собеседования пока даются тяжело.', B1: 'На B1 вы понимаете знакомые рабочие темы и можете объяснить, что хотели сказать, но пока это даётся с усилием. Дальше — быстрые созвоны и собеседования.', B2: 'На B2 по-английски можно обсудить почти любую рабочую тему. Дальше — говорить быстрее, точнее и естественнее.', C1: 'Начиная с C1 английским на работе пользуются свободно. Остаются тонкости: тон и уверенность в сложных разговорах.' },
         gen: { A1: 'A1 — это самое начало. Первым делом — простые фразы о своей жизни.', A2: 'На A2 по силам простые знакомые ситуации. Долгий разговор пока даётся тяжело.', B1: 'На B1 вы почти всегда справляетесь в быту, но пока это даётся с усилием. Дальше — говорить быстрее и свободнее.', B2: 'На B2 можно говорить почти на любую тему. Дальше — говорить точнее и естественнее.', C1: 'Начиная с C1 английским пользуются свободно. Остаются тонкости: тон, идиомы и спокойствие в сложных разговорах.' } },
    sub: { near: 'или около того', pair: 'любой из двух', top: 'или выше', about: 'примерно' },
    stick: ['Большинство запомнилось', 'Часть запомнилась', 'Большинство забылось', 'Вы знали почти все слова — измерить не получилось'],
    patt: ['Вы разгадали всё', 'Вы разгадали почти всё', 'Тут было непросто. С примерами было бы легче.'],
    cal: ['Вы почти угадали', 'Вышло лучше, чем вы ждали', 'Вышло хуже, чем вы ждали'],
    selfHi: 'Тест оценил вас ниже, чем вы себя. Возможно, говорите вы лучше, чем знаете грамматику, — но этого тест не слышит. Проверим на пробном занятии.',
    selfLo: 'Возможно, вы знаете больше, чем думаете: тест оценил вас выше, чем вы себя. Если говорить всё равно тяжело, на пробном занятии разберёмся почему.',
    noBugs: 'Ошибок нет. Исправлять нечего.',
    left: 'осталось около {m} мин', sure: 'Начать заново? Ответы пропадут.', share: 'Поделиться результатом', copied: 'Скопировано.',     nofind: 'Не вижу ошибку', stickD: 'Вспомнили {n} из {m} через {t} мин. Учили {s} сек.', pattD: '{n} из {m}, а правил вам никто не объяснял', rCan: { it: 'На работе люди с уровнем около {l} обычно могут', gen: 'Люди с уровнем около {l} обычно могут' }, rAlso: 'Люди с уровнем около {l} могут ещё и',
    both: 'Ваши ответы подходят и под {a}, и под {b}, а выбрать один уровень тест не может. Прочитайте оба списка и посмотрите, какой больше похож на вас.', rNext: 'Что дальше',
  }
};
const ARCH = {
  starter: [['The Beginner', 'You\'re still building the base, so it\'s too early to talk about a plateau. For now, just do a little every day.'], ['Новичок', 'Вы ещё собираете базу, про плато говорить рано. Пока просто занимайтесь понемногу каждый день.']],
  engineer: [['The Engineer', 'Your system works. To keep moving you need harder targets and some pressure, like speaking against the clock and getting feedback.'], ['Инженер', 'Ваша система работает. Чтобы расти дальше, нужны задачи посложнее и немного давления: например, говорить на время и потом разбирать, что получилось.']],
  silent: [['The Silent Expert', 'You know more than you say. Under pressure it just doesn\'t come out.'], ['Молчаливый эксперт', 'Вы знаете больше, чем говорите. Стоит разволноваться — и всё куда-то пропадает.']],
  collector: [['The Collector', 'A lot of English goes in and not much comes out. So you understand more than you can say.'], ['Коллекционер', 'Английского заходит много, а выходит мало. Поэтому понимаете вы больше, чем можете сказать.']],
  sprinter: [['The Sprinter', 'You study in bursts and forget in between. Shorter and more often would fix most of that.'], ['Спринтер', 'Вы занимаетесь рывками, а в перерывах всё забывается. Занимайтесь чаще и понемногу, и большая часть проблемы уйдёт.']],
  autopilot: [['The Autopilot', 'A translator, AI or a colleague writes for you, so they get the practice. Write it yourself first, then let them check it.'], ['Автопилот', 'За вас пишет переводчик, ИИ или коллега, и практика достаётся им. Сначала напишите сами, а они пусть проверяют.']],
  wanderer: [['The Wanderer', 'You practise, but you haven\'t picked what to work on. So it\'s hard to see if anything is changing.'], ['Странник', 'Вы занимаетесь, но не выбрали, над чем именно. Поэтому и не видно, меняется ли что-то.']]
};
const GROUP = { pretend: 'silent', passive: 'collector', nocapture: 'collector', words: 'collector', avoid: 'silent', translate: 'silent', reread: 'sprinter', noreview: 'sprinter', norevisit: 'sprinter', cram: 'sprinter', offload: 'autopilot', vague: 'wanderer', forget: 'wanderer' };
const GOALLINE = {
  interview: ['Mock interviews in English. We go through every answer.', 'Пробные собеседования на английском. Разбираем каждый ответ.'],
  meetings: ['Phrases for getting a word in, asking what someone meant and disagreeing on calls, until you don\'t have to think about them.', 'Фразы, чтобы вклиниться в разговор, переспросить и возразить на созвоне, — пока не начнут слетать с языка сами.'],
  writing: ['Slack messages, PRs and emails that people get the first time.', 'Сообщения в Slack, описания PR и письма, понятные с первого раза.'],
  move: ['English for the move: phone calls, paperwork, small talk.', 'Английский для переезда: звонки, документы, small talk.'],
  work: ['English for the job you have, using your own calls and emails.', 'Английский под вашу работу, на ваших же звонках и письмах.'],
  travel: ['Travel situations, until you can handle them without thinking.', 'Ситуации из поездок, пока не начнёте справляться не задумываясь.'],
  exam: ['Every part of the exam, one by one: how to approach it, then practice with feedback.', 'Каждая часть экзамена по очереди: сначала стратегия, потом практика с разбором.'],
  life: ['English for life outside work (trips, small talk, sorting things out), plus a bit of work English.', 'Английский для жизни (поездки, small talk, бытовые вопросы) и немного рабочего.'],
  talk: ['Conversations about things you care about. We fix what you say most often.', 'Разговоры на темы, которые вам интересны. Исправляем ошибки, которые вы делаете чаще всего.'],
  confidence: ['We talk until English stops feeling like an exam.', 'Разговариваем, пока английский не перестанет быть экзаменом.']
};
const LEVELLINE = [
  ['The grammar you need to start talking: present, past, questions.', 'Грамматика, без которой не заговорить: настоящее, прошедшее, вопросы.'],
  ['The mistakes that make you sound unsure. Start with the ones above.', 'Ошибки, из-за которых вы звучите неуверенно. Начните с тех, что выше.'],
  ['Speed. Answering without translating in your head first.', 'Скорость: отвечать сразу, не переводя в голове.'],
  ['Tone in difficult conversations: saying no, negotiating, giving feedback.', 'Тон в сложных разговорах: как возразить, договориться, дать фидбэк.']
];
const SKILLLINE = [
  ['Five new phrases a week from things you already read. Use each one once in a message of your own.', 'Пять новых фраз в неделю из того, что и так читаете. Каждую хотя бы раз используйте в своём сообщении.'],
  ['A short list of your own mistakes. Look through it once a week.', 'Короткий список своих ошибок. Просматривайте его раз в неделю.'],
  ['One short text a day, to the end, without a dictionary.', 'Один короткий текст в день, до конца и без словаря.'],
  ['Phrases from people whose English you like. Use them the same week.', 'Фразы людей, чей английский вам нравится. Используйте их на той же неделе.']
];
/* A habit the result names, or the type over it, can say the opposite of a good point: they come from different questions.
   The habit or the type stays, and the good point is left out. */
const AGAINST = { output: ['avoid', 'silent'], wtc: ['avoid', 'silent'], noticing: ['nocapture', 'words'], target: ['wanderer'] };
const PRIORITY = ['avoid', 'pretend', 'offload', 'passive', 'noreview', 'norevisit', 'forget', 'reread', 'cram', 'translate', 'words', 'nocapture', 'vague'];
/* The scale stops at C1, which here means "C1 or above" (2026-12-22): each track has two mistakes to find at C2 and no phrasing
   question, and nothing here is speaking or listening, so the test can't tell the two apart. */
const L = ['A1', 'A2', 'B1', 'B2', 'C1'];
const TOP = L.length - 1;
/* ---------- state ---------- */
const KEY = 'vitnyr-test-v2';
const fresh = () => ({ v: 2, sc: 'intro', field: '', goals: [], self: 0, known: {}, rf: {}, rfOrder: [],
  predB: null, bugs: [], bugCur: '', bugTap: null, predC: null, log: '', logAns: {}, logDone: false, sen: [], senCur: '', glorp: {}, recAns: {}, recDone: false, studyT: 0, studyMs: 0, hab: {}, hi: 0, t0: Date.now() });
let S;
function hash(s) { let h = 2166136261; for (const c of String(s)) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return h >>> 0; }
function shuffle(a, seed) { a = a.slice(); let x = hash(seed) || 1; for (let i = a.length - 1; i > 0; i--) { x = Math.imul(x ^ (x >>> 15), 2246822519) >>> 0; const j = x % (i + 1); [a[i], a[j]] = [a[j], a[i]]; } return a; }
const lang = () => (ROOT.getAttribute('data-lang') === 'ru' ? 'ru' : 'en');   // the site's switch decides (theme.js)
const t = () => T[lang()];
/* Track: people in or moving into IT get the IT set; everyone else gets the general set with no tech content. */
/* An IT person who picks everyday life and no work goal gets the general set for most things, with 20% IT questions mixed in. */
const WORKGOALS = ['interview', 'meetings', 'writing'];
const MIX = () => S.field === 'it' && S.goals.includes('life') && !S.goals.some(g => WORKGOALS.includes(g));
const TRK = () => (S.field !== 'it' || MIX() ? 'gen' : 'it');
/* The goals on offer follow the field, not the track: picking "everyday life" changes the track, and must not change the list under it. */
const MAXGOALS = 3;
const goalsOn = () => GOALS.filter(g => g[3] === 'both' || g[3] === (S.field === 'it' ? 'it' : 'gen'));
const keepGoals = () => { S.goals = S.goals.filter(x => goalsOn().some(g => g[0] === x)); };
const inTrack = (x, trk = TRK()) => (!x.tr || x.tr === 'both' || x.tr === trk) && (!x.fld || x.fld === S.field);
const WSET = () => TRK() + (S.self && S.self <= 2 ? 'Low' : S.self >= 5 ? 'High' : '');
const SP = () => SPRINTS[WSET()], RC = () => RECALLS[WSET()], GL = () => GLORPS[TRK()];
const tt = key => { const v = t()[key]; return v && typeof v === 'object' && !Array.isArray(v) && v.it ? v[TRK()] : v; };
const li = () => (lang() === 'ru' ? 1 : 0);
const raw = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
/* For anything shown: curly quotes and apostrophes, as on the rest of the site. What the reader types keeps its own (raw). */
const esc = s => raw(glue(String(s).replace(/"([^"]*)"/g, '“$1”').replace(/'/g, '’')));
/* The build's rule for Russian line breaks (no_stranded_words in tools/build/site.py), for words written here: в, и, с stay
   with the next word and a dash with the one before. No lookbehind: before 16.4 Safari would refuse the whole file. */
const glue = s => s.replace(/(^|[^\wа-яё-])((?:[а-яё]\s+)+)(?=\S)/gi, (m, before, words) => before + words.replace(/\s+/g, '\u00a0')).replace(/(\S)\s+(?=[—–](?:\s|$))/g, '$1\u00a0');
const blank = s => esc(s).replace('___', '<span class="gap">&nbsp;</span>');
/* ---------- measurement ---------- */
const GRID = []; for (let x = 0; x <= 7.0001; x += 0.05) GRID.push(x);
/* The chance of a right answer. b is an estimate and people slip, so one answer moves the level less than it could:
   SLOPE is gentler than the textbook 1.7, and nobody is sure to get even an easy one (SLIP). */
const SLOPE = 1.4, SLIP = 0.97;
const P = (th, b, c) => c + (SLIP - c) / (1 + Math.exp(-SLOPE * (th - b)));
function post(obs, mu, sd) {
  const w = GRID.map(th => { let p = Math.exp(-0.5 * ((th - mu) / sd) ** 2); for (const o of obs) { const q = P(th, o.b, o.c); p *= (o.ok ? q : 1 - q) ** (o.w || 1); } return p; });
  const z = w.reduce((a, b) => a + b, 0) || 1;
  const mean = GRID.reduce((a, th, i) => a + th * w[i], 0) / z;
  const sd2 = Math.sqrt(GRID.reduce((a, th, i) => a + (th - mean) ** 2 * w[i], 0) / z);
  let acc = 0, lo = GRID[0], hi = GRID[GRID.length - 1], gotLo = false;
  for (let i = 0; i < GRID.length; i++) { acc += w[i] / z; if (!gotLo && acc >= 0.1) { lo = GRID[i]; gotLo = true; } if (acc >= 0.9) { hi = GRID[i]; break; } }
  const at = L.map(() => 0); GRID.forEach((th, i) => { at[levelOf(th).i] += w[i] / z; });   // how likely each level is
  return { mean, sd: sd2, lo, hi, at };   // lo to hi holds 80%
}
function vocab() {
  // LexTALE-style score for the record, and a level from the real words, corrected for saying "real" to fakes.
  let real = 0, realYes = 0, fake = 0, fakeNo = 0; const obs = [];
  RF.forEach((r, i) => { if (!(i in S.rf)) return; if (r[1]) { real++; if (S.rf[i]) realYes++; obs.push({ b: r[2], ok: !!S.rf[i] }); } else { fake++; if (!S.rf[i]) fakeNo++; } });
  if (!real || !fake) return { score: 0, th: S.self || 3, fa: 0, ok: false, obs: [] };
  const score = 50 * (realYes / real + fakeNo / fake);
  const fa = 1 - fakeNo / fake; const c = Math.min(0.97, 0.03 + fa * 0.97); // the more fakes someone calls real, the less each "real" tells us
  const words = obs.map(o => ({ ...o, c }));
  const th = post(words, 3.2, 1.4).mean - fa * 1.2;
  const top = Math.max(...obs.map(o => o.b)) + 0.8; // can't claim much beyond the hardest word shown
  return { score, fa, obs: words, ok: fa < 0.5, th: Math.min(top, 6.2, Math.max(0.8, th)) };
}
/* Real or fake: real words within about two levels of the self-rating (at least 16), plus half as many fakes, like LexTALE's 2:1. */
function pickRF() {
  const me = S.self || 3; const real = RF.map((r, i) => [r, i]).filter(x => x[0][1]);
  let win = real.filter(x => Math.abs(x[0][2] - me) <= 2.2);
  if (win.length < 16) win = real.slice().sort((a, b) => Math.abs(a[0][2] - me) - Math.abs(b[0][2] - me)).slice(0, 16);
  const fakes = shuffle(RF.map((r, i) => i).filter(i => !RF[i][1]), S.t0 + 'f').slice(0, Math.ceil(win.length / 2));
  return shuffle([...win.map(x => x[1]), ...fakes], S.t0 + 'rf');
}
/* A lucky tap: half the share of the words that count as right, since not everyone who is lost taps at random. */
function bugObs() { return S.bugs.map(x => { const b = BUGS.find(b => b.id === x.id), w = words(b); return { b: b.b, c: 0.02 + 0.5 * w.filter(y => y.ok).length / w.length, ok: x.ok }; }); }
/* The gaps share one text: someone who follows it gets most of them. Together they count as half as many questions (w). */
function logObs() { const p = LOGS.find(l => l.id === S.log); if (!p || !S.logDone) return []; return gaps(p).map((g, i) => ({ b: p.bs[i], c: 0.02, w: 0.5, ok: !!S.logAns[i]?.ok })); }
function senObs() { return S.sen.map(x => ({ b: SENIOR.find(s => s.id === x.id).b, c: 0.25, ok: x.ok })); }
function prior() { const v = vocab(); return S.self ? 0.65 * v.th + 0.35 * S.self : v.th; }
function overall() { return post([...bugObs(), ...logObs(), ...senObs()], prior(), 1.15); }
function levelOf(th) { const i = Math.min(TOP, Math.max(0, Math.round(th) - 1)); return { i, frac: th - (i + 1) }; }
/* The level as it is shown: on its own only when it is clearly the likeliest, otherwise with the nearer neighbour (B1–B2).
   Which of the two is never said: the likelier one is right little more than half the time (BUILD-NOTES.md, 2026-12-22). */
function shown(o) {
  const lv = levelOf(o.mean), near = lv.i + (lv.frac < 0 ? -1 : 1);
  return o.at[lv.i] >= 0.65 || !L[near] ? [lv.i] : [Math.min(lv.i, near), Math.max(lv.i, near)];
}
/* The words of a mistake question as the reader taps them. bug: part of the mistake; ok: any tap that counts as finding it. */
function words(b) {
  const out = []; b.t.split(/(\[\[.*?\]\])/).forEach(seg => {
    const bug = seg.startsWith('[[') ? 1 : 0;
    (bug ? seg.slice(2, -2) : seg).split(' ').filter(Boolean).forEach(w => { if (!bug && out.length && /^[.,;:?!]+$/.test(w)) { out[out.length - 1].w += w; return; } out.push({ w, bug, ok: bug || (b.also || []).includes(w.replace(/[.,;:?!]+$/, '')) ? 1 : 0 }); }); });
  return out;
}
/* Adaptive choice. The first question sits a little below where the self-rating and vocabulary point, so people start with a win.
   After that the target is the running estimate, nudged up after a right answer and down after a wrong one,
   so someone who keeps getting it right climbs fast and someone who struggles drops to their level. */
function target(hist, bank) {
  if (!hist.length) return (S.self ? 0.6 * S.self + 0.4 * vocab().th : vocab().th) - 0.4;
  const last = hist[hist.length - 1]; const lb = bank.find(x => x.id === last.id).b;
  let t = overall().mean;
  if (last.ok) t = Math.max(t, lb + 0.35); else t = Math.min(t, lb - 0.45);
  return Math.min(lb + 1.2, Math.max(lb - 1.4, t));
}
function pick(bank, hist, seed, avoidKind, slots) {
  const used = new Set(hist.map(x => x.id)); const tg = target(hist, bank);
  const lastKind = avoidKind && hist.length ? bank.find(x => x.id === hist[hist.length - 1].id).k : '';
  const special = slots.includes(hist.length);
  // Special slots: an IT question for the 80/20 everyday mix, or a question from the person's own field.
  const ok = x => MIX() && special ? inTrack(x, 'it') && x.tr !== 'both' : inTrack(x);
  let pool = bank.filter(x => ok(x) && !used.has(x.id) && x.k !== lastKind);
  if (special && !MIX()) { const f = pool.filter(x => x.fld && Math.abs(x.b - tg) <= 1.2); if (f.length) pool = f; }
  if (!pool.length) pool = bank.filter(x => inTrack(x) && !used.has(x.id));
  pool.sort((a, b) => Math.abs(a.b - tg) - Math.abs(b.b - tg));
  return pool[(hash(S.t0 + seed + hist.length) % 2) % Math.max(1, Math.min(2, pool.length))].id;
}
function nextBug() { return pick(BUGS, S.bugs, ':b', true, MIX() ? [2] : [1, 4]); }
function nextSen() { return pick(SENIOR, S.sen, ':s', false, MIX() ? [2] : [1]); }
function pickLog() {
  if (!S.log) { const m = overall().mean; const ps = LOGS.filter(x => inTrack(x)).sort((a, b) => Math.abs(a.b - m + 0.2) - Math.abs(b.b - m + 0.2)); S.log = ps[0].id; }
  return LOGS.find(l => l.id === S.log);
}
function gaps(p) { return gapsOf(p.t); }
function gapsOf(txt) { const out = []; txt.replace(/\{([^|}]*)\|([^}]*)\}/g, (m, pre, rest) => { const alts = rest.split('/'); out.push({ pre, alts, n: alts[0].length }); return m; }); return out; }
/* ---------- flow ---------- */
const FLOW = ['intro', 'role', 'self', 'study', 'rf', 'predB', 'bug', 'predC', 'log', 'sen', 'glorp', 'recall', 'hab', 'result'];
const SECTION = { role: 0, self: 0, study: 1, rf: 2, predB: 3, bug: 3, predC: 4, log: 4, sen: 5, glorp: 6, recall: 7, hab: 8 };
/* After every answer the page ignores taps for a moment, so a double-click can't answer the next question too. */
let lock = 0;
const hold = () => { lock = Date.now() + 400; };
function go(sc) { S.sc = sc; hold(); save(); render(true); toTop(); }
/* main.js's smooth scroll would carry on from where it was, so it is told too. */
function toTop() { if (window.__lenis) window.__lenis.scrollTo(0, { immediate: true, force: true }); else scrollTo({ top: 0, behavior: 'instant' }); }
function advance() { go(FLOW[FLOW.indexOf(S.sc) + 1]); if (S.sc === 'result') document.dispatchEvent(new CustomEvent('vitnyr:finished')); }
/* One step back, only where the right answer hasn't been shown yet. */
function canUndo() {
  return { self: true, study: true, rf: Object.keys(S.rf).length > 0, predB: true, sen: S.sen.length > 0, glorp: true, hab: S.hi > 0 }[S.sc] || false;
}
function undo() {
  if (!canUndo()) return;
  if (S.sc === 'self') return go('role');
  if (S.sc === 'study') { S.studyT = 0; S.known = {}; return go('self'); }
  if (S.sc === 'rf' || S.sc === 'predB') { delete S.rf[S.rfOrder[Object.keys(S.rf).length - 1]]; return go('rf'); }
  if (S.sc === 'sen' || S.sc === 'glorp') { S.senCur = S.sen.pop().id; return go('sen'); }
  if (S.sc === 'hab') { S.hi--; delete S.hab[S.hi]; return go('hab'); }
}
function progress() {
  const u = { role: 1, self: 1, study: 2, rf: 6, predB: .5, bug: 6, predC: .5, log: 3, sen: 4, glorp: 3, recall: 3, hab: 9 };
  const tot = Object.values(u).reduce((a, b) => a + b, 0);
  let done = 0; for (const k of FLOW) { if (k === S.sc) break; done += u[k] || 0; }
  const part = { rf: Object.keys(S.rf).length / (S.rfOrder.length || 24), bug: S.bugs.length / 6, sen: S.sen.length / 4, hab: S.hi / HABITS.length }[S.sc] || 0;
  return Math.min(1, (done + part * (u[S.sc] || 0)) / tot);
}
/* ---------- rendering ---------- */
const $ = id => document.getElementById(id);
const ARROW = '<svg aria-hidden="true" viewBox="0 0 26 8"><path d="M0 4h23M19 1l4 3-4 3" fill="none" stroke="currentColor" stroke-width="1"/></svg>';
function head() {
  const n = SECTION[S.sc];
  return `<div class="tbar" aria-hidden="true"><span style="width:${(progress() * 100).toFixed(1)}%"></span></div>
  <p class="label tstep"><span>${n + 1} ${t().of} 9 · ${esc(tt('s')[n])}</span><span>${esc(t().left.replace('{m}', Math.max(1, Math.round(12 * (1 - progress())))))}</span></p>`;
}
function choices(name, opts, seed, sel) {
  const order = shuffle(opts.map((o, i) => i), seed);
  return `<div class="opts${/^(sen|gl)/.test(name) ? ' opts--mono' : ''}">${order.map((i, k) => `<button class="opt${sel === i ? ' on' : ''}" ${sel === undefined ? '' : `aria-pressed="${sel === i}" `}data-${name}="${i}"><b>${k + 1}</b><span>${opts[i]}</span></button>`).join('')}</div>`;
}
const SCREENS = {
  intro() { return INTRO; },
  role() {
    return head() + `<h2 id="fieldH">${esc(t().field)}</h2><div class="chips" role="group" aria-labelledby="fieldH">${FIELDS.map(f => `<button class="chip${S.field === f[0] ? ' on' : ''}" aria-pressed="${S.field === f[0]}" data-field="${f[0]}">${esc(f[1 + li()])}</button>`).join('')}</div>
    ${S.field ? `<h2 class="mt" id="goalH">${esc(t().goal)}</h2><p class="muted small" id="goalP">${esc(t().goalP)}</p><div class="chips" role="group" aria-labelledby="goalH" aria-describedby="goalP">${goalsOn().map(g => { const on = S.goals.includes(g[0]); return `<button class="chip${on ? ' on' : ''}" aria-pressed="${on}" data-goal="${g[0]}" ${!on && S.goals.length >= MAXGOALS ? 'disabled' : ''}>${esc(g[1 + li()])}</button>`; }).join('')}</div>
    ${S.goals.includes('own') ? `<label class="own">${esc(t().ownL)}<input id="goalOwn" maxlength="120" value="${raw(S.goalOwn || '')}" placeholder="${esc(t().ownPh)}"></label>` : ''}` : ''}
    <button class="page-cta go" id="nx" ${roleDone() ? '' : 'disabled'}>${esc(t().next)}</button>`;
  },
  self() {
    return head() + `<h2>${esc(t().self)}</h2><div class="opts">${SELF.map((s, k) => `<button class="opt${S.self === s[0] ? ' on' : ''}" data-self="${s[0]}"><b>${k + 1}</b><span>${esc(s[1 + li()])}</span></button>`).join('')}</div>`;
  },
  study() {
    if (!S.studyT) S.studyT = Date.now();
    return head() + `<h2>${esc(t().studyH)}</h2><p class="muted">${esc(t().studyP)}</p>
    <div class="cards">${SP().map((w, i) => `<article class="card"><h3>${esc(w.w)}</h3><p>${esc(w.d[li()])}</p><p class="ex">${esc(w.e)}</p>
    <label class="knew"><input type="checkbox" id="kn${i}" data-kn="${i}" ${S.known[i] ? 'checked' : ''}> ${esc(t().knew)}</label></article>`).join('')}</div>
    <button class="page-cta go" id="nx">${esc(t().studied)}</button>`;
  },
  rf() {
    if (!S.rfOrder.length) S.rfOrder = pickRF();
    const n = Object.keys(S.rf).length; const i = S.rfOrder[n];
    return head() + `<h2>${esc(t().rfH)}</h2><p class="muted">${esc(t().rfP)}</p>
    <div class="word">${esc(RF[i][0])}</div>
    <div class="yn"><button class="opt no" data-rf="0">← ${esc(t().no)}</button><button class="opt yes" data-rf="1">${esc(t().yes)} →</button></div>
    <p class="tcount">${n + 1} / ${S.rfOrder.length}</p>`;
  },
  predB() { return head() + predict(tt('predBH'), 6, 'predB'); },
  predC() { return head() + predict(t().predCH, gaps(pickLog()).length, 'predC'); },
  bug() {
    if (!S.bugCur) S.bugCur = nextBug();
    const b = BUGS.find(x => x.id === S.bugCur); const tapped = S.bugTap;
    const toks = words(b); // Each word is its own button, so spacing never shows which words belong to the mistake.
    const hit = tapped !== null && tapped >= 0 && !!toks[tapped]?.ok;
    const html = toks.map((x, i) => { let cls = 'tok'; if (tapped !== null) { if (tapped === i) cls += x.ok ? ' good' : ' bad'; else if (x.bug) cls += hit ? ' good' : ' miss'; } return `<button class="${cls}" data-tok="${i}" data-bug="${x.ok}" ${tapped !== null ? 'disabled' : ''}>${esc(x.w)}</button>`; }).join(' ');
    let fb = '';
    if (tapped !== null) { const ok = hit; fb = `<div class="fb ${ok ? 'ok' : ''}"><p><b>${esc(ok ? t().found : tt('missed'))}</b> ${esc(t().fix)}: <b>${esc(fixOf(b))}</b>. ${esc(b.x[li()])}</p></div><button class="page-cta go" id="nx">${esc(t().next)}</button>`; }
    return head() + `<h2>${esc(t().bugH)}</h2><p class="tcount">${S.bugs.length + (tapped !== null ? 0 : 1)} / 6</p><div class="msg">${html}</div>${fb || `<button class="tlink" id="nofind">${esc(t().nofind)}</button>`}`;
  },
  log() {
    const p = pickLog(); const html = gapHTML(p.t, 'g', S.logAns, S.logDone, 0);
    return head() + `<h2>${esc(t().logH)}</h2><p class="muted">${esc(t().logP)}</p><div class="msg log">${html}</div><p id="kb" class="fmsg" role="status"></p>
    <button class="page-cta go" id="${S.logDone ? 'nx' : 'chk'}">${esc(S.logDone ? t().next : t().check)}</button>`;
  },
  sen() {
    if (!S.senCur) S.senCur = nextSen();
    const s = SENIOR.find(x => x.id === S.senCur);
    return head() + `<h2>${esc(tt('senH'))}</h2><p class="tcount">${S.sen.length + 1} / 4</p><p class="ctx">${esc(s.c)}</p>${choices('sen', s.o.map(esc), s.id)}
    <button class="tlink" data-sen="-1">${esc(t().skip)}</button>`;
  },
  glorp() {
    return head() + `<h2>${esc(t().glH)}</h2><p class="muted">${esc(tt('glP'))}</p>
    <table class="gl"><tbody>${GL().ex.map(e => `<tr><td lang="x-glorp">${esc(e[0])}</td><td>${esc(e[1])}</td></tr>`).join('')}</tbody></table>
    ${GL().q.map((q, qi) => `<h3 class="mt">${esc(q.p[li()])}</h3>${choices('gl' + qi, q.o.map(esc), 'gl' + qi, S.glorp[qi])}`).join('')}
    <button class="page-cta go" id="nx" ${Object.keys(S.glorp).length === GL().q.length ? '' : 'disabled'}>${esc(t().next)}</button>`;
  },
  recall() {
    return head() + `<h2>${esc(t().recH)}</h2><p class="muted">${esc(t().recP)}</p>
    <ol class="recall">${RC().map((r, i) => `<li class="log">${gapHTML(r, 'r', S.recAns, S.recDone, i)}</li>`).join('')}</ol><p id="kb" class="fmsg" role="status"></p>
    <button class="page-cta go" id="${S.recDone ? 'nx' : 'rchk'}">${esc(S.recDone ? t().next : t().check)}</button>`;
  },
  hab() {
    const h = HABITS[S.hi];
    return head() + `<p class="muted">${esc(t().habH)}</p><h2>${esc((TRK() === 'gen' && h.qg ? h.qg : h.q)[li()])}</h2><p class="tcount">${S.hi + 1} / ${HABITS.length}</p>${choices('hab', h.o.map(o => esc(o[0][li()])), 'hab' + S.hi)}`;
  },
  result() { return resultHTML(); }
};
/* Cyrillic letters that look the same as Latin ones count as the Latin letter. */
const LOOK = { а: 'a', е: 'e', о: 'o', р: 'p', с: 'c', у: 'y', х: 'x', і: 'i', ѕ: 's', ј: 'j' };
const latin = v => v.trim().toLowerCase().replace(/[аеорсухіѕј]/g, c => LOOK[c]);
/* Accepts the ending or the whole word. */
function grade(g, raw) {
  let v = latin(raw || ''); const hit = x => g.alts.some(a => a.toLowerCase() === x); const pre = g.pre.toLowerCase();
  if (!hit(v) && v.startsWith(pre)) v = v.slice(pre.length);
  return { v, ok: hit(v) };
}
function gapHTML(txt, id, ans, done, start) {
  let gi = start;
  return esc(txt).replace(/\{([^|}]*)\|([^}]*)\}/g, (m, pre, rest) => {
    const i = gi++; const n = rest.split('/')[0].length; const a = ans[i] || {};
    const mark = done ? (a.ok ? ' ok' : ' no') : '';
    return `<span class="cw${mark}">${pre}<input id="${id}${i}" data-${id}="${i}" data-pre="${pre}" data-n="${n}" maxlength="${pre.length + n}" placeholder="${done ? '' : '·'.repeat(n)}" enterkeyhint="next" style="width:${n + 1}ch" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" aria-label="${pre}…" value="${raw(a.v || '')}" ${done ? 'disabled' : ''}>${done && !a.ok ? `<sup class="mark--target">${esc(pre + rest.split('/')[0])}</sup>` : ''}</span>`;
  });
}
function roleDone() { return S.field && S.goals.length && (!S.goals.includes('own') || (S.goalOwn || '').trim()); }
function predict(q, max, key) {
  return `<h2>${esc(q)}</h2><div class="chips chips--num">${Array.from({ length: max + 1 }, (_, i) => `<button class="chip" data-pred="${key}" data-v="${i}">${i}</button>`).join('')}</div>`;
}
/* ---------- results ---------- */
function compute() {
  const o = overall(); const lv = levelOf(o.mean); const v = vocab();
  // Each skill rests on 4 to 24 answers: too few for a level of its own, so it is only how far it sits from the whole.
  const off = obs => obs.length ? post(obs, o.mean, 1.0).mean - o.mean : null;
  const skills = [off(v.obs), off(bugObs()), off(logObs()), off(senObs())];
  // learning
  const unknown = SP().map((w, i) => i).filter(i => !S.known[i]);
  const rec = unknown.filter(i => S.recAns[i]?.ok).length;
  const stick = unknown.length < 2 ? 3 : rec / unknown.length >= 0.6 ? 0 : rec / unknown.length >= 0.34 ? 1 : 2;
  const gl = GL().q.filter((q, i) => S.glorp[i] === 0).length;
  const patt = gl === GL().q.length ? 0 : gl >= GL().q.length - 1 ? 1 : 2;
  const bOk = S.bugs.filter(x => x.ok).length; const p = LOGS.find(l => l.id === S.log); const ng = gaps(p).length;
  const cOk = Object.values(S.logAns).filter(a => a.ok).length;
  const d = ((S.predB - bOk) / 6 + (S.predC - cOk) / ng) / 2;
  const cal = Math.abs(d) < 0.17 ? 0 : d < 0 ? 1 : 2;
  // habits
  let bad = []; const good = new Set(), grp = {};
  HABITS.forEach((h, i) => { const a = S.hab[i]; if (a === undefined) return; const [, kind, key] = h.o[a]; if (kind === 'h' && !(key === 'noreview' && good.has('spacing'))) { bad.push(key); grp[GROUP[key]] = (grp[GROUP[key]] || 0) + 1; } if (kind === 'g') good.add(key); });
  if (bad.includes('noreview')) bad = bad.map(k => k === 'norevisit' ? 'noreview' : k);   // no regular practice covers the words too
  // The plateau type weighs habits first, then what the test itself saw.
  const selfGap = (S.self || 0) - o.mean;
  if (stick === 2) grp.sprinter = (grp.sprinter || 0) + 1;
  if (good.has('spacing')) delete grp.sprinter;   // "a little, most days" is their own answer: no habit above and no type may deny it
  if (selfGap <= -1) grp.silent = (grp.silent || 0) + 1;
  /* Each type is fed by a different number of questions, so raw counts favour the type with the most questions.
     Compare each count with what random answers would give (in standard deviations) and take the one that stands out most. */
  const stands = g => { let exp = 0, v = 0; HABITS.forEach(h => { const p = h.o.filter(o => o[1] === 'h' && GROUP[o[2]] === g).length / h.o.length; exp += p; v += p * (1 - p); }); return ((grp[g] || 0) - exp) / Math.sqrt(v); };
  let arch = 'engineer';
  const solid = !bad.length || (bad.length === 1 && good.size >= 5 && bad[0] !== 'offload');
  if (lv.i === 0) arch = 'starter'; // no plateau at A1 yet
  else if (!solid) { let best = -Infinity; for (const g of ['silent', 'collector', 'sprinter', 'wanderer', 'autopilot']) { const z = stands(g); if (grp[g] && z > best) { best = z; arch = g; } } }
  const cnt = {}; bad.forEach(x => { cnt[x] = (cnt[x] || 0) + 1; });
  const badU = Object.keys(cnt).sort((a, b) => cnt[b] - cnt[a] || PRIORITY.indexOf(a) - PRIORITY.indexOf(b));
  const holds = badU.slice(0, 3), named = [arch, ...holds];   // what the reader sees
  return { o, lv, show: shown(o), v, skills, stick, patt, cal, badU, holds, good: [...good].filter(g => !AGAINST[g]?.some(x => named.includes(x))), arch, selfGap, rec, nUnknown: unknown.length };
}
/* The fix as shown: "or" between two right answers follows the page language. */
const fixOf = b => (lang() === 'ru' ? b.f.replace('(or ', '(или ') : b.f);
/* What people can do at the level shown, and what comes next; for two levels, what they can do at each. */
function cando(r) {
  const lx = t(), k = li(), C = CANDOS[TRK()], [a, b] = r.show.map(i => L[i]);
  const list = (h, l) => `<div><h3>${esc(h.replace('{l}', l))}</h3><ul class="plain">${C[l].can.map(c => `<li>${esc(c[k])}</li>`).join('')}</ul></div>`;
  return `<div class="cando">${list(tt('rCan'), a)}${b ? list(lx.rAlso, b) : `<div><h3>${esc(lx.rNext)}</h3><p class="aside aside--target">${esc(C[a].next[k])}</p></div>`}</div>`;
}
/* A gap between skills smaller than this part of a level is often plain luck, so it isn't called one (BUILD-NOTES.md, 2026-12-22). */
const APART = 0.7;
function skillMap(r) {
  const lx = t();
  // Four rows that all say "about the same" are one sentence.
  if (r.v.ok && r.skills.every(d => d != null && Math.abs(d) < APART)) return `<p>${esc(tt('even'))}</p><p class="muted small even">${esc(lx.evenP)}</p>`;
  return r.skills.map((d, i) => i === 0 && !r.v.ok ? `<div class="srow"><span>${esc(tt('skills')[0])}</span><em>${esc(lx.vocabNo)}</em></div>` : skillRow(tt('skills')[i], d)).join('') + `<p class="muted small">${esc(lx.rMapP)}</p>`;
}
function skillRow(label, d) {
  if (d == null) return '';
  const k = d >= APART ? 2 : d <= -APART ? 0 : 1;
  return `<div class="srow"><span>${esc(label)}</span><div class="sline" aria-hidden="true">${[0, 1, 2].map(i => `<i${i === k ? ` class="on on--${k}"` : ''}></i>`).join('')}</div><strong>${esc(t().rel[k])}</strong></div>`;
}
/* The level in words, for the message to Igor and the shared line: "about B2", "about B1–B2", "C1 or above". */
function said(r) { return atTop(r) ? `${codeOf(r)} ${t().sub.top}` : `${t().sub.about} ${codeOf(r)}`; }
const codeOf = r => r.show.map(i => L[i]).join('–');
const atTop = r => r.show[0] === TOP;
function resultHTML() {
  const r = compute(); const lx = t(); const k = li();
  const [a, b] = r.show.map(i => L[i]), top = atTop(r);
  const sub = top ? lx.sub.top : b ? lx.sub.pair : lx.sub.near;
  const at = th => Math.min(100, Math.max(0, (th - 0.5) / L.length * 100)), loP = Math.min(at(r.o.lo), 100 * TOP / L.length), hiP = Math.max(at(r.o.hi), 100 / L.length);   // off either end of the scale, the band fills the last level
  const selfLine = r.selfGap >= 1 && r.lv.i < TOP ? lx.selfHi : r.selfGap <= -1 ? lx.selfLo : '';
  const A = ARCH[r.arch][k];
  const holds = r.holds.map(h => { const x = HABIT_INFO[h]; return `<li><h4>${esc(x.n[k])}</h4><p>${esc(x.w[k])}</p><p class="try"><b>${esc(lx.fixIt)}:</b> ${esc(x.f[k])}</p></li>`; }).join('');
  const works = r.good.map(g => `<li>${esc(GOOD_INFO[g][k])}</li>`).join('');
  // mistakes
  const ms = [];
  S.bugs.filter(x => !x.ok).forEach(x => { const b = BUGS.find(y => y.id === x.id); ms.push(`<li><p class="ctx ctx--mono">${esc(b.t).replace(/\[\[(.*?)\]\]/, '<s class="mark--specimen">$1</s>')}</p><p><b>${esc(lx.fix)}:</b> <span class="mark--target">${esc(fixOf(b))}</span>. ${esc(b.x[k])}</p></li>`); });
  S.sen.filter(x => !x.ok).forEach(x => { const s = SENIOR.find(y => y.id === x.id); ms.push(`<li><p class="ctx">${esc(s.c)}</p><p><b>${esc(lx.right)}:</b> <span class="mark--target">${esc(s.o[0])}</span></p></li>`); });
  const p = LOGS.find(l => l.id === S.log); const gs = gaps(p);
  const lw = gs.map((g, i) => ({ g, a: S.logAns[i] })).filter(x => !x.a?.ok).map(x => `${x.g.pre}<u>${x.g.alts[0]}</u>`);
  if (lw.length) ms.push(`<li><p class="ctx">${esc(tt('s')[4])}</p><p><b>${esc(lx.right)}:</b> ${lw.join(', ')}</p></li>`);
  const plan = [...S.goals.map(g => GOALLINE[g] ? GOALLINE[g][k] : g === 'own' && (S.goalOwn || '').trim() ? lx.ownPlan.replace('{g}', () => S.goalOwn.trim()) : ''), LEVELLINE[Math.max(0, r.show[0] - 1)][k], r.badU[0] ? HABIT_INFO[r.badU[0]].f[k] : SKILLLINE[r.skills.reduce((m, th, i) => th != null && (i || r.v.ok) && (m < 0 || th < r.skills[m]) ? i : m, -1)]?.[k]].filter(Boolean);
  // Igor prepares the trial lesson from this. "Something else" goes in as the reader typed it.
  const low = s => s.charAt(0).toLowerCase() + s.slice(1);
  const goals = S.goals.map(x => x === 'own' ? (S.goalOwn || '').trim().replace(/[.\s]+$/, '') : low(GOALS.find(g => g[0] === x)[1 + k])).filter(Boolean).join('; ');
  const tgText = lang() === 'ru'
    ? `Здравствуйте! Мой результат в вашем тесте по английскому: ${said(r)}, тип «${A[0]}».${goals ? ` Мои цели: ${goals}.` : ''} Хочу записаться на пробное занятие.`
    : `Hi! I took your English test. It puts me at ${said(r)}, and my type is ${A[0]}.${goals ? ` My goals: ${goals}.` : ''} I'd like a free trial lesson.`;
  const tg = `https://t.me/${TELEGRAM}?text=${encodeURIComponent(tgText)}`;
  const mail = `mailto:${EMAIL}?subject=${encodeURIComponent(lx.mailS)}&body=${encodeURIComponent(tgText)}`;
  // The smaller first step, as at the end of /english/. Not at A1: a minute of speaking is too much to ask there.
  const vm = `https://t.me/${TELEGRAM}?text=${encodeURIComponent(lang() === 'ru'
    ? `Здравствуйте! Мой результат в вашем тесте по английскому: ${said(r)}. Вот голосовое на минуту — по-английски.`
    : `Hi! I took your English test. It puts me at ${said(r)}. Here's a 60-second voice message in English.`)}`;
  const alt = r.show[0] === 0 ? '' : `<p class="res__alt">${esc(lx.alt[0])} <a class="lede__link" data-tap="voice" href="${esc(vm)}" target="_blank" rel="noopener">${esc(lx.alt[1]).replace('60-second', '<span class="nobr">$&</span>')}</a>${esc(lx.alt[2])}</p>`;
  const cta = esc(lx.cta).replace('30-minute', '<span class="nobr">$&</span>');
  return `<section class="res res--level">
    <p class="label">${esc(lx.rLevel)}</p>
    <div class="res__body">
    <h1 class="big${b ? ' big--two' : ''}"><span>${codeOf(r)}</span> <small>${esc(sub)}</small></h1>
    <div class="track" aria-hidden="true"><div class="band" style="left:${loP.toFixed(1)}%;width:${(hiP - loP).toFixed(1)}%"></div>${L.map((l, i) => `<i>${l}${i === TOP ? '+' : ''}</i>`).join('')}</div>
    <p class="muted small track__key" aria-hidden="true">${esc(lx.bar)}</p>
    <div class="sure"><h2>${esc(lx.sureH)}</h2><ul class="plain">${[top ? lx.sureTop : !b && a === L[0] ? lx.sureLow : lx.sureMid, ...lx.sureAll].map(x => `<li>${esc(x)}</li>`).join('')}</ul></div>
    <p class="tlede">${esc(b ? lx.both.replace('{a}', a).replace('{b}', b) : tt('lv')[a])}</p>
    ${selfLine ? `<p class="aside">${esc(selfLine)}</p>` : ''}
    <p class="tnow"><a class="page-cta page-cta--msg" data-tap="result" href="${esc(tg)}" target="_blank" rel="noopener"><span>${cta}</span> ${ARROW}</a></p>
    ${cando(r)}
    </div>
  </section>
  <section class="res"><h2>${esc(lx.rMap)}</h2><div class="res__body">${skillMap(r)}</div></section>
  <section class="res"><p class="label">${esc(r.arch === 'starter' ? lx.rStart : lx.rPlateau)}</p><div class="res__body"><h2 class="aname${r.arch === 'starter' || r.arch === 'engineer' ? ' aname--target' : ''}">${esc(A[0])}</h2><p class="tlede">${esc(A[1])}</p>
    <div class="trio"><div><span>${esc(lx.sticks)}</span><b>${esc(lx.stick[r.stick])}</b>${r.stick < 3 ? `<small>${esc(lx.stickD.replace('{n}', r.rec).replace('{m}', r.nUnknown).replace('{s}', Math.max(5, Math.round(S.studyMs / 1000))).replace('{t}', S.recMin || 1))}</small>` : ''}</div><div><span>${esc(lx.pattern)}</span><b>${esc(lx.patt[r.patt])}</b><small>${esc(lx.pattD.replace('{n}', GL().q.filter((q, i) => S.glorp[i] === 0).length).replace('{m}', GL().q.length))}</small></div><div><span>${esc(lx.calib)}</span><b>${esc(lx.cal[r.cal])}</b></div></div>
    ${holds ? `<h3 class="mt">${esc(lx.rHold)}</h3><ol class="holds">${holds}</ol>` : ''}
    ${works ? `<h3 class="mt">${esc(lx.rWork)}</h3><ul class="plain">${works}</ul>` : ''}</div>
  </section>
  <section class="res"><h2>${esc(lx.rBugs)}</h2><div class="res__body">${ms.length ? `<ul class="ms">${ms.join('')}</ul>` : `<p>${esc(lx.noBugs)}</p>`}</div></section>
  <section class="res"><h2>${esc(lx.rPlan)}</h2><div class="res__body"><ol class="plan">${plan.map(x => `<li>${esc(x)}</li>`).join('')}</ol></div></section>
  <section class="res res--contact" id="contact"><h2 class="vh">${esc(lx.cta)}</h2><div class="res__body">
    <a class="page-cta tcta" data-tap="result" href="${esc(tg)}" target="_blank" rel="noopener">${cta} ${ARROW}</a>
    <p class="contact__via">${esc(lx.via)} · @${TELEGRAM}<span class="contact__mail"> · <a href="${esc(mail)}">${esc(lx.byMail)}</a></span></p>
    <p class="muted">${esc(lx.ctaP)}</p>
    ${alt}
    <p class="quick"><button class="tlink" id="share">${esc(lx.share)}</button><button class="tlink" id="again">${esc(lx.again)}</button></p>
    <p id="shMsg" class="fmsg" role="status"></p>
    <details><summary>${esc(lx.how)}</summary>${howHTML()}</details></div>
  </section>`;
}
function howHTML() {
  const en = [
    ['Real or fake?', 'You say which words are real and which are made up. Calling everything real doesn\'t pay. The idea is from LexTALE (Lemhöfer & Broersma, 2012), with a different word list.'],
    ['Levels', 'Every grammar and vocabulary question has a CEFR level. These are estimates that haven\'t been checked on a large group of students. They follow the British Council/EAQUALS Core Inventory for General English, the English Grammar and Vocabulary Profiles, and English File. The list of what you can do is adapted from the CEFR descriptions.'],
    ['Spot the mistake and the phrasing questions', 'The questions change as you go. You start a little below the level you gave yourself. Get one right and the next is harder, get one wrong and it\'s easier. Many computer placement tests work this way. If you\'re not in IT, you get everyday and general work situations with no tech in them.'],
    ['Corrupted message', 'This is called a C-test. To restore the words you need grammar, vocabulary and reading at the same time, so it\'s a quick way to check your overall level. It has been studied a lot (Klein-Braley; Eckes & Grotjahn, 2006).'],
    ['Word sprint and Glorp', 'A rough look at how fast you learn. The idea comes from language aptitude tests (Carroll\'s MLAT, Meara\'s LLAMA): first you learn new words, then you work out the rules of a made-up language.'],
    ['Habits', 'This part comes from research on learning. Recalling works better than rereading, and practice spread over time works better than cramming (Dunlosky et al., 2013). And you learn to speak by speaking.'],
    ['What counts', 'Your level comes from the real or fake words, the mistakes, the corrupted message and the phrasing questions. What you said about your English at the start counts a little. The word sprint, Glorp and the habits don\'t count.'],
    ['Limits', 'It\'s a short test, so the level is rough: when two levels are both likely, you see both. It stops at C1, because it has too few C2 questions to go higher. You can\'t use it as a certificate, and it doesn\'t check speaking or listening.']
  ];
  const ru = [
    ['Есть такое слово?', 'Вы решаете, какие слова настоящие, а какие выдуманы. Отвечать «Есть такое» на всё подряд бессмысленно: выдуманные слова это выдадут. Идея взята из LexTALE (Lemhöfer & Broersma, 2012), но слова свои.'],
    ['Уровни', 'У каждого вопроса по грамматике и лексике есть уровень CEFR. Это оценка, на большой группе учеников её пока не проверяли. Она опирается на Core Inventory for General English (British Council/EAQUALS), English Grammar и Vocabulary Profile и English File. Список «что вы можете» составлен по описаниям уровней CEFR.'],
    ['Ошибки и естественные фразы', 'Вопросы меняются по ходу. Начинаете чуть ниже уровня, который сами себе поставили. Ответили верно — следующий труднее, ошиблись — легче. Так работают многие компьютерные тесты на уровень. Если вы не в IT, ситуации будут бытовые и общерабочие, без технических тем.'],
    ['Битое сообщение', 'Это называется C-тест. Чтобы восстановить слова, нужны сразу и грамматика, и лексика, и чтение, поэтому так можно быстро прикинуть общий уровень. Метод хорошо изучен (Klein-Braley; Eckes & Grotjahn, 2006).'],
    ['Словесный спринт и Глорп', 'Примерно показывает, как быстро вы учитесь. Идея из тестов на способности к языкам (MLAT Кэрролла, LLAMA Миары): сначала учите новые слова, потом разгадываете правила выдуманного языка.'],
    ['Привычки', 'Эта часть опирается на исследования о том, как люди учатся. Вспоминать полезнее, чем перечитывать, а заниматься понемногу полезнее, чем зубрить (Dunlosky et al., 2013). А говорить учатся, когда говорят.'],
    ['Что влияет на уровень', 'Настоящие и выдуманные слова, ошибки, битое сообщение и естественные фразы. Немного — то, как вы сами оценили свой английский в начале. Словесный спринт, Глорп и привычки не влияют.'],
    ['Ограничения', 'Тест короткий, поэтому уровень примерный: если вероятны сразу два, вы увидите оба. Выше C1 он не поднимается: вопросов на C2 слишком мало. Сертификат он не заменит, а речь и понимание на слух не проверяет.']
  ];
  return `<dl class="how">${(lang() === 'ru' ? ru : en).map(x => `<dt>${esc(x[0])}</dt><dd>${esc(x[1])}</dd>`).join('')}</dl>`;
}
/* ---------- events ---------- */
function bind() {
  const root = $('app');
  root.onclick = e => {
    const b = e.target.closest('button,[data-kn]'); if (!b || b.disabled) return;
    if (b.tagName === 'BUTTON' && Date.now() < lock) return;
    const d = b.dataset;
    if (b.id === 'start') return go('role');
    if (b.id === 'again') { S = fresh(); save(); return go('intro'); }
    if (b.id === 'restart') { if (confirm(t().sure)) { S = fresh(); save(); go('intro'); } return; }
    if (b.id === 'undo') return undo();
    if (b.id === 'share') return shareResult();
    if (d.field) { S.field = d.field; keepGoals(); save(); return render(); }
    if (d.goal) {
      const on = !S.goals.includes(d.goal); if (on && S.goals.length >= MAXGOALS) return;
      S.goals = on ? [...S.goals, d.goal] : S.goals.filter(g => g !== d.goal); save(); render(); if (on && d.goal === 'own') $('goalOwn')?.focus(); return; }
    if (d.self) { S.self = +d.self; return advance(); }
    if (d.rf !== undefined) return answerRF(+d.rf);
    if (d.pred) { S[d.pred] = +d.v; return advance(); }
    if (d.tok !== undefined) { const ok = d.bug === '1'; S.bugTap = +d.tok; S.bugs.push({ id: S.bugCur, ok }); hold(); save(); return render(); }
    if (d.sen !== undefined) { S.sen.push({ id: S.senCur, ok: d.sen === '0' }); S.senCur = ''; hold(); save(); return S.sen.length >= 4 ? advance() : render(); }
    for (let qi = 0; qi < GL().q.length; qi++) if (d['gl' + qi] !== undefined) { S.glorp[qi] = +d['gl' + qi]; save(); return render(); }
    if (d.hab !== undefined) { S.hab[S.hi] = +d.hab; S.hi++; hold(); save(); return S.hi >= HABITS.length ? advance() : render(); }
    if (b.id === 'chk') return checkLog();
    if (b.id === 'rchk') { RC().forEach((r, i) => { S.recAns[i] = grade(gapsOf(r)[0], $('r' + i)?.value); }); S.recDone = true; hold(); S.recMin = Math.max(1, Math.round((Date.now() - S.studyT - S.studyMs) / 60000)); save(); return render(); }
    if (b.id === 'nofind') { S.bugTap = -1; S.bugs.push({ id: S.bugCur, ok: false }); hold(); save(); return render(); }
    if (b.id === 'nx') {
      if (S.sc === 'bug') { S.bugTap = null; S.bugCur = ''; hold(); save(); return S.bugs.length >= 6 ? advance() : render(); }
      if (S.sc === 'role' && !roleDone()) return;
      if (S.sc === 'study') S.studyMs = Date.now() - (S.studyT || Date.now());
      return advance();
    }
  };
  root.onchange = e => { const k = e.target.dataset.kn; if (k !== undefined) { S.known[k] = e.target.checked; save(); } };
  root.oninput = e => {
    for (const [key, store] of [['g', 'logAns'], ['r', 'recAns']]) { const g = e.target.dataset[key]; if (g !== undefined) {
      // Someone may type just the ending or the whole word. If it starts like the whole word, wait for all of it, then keep the ending.
      const el = e.target, pre = el.dataset.pre.toLowerCase(), n = +el.dataset.n; let v = el.value, full = false; const low = latin(v);
      if (low && (pre.startsWith(low) || low.startsWith(pre))) { if (low.length >= pre.length + n) { v = v.slice(pre.length, pre.length + n); full = true; } }
      else if (v.length >= n) { v = v.slice(0, n); full = true; }
      if (v !== el.value) el.value = v;
      S[store][g] = { v }; save();
      $('kb').textContent = [...root.querySelectorAll('.cw input')].some(x => /[а-яё]/i.test(x.value)) ? t().kb : '';
      if (full) { const nx = $(key + (+g + 1)); if (nx) nx.focus(); }
    } }
    if (e.target.id === 'goalOwn') { S.goalOwn = e.target.value; save(); const nx = $('nx'); if (nx) nx.disabled = !roleDone(); }
  };
}
function answerRF(yes) { const n = Object.keys(S.rf).length; S.rf[S.rfOrder[n]] = yes; hold(); save(); return Object.keys(S.rf).length >= S.rfOrder.length ? advance() : render(); }
function checkLog() {
  const p = LOGS.find(l => l.id === S.log);
  gaps(p).forEach((g, i) => { S.logAns[i] = grade(g, $('g' + i)?.value); });
  S.logDone = true; hold(); save(); render();
}
addEventListener('keydown', e => {
  if (!S || e.repeat || Date.now() < lock) return;
  if (e.key === 'Enter' && e.target.matches('.cw input')) { // next empty gap, or check when all are filled
    e.preventDefault(); const all = [...document.querySelectorAll('.cw input')]; const at = all.indexOf(e.target);
    const empty = [...all.slice(at + 1), ...all.slice(0, at)].find(x => !x.value); if (empty) empty.focus(); else ($('chk') || $('rchk'))?.click(); return;
  }
  if (e.target.matches('input,textarea') || e.metaKey || e.ctrlKey || e.altKey) return;
  if (S.sc === 'rf') { if (e.key === 'ArrowLeft' || e.key.toLowerCase() === 'f') answerRF(0); if (e.key === 'ArrowRight' || e.key.toLowerCase() === 'r') answerRF(1); return; }
  if (/^[1-6]$/.test(e.key)) { const b = document.querySelectorAll('#app .opts .opt')[+e.key - 1]; if (b) b.click(); }
});
async function shareResult() {
  const r = compute(); const A = ARCH[r.arch][li()][0];
  const text = lang() === 'ru' ? `Мой результат в тесте по английскому: ${said(r)}, тип «${A}». Тест на 12 минут:` : `This English test puts me at ${said(r)}, and my type is ${A}. It takes 12 minutes:`;
  const url = location.origin + location.pathname + (lang() === 'ru' ? '?lang=ru' : '');
  try {
    if (navigator.share) { await navigator.share({ text, url }); return; }
    await navigator.clipboard.writeText(text + ' ' + url); $('shMsg').textContent = t().copied;
  } catch (e) { if (e && e.name !== 'AbortError') $('shMsg').textContent = text + ' ' + url; }
}
/* ---------- shell ---------- */
function render(moved) {
  // Only the mark and the theme and language controls stay during the questions; the menu is back with the result.
  ROOT.classList.toggle('is-testing', S.sc !== 'intro' && S.sc !== 'result');
  const hint = document.querySelector('.tools__hint'); if (hint) hint.setAttribute('href', S.sc === 'result' ? '#contact' : HINT);
  const was = document.activeElement, had = $('app').contains(was);
  const same = !had ? '' : was.id ? '#' + was.id : Object.keys(was.dataset).map(k => `[data-${k}="${was.dataset[k]}"]`).join('');
  // The opening screen is already on the page, its title rising: leave it be.
  if (drawn || S.sc !== 'intro') $('app').innerHTML = SCREENS[S.sc]() + (S.sc !== 'intro' && S.sc !== 'result' ? `<p class="quick restart">${canUndo() ? `<button class="tlink" id="undo">← ${esc(t().prev)}</button>` : ''}<button class="tlink" id="restart">${esc(t().back)}</button></p>` : '');
  drawn = true;
  footMove();
  // Keep keyboard and screen-reader users in place: the new question, the Next button, or the control they just used.
  const spot = moved ? 'h1,h2' : !had ? '' : S.sc === 'rf' ? '.word' : S.sc === 'sen' ? '.ctx' : S.sc === 'hab' ? 'h2' : S.sc === 'bug' ? (S.bugTap !== null ? '#nx' : 'h2') : (S.sc === 'log' && S.logDone) || (S.sc === 'recall' && S.recDone) ? '#nx' : same;
  if (spot) { const h = $('app').querySelector(spot) || $('app').querySelector('h1,h2'); if (h) { if (!h.matches('button,input,textarea,a')) h.tabIndex = -1; h.focus({ preventScroll: true }); } }
  const f = $('app').querySelector('input:not([disabled]):not([type=checkbox])'); if (f && (S.sc === 'log' || S.sc === 'recall')) f.focus({ preventScroll: true });
}
/* The footer's "Your move" says what the result's own button says; before that, its plain greeting. */
function footMove() {
  const foot = document.querySelector('.foot__move'), res = $('app').querySelector('.tcta');
  if (!foot) return;
  foot.setAttribute('href', res ? res.getAttribute('href') : foot.getAttribute('data-href-' + lang()));
  foot.dataset.tap = res ? 'result' : 'trial';
}
function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }
function load() { try { const d = JSON.parse(localStorage.getItem(KEY) || 'null'); if (d && d.v === 2 && Date.now() - d.t0 < 7 * 864e5) return d; } catch (e) {} return null; }
/* The opening screen is written in the page, in both languages, so it reads without scripts; here it is only put back. */
let INTRO = $('app').innerHTML, drawn = false;
const HINT = document.querySelector('.tools__hint')?.getAttribute('href') || '/english/#contact';
S = load() || fresh();
if ('role' in S) { if (S.role !== 'nonit') S.field = S.role && 'it'; delete S.role; }   // saved when an IT job was asked for first
if (!S.goals) { S.goals = S.goal ? [S.goal] : []; delete S.goal; if (S.sc === 'role') keepGoals(); }   // saved when the test took one goal
ROOT.classList.add('has-test');
bind(); render();
/* The title rises once, on load (style.css). Put back later, it is simply there. */
INTRO = INTRO.replaceAll('class="line__inner"', 'class="line__inner" style="animation:none"');
/* The static files swap language in place; the live site opens the other address, and the saved answers carry over. */
let drawnIn = lang();   // theme.js also fires this once on load, which only puts the footer's plain link back
document.addEventListener('vitnyr:langchange', () => { if (lang() !== drawnIn) { drawnIn = lang(); render(); } else footMove(); });
}
