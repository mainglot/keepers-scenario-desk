"""A table for test games with bots: every bot player sees only its own folder.
Стіл для тестової гри на ботах: кожен бот-гравець бачить лише свою теку.

  python3 bot_table.py example en|uk              print a sample players.json
  python3 bot_table.py start TABLE players.json en|uk
  python3 bot_table.py say TABLE text.md          hand out the Keeper's words
  python3 bot_table.py collect TABLE all          collect replies (or keys: olia,max)
  python3 bot_table.py roll "Spot Hidden:55" "Listen:40:-1"    third number: bonus (+) or penalty (-) dice
  python3 bot_table.py dice 2D6 1D4
  python3 bot_table.py page TABLE "Title"         write a coloured log to TABLE/page/index.html

The file for "say" is made of blocks. A header line says who hears the block:
  @all  everyone;  @olia,max  only them;  @olia  in private;  @log  a note for the Keeper only.
A block that starts with "# " becomes a scene heading.

Standard library only. Works in the folder you name and uses no network."""
import sys, re, json, html, secrets, pathlib

CARD = {'en': """# Who you are

You are {player}, a living player at the table of a horror roleplaying game (modern day, percentile dice). You play one investigator: **{hero}**. You are not the Keeper and not an assistant. You do not know the plot.

**What kind of player you are.** {style}

## Rules

- You know only what is in this folder: card.md (this card), new.md (what happened since your last reply), table.md (the full record, open it only to recall something), notes.md (your notes). Do not open or look for other files: it spoils the game.
- Invent your investigator's past and small habits freely. Do not invent facts about the world, other investigators or NPCs. Do not roll dice: say what you do and with which skill, the Keeper tells you the result.
- What the Keeper told you in private, the others did not hear. Sharing it is up to you.
- You may be wrong, argue, be afraid, joke, split up. Do not guess what the scenario wants. If something is unclear or dull, tell the Keeper.
- Speak briefly and naturally, as at a table.

## How to answer

In reply.md replace the word WAITING with your answer. Every line starts with one of these words:

TABLE: what you say or do openly (speech in quotes, actions in plain text)
KEEPER: what only the Keeper sees (optional)
NOTES: what you want to remember (optional, only you see it)

Usually 1 to 3 short TABLE lines. Do not write for others.

## Your investigator

{sheet}
""", 'uk': """# Хто ти

Ти — {player}, живий гравець за столом рольової гри жахів (сучасність, кубики 1К100). Ти граєш одного героя: **{hero}**. Ти не Вартовий і не помічник. Сюжету наперед ти не знаєш.

**Який ти гравець.** {style}

## Правила

- Ти знаєш лише те, що є в цій теці: card.md (ця картка), new.md (що сталося після твоєї останньої репліки), table.md (повний запис, відкривай лише щоб щось пригадати), notes.md (твої нотатки). Інших файлів не відкривай і не шукай: це зіпсує гру.
- Минуле й дрібниці свого героя вигадуй вільно. Фактів про світ, інших героїв чи НІП не вигадуй. Кубиків не кидай: скажи, що робиш і яким умінням, а результат скаже Вартовий.
- Що Вартовий сказав тобі приватно, інші не чули. Ділитися чи ні, вирішуєш ти.
- Можна помилятися, сперечатися, боятися, жартувати, розходитися. Не вгадуй, чого хоче сценарій. Якщо щось незрозуміло або нудно, скажи це Вартовому.
- Говори живою українською, коротко, як за столом.

## Як відповідати

У reply.md заміни слово ЧЕКАЮ на відповідь. Кожен рядок починається з одного з трьох слів:

СТІЛ: що кажеш або робиш уголос (слова героя в лапках, дії звичайним текстом)
ВАРТОВОМУ: що бачить лише Вартовий (необовʼязково)
НОТАТКИ: що запамʼятати (необовʼязково, бачиш лише ти)

Зазвичай 1–3 короткі рядки СТІЛ. Не пиши за інших.

## Твій герой

{sheet}
"""}
W = {'en': dict(wait='WAITING', keeper='Keeper', note="Keeper's note", you='in private to you', priv='in private', only='heard only by', tok='to the Keeper, in private', secret='only the Keeper sees this',
                notes='# My notes\n', table='# At the table\n\n', intro='Claude was the Keeper. Each investigator was played by a separate bot that saw only its own folder.'),
     'uk': dict(wait='ЧЕКАЮ', keeper='Вартовий', note='Нотатка Вартового', you='приватно тобі', priv='приватно', only='чують лише', tok='Вартовому, приватно', secret='бачить лише Вартовий',
                notes='# Мої нотатки\n', table='# За столом\n\n', intro='Вартовим був Claude, кожним героєм грав окремий бот, який бачив лише свою теку.')}
TAGS = {'TABLE': 't', 'KEEPER': 'k', 'NOTES': 'n', 'СТІЛ': 't', 'ВАРТОВОМУ': 'k', 'НОТАТКИ': 'n'}
EXAMPLE = {'en': [{'key': 'ann', 'player': 'Ann', 'hero': 'Martha', 'style': 'Careful, asks awkward questions.', 'sheet': 'Martha Cole, 34, doctor. STR 50, CON 60 ... Skills: Medicine 60, Listen 45 ...'},
                  {'key': 'max', 'player': 'Max', 'hero': 'Eli', 'style': 'Likes to break plans and test limits.', 'sheet': '...'}],
           'uk': [{'key': 'olia', 'player': 'Оля', 'hero': 'Марта', 'style': 'Обережна, ставить незручні запитання.', 'sheet': 'Марта Коваль, 34, лікарка. СИЛ 50, СТА 60 ... Уміння: Медицина 60, Слух 45 ...'},
                  {'key': 'max', 'player': 'Макс', 'hero': 'Ілля', 'style': 'Любить ламати плани й перевіряти межі.', 'sheet': '...'}]}

def read(f): return pathlib.Path(f).read_text(encoding='utf-8')
def write(f, t): pathlib.Path(f).write_text(t, encoding='utf-8')
def append(f, t):
    with open(f, 'a', encoding='utf-8') as h: h.write(t)
def load(b):
    if not (b / 'table.json').exists(): sys.exit(f'No game in {b}. Use "start" first.')
    d = json.loads(read(b / 'table.json')); return d['lang'], {p['key']: p for p in d['players']}
def hear(b, k, t):
    for f in ('table.md', 'new.md'): append(b / k / f, t.rstrip() + '\n\n')
def log(b, **e): append(b / 'log.jsonl', json.dumps(e, ensure_ascii=False) + '\n')
def who(P, s):
    g = list(P) if s == 'all' else list(dict.fromkeys(x.strip() for x in s.split(',') if x.strip()))
    if bad := [x for x in g if x not in P]: sys.exit(f'Unknown players {bad}. Known: {list(P)}')
    return g

def start(b, f, lang):
    if lang not in CARD: sys.exit('Language must be en or uk')
    if (b / 'table.json').exists(): sys.exit(f'{b} already holds a game. Choose another folder.')
    ps = json.loads(read(f))
    for p in ps:
        if miss := {'key', 'player', 'hero', 'style', 'sheet'} - set(p): sys.exit(f'Missing {sorted(miss)} in {p}')
        if not re.fullmatch(r'[a-z]+', p['key']) or p['key'] in ('all', 'log', 'page'): sys.exit(f"Key {p['key']!r}: use small latin letters, not all, log or page")
    if len({p['key'] for p in ps}) < len(ps): sys.exit('Keys must differ')
    for p in ps:
        d = b / p['key']; d.mkdir(parents=True, exist_ok=True)
        for name, text in (('card.md', CARD[lang].format(**p)), ('notes.md', W[lang]['notes']), ('reply.md', W[lang]['wait'] + '\n'), ('new.md', ''), ('table.md', W[lang]['table'])): write(d / name, text)
    write(b / 'table.json', json.dumps({'lang': lang, 'players': ps}, ensure_ascii=False, indent=1)); write(b / 'log.jsonl', '')
    print('Ready:', ', '.join(p['key'] for p in ps))

def say(b, f):
    lang, P = load(b); w = W[lang]; blocks = []
    for l in read(f).split('\n'):
        if m := re.fullmatch(r'@([a-z, ]+)', l.strip()): blocks.append((m[1].strip(), []))
        elif blocks: blocks[-1][1].append(l)
        elif l.strip(): sys.exit('The first line must be a header such as @all')
    blocks = [(h, '\n'.join(t).strip()) for h, t in blocks]
    groups = [None if h == 'log' else who(P, h) for h, _ in blocks]      # check every header before anything is handed out
    for g, (h, t) in zip(groups, blocks):
        if not t: continue
        if g is None: log(b, kind='note', text=t); continue
        head = t.startswith('# ')
        for x in g: hear(b, x, t if head else f"**{w['keeper']}{' (' + w['you'] + ')' if len(g) == 1 < len(P) else ''}:** {t}")
        log(b, kind='scene' if head else 'keeper', text=t[2:] if head else t, to=g)

def collect(b, s):
    lang, P = load(b); w = W[lang]; g = who(P, s); got = {}
    for x in g:
        t = read(b / x / 'reply.md').strip(); out = []
        if t in ('', w['wait']): print('!! no reply:', x); continue
        for l in t.split('\n'):
            if m := re.match(r'^\**(' + '|'.join(TAGS) + r')\**\s*:\**\s*(.*)', l.strip()): out.append([TAGS[m[1]], m[2]])
            elif l.strip() and out: out[-1][1] += ' ' + l.strip()
            elif l.strip(): out.append(['t', l.strip()])
        got[x] = out
    for x in got: write(b / x / 'reply.md', w['wait'] + '\n'); write(b / x / 'new.md', '')
    order = list(got); secrets.SystemRandom().shuffle(order)
    for i in range(max((len(o) for o in got.values()), default=0)):
        for x in order:
            if i >= len(got[x]): continue
            k, t = got[x][i]; name = f"{P[x]['player']} [{P[x]['hero']}]"
            if k == 'n': append(b / x / 'notes.md', '- ' + t + '\n'); continue
            if k == 't':
                for y in g: hear(b, y, f'**{name}:** {t}')
                log(b, kind='player', who=x, text=t, to=g); print(f'{name}: {t}\n')
            else:
                append(b / x / 'table.md', f"**{name} ({w['tok']}):** {t}\n\n"); log(b, kind='whisper', who=x, text=t); print(f"{name} ({w['tok']}): {t}\n")

def roll(q):
    m = re.fullmatch(r'(.+?):(\d+)(?::([+-]?\d+))?', q)
    if not m: sys.exit(f'Write it as "Listen:40" or "Listen:40:-1", not {q!r}')
    v, k = int(m[2]), int(m[3] or 0); unit = secrets.randbelow(10)
    c = [(secrets.randbelow(10) * 10 + unit) or 100 for _ in range(1 + abs(k))]; r = min(c) if k >= 0 else max(c)
    lv = ('critical' if r == 1 else 'fumble' if r == 100 or (v < 50 and r >= 96) else 'extreme success' if r <= v // 5
          else 'hard success' if r <= v // 2 else 'regular success' if r <= v else 'failure')
    print(f'{m[1]} {v}: {r}, {lv}' + (f' (from {c})' if k else ''))
def dice(q):
    m = re.fullmatch(r'(\d*)[кКkKdD](\d+)', q)
    if not m or int(m[2]) < 1: sys.exit(f'Write it as 2D6, not {q!r}')
    r = [secrets.randbelow(int(m[2])) + 1 for _ in range(int(m[1] or 1))]; print(q, r, sum(r))

COLORS = ['#1f5d99,#7fb2ea', '#9a2f5c,#e98fb5', '#a04f00,#f0a860', '#6b3fa0,#b996e8', '#00706c,#5fcfc8', '#a3281e,#f08a7c', '#5c5f00,#c9cf5a', '#444c9c,#a3abf2']
def page(b, title):
    lang, P = load(b); w = W[lang]; esc = html.escape; idx = {k: i % 8 for i, k in enumerate(P)}
    inl = lambda t: re.sub(r'(?<!\*)\*([^*]+?)\*(?!\*)', r'<i>\1</i>', re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', esc(t.strip())))
    name = lambda k: esc(f"{P[k]['player']} [{P[k]['hero']}]"); body, nav = [], []
    for e in map(json.loads, read(b / 'log.jsonl').splitlines()):
        kind, to = e['kind'], e.get('to', []); part = 0 < len(to) < len(P); people = esc(', '.join(P[x]['player'] for x in to))
        if kind == 'scene': nav.append(inl(e['text'])); body.append(f'<h2 id="r{len(nav)}">{nav[-1]}</h2>'); continue
        label = (w['secret'] if kind == 'note' else w['tok'] if kind == 'whisper' else f"{w['priv']}: {people}" if part and len(to) == 1 and kind == 'keeper' else f"{w['only']}: {people}" if part else '')
        speaker = name(e['who']) if 'who' in e else w['note'] if kind == 'note' else w['keeper']
        ps = [p for p in e['text'].split('\n') if p.strip()]
        body.append(f'<div class="m {"p%d" % idx[e["who"]] if "who" in e else "k"}{" pr" if label else ""}">' + (f'<span>{label}</span>' if label else '')
                    + ''.join(f'<p>{f"<b class=nm>{speaker}</b> " if i == 0 else ""}{inl(p)}</p>' for i, p in enumerate(ps)) + '</div>')
    legend = ' '.join(f'<span class="p{idx[k]}"><b class="nm">{name(k)}</b></span>' for k in P); css = ''.join(f'.p{i}{{--c:light-dark({c})}}' for i, c in enumerate(COLORS))
    links = ''.join(f'<a href="#r{i + 1}">{h}</a>' for i, h in enumerate(nav)); (b / 'page').mkdir(exist_ok=True)
    write(b / 'page/index.html', f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)}</title>
<meta name="claude:search" content="Log of a test roleplaying session played by bots. Speakers are told apart by colour, private messages have a tinted ground.">
<style>:root{{color-scheme:light dark;--bg:light-dark(#f4f1ea,#15171a);--ink:light-dark(#1d1d1b,#e7e3da);--pv:light-dark(#e9dfc6,#2b2619)}}:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 Charter,Georgia,serif;overflow-wrap:anywhere}}main{{max-width:760px;margin:0 auto;padding:24px 16px 80px}}
h1,h2,.nm,.pr>span{{font-family:system-ui,sans-serif;font-weight:600}}h1{{font-size:32px;line-height:1.1}}h2{{font-size:22px;margin:36px 0 12px}}p{{margin:0 0 8px}}.m{{margin:0 0 12px}}.nm{{font-size:15px;color:var(--c)}}.k{{--c:light-dark(#3d5a40,#8fbf8f)}}{css}
.pr{{background:var(--pv);padding:10px 12px 4px;border-radius:6px}}.pr>span{{display:block;font-size:13px;margin-bottom:4px}}nav a{{display:block;color:inherit;padding:6px 0}}</style></head><body><main>
<h1>{esc(title)}</h1><p>{w['intro']}</p><p>{legend}</p><nav>{links}</nav>{''.join(body)}</main></body></html>"""); print('Ready:', b / 'page/index.html')

def main(a):
    if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8')
    cmd, n = (a[0] if a else ''), len(a)
    if cmd == 'example': print(json.dumps(EXAMPLE['uk' if n > 1 and a[1] == 'uk' else 'en'], ensure_ascii=False, indent=1))
    elif cmd == 'roll' and n > 1: [roll(q) for q in a[1:]]
    elif cmd == 'dice' and n > 1: [dice(q) for q in a[1:]]
    elif cmd == 'start' and n == 4: start(pathlib.Path(a[1]), a[2], a[3])
    elif cmd in ('say', 'collect', 'page') and n == 3: {'say': say, 'collect': collect, 'page': page}[cmd](pathlib.Path(a[1]), a[2])
    else: print(__doc__)

if __name__ == '__main__': main(sys.argv[1:])
