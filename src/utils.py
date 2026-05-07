from __future__ import annotations

import re
from collections import Counter
from typing import List, Sequence

import pandas as pd

WORD_RE = re.compile(r"[^\W\d_]+(?:'[^\W\d_]+)?|\d+", re.UNICODE)
EN_STOP = {'a','an','the','and','or','but','if','then','than','so','because','as','of','in','on','at','to','for','from','with','without','by','about','into','over','under','through','during','before','after','between','among','this','that','these','those','is','are','was','were','be','been','being','i','you','he','she','it','we','they','me','him','her','us','them','my','your','his','their','our','mine','yours','ours','theirs'}
TR_STOP = {'ve','veya','ile','ama','fakat','ancak','da','de','bu','şu','o','bir','ve','için','gibi','çok','daha','en','mi','mı','mu','mü','ben','sen','o','biz','siz','onlar','olarak'}
ZH_STOP = {'的','了','和','也','就','都','很','在','是','有','不','我','你','他','她','它','我们','他们','这','那'}
TOK = {'english': lambda t:[x.lower() for x in WORD_RE.findall(t)], 'turkish': lambda t:[x.lower() for x in WORD_RE.findall(t)], 'chinese': lambda t:[x.lower() for x in WORD_RE.findall(t)]}
STOPS = {'english': EN_STOP, 'turkish': TR_STOP, 'chinese': ZH_STOP}
TARGETS = {'english': {'love': {'love'}, 'freedom': {'freedom'}, 'time': {'time'}}, 'turkish': {'love': {'aşk','sevgi'}, 'freedom': {'özgürlük','hürriyet'}, 'time': {'zaman','vakit'}}, 'chinese': {'love': {'爱','爱情'}, 'freedom': {'自由'}, 'time': {'时间','时候'}}}

def tokenize(text: str, language: str) -> List[str]:
    return TOK[language](text.replace('​', ' ').strip())

def sentence_counts(df: pd.DataFrame) -> pd.DataFrame:
    return df.groupby(['language','concept']).size().reset_index(name='sentence_count').sort_values(['language','concept'])

def _extract_windows(tokens: Sequence[str], target_set: set[str], window: int = 3):
    for i, tok in enumerate(tokens):
        if tok.lower() in target_set:
            yield i, list(tokens[max(0, i-window):i]), list(tokens[i+1:i+1+window])

def contextual_collocates(df: pd.DataFrame, window: int = 3) -> pd.DataFrame:
    records = []
    for (language, concept), group in df.groupby(['language', 'concept']):
        counts = Counter()
        target_set = TARGETS[language][concept]
        windows = 0
        for sentence in group['sentence']:
            toks = tokenize(sentence, language)
            for _, left, right in _extract_windows(toks, target_set, window=window):
                windows += 1
                for tok in left + right:
                    tt = tok.lower()
                    if tt in STOPS[language] or re.fullmatch(r'\W+', tt):
                        continue
                    counts[tt] += 1
        for tok, count in counts.most_common(20):
            records.append({'language': language, 'concept': concept, 'collocate': tok, 'count': count, 'windows': windows})
    return pd.DataFrame(records)

def top_ngrams(df: pd.DataFrame, n: int = 2, top_k: int = 15) -> pd.DataFrame:
    records = []
    for (language, concept), group in df.groupby(['language', 'concept']):
        counts = Counter()
        for sentence in group['sentence']:
            toks = tokenize(sentence, language)
            toks = [t.lower() for t in toks]
            toks = [t for t in toks if t not in STOPS[language] and not re.fullmatch(r'\W+', t)]
            for i in range(len(toks) - n + 1):
                counts[' '.join(toks[i:i+n])] += 1
        for ng, count in counts.most_common(top_k):
            records.append({'language': language, 'concept': concept, 'ngram': ng, 'count': count, 'n': n})
    return pd.DataFrame(records)

def kwic_examples(df: pd.DataFrame, max_examples: int = 5, window: int = 6) -> pd.DataFrame:
    records = []
    for (language, concept), group in df.groupby(['language', 'concept']):
        target_set = TARGETS[language][concept]
        added = 0
        for sentence in group['sentence']:
            toks = tokenize(sentence, language)
            for i, tok in enumerate(toks):
                if tok.lower() in target_set:
                    left = ' '.join(toks[max(0, i-window):i])
                    right = ' '.join(toks[i+1:i+1+window])
                    records.append({'language': language, 'concept': concept, 'kwic': f'{left} <<{tok}>> {right}'.strip()})
                    added += 1
                    break
            if added >= max_examples:
                break
    return pd.DataFrame(records)
