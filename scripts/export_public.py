"""Build data/internships.json (public-safe) from the private tracker.json.

Usage: python3 scripts/export_public.py ../_tooling/tracker.json data/internships.json
Drops anything personal: who/what was attached, grad dates, licence notes, names.
"""
import json, re, sys, hashlib

PERSONAL = re.compile(r'ishaq|licen[cs]e|graduat|\bgrad\b|conestoga|transcript|r[ée]sum[ée]|cover letter|'
                      r'applicant|attached|submitted|confirmed receipt|confirmed the application|'
                      r'drafts? delivered|github-checked|work authori|visa|international support|'
                      r'\bR26-\d+|OEB \w* ?\d{4}|lists computer vision|by email', re.I)
BOILER = re.compile(r'^(Discovery lead, not cleared to apply|Pay (not independently verified|reported by listing feed)|'
                    r'Check availability, exact dates)', re.I)

def clean(text):
    out = []
    for s in re.split(r'(?<=[.!?])\s+', text or ''):
        s = s.strip()
        if s and not PERSONAL.search(s) and not BOILER.search(s):
            out.append(s)
    return ' '.join(out)

STATUS = {'Eligibility check': 'To review', 'Submitted': 'Applied', 'Preparing': 'Preparing', 'Closed': 'Closed'}

def main(src, dst):
    rows = json.load(open(src))
    out = []
    for r in rows:
        status = STATUS.get(r['status'], r['status'])
        fit = r['fit']
        if fit.startswith('Closed') or r['status'] == 'Closed':
            status = 'Closed'
        elif status == 'To review' and r.get('materials', '').startswith('Batch'):
            status = 'Materials ready'
        if fit == 'Already applied':
            fit = 'Strong fit'
        notes = ' '.join(x for x in [clean(r.get('flags')), clean(r.get('notes'))] if x)
        if re.search(r'HTTP 410|Job not found|do not apply', r.get('notes', ''), re.I):
            status = 'Closed'
        deadline = r.get('deadline') or ''
        m = re.search(r'Reported application deadline (\d{4}-\d\d-\d\d)', r.get('notes', ''))
        if not deadline and m:
            deadline = m.group(1)
        key = f"{r['company']}|{r['role']}|{r['location']}|{r['url']}"
        out.append({
            'id': hashlib.sha1(key.encode()).hexdigest()[:10],
            'company': r['company'], 'role': r['role'], 'location': r['location'],
            'term': r['term'], 'category': r['category'], 'fit': fit,
            'status': status, 'applied': r.get('applied') or '',
            'deadline': deadline, 'pay': r.get('pay') or '',
            'url': r['url'], 'notes': notes, 'added': '',
        })
    json.dump({'updated': __import__('datetime').date.today().isoformat(), 'listings': out}, open(dst, 'w'), indent=1, ensure_ascii=False)
    print(len(out), 'listings written')

if __name__ == '__main__':
    main(*sys.argv[1:3])
