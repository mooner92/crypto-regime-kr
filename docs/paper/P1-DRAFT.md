# P1 — 초안 (작성 가능 절)

> 본문은 영문으로 쓴다. 국내 학회 투고 시 번역하되, P2·P3이 국제 대상이므로
> 용어를 통일해 두는 편이 낫다. 주석·메모는 한국어.
>
> **상태 범례**: ✅ 확정 · ⚠️ 수치 대기 · ❌ 미작성

---

## Title

**Do Korean News Frames Predict the Kimchi Premium? A Pre-Registered Test of
Media Framing and Localized Demand Pressure in Cryptocurrency Markets**

---

## I. Introduction ✅

*(초안. 문단 번호는 편집용)*

**[1]** A large literature links news text to asset returns, yet its findings
replicate poorly. Three recurring problems explain much of this: news volume is
*contemporaneous with or lagging* price rather than leading it; the space of
candidate features is large enough that some subset will appear significant by
chance; and the tests themselves are rarely specified before the data are seen.
The result is a body of work whose effect sizes shrink as scrutiny increases.

**[2]** We address a setting that avoids the first problem structurally and the
remaining two by design. Our observation is that **Korean-language news is
largely absent from the process that forms global cryptocurrency prices.**
Global crypto markets aggregate information continuously across venues and
languages, but the Korean press writes for a domestic audience and is rarely
translated into the inputs of global price discovery. If Korean news carries
information at all, it should carry information about *Korean* market behavior.

**[3]** This motivates our dependent variable. The **kimchi premium** — the
spread between Korean-won cryptocurrency prices and global dollar prices — is a
direct observable of Korea-specific demand pressure. Critically, it is *not*
arbitraged away: capital controls and banking practice make cross-border
arbitrage costly and legally constrained for Korean residents, so the premium
persists and fluctuates as a measure of local imbalance. This gives us a cleaner
identification than testing Korean news against global BTC returns, where any
signal would have to survive competition with the entire world's information set.

**[4]** We further restrict attention to 2017-09 through 2018-12. This window
contains the only period in which Korea was a plurality participant in global
cryptocurrency trading: the kimchi premium reached its historical maximum of
**+58.6% on 8 January 2018**, government intervention was continuous, and press
coverage was saturated. **If Korean news carries a signal, its magnitude should
be maximal here.** A null result in this window is therefore informative about
later periods, not merely about this one.

**[5]** Rather than search over features, we pre-register a single directional
hypothesis. Media framing theory holds that even factual reporting embeds
editorial choice: the same price movement can be framed as a milestone
("Bitcoin breaks 30 million won"), as overheating ("surge raises bubble
concerns"), or as a regulatory event. We hypothesize that a rising share of
**price-framed** articles indicates retail overheating, and therefore *precedes
a decline* in the kimchi premium. The sign is specified in advance; a
significant result with the opposite sign does not count as support.

**[6]** Our contributions:

- **C1.** The first pre-registered test of Korean-language news framing against
  a Korea-specific demand measure, with hypothesis, sign, estimator, thresholds,
  and kill criteria frozen in a public repository before data ingestion.
- **C2.** A quantification of **hindsight leakage** when contemporary LLMs label
  historical text: a controlled comparison of raw, entity-masked, and
  fixed-lexicon labeling of the same corpus around known collapse events.
- **C3.** A quantification of **news archive mutability** — evidence that the
  same query against a national news archive returns materially different
  article sets at different collection times, and the consequences for
  time-series feature construction.
- **C4.** A reproducible pipeline and a reporting protocol under which negative
  results are published with the same weight as positive ones.

> **메모**: [3]이 이 논문의 식별 논거다. 심사자가 "왜 김프인가"를 반드시 물으므로
> 여기서 완전히 답해야 한다. 자본통제 부분은 법률 자문이 아니라
> "차익거래 한계"라는 재무 문헌의 표준 프레임으로 서술할 것.

---

## III. Data ✅ *(표·그림은 적재 후)*

### A. News corpus

Articles are drawn from **BIGKINDS**, the news archive of the Korea Press
Foundation. Retrieval uses a fixed nine-term anchor query (Table I) designed for
precision over recall; the term set is a union across the period because Korean
usage drifted — *가상통화* (government usage, 2016–2020) was displaced by
*가상자산* after the 2020 amendment to the Act on Reporting and Using Specified
Financial Transaction Information. Querying any single term would measure
editorial convention rather than market conditions.

Two properties of the export format govern the analysis:

1. **Article bodies are truncated to 200 characters.** Full text is not
   available at any access tier we could obtain.
2. **The keyword and feature-extraction fields are derived from full text.**
   In a random sample of 200 truncated articles, **51.4%** of feature-extraction
   terms did not appear in the 200-character body or the headline. The
   lexical content of the full article therefore survives even though the
   body does not.

Consequently our **primary unit of analysis is the feature-extraction field**
(a bag of words computed by the archive over the full article), with the
headline as a secondary weighted field and the 200-character lead used only for
co-occurrence disambiguation.

The archive labels duplicate and syndicated items; **26.3%** of rows in a sample
day carried an exclusion flag. We retain these rows and derive two series —
unique events and total placements — whose ratio we treat as an *amplification*
feature (Section IV-B).

### B. Price and exchange-rate data

| Series | Source | Coverage | Note |
|---|---|---|---|
| KRW-BTC daily | Upbit public API | from 2017-09-25 | earliest available; volume is thin until launch (2017-10-24) |
| BTC-USDT daily | Binance public API | from 2017-08-17 | |
| USD/KRW daily | frankfurter.dev | full period | business days only |

The kimchi premium is computed as

    premium_t = P^KRW_t / (P^USD_t × FX_t) − 1

**Effective analysis window: 2017-09-25 to 2018-12-31 (463 days)**, the
intersection of news and price availability, further restricted by a liquidity
floor (Section IV-A).

> **메모**: 표 I(키워드), 표 II(연도별 히트·매체 분포), 표 III(기술통계),
> 그림 1(김프+기사량 시계열)은 적재 후. 그림 1에 2018-01-08 정점 표시.

---

## IV. Methodology ✅

### A. Pre-registration

All hypotheses, transformations, estimators, significance thresholds, pass
criteria, and kill criteria were frozen in a public repository **before any
article data were ingested**. The frozen document, its commit hash, and the
repository URL are given in the Reproducibility Statement. Deviations, if any,
are reported as a separate subsection of Section V rather than silently
incorporated.

Sample-period boundaries were likewise fixed in advance: the start is
determined by data availability (Upbit's first candle), not by inspection of
results. Days on which traded volume falls below 5% of that year's median are
flagged `low_liquidity`; days on which the exchange rate is carried forward from
the previous business day — **30.9% of observations**, since foreign exchange
does not trade on weekends while cryptocurrency does — are flagged `fx_stale`.
Both flags support robustness checks; neither removes rows from the primary
specification.

### B. Feature construction

Raw article counts are not used. Three normalizations are applied in sequence:

1. **Outlet-composition control.** Counts are divided by same-day total archive
   volume. Outlets enter and leave the archive over time, producing structural
   breaks in absolute counts.
2. **Duplication handling.** Using the archive's exclusion flag we form
   `unique` (distinct events) and `total` (all placements), and define
   `amplification = total / unique` as a separate feature capturing how widely a
   given event was syndicated.
3. **Day-of-week standardization.** Article volume depends strongly on weekday:
   in our data Sunday volume is **12%** and Saturday **60%** of a weekday.
   Features are converted to z-scores against an expanding-window mean and
   standard deviation *for that weekday*, and weekday dummies are additionally
   included in all regressions.

**Moving averages are not used.** Section IV-D measures lead–lag structure, and
smoothing destroys precisely the quantity being measured.

Frame classification assigns each article a five-dimensional score over
*price*, *regulation*, *incident*, *adoption*, and *meme* frames, using seed
lexicons expanded by pointwise mutual information within the corpus itself and
manually vetted. **The dictionary-based labels are the primary analysis.** LLM
labels are produced in parallel but are used only as the treatment arm of the
leakage experiment (C2), because (i) dictionary matching is computable in
real time with known latency, and (ii) a contemporary model labeling 2018 text
already knows how 2018 ended.

We do not use sentiment polarity. General-purpose Korean sentiment lexicons
misfire in this domain — *폭등* ("surge") is not straightforwardly positive —
and the coverage is predominantly factual reporting, where polarity has low
discriminative power. The *incident* frame serves the role a negative-polarity
measure would.

### C. Temporal alignment

Articles published on day *t* are matched to returns beginning on day *t+1*.
Upbit daily candles close at 09:00 KST and Binance at 00:00 UTC; because these
boundaries disagree, any within-day alignment would be sensitive to the choice.
Shifting by a full day makes the design robust to that choice at the cost of at
most one day of signal, which is acceptable at our horizons. Publication
timestamps are retained in the data but not used in this study.

### D. Stage 0 — lead–lag screening

We compute cross-correlations between each feature series and BTC returns at
lags *k* ∈ [−10, +10] days, for four feature families: raw normalized volume,
volume residualized on recent returns and realized volatility, frame shares,
and extreme-percentile indicators.

**Stage 0 is adjudicated by lag structure, not significance.** With 21 lags and
multiple families the test count exceeds 100; under multiplicity correction the
required correlation magnitude (≈0.13–0.15 at *n*=463) exceeds effect sizes
reported anywhere in this literature. Stage 0 is therefore a screen: a feature
whose peak lies at *k*<0 is confirmed lagging and is discarded in that form;
features peaking at *k*≥0 proceed. Corrected *p*-values are reported but not
used as a gate. If *all* families peak at *k*<0, the study terminates.

### E. Stage 1 — primary test

| Element | Specification |
|---|---|
| Independent variable | Price-frame share, weekday-standardized |
| Dependent variable | Change in kimchi premium |
| Horizons | 1, 3, 7, 14 days forward |
| Estimator | OLS with weekday dummies; Newey–West HAC, lag = 2*h* |
| Correction | Benjamini–Hochberg over the four primary tests only |
| **Predicted sign** | **Negative** |

Trading volume and BTC returns are examined as secondary dependent variables,
and the remaining four frames as secondary regressors. **All secondary results
are reported regardless of the primary outcome**; they are labeled exploratory
and are not corrected.

The hypothesis passes only if all four hold: (i) at least one horizon
significant after correction at α=0.05; (ii) the coefficient sign matches the
pre-specified negative direction; (iii) signs are consistent across adjacent
horizons; (iv) incremental R² over the baseline exceeds 0.01.

Baselines M0 (constant), M1 (AR(*p*)), and M2 (AR(*p*) plus realized volatility
and volume) are fitted and **frozen before any news feature is joined to the
panel**, so that "the news is merely tracking autocorrelation" is excluded by
construction rather than by argument.

### F. No held-out sample

We do not partition the 463 observations. A 70/30 temporal split would place a
pure bear-market quarter in the test set against a training set containing the
bubble, so failure would be uninterpretable and success would rest on *n*≈120.
**We state plainly that Phase 1 is in-sample under pre-registration and that
out-of-sample validation requires the extension described in Section VI.**
Pre-registration, not partitioning, is the device controlling overfitting here.

> **메모**: F절이 심사에서 반드시 공격받는다. 방어는 "쪼갤 수 없다"가 아니라
> "쪼개면 해석 불가능해진다 + 대신 사전등록으로 통제한다 + 진짜 검정은 Phase 2"의
> 3단 구조로. 숨기지 말고 절 제목에 명시하는 것이 낫다.

---

## V. Results ⚠️ *(표 구조는 확정, 수치 대기)*

**TABLE IV — Stage 0: cross-correlation peak location**

| Feature family | Peak lag *k* | ρ at peak | BH *p* | Verdict |
|---|---|---|---|---|
| F1 raw volume | | | | |
| F2 residualized | | | | |
| F3 frame shares (price) | | | | |
| F4 extreme indicators | | | | |

**TABLE V — Stage 1 primary: price-frame share → Δ kimchi premium**

| *h* | β | HAC SE | *t* | raw *p* | BH *p* | ΔR² vs M2 |
|---|---|---|---|---|---|---|
| 1 | | | | | | |
| 3 | | | | | | |
| 7 | | | | | | |
| 14 | | | | | | |

**TABLE VI — Pass criteria**

| Criterion | Required | Observed | Met |
|---|---|---|---|
| (i) ≥1 horizon significant (BH, α=.05) | yes | | |
| (ii) sign negative | yes | | |
| (iii) adjacent-horizon sign consistency | yes | | |
| (iv) ΔR² over M2 | ≥ 0.01 | | |

**TABLE VII — Secondary results** *(reported in full irrespective of primary outcome)*

**Attempt counter**: __ / 12 (definition: re-runs after design changes made
having seen results).
**Deviations from pre-registration**: __

---

## VII. Threats to Validity ✅

### A. Internal

*Look-ahead.* Features on day *t* are matched to returns from *t+1*, so no
information after the decision point enters any predictor. Baselines are frozen
before the news join. Expanding-window statistics are used for standardization.

*Archive mutability.* We find that the same archive query executed at different
times returns different article sets (Section C3). Because a retroactively
augmented archive is not a point-in-time record, features built from it may
contain a spurious trend. We measure the magnitude directly by comparing two
independent collections of the same period taken four months apart, and report
set differences, the composition of additions, and the stability of the
normalization denominator.

*Hindsight leakage.* Labeling 2018 text with a contemporary language model
introduces information unavailable at the time. Our primary analysis uses a
fixed lexicon and is immune by construction; the LLM arm exists to quantify the
gap under entity masking (Section C2).

*Survivorship.* The Korean exchange API does not serve historical candles for
delisted assets — queries for delisted tickers return 404. Cross-sectional
analysis over Korean prices is therefore infeasible without survivorship bias,
and we restrict this study to a single asset (BTC).

### B. External

Findings pertain to one market, one language, and one 16-month window. The
window was chosen because Korean participation in global crypto trading was at
its historical maximum; this maximizes power but limits generalization, and a
null here constrains later periods more strongly than a positive result would
generalize to them.

### C. Construct

The frame dictionary operationalizes an editorial construct with a lexical
proxy; inter-annotator agreement on a held-out sample is reported. The
feature-extraction field proxies full text, justified by the 51.4% measurement
in Section III-A but not equivalent to it. The kimchi premium proxies Korean
retail demand pressure; it also reflects funding frictions and exchange-specific
liquidity, which we do not separately identify.

### D. Conclusion

*n*=463 daily observations with overlapping horizons; effective independent
observations are fewer, and HAC standard errors address serial correlation but
not the small-sample limitation. The analysis is in-sample. Narrowing to four
primary tests raises power at the cost of coverage: a real effect residing in a
frame we did not designate as primary would be reported only as exploratory.

---

## VIII. Reproducibility Statement ⚠️

Repository: `https://github.com/mooner92/crypto-regime-kr`
Pre-registration document: `wiki/decision/ADR-K004-검정설계.md`, commit `______`,
frozen `2026-08-11`.

**Article text is not redistributable** and is therefore excluded from the
repository; all code, aggregate statistics, audit results, and the keyword
registry are included. Acquisition instructions for the corpus are given in
`wiki/protocol/`.
