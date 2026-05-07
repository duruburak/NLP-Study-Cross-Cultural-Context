from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from utils import contextual_collocates, kwic_examples, sentence_counts, top_ngrams


def save_bar_plot(df: pd.DataFrame, path: Path, title: str) -> None:
    if df.empty:
        return
    fig, ax = plt.subplots(figsize=(10, 5))
    labels = [f'{c} / {l}' for l, c in zip(df['language'], df['concept'])]
    ax.bar(range(len(df)), df['sentence_count'])
    ax.set_xticks(range(len(df)))
    ax.set_xticklabels(labels, rotation=45, ha='right')
    ax.set_title(title)
    ax.set_ylabel('Sentence count')
    fig.tight_layout()
    fig.savefig(path, dpi=200)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description='Analyze cross-cultural concept corpus.')
    parser.add_argument('--input', type=Path, default=Path('data/corpus.csv'))
    parser.add_argument('--output-dir', type=Path, default=Path('results'))
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(args.input)
    counts = sentence_counts(df)
    collocates = contextual_collocates(df)
    bigrams = top_ngrams(df, n=2, top_k=20)
    trigrams = top_ngrams(df, n=3, top_k=10)
    kwic = kwic_examples(df)
    counts.to_csv(args.output_dir / 'sentence_counts.csv', index=False)
    collocates.to_csv(args.output_dir / 'collocates.csv', index=False)
    bigrams.to_csv(args.output_dir / 'bigrams.csv', index=False)
    trigrams.to_csv(args.output_dir / 'trigrams.csv', index=False)
    kwic.to_csv(args.output_dir / 'kwic_examples.csv', index=False)
    save_bar_plot(counts, args.output_dir / 'sentence_counts.png', 'Sentence counts by language and concept')
    lines = ['# Analysis Summary', '', '## Sentence counts', counts.to_markdown(index=False), '', '## Top collocates']
    for (language, concept), group in collocates.groupby(['language', 'concept']):
        lines.append(f'### {language} / {concept}')
        lines.append(group.head(10).to_markdown(index=False))
        lines.append('')
    lines.append('## KWIC examples')
    for (language, concept), group in kwic.groupby(['language', 'concept']):
        lines.append(f'### {language} / {concept}')
        for item in group['kwic'].head(3):
            lines.append(f'- {item}')
        lines.append('')
    (args.output_dir / 'summary.md').write_text('\n'.join(lines), encoding='utf-8')
    print(f'Analysis written to {args.output_dir}')


if __name__ == '__main__':
    main()
