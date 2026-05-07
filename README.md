# 🌍 Cross-Cultural Concept NLP

> Comparative analysis of how **love**, **freedom**, and **time** are expressed across English, Turkish, and Chinese through corpus linguistics and KWIC analysis.

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Quick Start](#-quick-start)
- [Data Sources](#-data-sources)
- [Project Structure](#-project-structure)
- [Concepts & Translations](#-concepts--translations)
- [Analysis Methods](#-analysis-methods)
- [Methodology](#-methodology)
- [Findings](#-findings)
- [Outcomes](#-outcomes)
- [Future Work](#-future-work)

---

## 🎯 Overview

This project investigates cross-linguistic variation in abstract concept framing. By analyzing a multilingual corpus of naturally-occurring sentences, we examine how three foundational concepts—love, freedom, and time—are lexically and contextually realized across three typologically distinct languages.

**Key Insight:** Instead of simple translation tables, we use corpus-based analysis to reveal the linguistic patterns and cultural framings embedded in each language.

---

## ✨ Features

- 📚 **Offline Demo Corpus**: Hundreds of sentences pre-collected across three languages and concepts
- 🔍 **KWIC Analysis Pipeline**: Extract and analyze keyword-in-context examples
- 🤝 **Collocate Extraction**: Identify words that cluster around target concepts
- 📊 **N-gram Analysis**: Bigram and trigram frequency profiling
- 🌐 **Tatoeba Integration**: Optional expansion using the open-source Tatoeba database
- 📖 **Complete Documentation**: Methodology, design rationale, and linguistic findings

---

## 🚀 Quick Start

### Installation

```bash
pip install -r requirements.txt
```

### Run Analysis

```bash
python src/analyze.py --input data/corpus.csv --output-dir results
```

This generates:
- Sentence count summaries
- Collocate rankings
- Bigram and trigram frequencies
- KWIC examples
- Visualization plots

---

## 📊 Data Sources

### Demo Corpus (Built-in)

The `data/` directory contains three corpus formats:

| File | Format | Description |
|------|--------|-------------|
| `corpus.csv` | CSV | Main corpus with metadata |
| `corpus.jsonl` | JSONL | Line-delimited JSON format |
| `corpus_shuffled.csv` | CSV | Randomized version for blind analysis |

Each contains **hundreds of sentences** across:
- 3 languages: English, Turkish, Chinese
- 3 concepts: love, freedom, time
- Multiple sources and contextual metadata

### Tatoeba API (Optional Expansion)

Extend the corpus using the [Tatoeba](https://tatoeba.org/) open-source database:

```bash
python src/collect_tatoeba.py --out data/tatoeba_collected.csv --limit-per-term 200
```

**Parameters:**
- `--out`: Output file path (default: `data/tatoeba_collected.csv`)
- `--limit-per-term`: Sentences per term (default: 200)

---

## 📁 Project Structure

```
nlp-cross-cultural-concepts/
├── src/
│   ├── analyze.py              # Main analysis pipeline
│   ├── utils.py                # Utility functions
│   └── collect_tatoeba.py      # Tatoeba data fetcher
├── data/
│   ├── corpus.csv              # Primary demo corpus
│   ├── corpus.jsonl            # JSON-line format
│   └── corpus_shuffled.csv     # Randomized version
├── notebooks/
│   └── analysis_example.ipynb  # Jupyter notebook examples
├── results/                    # Output directory (generated)
├── tests/
│   └── test_utils.py           # Unit tests
├── pyproject.toml              # Project metadata
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

---

## 🗣️ Concepts & Translations

| Concept | English | Turkish | Chinese (Mandarin) |
|---------|---------|---------|-------------------|
| **Love** | love | aşk, sevgi | 爱 (ài), 爱情 (àiqíng) |
| **Freedom** | freedom | özgürlük, hürriyet | 自由 (zìyóu) |
| **Time** | time | zaman, vakit | 时间 (shíjiān), 时候 (shíhou) |

---

## 🔬 Analysis Methods

The pipeline implements four core analysis types:

| Method | Purpose | Output |
|--------|---------|--------|
| **Sentence Counts** | Measure corpus distribution | CSV table, bar charts |
| **KWIC (Keyword in Context)** | View target words with context | Formatted examples |
| **Collocate Analysis** | Identify co-occurring words | Ranked collocate lists |
| **N-gram Analysis** | Capture multi-word patterns | Bigram & trigram frequencies |

---

## 🛠️ Methodology

The analysis pipeline follows these steps:

1. **Tokenization & Normalization**: Tokenize and normalize text by language-specific rules
2. **Concept Detection**: Identify target concept lexemes (love, freedom, time) in each language
3. **Context Extraction**: Extract KWIC windows (typically 5-10 words left/right)
4. **Collocate Ranking**: Count and rank words co-occurring with targets
5. **Pattern Comparison**: Compare n-gram frequencies and lexical profiles across languages

**Output artifacts** are saved to the `results/` directory as CSV tables and visualizations.

---

## 📈 Findings

### Project Goals

This project compares how abstract concepts are **framed differently** across three languages: English, Turkish, and Chinese.

### Linguistic Patterns

Each language exhibits distinct framing patterns:

- **English**: Prefers explicit nominal style; abstract concepts treated as bounded entities
- **Turkish**: Shows rich agglutinative framing; morphologically complex predications
- **Chinese**: Uses compact relational framing; frequent noun-phrase chaining without overt markers

### Design Rationale

Why a corpus-based approach rather than simple translation equivalents?

> A translation table hides context. A sentence-based corpus lets you inspect which words cluster around each concept and how the surrounding frame shifts by language.

---

## 📝 Data Dictionary

| Field | Type | Description | Example |
|-------|------|-------------|---------|
| `id` | integer | Unique sentence identifier | `42` |
| `language` | string | Language code | `english`, `turkish`, `chinese` |
| `concept` | string | Target concept | `love`, `freedom`, `time` |
| `sentence` | string | Raw sentence text | "Love makes the world go round" |
| `source` | string | Data provenance | `tatoeba`, `demo` |
| `synthetic` | boolean | Demo corpus indicator | `true` / `false` |

---

## 🎓 Outcomes

How languages use the same-meaning words within different contexts?

FREEDOM: Chinese and English use the word "freedom" in similar context such as general community and public rights, on the other hand Turkish also uses the similar context while focuses on individual rights such as rights for speaking.

LOVE: Chinese perceives love as a mutual respect and emotion, English perceives as a companion, Turkish perceives as a poem and links directly to heart.

## 🎓 Outcomes

The corpus analysis revealed significant cross-linguistic variation in how abstract concepts are framed, providing insights into cultural and linguistic differences in conceptualization.

### Love (Aşk / 爱)

- **English**: Love is predominantly framed as an emotional state or relationship, often appearing in romantic contexts with verbs like "fall in" or "be in." Collocates include "true," "deep," and "passionate," suggesting a focus on intensity and authenticity.
- **Turkish**: Love manifests through richer morphological complexity, with agglutinative forms expressing possession and intensity (e.g., "aşkım" - my love). The concept appears in familial and romantic contexts, with collocates emphasizing devotion and sacrifice.
- **Chinese**: Love is expressed through compact relational framing, often in noun phrases like "爱情" (àiqíng - romantic love) or "母爱" (mǔ'ài - maternal love). The analysis shows frequent chaining with emotional verbs, highlighting relational bonds over individual emotion.

### Freedom (Özgürlük / 自由)

- **English**: Freedom is conceptualized as a possession or right, frequently paired with "of" (freedom of speech) or "to" (freedom to choose). Collocates include "personal," "political," and "economic," reflecting Western notions of individual liberty.
- **Turkish**: The concept shows agglutinative richness with forms like "özgürlüğüm" (my freedom). Analysis reveals emphasis on national and personal liberation, with collocates suggesting struggle and achievement.
- **Chinese**: Freedom appears in compact constructions like "自由" (zìyóu), often in political or personal contexts. The corpus shows frequent noun-phrase chaining, with collocates indicating liberation from constraints rather than inherent rights.

### Time (Zaman / 时间)

- **English**: Time is treated as a quantifiable resource or dimension, with expressions like "time management" or "spend time." Collocates include "precious," "limited," and "valuable," suggesting a commodity-like conceptualization.
- **Turkish**: Time appears as "zaman" or "vakit," with morphological variations expressing duration and opportunity. The analysis shows emphasis on time as a gift or burden, with collocates related to work and leisure.
- **Chinese**: Time is perceived as a linear flow of life, with expressions like "时间" (shíjiān) emphasizing progression and cycles. Collocates suggest time as a river or path, contrasting with English's quantitative view.

### Cross-Linguistic Patterns

The KWIC analysis consistently showed:
- **English**: Explicit nominal framing with clear boundaries
- **Turkish**: Rich morphological embedding and contextual depth
- **Chinese**: Compact relational structures with implicit connections

These findings validate the corpus-based approach over simple translation tables, demonstrating how surrounding lexical context reveals deeper cultural framings of universal concepts.

---

## 🚧 Future Work

Planned enhancements to expand scope and analytical depth:

- [ ] **Multi-language Support**: Add more language pairs (e.g., Spanish, German, Japanese)
- [ ] **Dependency Parsing**: Syntactic analysis of concept-bearing constructions
- [ ] **Embedding-based Clustering**: Semantic similarity and concept space mapping
- [ ] **Figurative vs. Literal**: Automatic detection and separation of metaphorical uses
- [ ] **Interactive Dashboard**: Web-based visualization and query interface
- [ ] **Work on Larger Dataset**: Expand corpus with more sentences for increased statistical reliability and pattern detection

---

**Last updated:** May 2026 | **Status:** Active
