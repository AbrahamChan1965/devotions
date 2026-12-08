"""出口安全檢查：公開檔案裡不可有工作語言、編輯語言、給講員的提示。
Exit check: public files must not contain working language. Exit code 1 when anything is found.
usage: python3 scripts/check_public.py [file or folder ...]   (default: public)
Known old files still waiting for cleanup are listed in scripts/public-allowlist.txt (shrink it; never add new weeks)."""
import os, re, sys
PAT = [r'\[slide\s*\d*\]', r'\[pause\]', r'\[/?extension\]', r'核心頁', r'延伸頁', r'約第\s*\d+\s*分', r'講員備註', r'提示詞',
       r'\bMuse\b', r'\bAbe\b', r'請講員', r'講員定', r'\bClaude\b', r'\bCodex\b', r'MUSE_TASKS', r'slide-map', r'presenter-notes', r'sermon-pulpit',
       r'\bYear[AB]-', r'yearb-advent\d', r'待查證', r'等級\s*[ABC]\b', r'\bTODO\b', r'\bbrief\.md\b', r'關鍵詞\s*[ABC]\b',
       r'工作檔', r'給講員']
rx = re.compile('|'.join(PAT))
EXT = ('.md', '.html', '.txt', '.json', '.ts', '.tsx', '.xml')
def scan(p):
    if os.path.basename(p) in ('llms.txt', 'weeks.json'): return  # machine index for crawlers, not a reader page
    text = open(p, encoding='utf-8', errors='ignore').read()
    if p.endswith('.html'):  # blank out what readers never see, keep line numbers
        text = re.sub(r'<(style|script)\b.*?</\1>|<!--.*?-->', lambda m: '\n' * m.group(0).count('\n'), text, flags=re.S)
    lines = text.split('\n')
    skip = 0
    if p.endswith('.md') and lines and lines[0].strip() == '---':  # YAML front matter is metadata, not shown
        skip = next((i for i in range(1, len(lines)) if lines[i].strip() == '---'), 0) + 1
    for line_no, line in enumerate(lines, 1):
        if line_no <= skip: continue
        for m in rx.finditer(line):
            print(f'{p}:{line_no}: {m.group(0)}  …{line.strip()[:70]}')
HITS = []
_print = print
def print(*a):  # record every hit
    HITS.append(a); _print(*a)
ALLOW = set()
_al = os.path.join(os.path.dirname(__file__), 'public-allowlist.txt')
if os.path.exists(_al):
    ALLOW = {l.strip() for l in open(_al, encoding='utf-8') if l.strip() and not l.startswith('#')}
_scan = scan
def scan(p):
    if os.path.normpath(p) in ALLOW: return
    _scan(p)
for a in (sys.argv[1:] or ['public']):
    if os.path.isdir(a):
        for d, _, fs in os.walk(a):
            for f in fs:
                if f.endswith(EXT): scan(os.path.join(d, f))
    else: scan(a)

if HITS:
    _print(f'\n出口檢查未通過：{len(HITS)} 處工作語言出現在公開檔案。規則見 PITFALLS.md 第二節 7b。')
    sys.exit(1)
