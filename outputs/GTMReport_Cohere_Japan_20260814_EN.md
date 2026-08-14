# Japan GTM Strategy Report: Cohere
Date: 2026-08-14 / Region: Japan / Perspective: Independent analysis (includes seller-side recommendations) / Audience: Leadership and GTM leads / Scope: A (full product, full market)

## Executive summary

Cohere is a foundation-model company that bets on **sovereign / private enterprise AI for regulated industries**, not consumer chat. The stack is generation (Command), retrieval (Embed / Rerank / Compass), a workplace agent platform (North), and dedicated inference (Model Vault). VPC, on-premises, and air-gapped deployment are the real contrast with OpenAI and Anthropic. In Japan, Fujitsu became the strategic partner in July 2024 and has **exclusive global rights to commercially offer Takane**, a Japanese-enhanced LLM built on the Command family. The Digital Agency selected Fujitsu’s Takane 32B as one of seven domestic LLMs for trial on the government AI environment “Gennai.” On 5 August 2026 Cohere announced a Japan legal entity and a doubling of APAC tech and sales headcount. The local team is still being stood up.

**Tier 1** is (1) large financial institutions buying privately deployed work agents, (2) central government via the Gennai path, (3) large manufacturers buying design/quality knowledge agents, and (4) mid-market automation sold through Fujitsu Kozuchi. The core position is “enterprise AI that reaches production without sending data outside your perimeter, with retrieval quality and auditable agents.” Cohere should concede up front that it will not win a generic ChatGPT / Claude seat war in Japan.

First moves: incorporate and ship a Japanese security / ringi pack; make the Fujitsu joint-offer split explicit (Takane = language layer, North / Embed / Rerank = workspace and retrieval); land two or three Japan references that name Cohere in finance and manufacturing; support the Gennai trial. Main risks: disappearing behind the Fujitsu brand, SoftBank × OpenAI and NEC × Anthropic taking the market, and the default SaaS data location (US GCP) failing Japanese gatekeepers.

---

Part 1 | Research (fact-based, sourced)
---

## 1. Product — current state

### Category and official positioning
Cohere Inc. (founded 2019, Toronto / San Francisco, CEO Aidan Gomez) sits in **enterprise foundation models plus agent / retrieval platforms**. The public line is “Your data. Your infrastructure,” emphasizing customer control of data and compute (source: cohere.com, checked 2026-08). There is no consumer chatbot. Narrow category: enterprise generative AI + RAG + agents. Broad category: sovereign AI platform.

Product lines (source: cohere.com/products, 2026-08):
- **North**: workplace workspace combining agents, document generation, and grounded search. Enterprise pricing is quote-only.
- **Compass**: intelligent search across fragmented enterprise data.
- **Command**: generative family. **Command A+**, announced 20 May 2026, is a mixture-of-experts model (218B total / 25B active parameters), text + image input, 48 languages, Apache 2.0 open weights. Official claim: runs at W4A4 on 1×B200 or 2×H100 (sources: cohere.com/blog/command-a-plus; docs.cohere.com/docs/command-a-plus, 2026-05-20).
- **Embed / Rerank**: semantic search and reranking. Embed 4 handles text and images; Rerank 4 ships Fast and Pro.
- **Transcribe**: speech-to-text (listed on the product page).
- **Model Vault**: dedicated, fully managed inference.

Command models list Japanese among optimized languages (English, French, Spanish, Italian, German, Brazilian Portuguese, **Japanese**, Korean, Simplified Chinese, Arabic) (source: Cohere docs FAQ, 2026).

### Recent releases and roadmap
- **North** is sold as a security-first agent platform. Vertical examples include North for Banking at RBC (sources: cohere.com/north; TechCrunch / Yahoo Finance, 2025). North Automations (workflow orchestration) was announced 27 July 2026 (source: cohere.com/north).
- **Command A+** (20 May 2026) is positioned for sovereign / critical infrastructure, including EU AI Act-era demand (source: Business Wire / Morningstar, 2026-05-20).
- At a 5 August 2026 Seoul briefing, CRO Frank O'Dowd said Cohere complements rather than replaces existing systems, and that finance, manufacturing, telecom, healthcare, and pharma can run on-premises. The company also described a **trillion-parameter-class model planned within the year** (sources: Digital Today JP; Asiae, 2026-08-05). The latter is a plan; shipment is unverified.

### Pricing (including Japan)
Official pricing is two-tier (source: cohere.com/pricing, checked 2026-08-14).

| Offer | Commercial model | Notes |
|---|---|---|
| North / Compass | Custom (contact sales) | Core enterprise motion |
| Model Vault | Per-instance hourly / monthly (e.g. Embed 4 Small $4/hr, $2,500/mo; Rerank 4 Pro Large $10/hr, $6,500/mo) | Fixed or Flex |
| Command R+ 08-2024 (legacy public list) | $2.50 input / $10.00 output per 1M tokens | Stated in official FAQ |
| Aya Expanse | $0.50 input / $1.50 output per 1M tokens | Research line |
| Command A / A+ and current generation | No public per-token list (sales-led) | Third parties note Bedrock provisioned throughput |
| Trial API | Free, rate-limited, not for production | Developer entry |

Yen list prices and a Japan billing entity are **unverified** until the subsidiary is live. Expected mix: yen contracts via Fujitsu, OCI Japan regions, or USD direct. Third-party sites quote Embed 4 text at $0.12/1M tokens; the live official page emphasizes Model Vault rows, so some token prices still depend on **legacy FAQ**.

### Customers and references
Global names in official or press materials include Dell, Oracle, RBC, Bell, Fujitsu, LG CNS, SAP, Ensemble Health Partners, and a Palantir pilot (sources: Converge Digest, 2025; Yahoo Finance / TechCrunch). RBC’s North for Banking is the most concrete financial-services reference (source: cohere.com/north, quote from RBC’s CSO).

In Japan, **named end-customer stories are scarce**. Visibility runs through Fujitsu.
- 16 July 2024: strategic partnership, joint Takane development, Fujitsu investment, Fujitsu exclusive global distribution of the jointly developed LLM (source: Fujitsu press release, 2024-07-16).
- Takane is embedded in Fujitsu Kozuchi, Data Intelligence PaaS, and Uvance, aimed at private use in finance, government, R&D, manufacturing, and national-security-adjacent work (sources: EnterpriseZine; ZDNET Japan; cohere.com/customer-stories/fujitsu).
- 26 January 2026: Fujitsu Kozuchi Enterprise AI Factory, with Takane at the core of a dedicated environment; trials from February, GA targeted for July 2026 (sources: Fujitsu global PR, 2026-01-26; ZDNET Japan).
- 6 March 2026: Digital Agency selected Fujitsu “Takane 32B” for Gennai trials (source: Digital Agency, 2026-03-06). July 2026 reporting listed Takane 32B among three models to run on domestic cloud (source: ITmedia, 2026-07-14).
- In APAC: LG CNS Korean-specialized model “Jiphyeon,” Singapore CSIT, among others (source: Asiae, 2026-08-05). Some coverage implying a direct Digital Agency collaboration is likely a restatement of the Fujitsu Takane selection; **whether Cohere is a contracting party is unverified**.

### Analyst ratings
This research did not find a primary source placing Cohere as a Leader in a current Gartner Magic Quadrant. Forrester’s Wave on AI Foundation Models for Language last published in Q2 2024, with no mid-2026 refresh noted by secondary buyer guides. Cloud MQs (e.g. Azure) mention Cohere as a model choice (source: Microsoft Azure Blog, 2024). **Japanese IT governance that requires “Gartner Leader” will be a headwind.** Use SOC 2 Type II, ISO 27001, and ISO 42001 (announced 27 June 2025) instead (sources: cohere.com/blog; trustcenter.cohere.com).

### Capital and ownership (going-concern)
Private. Cumulative funding is reported around $1.6B (source: Asiae, 2026-08-05; CB Insights lists about $1.54B). The most cited valuation is **about $7B in a September 2025 round** (Radical Ventures, Inovia Capital, Nvidia, AMD, Salesforce Ventures, PSP, Fujitsu, among others) (sources: CB Insights; multiple reports). CB Insights lists ~$240M FY2025 revenue and a pending $600M round (April 2026) involving Schwarz Group. ARR figures in secondary sources range from $150M+ to $500M and are **not confirmed**. An IPO-experienced CFO (Francois Chadwick) and listing speculation exist; no official IPO declaration was found as of August 2026. Continuity arguments: regulated-industry contracts, hyperscaler / semiconductor investors, Fujitsu’s stake. Weakness: scale versus OpenAI / Anthropic and thin pre-IPO disclosure.

### Japan delivery model
- **Legal entity**: On 5 August 2026 Cohere said it would establish subsidiaries in Korea and Japan, double APAC tech and sales staff, and expand regional footprint fourfold by end-2027 (sources: Asiae; The Elec, 2026-08-05). Incorporation, representative, and address are **unverified** as of this date.
- APAC lead: Hugh Jang, President, Asia-Pacific. APAC hub opened in Seoul in 2025.
- Public Japan talent: Founding Solutions Architect (Yuta Kihara, started July 2026, LinkedIn). At least one Applied ML profile lists Tokyo. Headcount is estimated as very small.
- **Primary partner: Fujitsu**. Oracle (OCI Generative AI model hosting and training infrastructure) is the global second channel (source: oracle.com/customers/cohere). AWS Marketplace lists Rerank / Embed. Azure includes Cohere in model choice.
- Japanese-language SLA, ISMAP listing, and a public FISC mapping are **unverified**. The Trust Center states default hosting on GCP US-Central, with a mode that does not persist customer data on Cohere systems (source: trustcenter.cohere.com). For Japanese finance and government, default SaaS is likely rejected; **private deployment is the default deal shape**.

## 2. Competitive landscape

Competitors include other LLMs, absorption into the Fujitsu brand, status-quo personal ChatGPT use, in-house Llama / domestic open weights, and full custom SI builds.

| Competitor | One-line position | Strengths | Weaknesses | Japan presence | Recent moves |
|---|---|---|---|---|---|
| **OpenAI + SB OAI Japan** | Frontier quality and seat scale | Brand, model quality, SoftBank distribution, FDEs | Data sovereignty / on-prem often lag the pitch | Very high | Crystal intelligence rollout in 2026; SoftBank Group announced ~$3B/year for group deployment (sources: SBG, 2025-02-03; SoftBank, 2026-02-06) |
| **Anthropic + NEC / NTT DATA / Hitachi** | Safety and domain agents | Named financial consortium, SI “customer zero” | On-prem less central than Cohere’s story | Rising fast | Japan entity (2025-08); NEC as first Japan global partner (2026-04); eight financial firms in a 2026-06 collaboration (press reporting, 2026) |
| **Microsoft Azure OpenAI / Copilot** | Ride existing M365 / Entra procurement | Incumbent IT contracts, compliance history | Even dedicated regions read as “Microsoft-dependent” for sovereignty buyers | Default in many large firms | Ongoing Copilot / Azure AI expansion |
| **Google Gemini / Vertex** | Multimodal + GCP | Proximity to search and data | Google’s enterprise share often trails Microsoft in Japan | Medium–high | Vertex model garden |
| **AWS Bedrock** | Neutral multi-model substrate | Incumbent AWS accounts; Cohere itself is on Bedrock | Buying “Bedrock” dilutes a Cohere-only story | High | Rerank 4 on Marketplace |
| **Domestic LLMs (NTT tsuzumi 2, NEC cotomi, PFN PLaMo, ELYZA, etc.)** | Japanese language, domestic development, government | Gennai selection, sovereignty narrative, local support | Often weaker on frontier agents and retrieval components | Rising in public sector and banks | Digital Agency seven-model trial (2026-03-06); domestic-cloud operation announced 2026-07 (ITmedia) |
| **Fujitsu Takane / Kozuchi** | Partner and brand competitor | Coverage, Japanese, dedicated AI Factory | Cohere’s name is easy to lose | High in regulated verticals | 2026-01 AI Factory; Gennai Takane 32B |
| **Status quo / shadow ChatGPT** | No new spend | Fast, cheap | Leakage, no governance | Persistent on the floor | IPA ranked AI-use cyber risk in its 2026 top threats |
| **In-house OSS + SI custom** | Full control | Data never leaves | Ops burden, model drift, talent | Remains in large IT subsidiaries | Open weights (including Command A+) widen the DIY option |

Japan in 2026 is not “foreign frontier vs domestic.” Buyers are moving to **multi-model by workload** (sources: Gennai multi-model trials; NTT DATA and others’ customer-zero strategies). Cohere wins by not replacing everything: **private execution of sensitive workloads plus retrieval (Embed / Rerank) quality**.

## 3. Japan market — current state

### Market size and growth
Definitions differ by firm; treat figures as ranges.
- **IDC Japan** (Worldwide AI and Generative AI Spending Guide 2026V1, March 2026): Japan AI spend **¥2.3725 trillion in 2025** (~$15.8B at ¥150/USD, indicative) to **¥6.8897 trillion in 2029** (~$45.9B), about 2.9×, 2024–2029 CAGR **36.0%**. AI software CAGR **48.9%**. About 20% of Japan IT spend by 2029. IDC calls 2026 the first year of real business use of AI agents. More than half of firms used generative AI by end-2025, mostly translation/summarization; **60% had a PoC that missed expectations** (source: IDC Japan blog, 2026-03).
- **Fuji Chimera Research** (19 March 2026): FY2025 Japan AI-related market **¥1.8301 trillion** (~$12.2B), of which generative AI is **36.4%**. Agent and edge AI expected to accelerate around FY2026 (source: Fuji Chimera PR 26027).
- An older IDC generative-AI-only forecast (April 2024) had ¥101.6B in 2024 → ¥802.8B in 2028, CAGR 84.4% — a narrower definition than “all AI spend.”

Cohere’s addressable slice is not all AI spend; it is **privately deployable foundation models + RAG + agents**. Japan share for that slice is not published.

### Macro factors
- **Labor shortage and government AI**: The Digital Agency cites demographic pressure as the reason for Government AI. Gennai is planned for about 180,000 officials across ministries in FY2026 (source: Digital Agency). Political language around “Japan AX” pushes the public sector to go first (source: ITmedia, 2026-07-14).
- **DX / legacy**: IPA “DX Trends 2026” points (16 July 2026, 1,799 firms) find AI adoption spreading mainly among large firms, effects concentrated on efficiency, “as expected or better” still limited, and limited progress toward new value creation (source: IPA, 2026-07-16).
- **Security**: IPA’s “10 Major Security Threats 2026” ranked “cyber risk around AI use” #3 for organizations for the first time (source: IPA / secondary explainers). Reluctance to send secrets to public cloud creates private-AI demand (source: NTT DATA DATA INSIGHT, 2026-01-08).
- **Sovereign AI**: Cohere cites IDC that 80% of APAC enterprises will prioritize AI sovereignty for core operations (source: Asiae, 2026-08-05; IDC page not independently verified — indirect citation).
- **“2025 cliff”**: Legacy refresh budgets remain, but generative AI is increasingly a separate envelope. For this category, **PoC graveyards and data-residency rules** constrain deals more than the cliff itself.

### Adoption patterns
Copilot / ChatGPT Enterprise SaaS went first. A second wave of **private AI, on-prem, dedicated environments** follows from weak ROI and leakage fear. RAG is becoming table stakes (Fuji Chimera). Agents are the 2026 production story (IDC) but stall without governance. In-house build is strong in telecom / IT / digital natives; finance, manufacturing, and government still buy through SIs.

### SI / partner structure
Large Japanese IT spend still routes through SIs. In 2026 they aligned to frontier camps:
- SoftBank / SB OAI Japan → OpenAI
- NEC (plus Hitachi and NTT DATA in Anthropic reporting) → Anthropic
- Fujitsu → **Cohere (Takane exclusive)**
- NTT DATA runs OpenAI relationships, Anthropic customer-zero, and tsuzumi 2 on Gennai — multi-model

Fujitsu is strong in finance, manufacturing, and government, but is not the default SI in every account that NTT DATA / NEC / Hitachi occupy. A Fujitsu-only bet cedes NEC and NTT DATA books. Oracle Japan / OCI is a second box; OCI share versus AWS / Azure in Japan is **not quantified in this study**.

## 4. How Japanese firms buy (criteria and process)

### Common traits applied to this category
Ringi and nemawashi remain. Generative AI almost always requires a PoC, but IDC’s 60% disappointment rate means **a PoC without success criteria only burns budget**. Stakeholders: business (problem and value), IT (architecture, integration), security / risk (FISC, personal data, trade secrets), procurement (competitive quotes), executives (large spend). Legal and audit join for generative AI. Reference culture is strong; finance stalls without a named peer. Going-concern risk is acute for unlisted AI labs. Japanese human coverage is scored alongside the product.

### Evaluation criteria (typical weight order for enterprise LLM / agents)
1. Data sovereignty and security (no training on prompts, domestic processing, closed network, audit logs)
2. Same-industry, same-scale references
3. Japanese business-document quality (contracts, ringi, specs, forms) and hallucination control (cited RAG)
4. Support (Japanese language, local presence, SI)
5. Vendor continuity (capital, hyperscaler ties, Japan entity)
6. Fit with existing systems / IdP / content stores (SharePoint, Box, SAP, bespoke cores)
7. TCO (GPUs, tokens, SI). “Doesn’t leak / doesn’t go down” often beats a precise ROI model
8. Frontier quality (coding, math). Heavy for generic chat; secondary for sensitive RAG

### By company size
- **Large enterprise**: six to eighteen months. Security questionnaires, PoC, three-vendor procurement. The SI writes the proposal. Top-down “company-wide genAI” runs in parallel with departmental PoCs. Private deployment needs executive approval because of capex.
- **Mid-market**: Fujitsu-style packages (Kozuchi, Private AI on PRIMERGY) are the realistic path. A North America startup selling direct is a poor match. Price sensitivity is high; Command A+ on 2×H100 is a relevant claim.
- **SMB**: ChatGPT / Copilot / domestic APIs. Cohere’s sales-led motion does not fit.

### By industry (this category)
- **Financial services**: FISC, JFSA, personal data. In-datacenter completion is often a condition. RBC helps as “a large foreign bank” but buyers want a named Japanese mega-bank. Cycles are longest. Anthropic + NEC’s 2026 eight-firm financial collaboration makes this a race against time.
- **Manufacturing**: drawings, quality, supply-chain secrets. Often starts in the business unit. Aligns with Fujitsu Uvance manufacturing offers. Multi-site language coverage (Command A+ 48 languages) can differentiate.
- **Public sector**: tenders, fiscal-year budgets, political preference for domestically developed LLMs (explicit in Gennai selection criteria). ISMAP and Government Cloud. Fujitsu is the bidder; Cohere is back-office. Paid procurement in FY2027 is the next peak (source: Digital Agency timetable).
- **Retail / distribution**: speed and cost. Cloud SaaS often suffices; sovereignty messaging is weak.
- **Telecom / IT**: in-house, APIs, multi-model. Embed / Rerank as components can sell. Generation defaults to GPT / Claude.
- **Healthcare / pharma**: sensitive personal data, GxP. Private RAG fits. No public Japan references found; reference culture is a high wall.

---

Part 2 | Strategy (judgments tied to Part 1)
---

## 5. Segmentation

Axes are **industry × size × deployment / buying motion**. The jobs-to-be-done collapse to: cannot send secrets to an external LLM; PoCs never reach production; if retrieval is accurate, generation can be swapped later.

| ID | Segment (named) | Who, what pain, how they buy |
|---|---|---|
| S1 | Large financials — privately deployed work agents | CDO / risk / IT at megabanks and major insurers. Want closed-network agents for underwriting, compliance, research. Multi-year deal with SI (Fujitsu et al.) after FISC review. |
| S2 | Large manufacturing — design/quality knowledge agents | Quality, design, IT. RAG over drawings and past defects to cut shop-floor questions. Via Uvance / Kozuchi or direct North. |
| S3 | Central government — sovereign Government AI (Gennai path) | Digital Agency and ministry IT. Domestic LLM + Government Cloud required. Fujitsu bids; Cohere is behind the model. Paid FY2027 is the prize. |
| S4 | Mid-market automation via SI (Fujitsu Kozuchi) | Mid-market IT. Wants a packaged dedicated environment. Fujitsu sells; Cohere does not appear. |
| S5 | Telecom / IT in-house multi-model (API / RAG) | ML platform teams. Want Embed / Rerank on Bedrock / Azure. Trial → production keys. |
| S6 | Pharma / healthcare — confidential R&D document RAG | Research, PV, regulatory. Closed search over literature and trials. Slow to qualify without industry references. |
| S7 | SMB self-serve generic chat | Owner-operators. ChatGPT is enough. Cohere does not win. |

## 6. Targeting and priority

Two axes follow the standard weights (attractiveness = size, growth, pain, budget, tailwind; ability to win = fit, references, partners, motion, differentiation). Threshold 3.0. Machine output from `prioritize.py` (2026-08-14).

| Rank | Segment | Attractiveness | Ability to win | Combined | Tier |
|---|---|---|---|---|---|
| 1 | S1 Large financials — private agents | 5.0 | 4.45 | 4.72 | Tier 1 (attack) |
| 2 | S3 Public — Gennai path | 4.35 | 4.05 | 4.20 | Tier 1 (attack) |
| 3 | S2 Large manufacturing — knowledge agents | 4.25 | 4.00 | 4.12 | Tier 1 (attack) |
| 4 | S4 Mid-market via Kozuchi | 3.80 | 3.80 | 3.80 | Tier 1 (attack) |
| 5 | S6 Pharma — R&D RAG | 4.00 | 3.25 | 3.62 | Tier 1 (attack)* sequence later |
| 6 | S5 Telecom / IT multi-model | 3.65 | 2.60 | 3.12 | Tier 2 (build the right to win) |
| 7 | S7 SMB generic chat | 2.45 | 1.80 | 2.12 | Tier 4 (pass) |

**Why these tiers (tied to Part 1)**
- S1 ranks first because of FISC / data-residency pain, the RBC vertical reference, Fujitsu’s financial coverage, private North / Command fit, and IDC’s 2026 agent-in-production call. Ability to win is not 5 because Japan mega-bank names are missing and Anthropic + NEC already has eight named financial firms.
- S3 is lifted by Takane 32B on Gennai and FY2027 paid procurement. Motion scores 3 because Cohere cannot bid directly and depends on Fujitsu.
- S2 matches Fujitsu manufacturing offers and trade-secret pain. Public Japan stories are still thin.
- S4 has weak direct-sales efficiency, but Fujitsu packaging lifts ability to win. While the Japan entity is thin, delegate S4 to Fujitsu.
- S6 is attractive but references score 2. Treat as opportunistic (run as Tier 2) until the team is larger.
- S5 has a developer PLG seed (Embed / Rerank) but generation will usually go elsewhere. Grow it as a component.
- S7 matches neither product nor channel.

Indicative resource split: 70% on S1+S2+S3, 15% enablement for S4, 10% DevRel for S5, 5% S6, 0% S7.

## 7. Positioning

Honesty-first umbrella: **“We will not win a generic-chat quality contest against OpenAI and Anthropic in Japan today. We win when sensitive data must stay on your infrastructure, retrieval must be accurate, and agents must be auditable. Japanese document quality at production grade assumes Fujitsu Takane or equivalent continued training. Default SaaS regions are in the United States; regulated deals require private deployment.”**

### S1 Financial services
For closed-network work in large financial firms, Cohere is a privately deployable enterprise AI platform that agentizes review, research, and knowledge with North / Command / retrieval. Unlike ChatGPT Enterprise or Claude, on-prem / air-gap and cited RAG are the design center. Proof: RBC North for Banking, ISO 27001 / 42001, Fujitsu financial coverage. Limits: no public Japanese bank reference; weaker on coding-centric workloads.

### S3 Public sector
For ministry Government AI, Cohere technology (via Takane) is a Japanese-enhanced model already on Gennai as a domestically developed LLM. Unlike overseas SaaS, it can be argued against Government Cloud and Confidentiality-2 handling rules. Proof: Digital Agency selection. Limits: Fujitsu is the contracting party; Cohere cannot bid under its own brand; paid FY2027 demand is not guaranteed.

### S2 Manufacturing
For design and quality knowledge in large manufacturers, Cohere offers multilingual, multimodal retrieval and low-GPU private inference. Unlike generic Copilot, drawings and procedures do not leave the plant. Proof: Fujitsu Uvance / AI Factory; Command A+ image input and two-GPU efficiency. Limits: OT-floor integration is SI work; Cohere does not complete the stack alone.

### S4 Mid-market
For mid-market buyers, Cohere is the engine inside Fujitsu Kozuchi / PRIMERGY “dedicated AI.” Unlike a direct-sales startup, it rides an existing Fujitsu maintenance relationship. Limit: customers see Takane / Kozuchi, so North upsell does not happen automatically.

## 8. Differentiation (technology, people, service, ROI, proof)

Comparables that actually appear in Japanese ringi: **OpenAI (+ SB OAI)**, **Anthropic (+ NEC and others)**, **domestic LLM / in-house**. Azure OpenAI is grouped with OpenAI.

| Axis | Cohere | OpenAI + SB | Anthropic + NEC et al. | Domestic LLM / in-house |
|---|---|---|---|---|
| **Technology** | Command + Embed + Rerank for RAG; North agents; VPC / on-prem / air-gap; Command A+ low-GPU MoE and open weights. Japanese is an official optimized language, but Takane continued training is the production path (sources: product pages; Fujitsu PR; Command A+ docs) | Frontier quality, ecosystem, Crystal / Frontier. On-prem often feels late (sources: SBG / SoftBank PR) | Safety, long context, work agents (e.g. Cowork). Financial co-creation (2026 reporting) | Japanese language, small GPU (tsuzumi-class), domestic development. Often weaker agents and retrieval parts |
| **People** | Few Japan SAs + Fujitsu. Mid-size global developer community. No confirmed official Japan user group | SoftBank enterprise sales, FDEs, huge community | NEC / NTT DATA / Hitachi account graphs; AISI-type ties | NTT / NEC / PFN domestic talent; proximity to government |
| **Service** | SA / AML / CSM for private rollouts (official). Japanese SLA unverified. Fujitsu does implementation and care | SB OAI covers deploy-to-operate. Thick Japanese coverage | SI industry solutions and CoEs | Thick local support; slower model cadence |
| **ROI** | Legacy public token prices are competitive. True TCO is dedicated GPUs + SI. No Forrester TEI found in this study. “A+ on 2×H100” is the cost claim (source: Command A+) | Seat pricing is predictable; value dies if secrets cannot be loaded | Same: seats + SI | Lower GPU, but dual-running a frontier model if quality fails |
| **Proof** | Global regulated names (RBC, Dell, Oracle). In Japan, Takane / Gennai matter most but are **Fujitsu-badged**. MQ Leader status unverified | Advantage in awareness and likely account count (estimate) | 2026 eight named financial firms is heavy | Gennai seven models. Private-sector counts vary |

Honesty: **generic intelligence and Japan people-coverage currently favor OpenAI / Anthropic camps.** Cohere wins on deployment flexibility and retrieval quality (technology), private regulated rollouts (proof), and GPU efficiency (ROI). Service strength is also Fujitsu dependence.

What matters by segment: S1 / S3 = deployment + proof (Gennai, RBC); S2 = retrieval + dedicated environments; S5 = Embed / Rerank technology only.

## 9. Motion plan by target (what, sequence, how to measure)

Sequence rule for Japan: **entity, contracts, security pack, and Fujitsu joint-offer design before demand gen.** In evaluation, pair every PoC with success criteria and ringi collateral.

### S1 Financial services (highest priority)

| Phase | Activity | Sequence | Leading KPI | Lagging KPI | Source |
|---|---|---|---|---|---|
| 0 Foundation | Japan entity; Japanese FISC / security questionnaire pack; Japanese RBC case; joint playbook with Fujitsu financial (North for Banking analogue) | First. Do not contract without an entity | Pack complete; one joint-offer template; certified financial SEs | — | Legal / partner ops |
| 1 Demand | Closed CISO / risk roundtables, Fujitsu co-host; practitioners (FISC), not vanity analyst tours | After 0 | Target-account touches; CISO meetings | — | CRM / events |
| 2 Evaluate | Closed-network PoC. Success = citation precision, zero leakage, latency. Clear security before PoC | After a sponsor exists | PoC count; security-clear rate | SQL rate | CRM |
| 3 Close | Multi-year, staged GPUs; use OCI / Fujitsu as commercial path against three-vendor quotes | After a value review | Use of ringi kit | Win rate, ACV, cycle | CRM |
| 4 Expand | One process → adjacent (compliance → research → sales enablement); case study (named if possible) | 90 days after production | Additional workspaces | NRR, published stories | CSM |

### S3 Public sector

| Phase | Activity | Sequence | Leading KPI | Lagging KPI | Source |
|---|---|---|---|---|---|
| 0 | Support Fujitsu’s Gennai team on model / quantization; evaluation-test readiness | During trial (from 2026-08) | Stable Gennai runtime; ticket time | — | Partner CS |
| 1 | Suppress direct marketing; ministries via Fujitsu | Parallel with 0 | Participating ministries (via Fujitsu) | — | Fujitsu QBR |
| 2 | Feed 2026 trial quality into FY2027 spec | After trial starts | Evaluation metrics aligned to Agency publication | — | Agency / Fujitsu |
| 3 | Fujitsu bids paid procurement from 2027-04; Cohere supplies the back-office quote | After evaluation publication | Bid-support complete | Award | Partner |
| 4 | Local government is a separate tender motion | After central proof | Local pipeline | Count | CRM |

### S2 Manufacturing

| Phase | Activity | Sequence | Leading KPI | Lagging KPI | Source |
|---|---|---|---|---|---|
| 0 | Map North / Compass onto Uvance manufacturing; multimodal drawing demo | Can run parallel to finance | One joint demo | — | Partner |
| 1 | Shop-floor workshops for quality / design (less katakana, more gemba language) | After demo | Workshop count | — | Marketing |
| 2 | RAG PoC limited to one plant and one corpus | After a champion | PoC success rate | — | CRM |
| 3 | Contract for global rollout (multilingual) | After one domestic site | — | ACV | CRM |
| 4 | Other plants and HQ knowledge | After production | Site count | NRR | CSM |

### S4 Mid-market (partner-led)

Cohere activity is Phase 0 enablement (price, win stories, GPU sizing) and quarterly pipeline reviews. KPIs: partner-sourced opportunities and wins. Direct AE touches stay minimal.

### S5 (Tier 2)

DevRel: Japanese “improve existing search in ~10 lines with Embed + Rerank” quickstart; position as a Bedrock / Azure component. AEs pick up PQLs (production-key requests, monthly search volume). Do not push generation models.

## 10. Accelerating GTM motions (PLG and enterprise sales)

**Primary motion is sales-led enterprise.** North, private deployment, and Model Vault are quote-priced; Japan’s core market will not self-serve. PLG is assistive (Trial API, Command A+ open weights, retrieval APIs). Be explicit about what does not apply: large Japanese enterprises will not put North company-wide on a credit card.

### PLG acceleration (limited, do not drop)
- Time-to-value: Trial API plus a Japanese tutorial that improves existing search with Embed + Rerank. Create the aha before a full North PoC.
- In-product spread: North workspace invites need IT approval in private environments, so spread is weak. Multiple apps calling the same search APIs is the real expansion path.
- DevRel: Connect Command A+ Apache 2.0 to IT’s “open-weight evaluation” demand (Hugging Face). Japanese OSS meetups.
- PQLs: production keys, Model Vault trial instances, direct API growth that is not Fujitsu-sourced.
- Individual → team: converting shadow ChatGPT into governed North is rare in Japan; mostly S5.
- Expansion friction: show dedicated-instance monthly cost up front; avoid token-bill shock.

### Enterprise-sales acceleration
- Executive sponsor: TCO story of “doesn’t leak,” “fewer GPUs,” “doesn’t rip out the incumbent SI” (aligned with O'Dowd’s August 2026 remarks).
- Security / procurement ahead of time: Trust Center, SOC 2 / ISO, DPA, subprocessors, and **a first-meeting architecture that does not use US-Central**.
- Champion enablement: shortened §8 comparison, FISC mapping, PoC success-criteria template for ringi.
- Proof: RBC (finance), Gennai (public, Fujitsu-badged), Takane (Japanese). Two named or deeply anonymized domestic commercial stories in 12 months.
- MEDDICC + multi-threading: do not live on a single IT contact; run risk, business, and Fujitsu in parallel.
- Land and expand: one use case + two GPUs first. Company-wide North later.
- Partners: Fujitsu first, Oracle / OCI second, a specialist financial SI as a future second column (needs conflict design versus Fujitsu).

### Combining them (product-led sales)
S5 PQL (search volume, multiple endpoints) → private architecture for the security gate → North with an executive sponsor. S1 is the reverse: enterprise-first. Measure both wheels: PLG = production keys and Rerank queries; enterprise = security clears, ACV, NRR.

## 11. KPI system

### Leading
Japan entity live; Japanese security pack done; Fujitsu joint playbooks; certified partner SEs; multi-thread rate on Tier 1 accounts; PoCs started; Gennai stability; trial → production keys; CISO meetings rather than vanity webinars. Sources: legal, partner portal, CRM, Fujitsu QBR, product telemetry.

### Lagging
Wins, win rate versus OpenAI / Anthropic / domestic, ACV, cycle time, partner-sourced mix, NRR, published Japan stories, Gennai paid-procurement outcome (2027). Sources: CRM, CSM, PR.

### Near-term thinking by tier (12 months, directional)
- S1: 5 PoCs, 1–2 closes (mega-bank cycles are long; judge pipeline quality).
- S3: zero severity quality incidents on Gennai; Takane remains in the 2027 spec.
- S2: 4 PoCs, 1 close.
- S4: Fujitsu Takane / Factory volume (Cohere ARR depends on an **unverified** revenue-share).
- S5: paid production keys and Rerank usage. ARR can stay small.
- Partner-sourced mix: >70% is healthy in stand-up. Too little direct is a brand problem; too much is dependency.

Absolute targets scale with team size. They assume the ~10-person Japan team below; they are not commitments.

## 12. Operating model (roles, skills, headcount)

Headcount is **indicative**. Scale with parallel opportunities and how much is delegated to Fujitsu. Elite in-house teams (S5) require SAs who can debate peer-to-peer with the customer’s ML engineers.

| Role | Skills / experience | Indicative Japan headcount (first 12 months) | Phases |
|---|---|---|---|
| Japan country / sales lead | Large-IT or cloud enterprise sales, regulated industries, English | 1 | 0–4, executive |
| AE | Large finance or manufacturing deals, SI co-selling, MEDDICC | 2 (finance; manufacturing/public) | 1–3 |
| SA / SE | LLM / RAG, private GPUs, FISC / architecture in Japanese. One founding-SA caliber | 2–3 | 0, 2, 4 |
| Partner manager | Fujitsu (required), Oracle, future second SI; channel conflict | 1–2 | 0–3 |
| CSM | Production, case studies, NRR | 1 (add after first wins) | 4 |
| Field marketing | Japanese content, closed events. Do not flood demand gen | 1 | 0–1 |
| Industry SME | Financial risk / FISC. External advisor acceptable at first | 0.5–1 | 2–3 |
| Delivery | Default Fujitsu / customer IT. Cohere AML only on hard problems | 0–1 (AML rotation) | 2–4 |
| APAC / HQ executive sponsor | Hugh Jang and the CRO line | 0.2 FTE-equivalent | 3, executive |

Ramp: now (pre-entity) SA + partner manager + HQ sponsor → AEs after incorporation → CSM after first production. Do not staff marketing heavily first. **About 8–12 people** is the minimum Scope A team. Decide Seoul hub split (support hours, demo environments) immediately.

## 13. Execution challenges and responses

Distinct from residual risk in §14.

| Challenge | Response | Owner / timing |
|---|---|---|
| Fujitsu exclusivity erases the Cohere brand | Contract for co-branding; split North (workspace) vs Takane (model); keep Cohere named in customer stories | Partner manager, 90 days after entity |
| SoftBank × OpenAI and NEC × Anthropic take seats and named logos | Do not collide on generic seats. Sell multi-model: Claude for open work, Cohere for closed | AE / SA, ongoing |
| Default SaaS is US-Central | First collateral is private-only. Never offer SaaS PoCs to regulated buyers | SA, immediately |
| Thin Japan references | Gennai (public) plus one finance and one manufacturing named or deep anonymous case. Translating RBC is not enough | CSM / PR, 12 months |
| Entity, invoicing, hiring not done | Treat incorporation as the critical path. Until then, Fujitsu commercial path and existing global paper | Country lead, CY2026 (aligned to public plan) |
| PoC death (market where 60% missed expectations) | Lock success criteria before contract. Measure retrieval quality and hours. Keep agent scope narrow | SA, standardize in Phase 2 |
| Delivery talent concentrated at Fujitsu | Joint certification, shadowing, Japanese runbooks for Command A+ | Partner, quarterly |
| Commercial: high GPU + SI start cost | A+ on two GPUs; staged contracts; ride existing PRIMERGY / OCI | AE, at proposal |
| In-house teams say “we will run Llama” | Offer A+ Apache 2.0 as the eval option; keep revenue on ops and Rerank | SA, S5 |

## 14. Risks, assumptions, unverified items

### Material risks
- **Product**: frontier gap on coding / generic agents causes IT to shortlist-and-drop. Trillion-parameter plan slips or under-delivers.
- **Competitive**: OpenAI’s Japan exclusive channel and Anthropic’s named banks encroach on sovereign workloads. Fujitsu dual-sources models and deprioritizes Takane.
- **Market**: Gennai paid procurement shrinks with politics or budget. GenAI spend cools in 2027 after PoC fatigue.
- **Execution**: delayed Japan entity, scarce bilingual SAs, channel conflict damaging Fujitsu.

### Assumptions
Budget remains for “sensitive + production.” The Fujitsu relationship holds for 12 months. Command A+ Japanese quality is PoC-viable without Takane (if not, Takane is mandatory).

### Unverified (research limits)
- Japan entity registration, representative, capital, support site.
- Current Fujitsu revenue share and the geographic / product scope of exclusivity after the 2024 announcement.
- Confirmed ARR / revenue (press figures conflict).
- ISMAP listing; official FISC mapping.
- Named Japan end customers in finance and manufacturing.
- Yen / token public prices for Command A / A+.
- Current Gartner MQ placement.
- Third-party ROI (e.g. Forrester TEI).
- Whether the Digital Agency contract is Fujitsu-only or Cohere is a subcontractor.
- Close of the Schwarz Group $600M round.

Re-score tiers and channel mix when these resolve.

## Sources

1. Cohere Products — https://cohere.com/products — checked 2026-08
2. Cohere Pricing — https://cohere.com/pricing — checked 2026-08-14
3. Introducing Command A+ — https://cohere.com/blog/command-a-plus — 2026-05-20
4. Command A+ docs — https://docs.cohere.com/docs/command-a-plus — 2026-05-20
5. Cohere North — https://cohere.com/north — checked 2026-08 (North Automations 2026-07-27)
6. Private deployments — https://cohere.com/private-deployments — checked 2026-08
7. ISO 27001 / 42001 — https://cohere.com/blog/iso-42001-and-iso-27001-certifications — 2025-06-27
8. Trust Center — https://trustcenter.cohere.com/ — checked 2026-08
9. Fujitsu customer story — https://cohere.com/customer-stories/fujitsu
10. Fujitsu × Cohere partnership PR — https://info.archives.global.fujitsu/jp/news/2024/07/16.html — 2024-07-16
11. Fujitsu Kozuchi Enterprise AI Factory PR — https://global.fujitsu/en-global/pr/news/2026/01/26-02 — 2026-01-26
12. ZDNET Japan (AI Factory) — https://japan.zdnet.com/article/35243173/ — 2026-01-26
13. Digital Agency Gennai LLM selection — https://www.digital.go.jp/news/10d55c63-b3e1-42b9-9cc5-93a06943ae0e — 2026-03-06
14. Digital Agency Government AI Gennai — https://www.digital.go.jp/policies/genai
15. ITmedia (Gennai on domestic cloud) — https://www.itmedia.co.jp/business/articles/2607/14/news034.html — 2026-07-14
16. Asiae (Japan / Korea entities, APAC doubling) — https://www.asiae.co.kr/en/article/2026080510543067745 — 2026-08-05
17. Digital Today JP (sovereign AI, trillion-parameter plan) — 2026-08-05
18. The Elec (Korea entity in Q4, deeper Fujitsu) — 2026-08
19. IDC Japan AI market blog — IDC Spending Guide 2026V1 — 2026-03
20. Fuji Chimera Research PR 26027 — https://www.fcr.co.jp/pr/26027.htm — 2026-03-19
21. IPA DX Trends 2026 points — https://www.ipa.go.jp/pressrelease/2026/press20260716.html — 2026-07-16
22. Oracle × Cohere — https://www.oracle.com/customers/cohere/ ; OCI Generative AI GA — 2024-01-23
23. SoftBank Group × OpenAI — https://group.softbank/news/press/20250203_0 — 2025-02-03
24. SoftBank Crystal intelligence / Frontier — https://www.softbank.jp/corp/news/press/sbkk/2026/20260206_01/ — 2026-02-06
25. NTT DATA tsuzumi 2 Gennai selection — https://www.nttdata.com/global/ja/news/topics/2026/032302/ — 2026-03
26. NTT DATA “Private AI” — https://www.nttdata.com/jp/ja/trends/data-insight/2026/0108/ — 2026-01-08
27. CB Insights Cohere financials — https://www.cbinsights.com/company/cohere-7/financials — checked 2026-08
28. Cohere FAQ (languages) — https://docs.cohere.com/docs/cohere-faqs
29. Cohere models — https://docs.cohere.com/docs/models
30. EnterpriseZine / ZDNET Japan (Takane availability, 2024–2025)
31. Converge Digest / Yahoo Finance (North, customer lists, funding)
32. AWS Marketplace: Cohere Rerank v4.0 Pro
33. 2026 secondary reporting on Anthropic Japan, NEC, and eight financial firms (re-confirm on primary press pages)
