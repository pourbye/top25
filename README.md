# 🏆 Top 25

A small, perfect collection of the **25 most important words** in each language —
**5 English lists + 5 Persian (فارسی) lists**, and *nothing else*.

Every list is:

| # | Standard | What it means |
|---|----------|----------------|
| 1 | ✅ **Real** | Every word is a genuine, attested word — from published corpora & dictionaries, never invented. |
| 2 | ✅ **Correct dictation** | Spelling/orthography checked word-by-word (incl. Persian **ک / ی**, Arabic-style **ك / ي** are rejected). |
| 3 | ✅ **Complete** | Exactly 25 entries per list — no more, no fewer. |
| 4 | ✅ **Consistent sorting** | All lists sorted the same way: **by corpus frequency, rank 1 → 25**. |
| 5 | ✅ **Referenced** | Each list cites the real corpus/dictionary it is based on. |
| 6 | ✅ **Native, never translated** | English lists come from English corpora; Persian lists come from Persian corpora. **No list is a translation of another list.** |

---

## 📚 The 10 lists (that's all — by design)

### 🇬🇧 English (`lists/en/`)

| File | List | Basis |
|------|------|-------|
| [01-verbs.md](lists/en/01-verbs.md) | Top 25 Most Common Verbs | Oxford English Corpus |
| [02-nouns.md](lists/en/02-nouns.md) | Top 25 Most Common Nouns | Oxford English Corpus |
| [03-adjectives.md](lists/en/03-adjectives.md) | Top 25 Most Common Adjectives | Oxford English Corpus |
| [04-phrasal-verbs.md](lists/en/04-phrasal-verbs.md) | Top 25 Phrasal Verbs | BNC (Gardner & Davies, 2007) |
| [05-irregular-verbs.md](lists/en/05-irregular-verbs.md) | Top 25 Irregular Verbs (3 forms) | COCA / standard ELT canon |

### 🇮🇷 فارسی (`lists/fa/`)

| فایل | فهرست | مبنا |
|------|-------|------|
| [01-verbs.md](lists/fa/01-verbs.md) | ۲۵ فعل سادهٔ پرتکرار | فرهنگ فراوانی واژگان فارسی (راتلج، ۲۰۱۷) |
| [02-nouns.md](lists/fa/02-nouns.md) | ۲۵ اسم پرتکرار | فرهنگ فراوانی واژگان فارسی (راتلج، ۲۰۱۷) |
| [03-adjectives.md](lists/fa/03-adjectives.md) | ۲۵ صفت پرتکرار | فرهنگ فراوانی واژگان فارسی (راتلج، ۲۰۱۷) + پیکرهٔ لایپزیگ |
| [04-compound-verbs.md](lists/fa/04-compound-verbs.md) | ۲۵ فعل مرکب پرتکرار | راتلج (افعال مرکب) + پیکرهٔ لایپزیگ |
| [05-adverbs.md](lists/fa/05-adverbs.md) | ۲۵ قید پرتکرار | راتلج + پیکرهٔ لایپزیگ |

> ترتیب همهٔ فهرست‌ها بر اساس **فراوانی در پیکره** است (رتبهٔ ۱ = پرتکرارترین).
> رتبه‌بندی دقیق بین منابع کمی تفاوت دارد؛ ترتیب‌ها «تقریبیِ مبتنی بر پیکره» هستند
> و در هر فهرست دقیقاً ۲۵ واژهٔ بازبینی‌شده آمده است.

---

## 🧹 Quality policy: why there are *only* 10 lists

The curator's rule for this repo: **delete trash, keep perfection.**
Ideas reviewed and deliberately *rejected* (so the repo stays clean):

| Rejected idea | Why rejected |
|---------------|--------------|
| Persian ↔ English paired word lists | A translation list — **banned** by project rules (پیوسته ممنوع: فهرست ترجمه). |
| Themed micro-lists (colors, fruits, animals…) | Too trivial; identical theme in both languages reads as translation; weak references. |
| Frequencies copied from Wikipedia/blog roundups | Unverifiable or circular sources — failed the "Referenced" standard. |
| Persian proverbs / English idioms lists | Cultural matching forces loose translations; not frequency-verifiable. |
| Any list shorter/longer than 25 | Fails the "Complete" standard — exactly 25 or deleted. |

Result: **exactly 10 lists. Perfect or nothing.**

---

## 🔬 Verification (run it yourself)

```bash
python3 scripts/validate_lists.py
```

The validator enforces, for every list:

* exactly **25 unique entries** (no duplicates, numbering 1–25 unbroken)
* **dictation rules**: Persian files may contain only Persian script with correct
  **ک (U+06A9)** and **ی (U+06CC)** — Arabic **ك/ي** are rejected;
  English files only Latin letters
* every file has a **📚 References** section with at least two cited sources
* repo contains **exactly 5 en + 5 fa** lists (stray lists are flagged as trash → delete)

Exit code `0` = everything is perfect. ✨

---

## 🗂️ Repository layout

```
top25/
├── README.md                  ← you are here
├── lists/
│   ├── en/                    5 English lists (Top 25 each)
│   └── fa/                    5 Persian lists (Top 25 each)
└── scripts/
    └── validate_lists.py      QA gate — run it to re-check everything
```

## 📖 Source corpus & dictionary references (shared)

1. **Oxford English Corpus (OUP)** — billion-word 21st-century English corpus;
   top-25 verb/noun/adjective lists published by Oxford Dictionaries alongside the
   *Concise Oxford English Dictionary*, 11th ed. (2006).
2. **Corpus of Contemporary American English (COCA)** — corpus.byu.edu.
3. **Miller, C. & Aghajanian-Stewart, K. (2017)** — *A Frequency Dictionary of Persian:
   Core Vocabulary for Learners*, Routledge Frequency Dictionaries. 5,000 most frequent
   words from a 150-million-word corpus of written & spoken Persian. ISBN 9781138833241.
4. **Leipzig Corpora Collection** — Persian news corpus `fas_news_2020`
   (21,769,260 tokens): https://corpora.uni-leipzig.de/en?corpusId=fas_news_2020
5. **Gardner, D. & Davies, M. (2007)** — “Pointing Out Frequent Phrasal Verbs:
   A Corpus-Based Analysis”, *TESOL Quarterly* 41(2) — BNC-based phrasal-verb frequency.
6. Persian orthography: **فرهنگ معین** and **واژه‌یاب** (vajehyab.com) headword forms;
   English spelling: Oxford / Merriam-Webster standard forms.

---

*Built with 💛 by a joyful senior developer. 10 lists. 250 words. Zero trash.*
