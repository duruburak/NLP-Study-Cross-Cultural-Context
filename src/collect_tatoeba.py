from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd
import requests

DEFAULT_LANGS = {'english': 'eng', 'turkish': 'tur', 'chinese': 'cmn'}
DEFAULT_TERMS = {'english': ['love', 'freedom', 'time'], 'turkish': ['aşk', 'özgürlük', 'zaman'], 'chinese': ['爱', '自由', '时间']}


def fetch_tatoeba_sentences(lang: str, query: str, limit: int = 200, page_limit: int = 4) -> pd.DataFrame:
    base = 'https://api.tatoeba.org/v1/sentences'
    rows = []
    page = 1
    while page <= page_limit and len(rows) < limit:
        params = {'lang': lang, 'q': query, 'limit': min(500, limit - len(rows)), 'page': page, 'is_unapproved': 'no'}
        response = requests.get(base, params=params, timeout=30)
        response.raise_for_status()
        payload = response.json()
        data = payload.get('data', [])
        if not data:
            break
        for item in data:
            rows.append({'id': item.get('id'), 'language': lang, 'query': query, 'sentence': item.get('text', ''), 'source': 'tatoeba'})
        page += 1
    return pd.DataFrame(rows).drop_duplicates(subset=['id', 'sentence'])


def main() -> None:
    parser = argparse.ArgumentParser(description='Collect concept sentences from Tatoeba.')
    parser.add_argument('--out', type=Path, default=Path('data/tatoeba_collected.csv'))
    parser.add_argument('--limit-per-term', type=int, default=200)
    args = parser.parse_args()
    frames = []
    for language, code in DEFAULT_LANGS.items():
        for term in DEFAULT_TERMS[language]:
            try:
                df = fetch_tatoeba_sentences(code, term, limit=args.limit_per_term)
                if not df.empty:
                    df['language_name'] = language
                    df['term'] = term
                    frames.append(df)
            except Exception as exc:
                print(f'[warn] {language}/{term}: {exc}')
    if frames:
        result = pd.concat(frames, ignore_index=True)
        args.out.parent.mkdir(parents=True, exist_ok=True)
        result.to_csv(args.out, index=False)
        print(f'Saved {len(result)} rows to {args.out}')
    else:
        print('No rows collected.')


if __name__ == '__main__':
    main()
