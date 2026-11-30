import json
import os
import signal
import sys
import time
from datetime import datetime

from scholarly import scholarly, ProxyGenerator

SCHOLAR_ID = os.environ['GOOGLE_SCHOLAR_ID']
MAX_ATTEMPTS = 4
ATTEMPT_TIMEOUT = 300  # seconds; without a limit scholarly can retry for hours when blocked


class AttemptTimeout(Exception):
    pass


def _on_alarm(signum, frame):
    raise AttemptTimeout(f'attempt exceeded {ATTEMPT_TIMEOUT}s')


def fetch_author():
    # Route requests through a free public proxy so Google Scholar does not see
    # the (frequently blocked) GitHub Actions IP.
    pg = ProxyGenerator()
    if not pg.FreeProxies():
        raise RuntimeError('no working free proxy found')
    scholarly.use_proxy(pg, pg)

    author = scholarly.search_author_id(SCHOLAR_ID)
    scholarly.fill(author, sections=['basics', 'indices', 'counts', 'publications'])
    if 'citedby' not in author:
        raise RuntimeError('response has no citation count')
    return author


def fetch_with_retries():
    scholarly.set_retries(2)
    has_alarm = hasattr(signal, 'SIGALRM')  # not available on Windows
    if has_alarm:
        signal.signal(signal.SIGALRM, _on_alarm)

    for attempt in range(1, MAX_ATTEMPTS + 1):
        start = time.time()
        try:
            if has_alarm:
                signal.alarm(ATTEMPT_TIMEOUT)
            author = fetch_author()
            print(f'attempt {attempt}: ok in {time.time() - start:.0f}s', flush=True)
            return author
        except Exception as e:
            print(f'attempt {attempt}: failed after {time.time() - start:.0f}s: '
                  f'{type(e).__name__}: {e}', flush=True)
        finally:
            if has_alarm:
                signal.alarm(0)
        if attempt < MAX_ATTEMPTS:
            time.sleep(30)
    return None


author = fetch_with_retries()
if author is None:
    # Exit non-zero so the workflow stops before pushing and keeps the old data.
    sys.exit('all attempts failed')

author['updated'] = str(datetime.now())
author['publications'] = {v['author_pub_id']: v for v in author['publications']}
print(json.dumps(author, indent=2))
os.makedirs('results', exist_ok=True)
with open('results/gs_data.json', 'w', encoding='utf-8') as outfile:
    json.dump(author, outfile, ensure_ascii=False)

shieldio_data = {
    "schemaVersion": 1,
    "label": "citations",
    "message": f"{author['citedby']}",
}
with open('results/gs_data_shieldsio.json', 'w', encoding='utf-8') as outfile:
    json.dump(shieldio_data, outfile, ensure_ascii=False)
