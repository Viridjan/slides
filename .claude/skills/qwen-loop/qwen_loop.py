#!/usr/bin/env python3
# Proprietà intellettuale di Francesco Antonio Binetti
"""Qwen drafts, Claude verifies, Qwen fixes: repeat until Claude approves.

Usage:
  qwen_loop.py --task "..." [--input FILE ...] [--rules FILE ...]
               [--model qwen4:35b-a3b] [--max-rounds 4] [--out FILE]

Every round is saved in --log-dir (default: ./qwen-loop-runs/<timestamp>/).
Exit code 0 = approved, 1 = still rejected after --max-rounds.
"""
import argparse, json, os, re, subprocess, sys, time, urllib.request

OLLAMA = os.environ.get('OLLAMA_HOST', 'http://localhost:11434')


def degenerate_at(text):
    """Index where the end of text turns into gibberish, or None. Meant to run while the text streams in."""
    words = list(re.finditer(r'\S+', text[-2000:]))[-80:]
    if len(words) == 80 and sum(bool(re.search(r'[^\w\s/\'’-]', w.group())) for w in words) <= 2:
        return text.rfind('\n') + 1  # word salad: 80 words with almost no punctuation or markup
    tail = text[-200:]
    if len(tail) == 200 and len(set(tail)) > 8 and text.count(tail) >= 3:
        first = text.find(tail)
        return text.find(tail, first + 1)  # same block again and again: keep the first copy
    return None


def generate(model, prompt):
    # Penalties off: qwen3.5 ships presence_penalty 1.5, which pushes long pages away from the
    # words they must copy, into endless lists of synonyms. degenerate_at() catches what still loops.
    opts = {'num_ctx': 32768, 'num_predict': 12000,  # long wiki pages hit ollama's default output cap
            'temperature': 0.3, 'repeat_penalty': 1.0, 'presence_penalty': 0.0}
    if os.environ.get('QWEN_THREADS'):  # fewer CPU threads keep the PC usable while Qwen runs
        opts['num_thread'] = int(os.environ['QWEN_THREADS'])
    body = json.dumps({'model': model, 'prompt': prompt, 'stream': True,
                       'think': False, 'options': opts}).encode()
    req = urllib.request.Request(f'{OLLAMA}/api/generate', body, {'Content-Type': 'application/json'})
    text = ''
    with urllib.request.urlopen(req, timeout=1800) as r:
        for n, line in enumerate(r, 1):
            chunk = json.loads(line)
            if 'error' in chunk:
                sys.exit(f'ollama: {chunk["error"]}')
            text += chunk.get('response', '')
            if n % 20 == 0 or chunk.get('done'):
                cut = degenerate_at(text)
                if cut is not None:  # leaving the with block closes the connection, which stops ollama
                    return text[:cut].strip(), True
    return text.strip(), False


def ask_qwen(model, prompt, tries=3):
    best = ''
    for i in range(1, tries + 1):
        text, looped = generate(model, prompt)
        if not looped:
            return text
        print(f'Qwen in loop (tentativo {i}/{tries}), testo ripetuto scartato', file=sys.stderr)
        best = max(best, text, key=len)
    return best  # clean but incomplete: the reviewer lists what is missing


def ask_claude(prompt):
    r = subprocess.run(['claude', '-p'], input=prompt, capture_output=True, text=True, timeout=1800)
    if r.returncode:
        sys.exit(f'claude -p fallito: {r.stderr.strip()}')
    return r.stdout.strip()


def parse_verdict(text):
    """First non-empty line decides: APPROVATO or DA CORREGGERE. Anything else counts as rejected."""
    lines = [l for l in text.splitlines() if l.strip()]
    first = lines[0].strip().strip('*#').strip().upper() if lines else ''
    return first.startswith('APPROVATO'), '\n'.join(lines[1:]).strip()


def files_block(paths, title):
    return ''.join(f'\n\n### {title}: {p}\n```\n{open(p, encoding="utf-8").read()}\n```' for p in paths)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--task', required=True)
    ap.add_argument('--input', nargs='*', default=[], help='files Qwen must analyse')
    ap.add_argument('--rules', nargs='*', default=[], help='rules both models must respect (e.g. CLAUDE.md)')
    ap.add_argument('--model', default='qwen4:35b-a3b')
    ap.add_argument('--max-rounds', type=int, default=4)
    ap.add_argument('--out')
    ap.add_argument('--log-dir', default=os.path.join('qwen-loop-runs', time.strftime('%Y%m%d-%H%M%S')))
    a = ap.parse_args()
    os.makedirs(a.log_dir, exist_ok=True)

    context = files_block(a.rules, 'Regole') + files_block(a.input, 'Input')
    draft, feedback = '', ''
    for rnd in range(1, a.max_rounds + 1):
        if not feedback:
            qp = f'## Compito\n{a.task}{context}\n\nRispondi solo con il risultato richiesto.'
        else:
            qp = (f'## Compito\n{a.task}{context}\n\n## La tua bozza precedente\n{draft}\n\n'
                  f'## Correzioni del revisore (applicale tutte, cambia solo ciò che chiedono)\n{feedback}\n\n'
                  'Rispondi solo con la versione corretta completa.')
        print(f'[round {rnd}] Qwen ({a.model}) scrive…', file=sys.stderr)
        draft = ask_qwen(a.model, qp)
        open(f'{a.log_dir}/{rnd:02d}-qwen.md', 'w').write(draft)

        cp = (f'Sei il revisore. Verifica la bozza qui sotto rispetto al compito, agli input e alle regole: '
              f'correttezza dei fatti, completezza, rispetto delle regole.\n'
              f'La PRIMA riga della risposta deve essere esattamente APPROVATO oppure DA CORREGGERE. '
              f'Se DA CORREGGERE, elenca sotto correzioni numerate, concrete e verificabili, '
              f'indicando il punto esatto da cambiare. Non riscrivere tu la bozza.\n\n'
              f'## Compito\n{a.task}{context}\n\n## Bozza da verificare\n{draft}')
        print(f'[round {rnd}] Claude verifica…', file=sys.stderr)
        review = ask_claude(cp)
        open(f'{a.log_dir}/{rnd:02d}-claude.md', 'w').write(review)
        ok, feedback = parse_verdict(review)
        if ok:
            if a.out:
                open(a.out, 'w').write(draft + '\n')
            print(f'APPROVATO al round {rnd}. Log: {a.log_dir}', file=sys.stderr)
            print(draft)
            return 0
        print(f'[round {rnd}] da correggere:\n{feedback}\n', file=sys.stderr)
    print(f'Non approvato dopo {a.max_rounds} round. Ultima bozza e revisioni in {a.log_dir}', file=sys.stderr)
    return 1


if __name__ == '__main__':
    if sys.argv[1:] == ['--self-test']:
        assert parse_verdict('APPROVATO\n') == (True, '')
        assert parse_verdict('**APPROVATO**') == (True, '')
        assert parse_verdict('\nDA CORREGGERE\n1. x') == (False, '1. x')
        assert parse_verdict('Ok, sembra buono') == (False, '')
        assert parse_verdict('') == (False, '')
        good = '# Titolo\n\nUna regola, con `codice`.\n'
        salad = ' '.join(f'parola{i}' for i in range(100))
        assert degenerate_at(good) is None
        assert degenerate_at(good + salad) == len(good)
        block = ''.join(f'- voce {i}: valore\n' for i in range(20))
        assert degenerate_at(good + block) is None
        assert good + block[:5] in (good + block * 4)[:degenerate_at(good + block * 4)]
        print('self-test ok')
        sys.exit(0)
    sys.exit(main())
