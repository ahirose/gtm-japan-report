# Japan Market GTM Strategy Report: Devin
Date: 2026-08-14 / Region: Japan / Perspective: Neutral third-party analysis / Audience: Leadership and GTM leaders / Scope: A (product-wide, market-wide)

## Executive Summary

Devin (Cognition) is not a completion-style coding assistant; it is an **autonomous AI software engineer**. It plans, implements, tests, and opens pull requests asynchronously in a cloud sandbox (MicroVM). After acquiring Windsurf, Cognition unified Desktop IDE and CLI under the same brand. The May 2026 Series D disclosed a $26B valuation and ~$492M annualized revenue run-rate, with official claims of >10x enterprise usage growth year-to-date. In Gartner’s 2026 Magic Quadrant for Enterprise AI Coding Agents, Cognition is a **Challenger** (Leaders: Anthropic, Cursor, GitHub, OpenAI). Secondary coverage of the MQ cites integration/customization burden, opaque ACU billing, and weak self-serve conversion as caution points.

In Japan, Cognition opened its **first Asian entity** in April 2026, led by Takumi Masai (former president of Datadog Japan). Public customers include DeNA (2,000+ employees on VPC), Mizuho Securities (large-scale financial deployment), and AI inside. Partners include SHIFT (Japan’s first master partner), CTC, SB C&S (first Japan distributor), DeNA, Toyota Tsusho, and ULS. As of May 2026 the Japan GM reported **1,582% YoY growth in Japan users** and 140% growth in adopting companies. Individual developer share still sits behind Copilot, Claude Code, and Cursor.

**Tier 1**: (1) SIers / QA / custom-development firms (use internally, then deliver to clients), (2) mid-to-large digital natives (games/internet/in-house engineering), (3) large financial institutions. **Core positioning**: an AI software engineer that burns down legacy modernization and ticket backlogs with auditable autonomous agents. **Honest limits first**: Devin often loses the daily in-IDE coding experience to Cursor/Copilot/Claude Code; ACUs are hard to put in a Japanese approval memo; outcomes depend on task design and review gates.

The first 90 days should concentrate on partner playbooks (migration, security, success criteria), Japanese approval packs from DeNA/Mizuho/AI inside, localizing ACU-to-hours math plus the Productivity Guarantee, and continuing Tokyo Merge / a Japan community.

---

━━━━━━━━━━━━━━━━━━━━━━━━━━
Part 1 | Research (fact-based, all cited)
━━━━━━━━━━━━━━━━━━━━━━━━━━

## 1. Product status (Devin)

### Category and official positioning
Devin is an **autonomous AI software engineer** from Cognition (San Francisco, founded 2023, CEO Scott Wu). The company markets “the first autonomous software engineer,” with humans as architects and agents on repetitive engineering. Tasks are assigned from Slack/Teams/Jira/Linear; Devin uses an IDE, shell, and browser inside a sandbox through plan → test → PR. Surfaces are **Devin Cloud (web) / Devin Desktop / Devin CLI** (Sources: cognition.com, docs.devin.ai, ITmedia 2026-06-24).

The category is not “AI code assistant (completion)” but Gartner’s 2026 **Enterprise AI Coding Agents** (asynchronous plan-act-verify) (Source: Virtualization Review summary of the Gartner MQ, 2026-06).

### Recent releases and roadmap
- **Windsurf acquisition (2025-07-14)**: agentic IDE, IP, ~$82M ARR, 350+ enterprise customers; later folded into Devin Desktop (Sources: cognition.com/blog/windsurf; cognition.com/blog/one-year-of-building-together).
- **Cognition for Government (2026-02)**: official government offering announced.
- **SWE-1.6 / 1.7**: in-house software-engineering models. SWE-1.7 (2026-07-08) ships in Devin Web/Desktop/CLI. Cognition reports 42.3% FrontierCode 1.1 Main, 81.5% Terminal-Bench 2.1, 77.8% SWE-Bench Multilingual (vendor benchmarks; trails Opus 4.8 on some) (Source: cognition.com/blog/swe-1-7).
- **Devin Fusion (2026-06-29)**: site headline “Frontier Performance at 35% Lower Cost.”
- **The Interaction Company (2026-07-23)**: announced on the homepage; conversational capabilities reported; deal terms **unconfirmed**.
- **AI Productivity Guarantee (2026-06-04)**: for enterprises, if delivered engineering value is below spend, Cognition funds usage with credits up to $10M. Measurement is Cognition’s own hour estimator (Sources: cognition.com/blog/ai-guarantee; devin.ai/guarantee). **Not a third-party TEI study.**

### Pricing (including Japan availability)
Self-serve was restructured in 2026 away from the old ~$500/month Team + pure ACU model toward subscription quotas plus overage (Sources: devin.ai/pricing, checked 2026-08-14).

| Plan | Official price | Primary buyer |
|---|---|---|
| Free | $0 | Light agent quota; unlimited Tab/inline; limited models |
| Pro | $20/month | Frontier models, Devin Cloud; overage at API pricing |
| Max | $200/month | Pro plus much higher quotas |
| Teams | $80/month + $40/full seat | Sharing, admin analytics, priority support; flex seats share quota |
| Enterprise | Contact sales | SSO, centralized admin, VPC/dedicated deploy, named support. **Billed in ACUs per order form** |

(Sources: devin.ai/pricing; Enterprise ACUs: docs.devin.ai/admin/billing/enterprise)

No public JPY list price or standard domestic invoicing page was found. Licenses move **direct plus partners** (SHIFT, CTC, SB C&S, etc.). Overage and ACUs are the predictability issue in Japanese procurement (consistent with Gartner cautions below).

### References (Japan / peer)
**Japan (public)**
- **DeNA**: Strategic partnership July 2025; alpha/beta over ~six months; company-wide March 2026. 2,000+ employees enabled (ITmedia reported ~3,000). VPC in DeNA’s cloud plus SSO. Perl→Go migration: ~6 months estimated → ~1 month (~6x). Wonderia Yokohama app ~2x faster. Offshore acceptance from days to hours. Non-engineer spec checks up to 10x faster; analytics 3x+; sales estimates 8x (Sources: dena.com/jp/news/5356, 2026-03-04; devin.ai/ja/customers/dena). DeNA AI Link also sells enablement in Japan.
- **Mizuho Securities**: Trial from Sep 2025, production Apr 2026. ULS supported a first large-scale Japan FI deployment with a dedicated environment. Mizuho FG has stated up to ¥100B AI investment for FY2026–28 (Sources: ulsconsulting.co.jp, 2026-01-22; ITmedia 2026-01-22). Secondary articles cite 70–90% effort reduction; **the ULS official release does not include that figure (unconfirmed)**.
- **AI inside**: Two engineers plus Devin shipped Leapnet in ~3 months vs. 6+ planned; 3.5x PR merge rate; perceived 3x+ speed. Mix shifted from ~50/50 Copilot to 80–90% Devin by autumn (Source: devin.ai/ja/customers/ai-inside).

**Global (Series D post)**: Citi, Mercedes-Benz, Goldman Sachs, Elevance, Dell, Santander, U.S. Army and Navy, Infosys, Cognizant, and others. Cognition claims Mercedes compressed an eight-month legacy program to eight days and Itaú auto-remediates 70% of detected vulnerabilities (Source: cognition.com/blog/series-d, 2026-05-27). Goldman’s pilot was reported by CNBC in July 2025.

### Analyst evaluation
Gartner **Magic Quadrant for Enterprise AI Coding Agents** (2026-05-20, new category):
- **Leaders**: Anthropic, Cursor, GitHub, OpenAI
- **Challengers**: AWS, Google, Alibaba Cloud, **Cognition**
- Public secondary sources report cautions on Cognition: heavy integration/customization, abstract ACU unit, low self-serve conversion (Sources: Virtualization Review 2026-06-05; Dawn Liphardt. **Paid Gartner original not accessed**).

No Forrester Wave placement was identified in this research.

### Funding and ownership (continuity)
- Series D (2026-05-27): >$1B at **$26B** post-money. Led by Lux Capital, General Catalyst, 8VC; existing Founders Fund and others; new Ribbit, Atreides, Layer Global. **$492M** run-rate revenue; >10x enterprise usage YTD; CEO told TechCrunch ~50% MoM enterprise usage for six months (Sources: cognition.com/blog/series-d; TechCrunch 2026-05-27).
- Cognition says Devin commits **89%** of its own engineers’ code (same).
- 2026-08-12 Bloomberg/TechCrunch: talks of a round at **~$40B** tied to a ~$1B run-rate. **Unconfirmed** (Source: TechCrunch 2026-08-12).
- Private company. Capital is a continuity positive; valuation spikes versus well-funded peers (Cursor and others) still show up in CIO “vendor stability” questions.

### Japan go-to-market presence
- **Japan entity**: announced 2026-04-09, first Asia office. President & GM **Takumi Masai** (IBM, Pivotal, Microsoft, Workday, Datadog Japan). Field CTO Akira Shibata spoke at the June strategy briefing (Sources: cognition.com/blog/launching-in-japan; ITmedia 2026-04-09, 2026-06-24).
- **Japanese site**: devin.ai/ja. Claims SOC 2 Type II, ISO/IEC 27001, dedicated SaaS, zero data retention.
- **Partners listed**: ITOCHU Techno-Solutions (CTC), SHIFT, SB C&S, DeNA, Toyota Tsusho, ULS Consulting, others.
  - SHIFT: first Japan master partner (2026-02-19). Dedicated (VPC/dedicated SaaS) vs Standard Enterprise; Japanese onboarding through adoption.
  - SB C&S: first Japan distributor (2026-03-23) for Devin and Windsurf.
  - CTC: launched offering 2026-04-22. License plus guardrail design and quality-verification process; leans on financial/manufacturing SI pedigree.
  - ULS: Mizuho implementation; financial professional services.
- **Community**: Tokyo Merge at launch; Masai said a Japan community is planned in 2026 (ITmedia 2026-06-24).
- **Japan KPIs (company)**: as of May 2026, Japan users +1,582% vs 2025, adopting companies +140%. Pre-April mostly partner-led; more direct deals after the entity (same).

Japan field CTO highlights **MicroVM** isolation per agent as a technical differentiator (same).

---

## 2. Competitive landscape

Competitors include other products **and** completion-tool stacks, status quo, homegrown scripts, and SI staff-augmentation. Devin’s battlefield is “throw a ticket, get a PR” asynchronous agents—not keystroke completion.

| Competitor | One-line position | Strength | Weakness | Japan presence | Recent move |
|---|---|---|---|---|---|
| **GitHub Copilot** | Default GitHub/Microsoft assistant | Procurement ease, GHES, awareness | Agentic experience is follower | overflow Apr 2025: 60.1% usage share | 2026 usage-based billing; “start with Copilot” remains |
| **Cursor** | AI-native IDE | Daily DX, Fortune penetration, MQ Leader | Japan entity/resellers were weak as of mid-2026 third-party GTM notes | overflow 20.7%; Kakaku.com, Money Forward, etc. | Agent features; Gartner 2026 Leader |
| **Claude Code** | Terminal-centric high-quality agent | Model quality, fast growth, MQ Leader (Anthropic) | IDE cohesion varies | LAPRAS Jun 2026: Claude family 72.4% among surveyed JP engineers | Enterprise push |
| **OpenAI Codex et al.** | Model-vendor coding agent | Brand, ChatGPT procurement path, MQ Leader | Workflow fit depends on product | Enters via existing ChatGPT enterprise | Gartner 2026 Leader |
| **AWS / Google coding agents** | Cloud-bundled agents | Existing cloud contracts, data residency | Reported as Challengers in 2026 MQ | Often evaluated with AWS/GCP standards | Category redefinition dropped them from Leader (press) |
| **Status quo + SI person-months** | No new tool / outsource the backlog | Lower perceived security risk, existing commercial path | Talent shortage, stuck legacy | Dominant Japan IT spend path | Some SIs adopt Devin as a delivery engine (global Infosys/Cognizant analogue) |
| **In-house agents (Claude/Codex+CI)** | Custom harness | Data sovereignty, custom fit | Operating cost, quality variance | Rising in telecom/IT/advanced in-house shops | Competes with Devin as a “finished agent product” |

**Honest map**: Daily IDE share belongs to Copilot/Cursor/Claude Code. Devin wins more often on (a) long, parallel jobs (migrations, impact analysis, test generation), (b) **VPC/dedicated** environments that pass security, (c) **SI delivery productivity** as a substitute for adding headcount.

---

## 3. Japan market

### Size and growth
- MIC Economic Research, *AI-enabled software development support solutions, FY2026*: FY2024 ¥4.49B → FY2025 ¥6.19B → **FY2026 ¥12.16B**, FY2030 ¥56.0B, CAGR **52.3%** FY2024–30. Growth drivers include test automation, spec visualization, modernization support (Source: Nikkei summary of MIC, 2026-06).
- Global “AI coding” market ~$4B, top three ~70% share (Nikkei, 2026-01). Devin’s Japan revenue share is **unpublished**.
- IDC Japan: domestic AI systems ¥1.3412T in 2024, ¥4.1873T in 2029, CAGR 25.6%; productivity use cases including programming assistance (Source: IDC prJPJ53362125, 2025-05).

### Macro
- **After the 2025 cliff**: legacy refresh moved from forecast to actual cost. Devin marketing leads with COBOL/Perl/VB6-style migrations.
- **IT talent**: METI 2019 IT talent supply-demand study, high scenario, up to 790k shortage by 2030. Post-genAI commentary reframes this toward **skills and productivity**, not headcount alone (Sources: METI 2019; Nikkei explainers). Info-processing job openings still run above the all-occupation average (MHLW via Nikkei).
- **GenAI moving into production**: code-oriented genAI adoption is up; Japan’s financial return from genAI has ranked weak in some international comparisons. Devin’s Guarantee is a “outcomes not tokens” message aimed at that gap.
- **Regulation**: financial FISC and vendor management; public procurement and ISMAP. VPC/dedicated SaaS, no-training, audit logs are the ticket to enter.

### Adoption trends
- overflow (Mar 2025 fieldwork, n=208): 63.4% use coding agents. Copilot 60.1%, Cursor 20.7%, Claude Code 15.4%, **Devin also 10%+**. Requirements and ops usage remain limited (Source: overflow.co.jp/news/7504). **Survey predates the Japan entity**; it does not capture the later +1,582% user claim.
- JetBrains AI Pulse (Jan 2026, global): Copilot 29% work usage; Claude Code and Cursor 18% each.
- LAPRAS (Jun 2026, Japan engineers): 91.8% use AI almost daily. Claude family 72.4%, ChatGPT 50.9%, Copilot 31.5%, Cursor 13.6%. **Devin not in the published top list** (advanced individuals may skew Claude).
- Multi-tool stacks are the norm. The realistic sale is Devin as a **backlog-burn layer**, not a Copilot replacement.

### SI / partner structure
A large share of Japan IT spend flows through SIers. Masai described Japan strategy as (1) **enterprise in-house AI/DX** and (2) **SI delivery productivity** (ITmedia 2026-06-24). Globally Infosys and Cognizant embed Devin in delivery. In Japan, SHIFT (quality/dev), CTC (large SI), ULS (financial depth), SB C&S (distribution), and DeNA (enablement) map onto that structure. **Unlike Cursor’s direct-only model, Devin can ride Japan’s commercial channels—a structural advantage.**

---

## 4. Japanese software buying: criteria and process (this category)

### Shared traits
An autonomous agent is not “another editor plugin.” **Code runs in a cloud VM and PRs are generated**, so InfoSys, security, engineering, procurement, and (in finance) risk all sit in the loop. Nemawashi before ringi, plus a PoC with written success criteria, is nearly mandatory. DeNA used alpha→beta→company-wide; Mizuho ran a 6+ month trial before production—that is the Japan pattern.

### Evaluation criteria (approximate weight for this category)
1. **Security, data location, no training** (VPC/dedicated SaaS, ZDR, SOC 2/ISO 27001, audit logs)
2. **Same-industry, same-scale Japan references** (finance: Mizuho; internet: DeNA)
3. **Vendor continuity** (capital, Japan entity, Japanese support, partner delivery)
4. **TCO predictability** (seats + ACUs; overage and “what is one ACU?” stall deals)
5. **SDLC fit** (GitHub/GitLab, Jira/Linear, Slack, CI, review gates)
6. **Functional fit** (migration, impact analysis, test generation—jobs a PoC can measure)
7. **ROI** (hours saved; the Guarantee is usable if disclosed as vendor-measured)

### By company size
- **Large enterprise**: 6–18 months. Questionnaires, dedicated environments, SI accompaniment, multi-year. Entry may be digital or engineering; company-wide needs CIO/CISO/procurement. Invoice/PO, SSO/SCIM required.
- **Mid-market**: 3–6 months. Eng leader plus InfoSys. SB C&S / SHIFT Standard as path. Price sensitivity and “who can operate this” constrain deals.
- **SMB / individual**: Pro/Max on a card. Decision is experiential vs Copilot/Claude/Cursor. Small ACV, but shadow usage can become a PQL inside a larger account.

### By industry (this category)
- **Financial services**: FISC, audit, vendor management. Mizuho plus Goldman-class overseas peers matter. Dedicated environment is table stakes. Slow cycle; once in, group-company expand is plausible.
- **Internet / games**: thick in-house engineering; speed is a KPI. DeNA-style company rollouts are the template. Security appetite varies by business line.
- **Manufacturing**: legacy (COBOL/custom) plus shop-floor systems. CTC/Toyota Tsusho channels exist, but **public HQ case studies are thin**. PoC success must be defined as completed migration steps.
- **SIers / custom dev**: not “sell and leave”—a factory productivity tool. Conflicts with person-month economics unless leadership commits to an AI-driven delivery model.
- **Public sector**: tenders, ISMAP, fiscal-year budgets. Cognition for Government is U.S.-oriented. **No named Japan public case found.** ITmedia relays company comments that finance and public are moving; no names.
- **Healthcare / pharma**: global AstraZeneca/Evinova story. Japan is slower (GxP, sensitive personal data).

---

━━━━━━━━━━━━━━━━━━━━━━━━━━
Part 2 | Strategy (judgments grounded in Part 1)
━━━━━━━━━━━━━━━━━━━━━━━━━━

## 5. Segmentation

Cuts: **industry × size × buying path (direct vs partner) × job (migration vs daily coding)**.

| ID | Segment | Who, what job, how they buy |
|---|---|---|
| S1 | Digital-native mid-to-large (games/internet/in-house) | CTO/VPoE; hiring race and backlog. Eng-led, relatively fast. DeNA/AI inside pattern. |
| S2 | SIers / QA / custom development | Business heads; headcount and deadlines. Use internally, then on client work. SHIFT/CTC pattern. |
| S3 | Large financials (bank/securities/insurance) | CIO/IT planning; legacy plus audit. SI in the room, dedicated env, long PoC. Mizuho+ULS pattern. |
| S4 | Large manufacturing (legacy refresh, in-house) | Digital office and InfoSys after the 2025 cliff. Via CTC/Toyota Tsusho. Thin public references. |
| S5 | Mid-market via distributors | InfoSys/dev managers; small-team velocity. SB C&S etc. Budget and skill constraints. |
| S6 | Public sector | Specs and certifications; annual budget. Domestic cases and ISMAP unconfirmed. |
| S7 | Individual developers / SMB (PLG) | Personal Pro/Max. Compared directly with other daily IDEs. |

---

## 6. Targeting and priority

Axes follow the default weights (attractiveness: size 25 / growth 20 / pain 25 / budget 20 / tailwind 10; winnability: fit 25 / references 20 / partners 20 / motion 15 / differentiation 20). Mechanical tiers use threshold 3.0. **Investment ranking demotes S4/S5 to Tier 2** because winnability is thinner (Part 1: few public manufacturing references; mid-market ACU learning cost).

| Rank | Segment | Attract. | Win | Combined | Mechanical | **Adopted tier** | Part 1 grounding |
|---|---|---|---|---|---|---|---|
| 1 | S2 SIer / custom | 4.8 | 4.8 | 4.8 | Tier1 | **Tier1** | Japan IT channels; SHIFT/CTC; Infosys-class global precedent; Masai’s two-axis strategy |
| 2 | S1 Digital native | 4.5 | 4.8 | 4.65 | Tier1 | **Tier1** | DeNA company-wide; AI inside; in-house culture; faster decisions |
| 3 | S3 Large financials | 4.8 | 4.2 | 4.5 | Tier1 | **Tier1** | Mizuho; Goldman/Citi; ULS; VPC; AI budgets |
| 4 | S4 Large manufacturing | 4.5 | 3.45 | 3.98 | Tier1 | **Tier2** | Large migration need; thin Japan public references |
| 5 | S5 Mid-market (distribution) | 3.8 | 3.15 | 3.47 | Tier1 | **Tier2** | SB C&S exists; experience war vs Copilot/Cursor and enablement remain issues |
| 6 | S6 Public | 3.25 | 2.25 | 2.75 | Tier2 | **Tier3** | Procurement, certifications, no named cases. Opportunistic |
| 7 | S7 PLG individual/SMB | 3.1 | 2.4 | 2.75 | Tier2 | **Tier3** | Other tools win awareness and daily UX. Keep as a PQL source |

---

## 7. Positioning

Honesty-first preface for every segment: **Devin is not the winner of daily tab-complete. It fits ticket-sized mid-horizon work, legacy investigation/migration, tests and review, and parallel backlogs. Human design and acceptance, plus a security boundary, are prerequisites.**

### S2 (Tier1) SIers / custom
For SI business leaders, Devin is an **AI software engineer on the delivery floor**—plan through test with an auditable agent, so a small team can take larger jobs. Adding person-months or completion tools will not clear migration and impact-analysis queues. Reasons to believe: SHIFT’s reported 30–50% efficiency on some projects (partner claim, project-dependent), Infosys/Cognizant globally, CTC’s financial/manufacturing SI. Limits: conflict with person-month revenue; quality gates must be written into client contracts.

### S1 (Tier1) Digital natives
For in-house CTOs, Devin is a **colleague that asynchronously burns backlog and legacy**. Unlike Copilot/Cursor, it runs long jobs in parallel on VPC and returns PRs. Reasons to believe: DeNA 6x migration and 2,000-person rollout; AI inside 3-month ship. Limits: in-IDE conversational edit is often faster in Cursor/Claude Code; ACU hygiene must be taught.

### S3 (Tier1) Financial services
For financial IT, Devin is an **agent that can run in a dedicated, reviewable environment**. Generic chat AI and IDE extensions fail on code-execution isolation and audit trail. Reasons to believe: Mizuho+ULS, Goldman, SOC 2/ISO, VPC. Limits: dropping it unreviewed onto core banking is fantasy; scoping the PoC and documenting FISC fit *is* the deal.

### S4 (Tier2) Manufacturing
For manufacturing refresh teams, Devin is an **execution engine for visualizing and stepwise-migrating COBOL/custom estates** (DeepWiki + parallel agents). Reasons to believe: official language pairs and Mercedes. Limits: few public Japan factory-IT successes; fitting SI shop-floor process is the real work.

---

## 8. Competitive differentiation (tech, people, service, ROI, proof)

| Axis | Devin | GitHub Copilot | Cursor | Claude Code | Status quo / SI labor |
|---|---|---|---|---|---|
| **Tech** | Long-horizon autonomy on MicroVMs, parallel migration, DeepWiki, model-agnostic + SWE-1.7, VPC. Daily complete via Desktop/Tab (Sources: official, ITmedia) | GH/IDE integration; completion plus agents. MQ Leader | AI-native IDE, agents, MCP. MQ Leader | Strong terminal agents. MQ Leader | No added risk. Speed is human-bound |
| **People** | Japan entity + SHIFT/CTC/SB C&S/ULS/DeNA. Smaller global IDE-style community | Microsoft/GitHub installed base and Japan contracts | Dense developer community; Japan meetups | Anthropic brand, engineer affinity | Incumbent SI relationships |
| **Service** | Named AM; Japanese delivery claimed via partners; Productivity Guarantee | Japan-entity support, fits buying customs | Direct-heavy; Japan support relatively thin in mid-2026 third-party notes | Enterprise packaging catching up | SI resident/maintenance contracts |
| **ROI** | DeNA 6x migration; AI inside 3.5x PRs; Mercedes 8 months→8 days; Guarantee up to $10M (**vendor-measured**). ACUs hard to forecast | Clearer seat economics; many productivity studies | Seats + credits; some quantified JP stories | Token/quota; expensive Max | Person-months are forecastable but expensive and scarce |
| **Proof** | Japan: DeNA, Mizuho, AI inside. Global banks, auto, government. MQ **Challenger** | Category-leading JP share, procurement proof | Many public JP internet cases. MQ Leader | Usage surge. MQ Leader | Comfort of “how we always did it” |

**Honesty**: on Gartner Ability to Execute / Completeness of Vision as reported, Cognition trails the four Leaders. In Japan it can invert that vs Cursor specifically via **entity, channel, financial reference, and VPC**. Do not design the motion as a daily-coding seat war.

---

## 9. Per-target activity plan (what, sequence, how measured)

Sequence rule: **partner enablement and security/ringi packs before demand gen.** PoCs are not demos; write success criteria first (one migration, one impact analysis, one test-gen job).

### Tier1-A: S2 SIers

| Phase | Activity | Prerequisite / order | Leading KPI | Lagging KPI | Source |
|---|---|---|---|---|---|
| 0 Foundation | Joint proposal kit with SHIFT/CTC (quality gates, AI clauses), certified engineers, Japanese runbooks | First | Certified people, joint assets | — | Partner portal |
| 1 Demand | SI events, quality/test webinars, ABM to existing SI clients | After 0 | Co-hosted registrations, partner-sourced leads | — | MA / partner CRM |
| 2 Evaluation | Joint PoC on one live client project; guardrail design (CTC pattern) | After lead | Joint PoCs, success rate | SQL rate | CRM |
| 3 Close | License + SI bundle, multi-year ACU commit | After successful PoC | Proposals | Win rate, partner-sourced mix | CRM |
| 4 Expand | Same SI, next clients; factory standard; case studies | After close | Accounts per SI | NRR, joint stories | CS / partner |

### Tier1-B: S1 Digital natives

| Phase | Activity | Prerequisite / order | Leading KPI | Lagging KPI | Source |
|---|---|---|---|---|---|
| 0 Foundation | One-pager from DeNA/AI inside metrics; VPC pattern; Slack operating rules (DeNA beta) | First | Case pack complete | — | Content |
| 1 Demand | Tokyo Merge, closed VPoE dinners, engineering-blog amplification | After 0 | CTO/VPoE attendance, Cloud PQLs | — | Events / product |
| 2 Evaluation | 30–90 days on one migration or one new service; ACU cap | After interest | PoCs, session success | SQL | CRM / consumption UI |
| 3 Close | Teams→Enterprise, SSO, invoice | After PoC | Proposals | ACV | CRM |
| 4 Expand | Non-eng roles (DeNA sales/analytics), other BUs, case study | After close | Active orgs | NRR | CS |

### Tier1-C: S3 Financials

| Phase | Activity | Prerequisite / order | Leading KPI | Lagging KPI | Source |
|---|---|---|---|---|---|
| 0 Foundation | FISC/vendor checklist, Mizuho-style dedicated reference arch, ULS/CTC alignment | First | Security answer templates, finance pack | — | SE |
| 1 Demand | Financial-IT conferences; CXO meetings in the Mizuho FG AI-investment context (where disclosable) | After 0 | Executive touches on target accounts | — | CRM |
| 2 Evaluation | Long PoC on low-risk work (impact analysis, tests); audit in the room early | After touch | PoCs, security clears | Stage movement | CRM |
| 3 Close | Dedicated-env production contract; group-expand option | After clear | Ringi pack submitted | Win rate, cycle time | CRM |
| 4 Expand | Group companies; batch maintenance; finance community | After close | Group entities | NRR | CS |

S4 manufacturing rides CTC’s S2 motion with “one migration PoC” as the leading KPI (Tier 2). S7 is product PQL plus community only—do not staff AE coverage.

---

## 10. Accelerating GTM motions (PLG / enterprise selling)

**Primary motion in Japan: enterprise + partners. PLG is assistive** (Free/Pro at $20 lets individuals in, but Gartner flags weak self-serve conversion, and the Japan GM has said the focus is enterprise).

### Accelerate PLG
- Shorten time to first **merged PR** on Free/Pro (Japanese quickstart, Jira/GitHub wizards).
- Route users to Desktop/CLI so Devin is “throw work to Cloud,” not “abandon your IDE.”
- PQLs: rising Pro seats on one company domain, weekly Cloud sessions, migration-shaped prompts.
- Normalize shadow IT with SSO and Teamspaces so InfoSys can **contain** rather than ban.
- Remove expand friction: ACU cap alerts and per-org limits (already in Enterprise) explained in mid-market language.

What PLG will not do: close financial or manufacturing production contracts, or move ISMAP-bound public buyers.

### Accelerate enterprise selling
- Executive: TCO of talent shortage × legacy. Use the Guarantee with the $10M cap and vendor-measurement caveat explicit.
- Security ahead of the deal: SOC 2/ISO, ZDR, VPC, no-training, subprocessors, Japanese questionnaires.
- Champion kit: comparison table (keep Copilot, add Devin), PoC success criteria, ACU estimate.
- References: DeNA (internet), Mizuho (finance), AI inside (small elite team). Manufacturing: Mercedes as “overseas analogue,” Japan still to be proven.
- MEDDICC + multi-thread: not only the eng owner—CISO, procurement, SI PM.
- Land and expand: one workstream ACU commit → company seats. DeNA’s three stages are the template.
- Partners: write account-ownership rules before conflict with direct.

### Combine (Product-Led Sales)
Personal Pro/collab → AE sees same-domain growth → security review → Enterprise/VPC. Split KPIs: PLG (activation, PQL) vs enterprise (security clear, ACV, NRR).

---

## 11. KPI system

| Type | KPI | Near-term target logic | Source |
|---|---|---|---|
| Leading | Certified partner SEs | Grow each quarter across SHIFT/CTC/ULS | Partner |
| Leading | Joint PoCs started (S2+S3) | ≥2/month in standup phase | CRM |
| Leading | Mean days to answer security questionnaires | Compress (gate speed) | SE |
| Leading | Tokyo Merge-class attendance by target titles | ≥1/quarter; VPoE/CIO mix | Events |
| Leading | PQLs (paid seats / Cloud use on one company) | Weekly review | Product |
| Lagging | Japan Enterprise ACV | Read migration deals as ACU commit, not seat price | CRM / billing |
| Lagging | Partner-sourced revenue mix | Designing for majority partner mix fits Japan channels | CRM |
| Lagging | Win rate after written-criteria PoCs | Only count those PoCs | CRM |
| Lagging | NRR / active orgs | ACU continuation after company rollout | CS |
| Lagging | Named Japan public case studies | ~1/quarter; quality over rushing manufacturing | Marketing |

Channel hygiene: split direct (S1) vs partner (S2/S3/S5) pipelines; forbid double-counting.

---

## 12. Operating model (roles, skills, headcount)

Headcount is a **Japan standup estimate**. Scale with concurrent deals. Elite in-house buyers (S1) require SEs who can debate as peers.

| Role | Skills / experience | Indicative FTE | Phases |
|---|---|---|---|
| Japan GM (in seat) | Japan enterprise SaaS, executive access | 1 | All |
| Field CTO (in seat) | Agent architecture, Japanese technical narrative | 1 | 0–2, evangelism |
| AE, product companies | Dev tools, CTO/VPoE | 2 | 1–3 (S1) |
| AE, finance/regulated | Financial IT, procurement, SI accompaniment | 1–2 | 1–3 (S3) |
| AE / partner sales | SI economics, indirect | 1–2 | 0–3 (S2) |
| SA/SE | Git, security, VPC, PoC design | 3–4 | 2–4 |
| Partner manager | Plans and conflict rules for SHIFT/CTC/SB C&S/ULS | 1–2 | 0–4 |
| CSM | ACU education, adoption, expand | 2 | 4 |
| Marketing / community | Japanese, developer events | 1–2 | 0–1 |
| Delivery | Keep vendor PS thin; partners implement | Partner-side | 2–4 |
| Executive sponsor | HQ exec travel; financial CXO | 0.2 FTE | 3 |

Ramp: AE+SE+partner manager first; more SE in financial PoCs; CSM after close. Manufacturing borrows CTC SEs; in-house industry SME can stay <1 FTE for now.

---

## 13. Execution issues and remedies

Distinct from residual risk / unknowns.

| Issue | Remedy | Owner / timing |
|---|---|---|
| ACUs cannot be explained in ringi | Japanese “task type × ACU guide,” caps, Guarantee caveats | SE/CS / immediate |
| Copilot/Cursor already company-standard | Position as async backlog layer, not replacement; PoC only on migration-class work | AE / immediate |
| Partner vs direct collision | Account rules (S1 direct; S2/S3 partner-led) plus referral economics | Partner mgr / 0–90 days |
| SI person-month P&L conflict | Translate to gross margin and cycle time for execs; redefine SE job as review | AE S2 / ongoing |
| Long financial reviews | Reuse ULS/CTC dedicated patterns; put audit on the PoC team | SE / per deal |
| No manufacturing reference | Recreate DeNA migration play at one manufacturer; capture metrics even if anonymized | AE+CTC / 6–12 months |
| Skill variance | Hands-on (DeNA’s 200-person workshop pattern); standard tickets/prompts | CSM / right after close |
| Community still thin | Turn the planned 2026 community into DevRel; make Tokyo Merge recurring | Marketing / this year |
| MQ Challenger narrative | Analyst brief plus Japan entity/VPC/finance proof to overwrite “execution” | GM / ongoing |

---

## 14. Risks, assumptions, unknowns

- **Assumptions**: Japan entity and partner investment continue. Product keeps Cloud agent + Desktop as a pair. Self-serve repricing does not contradict Enterprise ACU contracts.
- **Product risk**: autonomous failure or over-trust causing production incidents; company-wide rollout without review gates.
- **Competitive risk**: Claude Code/Cursor/Copilot agent quality closes the gap and “need a dedicated Devin” fades; model vendors bundle discounts.
- **Market risk**: genAI budget hangover; falling SI rates changing buyer hunger.
- **Capital risk**: $40B round is unconfirmed. Valuation headlines reassure continuity *and* invite bubble questions.
- **Unknowns**: Japan paid seats and revenue; Mizuho quantified impact (70–90% is secondary); ISMAP status; Toyota Tsusho’s actual Devin transaction volume; full Gartner caution text; product impact of The Interaction Company; standard JPY invoicing terms.

---

## Sources

1. Cognition homepage — https://cognition.com/ (checked 2026-08-14)
2. Devin Pricing — https://devin.ai/pricing (2026-08-14)
3. Devin Japan site — https://devin.ai/ja (2026-08-14)
4. Launching in Japan — https://cognition.com/blog/launching-in-japan (2026-04)
5. Series D / More Devins — https://cognition.com/blog/series-d (2026-05-27)
6. Windsurf acquisition — https://cognition.com/blog/windsurf (2025-07-14)
7. One Year of Building Together — https://cognition.com/blog/one-year-of-building-together (2026-07)
8. AI Productivity Guarantee — https://cognition.com/blog/ai-guarantee / https://devin.ai/guarantee/ (2026-06-04)
9. SWE-1.7 — https://cognition.com/blog/swe-1-7 (2026-07-08)
10. Enterprise ACUs — https://docs.devin.ai/admin/billing/enterprise
11. TechCrunch Series D — https://techcrunch.com/2026/05/27/ai-coding-startup-cognition-raises-1b-at-25b-pre-money-valuation/
12. TechCrunch $40B talks — https://techcrunch.com/2026/08/12/ai-coding-startup-cognition-reportedly-already-in-talks-to-raise-at-40b-valuation/
13. DeNA company-wide — https://dena.com/jp/news/5356/ (2026-03-04)
14. DeNA customer page — https://devin.ai/ja/customers/dena
15. AI inside customer page — https://devin.ai/ja/customers/ai-inside
16. ULS / Mizuho — https://www.ulsconsulting.co.jp/news/press/2026-01-22.html (2026-01-22)
17. ITmedia Mizuho — https://www.itmedia.co.jp/aiplus/article/2601/22/1260122078/ (2026-01-22)
18. ITmedia Japan entity — https://www.itmedia.co.jp/aiplus/article/2604/09/1260409078/ (2026-04-09)
19. ITmedia strategy (1,582%) — https://www.itmedia.co.jp/aiplus/article/2606/24/2000000124/ (2026-06-24)
20. SHIFT master partner — https://www.shiftinc.jp/news/20260219_cognition_ai/ (2026-02-19)
21. CTC launch — https://www.ctc-g.co.jp/news/release/20260422-02083.html (2026-04-22)
22. SB C&S distributor — https://prtimes.jp/main/html/rd/p/000001012.000022656.html (2026-03-23)
23. overflow survey — https://overflow.co.jp/news/7504 (2025-04; fieldwork 2025-03)
24. MIC via Nikkei — https://www.nikkei.com/article/DGXZRSP709097_Z20C26A6000000/ (2026)
25. Nikkei AI coding $4B — https://www.nikkei.com/article/DGXZQOUC194FE0Z10C26A1000000/
26. IDC Japan AI systems — https://my.idc.com/getdoc.jsp?containerId=prJPJ53362125 (2025-05)
27. Nikkei IT talent shortage — https://www.nikkei.com/article/DGXZQOUC2425Y0U5A221C2000000/
28. Gartner MQ secondary: Virtualization Review — https://virtualizationreview.com/articles/2026/06/05/ai-firms-push-cloud-giants-from-leaders-quadrant-in-gartner-ai-coding-report.aspx (2026-06-05)
29. CNBC Goldman Sachs — https://www.cnbc.com/2025/07/11/goldman-sachs-autonomous-coder-pilot-marks-major-ai-milestone.html (2025-07)
30. LAPRAS engineer survey — https://hr-tech-lab.lapras.com/knowledge/research-report/engineer-survey2026_01/ (2026-06)
31. JetBrains AI Pulse (secondary write-ups of Jan 2026 survey, published Apr 2026)
32. Gartner Enterprise AI Coding Agents Market — https://www.gartner.com/en/articles/enterprise-ai-coding-agent-market
