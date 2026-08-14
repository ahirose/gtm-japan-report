# Japan Market GTM Strategy Report: Devin
Date: 2026-08-14 / Region: Japan / Perspective: Independent, third-party analysis / Audience: Leadership and GTM leaders / Scope: A (full product, full market)

## Executive summary

Devin (Cognition AI) is not a code-completion assistant. It is an **AI software engineer** that plans, implements, tests, and opens pull requests autonomously. In May 2026 Cognition disclosed a $26B valuation and ~$492M annualized revenue; in August 2026 Bloomberg-sourced reporting described talks around a $40B+ round on a ~$1B run rate. Japan is Cognition’s first Asia hub: Cognition AI Japan was established in April 2026, led by Takumi Masai (formerly President of Datadog Japan). The Japan entity has stated that Japan is Devin’s **second-largest user base after the United States**.

Public Japanese proof points include DeNA (enterprise rollout to 2,000+ employees; ~6x faster Perl-to-Go migration), Mizuho Securities (first large-scale deployment at a major Japanese financial institution; production from April 2026), AI inside (~50% of feature/bug PRs authored by Devin), and Kewpie (78.8% reduction in factory-simulation model effort), plus a partner layer of SHIFT (Japan’s first master partner), CTC, SB C&S, ULS Consulting, Toyota Tsusho, and DeNA. **Relative to Cursor or Copilot, Devin is ahead in Japan on legal entity, SI partners, and a named financial-services reference**—that is the structural difference.

**Tier 1** is (1) internet / digital-native product companies with in-house engineering, (2) large financial institutions modernizing systems around the core, and (3) major SIers and QA firms embedding Devin in delivery. Core positioning: an AI software engineer that lets humans keep design and review while delegating long-horizon tasks and legacy migration to fleets of cloud agents. Limits to state first: **Copilot/Cursor still win daily in-IDE completion; outcomes depend on tests, knowledge, and human review; usage credits can dwarf seat fees.** The first 90 days should concentrate on replicating DeNA/Mizuho-style quantified stories, a joint partner PoC playbook, Japanese security questionnaires, and Product-Led Sales (shadow Free/Pro usage → Teams).

---

━━━━━━━━━━━━━━━━━━━━━━━━━━
Part 1 | Research (fact-based, fully sourced)
━━━━━━━━━━━━━━━━━━━━━━━━━━

## 1. Current state of the product

### Category and official positioning
Devin is the autonomous **AI software engineer / agentic software-engineering platform** from Cognition AI, Inc. (San Francisco; CEO Scott Wu; founded late 2023). The official Japanese site describes an AI software-engineering platform built around a leading cloud agent: assign work from Slack / Teams / Linear / Jira → Devin executes → humans review and merge PRs. The claimed job is not snippet generation. It spans legacy migration (COBOL→Java, Perl→Go, VB6→.NET, and others), documentation via DeepWiki, code review, test generation, and incident response—the full SDLC (source: Devin JP, https://devin.ai/ja, checked 2026-08).

After the Windsurf acquisition (mid-2025), the surface area is **Devin Cloud (autonomous cloud agent) / Devin Desktop (formerly Windsurf, rebranded 2 June 2026) / Devin CLI**. The official story is one workflow from local interactive agents to long-running cloud execution (sources: Cognition “One Year of Building Together”; ToolNav, 2026-06-02).

### Recent releases and roadmap
- **Managed Devins**: a coordinator session splits work and delegates to multiple Devins on isolated VMs (Cognition blog, “Devin can now Manage Devins”).
- **First-party models SWE-1.6 / SWE-1.7**: aimed at long-horizon asynchronous engineering. SWE-1.7 is included on Pro and above; OpenAI, Anthropic, and Google frontier models are routed per task (https://devin.ai/pricing, checked 2026-08; Cognition Series D post, 2026-05-27).
- **Devin Review / DeepWiki / Ask Devin / Automations / Security Swarm**. The Japanese homepage cites anonymous results: 70–90% of security vulnerabilities remediated at a top-50 global bank; 8x unit-test coverage at a top-10 insurer (https://devin.ai/ja, 2026-08).
- **AI Productivity Guarantee** (2026-06-04): for qualifying enterprise customers, if measured engineering value is below spend, Cognition funds usage with credits up to $10M (~¥1.5B at ¥150/$). Measurement is Cognition’s own estimator, **not a Forrester TEI or other independent ROI study** (https://cognition.com/blog/ai-guarantee; https://devin.ai/guarantee/).
- Fast follow on frontier models, including GPT-5.6 in Desktop/CLI (Devin blog, “GPT-5.6 models are now available in Devin”).

### Pricing (including Japan availability)
Self-serve was rebuilt in 2026, retiring Core (pure usage) and the old Team plan (about $500/month entry) (Cognition, “New self-serve plans for Devin”). List prices are in USD; JPY is an approximate conversion at ¥150 per USD.

| Plan | List price | Notes |
|---|---|---|
| Free | $0 (¥0) | Light quota, limited models; unlimited inline edits and Tab |
| Pro | $20/month (~¥3,000) | Individual. Daily and weekly quota, frontier models, Devin Cloud; overage at API-priced on-demand credits |
| Max | $200/month (~¥30,000) | Individual power users. Much larger weekly quota, no daily cap |
| Teams | $80/month minimum (~¥12,000) + $40/month per full seat (~¥6,000) | Unlimited members. Full seats include Pro-equivalent quota and Desktop; flex seats are free and draw shared credits |
| Enterprise | Custom | SAML/OIDC SSO, dedicated deploy (VPC / Dedicated SaaS), audit, priority support. Billing remains on ACUs (Agent Compute Units) |

(Sources: https://devin.ai/pricing; https://docs.devin.ai/admin/billing/self-serve, checked 2026-08.)

Overage is prepaid on-demand credits that roll over. Legacy enterprise commentary still describes ~1 ACU ≈ 15 minutes and ~$8–9/hour; that is a separate lineage from 2026 self-serve (Hakky Handbook, 2026). **Whether Cognition invoices in JPY, and on what reseller terms, is unconfirmed in this research** (estimate: possible via Enterprise and partners).

### Customers and references (Japan / peer verticals)
**Japan**
- **DeNA**: Strategic partnership from July 2025; Devin Enterprise available to 2,000+ employees. A ~6,000-line Perl asset-management API moved to Go in about one month versus a six-month manual estimate (~6x). Mix: Devin 80% / Claude Code 15% / human 5%. Production at end of January 2026 (DeNA, https://dena.com/jp/news/5356/; DeNA Engineering Blog, 2025-12; Nikkei xTECH; https://devin.ai/ja/customers/dena).
- **Mizuho Securities**: Trial from September 2025; production from April 2026. First large-scale Devin deployment at a major Japanese financial institution. ULS Consulting supported a dedicated environment against Mizuho’s security bar. Mizuho Financial Group has stated up to ¥100B (~$670M) of AI-related investment for FY2026–FY2028 (ITmedia AI+, 2026-01-22; ZDNET Japan, 2026-01-23).
- **AI inside / YOUTRUST**: ~50% of DX Suite feature and bug-fix PRs created by Devin; 15% of production features and 20% of fixes (second on the team). Mean time to merge fell from over two days to under one (IT Leaders, 2025-05; ASCII.jp).
- **Kewpie**: With DeNA AI Link. Devin + Devin CLI generated and verified SimTalk for Siemens Plant Simulation. Effort per small model: 8.5 person-days assumed → 1.8 (78.8% reduction) (DeNA, https://dena.com/jp/news/5423/, 2026-08-04; ZDNET Japan).
- A Japan-GM interview also names Mitsubishi UFJ e-Smart Securities, Mitsui Knowledge Industry, Sega Sammy, and Works Applications as customers (ZDNET Japan). **Quantified outcomes for those names are unconfirmed.**

**Global (official Series D post)**: Citi, Mercedes-Benz (vendor claim: an eight-month legacy modernization cut to eight days), Goldman Sachs, Elevance, Dell, Santander, U.S. Army and Navy. Itaú: 70% of vulnerabilities fixed automatically. Infosys and Cognizant embed Devin in delivery (Cognition, “More Devins in More Places”, 2026-05-27).

### Analyst ratings
A Gartner Magic Quadrant or Forrester Wave **cell for Devin itself was not verified from primary sources in this research (unconfirmed)**. Market roundups list Cognition among agentic-coding vendors, while IDE-assistant share surveys (JetBrains and others) put Copilot, Cursor, and Claude Code in front. Devin’s bid is less “developer headcount share” and more **long-horizon autonomy, legacy migration, and enterprise deployment**.

### Funding and ownership
- May 2026: $1B+ raised at $26B+ valuation. Leads: Lux Capital, General Catalyst, 8VC; Founders Fund, Ribbit Capital, and others participated. Disclosed $492M run-rate revenue, >10x enterprise usage since the start of the year, and 89% of Cognition’s own commits authored by Devin (Cognition, “More Devins in More Places”, 2026-05-27; THE DECODER, 2026-05-27).
- 12 August 2026: TechCrunch, citing Bloomberg, reported early talks for a round at $40B+ on a ~$1B run rate. **Not closed** (TechCrunch, 2026-08-12).
- ~July 2025: After Google hired Windsurf leadership, Cognition acquired remaining Windsurf assets for a reported ~$250M (CodePick; NxCode; figure is press-based).
- Private company. Capital is deep; valuation multiples and usage-based revenue volatility remain watch items.

### Japan go-to-market presence
- **Cognition AI Japan**: April 2026, first APAC hub. President and GM Takumi Masai (IBM, Pivotal, Microsoft, Workday, Datadog Japan). Flagship event “Cognition Merge: Tokyo” (Cognition, “Launching in Japan with Takumi Masai”; Masai LinkedIn, 2026-04; ZDNET Japan).
- **Partners listed on the Japanese site**: Itochu Techno-Solutions (CTC), SHIFT, SB C&S, DeNA, Toyota Tsusho, ULS Consulting, and others. Official policy: implementation, onboarding, and ongoing support through domestic partners (https://devin.ai/ja).
  - SHIFT: strategic partnership October 2025; Japan’s first master partner on 19 February 2026. Dedicated vs Standard enterprise tracks; Japanese-language path from land to adoption (https://www.shiftinc.jp/news/20260219_cognition_ai/).
  - SB C&S: first Japan distributor agreement, 23 March 2026, for Devin and (then) Windsurf (PR TIMES, SB C&S).
  - CTC: 22 April 2026, licenses plus guardrail design and quality-verification services, citing finance and manufacturing SI experience (https://www.ctc-g.co.jp/news/release/20260422-02083.html).
- **Security**: SOC 2 Type II (since September 2024), ISO/IEC 27001, zero data retention (ZDR), no training on customer data by default, Dedicated SaaS / customer VPC. Enterprise VPC docs place Devboxes in the customer VPC and the control plane in Cognition’s tenant (Trust Center https://trust.cognition.ai/; docs.devin.ai enterprise deployment; https://devin.ai/ja). **ISMAP listing was not found (unconfirmed).**
- Japanese UI and docs are expanding via the site and partners. Cognition says it is hiring in Japan across engineering, GTM, and partnerships. **Headcount of the Japan entity is unconfirmed.**

## 2. Competitive landscape

The category splits into **AI coding assistance** overall and **autonomous agents that finish tickets**. Devin competes directly in the second, but Japanese purchase requests usually compare it in the same budget line as Copilot and Cursor.

| Competitor | One-line positioning | Strengths | Weaknesses | Japan presence | Recent moves |
|---|---|---|---|---|---|
| **GitHub Copilot** | Default assistant + agents inside GitHub/Microsoft | Leading workplace usage, procurement path, Agent HQ now includes Claude and Codex, IP indemnity | Long-horizon isolated-VM execution is less central than Devin’s pitch | 60.1% in overflow’s Mar 2025 survey; easy SI procurement | 26 Feb 2026: Claude and Codex agents for Copilot Business/Pro; billing moving to AI Credits (GitHub Changelog; GitHub Japan) |
| **Cursor (Anysphere)** | AI-native IDE for daily edit loops through agents | Developer experience, growth, VS Code familiarity | Weak Japan entity/reseller motion as of mid-2026 GTM work | 20.7% overflow; Kakaku.com, Money Forward, and others | Reported ARR surge; stronger agents |
| **Claude Code (Anthropic)** | Terminal-native agentic coding | Agent quality, growth, Bedrock/Vertex data-path options | Weaker IDE cohesion than Cursor | 15.4% overflow; used alongside Devin at DeNA | Also available inside Copilot; Anthropic has a Japan presence |
| **OpenAI Codex** | ChatGPT/CLI coding agent | Brand; reported rapid weekly-user growth | Less of a dedicated cloud-agent control plane than Devin (estimate) | Enters via ChatGPT Enterprise | Awareness jumped from May 2025 |
| **Status quo (IDE + humans)** | No incremental spend | Skips security review; simple accountability | Talent shortage and legacy backlog remain | Thick in large/regulated firms | — |
| **In-house agents (Cline, etc.) + general LLMs** | Own harness | Data sovereignty, customization | Ops burden, uneven quality | Advanced in-house teams | OSS harnesses keep improving |
| **SI staff-augmentation / T&M** | Outsource the work | Clear liability, references, Japanese delivery | Cost, speed, key-person risk; AI threatens the model | Primary channel for Japan IT spend | Infosys/Cognizant now put Devin inside their own delivery |

(overflow / Offers survey, early March 2025: 63.4% of engineers use AI coding agents. Copilot 60.1%, Cursor 20.7%, Claude Code 15.4%; Devin “over 10%”; Windsurf 7.2%. Source: https://overflow.co.jp/news/7504.)

Globally, JetBrains (January 2026) reported workplace use of Copilot 29% and Cursor / Claude Code 18% each. Devin does not lead that headcount metric. Cognition instead argues agent-first architecture and enterprise usage growth (CEO: 50% month-over-month for six months at the May 2026 raise, restated in TechCrunch’s August 2026 piece).

## 3. Japan market

### Market size and growth
Deloitte Tohmatsu MIC Research Institute, *AI-Enabled Software Development Support Solutions Market 2026* (released 29 June 2026), puts the Japan market at ¥4.486B in FY2024 → ¥6.192B in FY2025 → **¥12.164B in FY2026** (196.4% of prior year), reaching ¥56B in FY2030 (CAGR 52.3% FY2024–FY2030). In FY2026 software is ¥7.257B (59.7%) while **services jump to ¥4.907B (40.3%)**—implementation and adoption work becomes a large share of spend (Nikkei / IBTimes JP summaries of the MIC report).

That TAM is broader than Devin (test automation, QA, reverse engineering, spec visualization). A global AI code-tools estimate from Mordor Intelligence is $7.37B in 2025 and $23.97B in 2030 (26.6% CAGR), cited in secondary roundups (primary pages should be re-checked).

### Macro
- **After the “2025 cliff”**: IPA’s *DX Trends 2025* treats 2025 as the year METI’s DX Report warned about; legacy refresh and DX talent gaps are moving from forecast to cost. 89.1% of Japanese firms report DX talent as somewhat or severely short—far more than the U.S. or Germany (IPA, https://www.ipa.go.jp/).
- **IT talent**: METI’s 2019 *IT Talent Supply-Demand* study: up to ~790,000 short by 2030 in the high-demand scenario. Legacy maintainers are also retiring.
- **Generative AI adoption**: Teikoku Databank (March 2026 survey, published May): 34.5% of firms use genAI in operations (46.5% of large firms); 86.7% of users report impact. Top concerns: accuracy 50.4%, specialist talent/know-how 41.3%, leakage 33.5% (TDB). NRI time series: 33.8% (FY2023) → 57.7% (FY2025), with definitions that differ across surveys (AI Japan Index compilation).
- **Regulation**: FISC in finance; ISMAP and public tender rules in government. Accountability and cross-border data dominate ringi.

### Adoption trends
Engineering orgs are past “whether to use AI” and into “which tools and how to govern them.” overflow found the highest use in front-end/back-end work; requirements and deploy/ops lag. That gap is exactly the SDLC edges Devin markets (planning, review, operations).

In-house build and SI dependence coexist. In an August 2026 ITmedia interview, Masai noted that ~70% of Japan’s IT talent sits on the vendor side, and some user companies now ask Cognition to get their SIer to use Devin.

### SI / partner structure
A large share of Japan IT spend still flows through SIers. Devin’s Japan motion is **direct (Japan entity) + master partner (SHIFT) + large SI (CTC) + distributor (SB C&S) + vertical specialists (ULS in finance, DeNA AI Link for advanced/manufacturing use cases, Toyota Tsusho)**. Globally, Infosys (around January 2026) and Cognizant (28 January 2026) signed strategic deals—SI as both customer and channel. For Japanese SIers, Devin is a double-edged tool: higher delivery speed and margin on fixed-price work, versus threat to billable hours.

## 4. How Japanese firms buy software (criteria and process)

### Common traits, applied to this category
AI coding/agents pull in IT, security, engineering, and procurement at once. Ringi arguments are less about feature matrices than (1) source code leaving the premises and training use, (2) license and quality liability for generated code, (3) caps on usage billing, (4) same-industry references, and (5) Japanese support and incident ownership. Typical nemawashi: a tech-lead champion runs a PoC, IT security gates, and the CTO/business owner funds. PoCs are near-mandatory; without pre-agreed success metrics (PR merge rate, cycle time, defect density) they die as demos.

### Criteria (approximate weight order for this category)
1. Security and data handling (no-training terms, dedicated tenant, audit logs, SSO)
2. Same-industry, similar-scale references (non-negotiable in finance)
3. Japanese land-and-adopt support (including partners)
4. Vendor continuity (capital, Japan entity, SLA)
5. TCO predictability (seats + credit caps, measured in PoC)
6. Toolchain fit (GitHub/GitLab, Jira, Slack, CI)
7. Functional fit (autonomous success rate, legacy languages, review quality)

“Feel of the IDE” matters on the floor; items 1–5 decide enterprise ringi.

### By company size
- **Large enterprises**: 6–18+ months. Dedicated SaaS/VPC, FISC/security questionnaires, competitive quotes (Copilot is the default comparison), SI on the proposal. Mizuho’s path was trial → dedicated environment → production in about seven months.
- **Mid-market**: Tighter budgets; packaged motion via SB C&S / SHIFT is realistic. ROI and low ops load. Few decision-makers.
- **SMB / individuals**: Price-sensitive. Free/Pro at $20 sits with Cursor/Claude Code, so PLG works. Weak IT governance → shadow IT, then a later Teams regularization play.

### By industry (this category)
- **Financial services**: References, dedicated environments, and audit are the door. Mizuho plus global Goldman/Citi/Itaú help. Start around the core (securities, digital, satellite systems), not the mainframe core. FISC narrative is carried by ULS/CTC.
- **Manufacturing**: Gemba fit and OT/IT. Kewpie is “domain experts driving Devin,” not generic coding demos. Domain languages (SimTalk and similar) need accompanied PoCs.
- **Public sector**: Tenders, ISMAP, fiscal-year budgets. Not a serious Devin target yet (Cognition for Government is U.S. federal).
- **Telecom / IT / web**: High literacy; multi-tool is assumed (DeNA: Devin + Claude Code). Speed, APIs, and parallel agents are the scorecard.
- **Retail / healthcare**: Thin public references; expansion comes later.

Recent shift: separate genAI budget lines, “next agent after Copilot” bake-offs, and SIers announcing AI-driven delivery.

---

━━━━━━━━━━━━━━━━━━━━━━━━━━
Part 2 | Strategy (judgment, grounded in Part 1)
━━━━━━━━━━━━━━━━━━━━━━━━━━

## 5. Segmentation

Axes: **industry × size × job-to-be-done (in-house agentization / legacy migration / SI delivery) × channel (direct / partner)**. Seven segments:

1. **Internet / digital-native (mid to large) in-house engineering — autonomous agents**  
   Who: DeNA-, AI inside-, YOUTRUST-like product companies; CTO/VPoE as buyer.  
   Job: ship and maintain with too few engineers.  
   How they buy: floor PoC → company-wide Enterprise. Direct sales plus peer logos.

2. **Large financial institutions — modernization around legacy cores and in-house shift**  
   Who: securities/bank IT and digital units, IT subsidiaries.  
   Job: stalled legacy, talent shortage, AI investment mandates (e.g. Mizuho FG’s AI budget).  
   How they buy: long PoC, dedicated environment, ULS/CTC on the deal, risk and exec approval.

3. **Major SIers and QA firms — delivery productivity (internal + client work)**  
   Who: SHIFT, CTC, and similar delivery/QA firms.  
   Job: limits of T&M, client demand for AI-driven development, offshore competition.  
   How they buy: master/resale contracts, internal rollout, bundling into client proposals.

4. **Large manufacturers — domain languages and legacy around plants / core systems**  
   Who: production engineering, IT, digital subsidiaries.  
   Job: tribal simulation/core-adjacent systems; scarce IT at the plant.  
   How they buy: narrow PoC with domain accompaniment (DeNA AI Link, CTC, Toyota Tsusho).

5. **Mid-market via distributors — AI-driven development**  
   Who: mid-size firms with thin IT staff.  
   Job: batch repairs Copilot does not finish; missing docs.  
   How they buy: SB C&S / SHIFT packages, short PoCs.

6. **SMB / individual self-serve (Devin Desktop / Pro)**  
   Who: individuals and startups.  
   Job: daily coding speed.  
   How they buy: card Free/Pro; compared directly with Cursor/Claude Code.

7. **Public sector / local government systems refresh**  
   Who: ministries, municipalities, government SIers.  
   Job: legacy and talent.  
   How they buy: tenders and ISMAP. Evidence of fit is lacking today.

## 6. Targeting and priority

Same two axes as the skill framework. Factors scored 1–5. Attractiveness weights: size 25%, growth 20%, pain 25%, budget 20%, tailwind 10%. Winnability: fit 25%, references 20%, partners 20%, motion 15%, differentiation 20%. Threshold 3.0. Computed with `prioritize.py`.

| Rank | Segment | Attractiveness | Ability to win | Combined | Tier |
|---|---|---|---|---|---|
| 1 | Internet / digital-native (mid–large) in-house autonomous agents | 4.75 | 4.80 | 4.78 | Tier 1 (attack) |
| 2 | Large financials — legacy-adjacent modernization and in-house shift | 4.80 | 4.40 | 4.60 | Tier 1 (attack) |
| 3 | Major SIers / QA — delivery productivity | 4.80 | 4.35 | 4.57 | Tier 1 (attack) |
| 4 | Large manufacturing — plant/core domain languages and legacy | 4.25 | 2.85 | 3.55 | Tier 2 (build) |
| 5 | Mid-market via distributors | 3.55 | 2.85 | 3.20 | Tier 2 (build) |
| 6 | SMB / individual self-serve | 2.55 | 3.15 | 2.85 | Tier 3 (opportunistic) |
| 7 | Public sector / government systems | 2.25 | 1.80 | 2.02 | Tier 4 (pass) |

**Why these tiers (mapped to Part 1)**
- **Tier 1 digital-native**: Quantified DeNA / AI inside results; Devin already visible in overflow; both Pro $20 PLG and Enterprise work; acute talent/speed pain.
- **Tier 1 financials**: Named Mizuho reference, dedicated-environment proof, ULS/CTC, global bank logos, Mizuho FG AI spend. Winnability slightly below digital-native because of review cycle time and Copilot budget competition.
- **Tier 1 SIers**: Japan’s channel structure (Part 1 §3), SHIFT master, CTC launch, Infosys/Cognizant precedent. Treating SIers as both customers and channels is the Japan GTM lever.
- **Tier 2 manufacturing**: Kewpie is strong but n=1; Toyota Tsusho is listed with little public scope. Hard to repeat without domain accompaniment → build win conditions.
- **Tier 2 mid-market**: Broad demand, thin logos; enable SB C&S first.
- **Tier 3 SMB**: Mid winnability at Pro price, poor use of Japan-entity time. Harvest via global PLG; sales only on PQLs.
- **Tier 4 public**: ISMAP unconfirmed, no domestic logos, U.S. Government SKU is a different product. Pass for now.

## 7. Positioning

### Honesty-first message (all segments)
Devin does not replace every developer’s daily IDE. Tab completion and short edit loops still belong to Copilot and Cursor; Japan usage shares show it (Part 1 §2). Devin fits (a) ticket-sized work that takes hours to days, (b) undocumented legacy visualization and staged migration, and (c) raising review/test/vulnerability coverage. Success assumes automated tests, repo permission design, knowledge/playbooks, and human merge review (DeNA’s 80/15/5). Usage credits can exceed seat fees.

### Tier 1 statements
**For digital-native in-house orgs**, Devin is an autonomous AI software engineer that runs implementation, fixes, and migrations in isolated environments in parallel, returning engineers to design and review. Unlike Copilot / Cursor / Claude Code as daily drivers, it bets on long cloud sessions, managed agent fleets, and DeepWiki codebase understanding to finish tickets. Reasons to believe: DeNA’s 6x migration and AI inside’s PR share. It will often run **alongside** conversational agents; it is not a single-tool promise.

**For large financials modernizing around legacy**, Devin is an AI software engineer that can sit in a dedicated deployment and chip at satellite systems humans keep deferring. Unlike hiring more T&M or standing still, Mizuho’s dedicated-environment production use, global bank logos, SOC 2 / ISO 27001, and no-training defaults are the trust case. Do not claim the deposit core; start at the periphery. ISMAP is unconfirmed.

**For major SIers and QA firms**, Devin is a delivery execution engine that raises output and quality gates per person-month. Unlike more offshore or a homegrown agent, SHIFT/CTC commercial paths and Infosys/Cognizant exist. Because it can threaten T&M revenue, sell **faster fixed-price margin and net-new modernization deals**, not headcount replacement.

## 8. Competitive differentiation (technology, people, service, ROI, proof)

Comparators: GitHub Copilot, Cursor, Claude Code, status quo / SI T&M. Where others win, say so.

| Axis | Devin | GitHub Copilot | Cursor | Claude Code | Status quo / SI T&M |
|---|---|---|---|---|---|
| **Technology** | Long-horizon autonomy on isolated VMs, Managed Devins, DeepWiki, legacy-migration workflow, model-agnostic routing, Desktop+Cloud+CLI. VPC/Dedicated available. Control plane typically remains with Cognition (full on-prem “brain” is largely out of scope) | IDE + GitHub native; Claude/Codex agents inside Copilot from 2026; GHES | Best-in-class daily IDE, MCP | Terminal agent quality; Bedrock/Vertex path options | Existing QA process; speed scales with people |
| **People** | Japan entity + SHIFT/CTC/SB C&S/ULS/DeNA; Infosys/Cognizant globally. Smaller grassroots community than Cursor/Copilot | Microsoft/GitHub channel; SI procurement muscle | Thick developer community and meetups; thin Japan corporate net | Anthropic community and research brand | Incumbent account teams—often the strongest relationship |
| **Service** | Partner-led Japanese accompaniment, dedicated success, onboarding; productivity guarantee (vendor-measured) | Microsoft support / Premier | Mostly self-serve; limited official Japanese enterprise support | Anthropic / cloud-partner support | Single throat to choke; looks “easiest” |
| **ROI** | DeNA 6x, Kewpie −78.8%, Mercedes 8 months→8 days (vendor claim). Guarantee up to $10M but **vendor estimator, eligibility-limited**. Credits are the real TCO | Business at $19/seat is a cheap door; credits rise with agents | Strong personal-productivity feel; company TCO follows usage | Usage-based; high quality, spend can spike | Predictable T&M; does not fix shortage |
| **Proof** | Japan: DeNA, Mizuho, AI inside, Kewpie. Global finance/manufacturing logos. overflow 10%+ | Japan usage leader; Fortune-scale GitHub install base | Growing Japan internet-company stories; thin at bank HQ | Fast rise; DeNA uses it with Devin | “How we work today” still has the largest share |

**Axes that matter in priority segments**: finance → proof, service, technology (dedicated deploy). Digital-native → technology (autonomy/parallelism) and ROI stories. SIers → people (contracts) and ROI (delivery margin).

Copilot wins procurement ease and daily IDE. Cursor wins developer experience and community. Claude Code wins agent quality and some sovereignty topologies. Devin wins **ticket-completing cloud execution, the legacy-migration narrative, and Japan’s finance reference plus SI distribution**.

## 9. Plays by target (what, sequence, how to measure)

Sequence rule for Japan: **partner enablement and a security pack before demand gen**. In evaluation, arm the champion with ringi material (no-training terms, dedicated-tenant diagram, Mizuho/DeNA stories, credit caps).

### Tier 1-A | Digital-native in-house

| Phase | Activity | Sequence | Leading KPI | Lagging KPI | Source |
|---|---|---|---|---|---|
| 0 Foundation | DeNA-style playbook (80/15/5, test-first migration), Japanese Trust pack, Desktop+Cloud demo | First | Playbooks shipped, SAs certified | — | Enablement tracker |
| 1 Demand | Merge/community, joint engineering blogs, VPoE ABM | After 0 | Event attendance, MQLs, PQLs (Pro saturation) | — | MA / product |
| 2 Evaluate | 2–4 week PoC on one repo (one migration or a bug backlog); success = PR merges and cycle time | After 1 | PoCs, success-criteria signed | Opportunity rate | CRM |
| 3 Close | Enterprise (SSO, spend caps, invoicing); exec = CTO | After proven value | Security reviews completed | Win rate, ACV | CRM |
| 4 Expand | All-engineer rollout, Review/Automations, case study | After close | Weekly active sessions | NRR, published cases | Success |

### Tier 1-B | Large financials

| Phase | Activity | Sequence | Leading KPI | Lagging KPI | Source |
|---|---|---|---|---|---|
| 0 Foundation | FISC narrative pack for ULS/CTC, dedicated SaaS/VPC reference architecture, bounded Mizuho reference design | First | Certified finance partners, questionnaire templates | — | Partner / SA |
| 1 Demand | Closed-door financial-IT sessions; ABM into Mizuho FG / mega-bank complex. Avoid loud ads | After 0 | Named-account coverage, CXO meetings | — | ABM list |
| 2 Evaluate | Paid PoC on a satellite system; stand up dedicated environment first; risk/audit in week one | After 1; env is a gate | Dedicated-env PoCs | PoC→production rate | CRM |
| 3 Close | Multi-year, caps, audit rights, subprocessor list; Copilot comparison for procurement | After 2 | Use of ringi kits | Cycle time, ACV | CRM |
| 4 Expand | Securities → bank group; maintenance → migration; auto Review | After close | Additional BUs | NRR | Success |

### Tier 1-C | SIers / QA

| Phase | Activity | Sequence | Leading KPI | Lagging KPI | Source |
|---|---|---|---|---|---|
| 0 Foundation | Joint proposal patterns (modernize / tests / maintenance), margin and deal-reg rules, engineer certification | First | Certified engineers, proposal templates | — | Partner manager |
| 1 Demand | Co-hosted seminars; intro incentives on existing QA/dev accounts | After 0 | Co-sourced leads, partner-registered opps | — | Partner CRM |
| 2 Evaluate | Partner dogfood on an internal project + one three-party client PoC | After 1 | Internal seats, three-party PoCs | Opportunity rate | CRM |
| 3 Close | Draw down master (licenses + services); client contract may be SI-led | After 2 | Partner-sourced pipeline | Partner-sourced revenue mix | CRM |
| 4 Expand | Joint customer stories, industry packs | After close | Follow-on proposals | NRR, referrals | Success |

### Tier 2 (manufacturing, mid-market)
Manufacturing: reproduce Kewpie’s “domain accompaniment + CLI/local execution” in one or two verticals before scaling. Mid-market: SB C&S sales kit and a short PoC box first. Do not put large demand-gen money here until Tier 1 is moving.

## 10. Accelerating GTM motions (PLG and enterprise selling)

**Dual motion.** Japan revenue will be won by enterprise + partners (sales-led), but the 2026 price redesign made PLG real. The old ~$500 Team floor shut out individuals and small teams. Free → Pro $20 → Max $200 → Teams $80 now sits on the same field as Cursor and Claude Code.

### PLG acceleration
- **Time-to-value**: Free Desktop completions plus a light cloud session. Japanese quickstart to first merged PR in under 60 minutes.
- **In-product spread**: Flex seats for invites; Devin Review on a PR pulls reviewers in.
- **DevRel**: Recurring Merge Tokyo; DeNA/AI inside engineers on stage; keep campus/meetup spend small.
- **PQLs**: Individuals burning weekly Pro quota; multiple Free/Pro seats on one company domain; repos in legacy languages.
- **Shadow → official**: Show IT that usage already exists; offer Teams governance (SSO, credit caps).
- **Expand without friction**: Japanese in-product explanation of credit forecasts and auto-reload caps.

What does **not** fully apply: JPY self-serve invoicing is unconfirmed, so PLG is limited to card-capable buyers.

### Enterprise-selling acceleration
- **Executive sponsor and business case**: Not “replace hires you cannot make,” but “finish migrations and maintenance you kept deferring.” External props: Mizuho FG AI spend, METI talent-gap study.
- **Security/procurement ahead of the deal**: Trust Center, SOC 2/ISO, no-training, dedicated diagram, subprocessors, Japanese questionnaires. If ISMAP is absent, say “out of scope / compensating controls” on day one.
- **Champion enablement**: Role-split vs Copilot, PoC success-criteria template, credit model.
- **Proof**: Reference calls—DeNA (in-house) and finance where allowed. Treat the guarantee as **vendor-measured**, not third-party ROI.
- **MEDDICC + multithread**: Economic buyer (CTO), gate (IT/risk), user (engineering), payer (procurement), incumbent SI—in parallel.
- **Land and expand**: One team / one repo → enterprise pool. Review/Automations as the wedge.
- **Partners**: Finance = ULS/CTC; QA/mid-market = SHIFT; distribution = SB C&S; advanced use cases = DeNA AI Link.

### Combining them (Product-Led Sales)
Sequence: bottom-up proof (land) → security/procurement regularization → executive sponsor for the company contract (expand). AEs pick up PQLs and insert a partner when the account needs one. Measure both wheels: PLG (free→paid, same-domain seats, PQL count) and enterprise (PoCs, security clear, ACV, NRR).

## 11. KPI system

**Leading**: certified partners, Japanese content items, MQLs, PQLs, PoCs started, security packets submitted, partner-registered opportunities. Sources: MA, product analytics, CRM, partner portal.  
**Mid**: PoC success rate, opportunity rate, ringi cycle days, dedicated-env lead time.  
**Lagging**: wins, win rate, ACV, partner-sourced revenue mix, NRR, weekly active agent sessions, published case studies.

Near-term target logic (Japan entity still ramping; headcount is indicative):
- 90 days: 8–12 Tier 1 PoCs; monthly partner certification sessions; +2 public stories (second finance or manufacturing).
- 12 months: ≥50% of opportunities partner-sourced; several logos each in digital-native and finance; NRR is directional only in year one.
- SMB paid conversion is a global PLG metric, not a Japan-entity primary.

Channel hygiene: tag direct (mostly digital-native) vs partner (finance, mid-market, SI) in CRM and define double-count rules before volume arrives.

## 12. Operating model (roles, skills, indicative headcount)

Scope A for the Japan market. **Indicative** counts; scale with concurrent deals. Elite in-house buyers (DeNA-class) require SEs who can debate design as peers.

| Role | Skills / experience | Indicative # | Phases |
|---|---|---|---|
| Japan GM / executive sponsor | Japan enterprise sales, CXO access (Masai already in seat) | 1 | All; especially finance exec |
| AE | Multi-thread ringi for dev tools or infra SaaS; MEDDICC | 3–5 | 1–3; split finance vs SI |
| SA/SE | Agent ops, Git/CI, security questionnaires, legacy-migration design | 3–4 (one with finance) | 0, 2, 4 |
| Partner manager | Enable SHIFT/CTC/SB C&S/ULS, deal registration, conflict rules | 2 | 0–3 |
| CSM | Adoption, spend caps, case studies, NRR | 2–3 | 4 (from late eval) |
| Field marketing | Events, ABM, Japanese content; can share a technical editor | 1–2 | 0–1 |
| Delivery / PS | Thin in-house; partners implement; one solutions architect | 1 + partners | 2–4 |
| Industry SME | FISC via ULS/CTC; internal as a fraction | 0.5–1 | Finance deals |

Ramp: GM + 2 AEs + 2 SEs + 1 partner manager first. Add SE/CSM as PoCs grow. Keep marketing small and share content with partners.

## 13. Execution issues and responses

Separate from residual risk in §14.

| Issue | Response | Owner / when |
|---|---|---|
| Culture: “We already have Copilot” | Role-split diagram (completion vs ticket completion); lead with DeNA’s dual-tool use | AE/SA, first meetings |
| Culture: SIers fear lost T&M | Design for fixed-price margin and deals they could not staff; partner incentives | Partner manager, phases 0–1 |
| Tech/security: code egress, no ISMAP | Dedicated tenant/VPC, no-training contract, questionnaire in week one; ISMAP roadmap or explicit out-of-scope | SE, start of eval |
| Tech: over-claiming autonomy, failed PoCs | Small success bar (one service migration, N bugs). If tests are missing, refuse or require test setup as a gate | SA, PoC design |
| Proof: thin logos outside finance/internet | Replicate Kewpie; prefer named Japan logos over anonymous global stats | CSM/marketing, quarterly |
| Talent: too few high-skill SEs | Partner SE certification; productize DeNA AI Link-style accompaniment | Partner + SE, first two quarters |
| Channel: direct vs SHIFT/CTC collision | Primary-by-segment rules (finance ULS/CTC, QA SHIFT, mid-market SB C&S) | GM, foundation phase |
| Commercial: unpredictable credits | Measure in PoC, monthly caps, document guarantee eligibility | AE/CSM, eval through renewal |

## 14. Risks, assumptions, unconfirmed items

**Key risks**
- Product: autonomous success tracks repo maturity. Public failure stories can revive the “expensive toy” frame.
- Competitive: Copilot now bundles agents plus Claude/Codex, inviting single-vendor procurement. A Cursor Japan entity would collide on digital-native.
- Market: genAI budget hangover; finance allergy to uncapped usage.
- Execution: logos can outrun an unconfirmed Japan team size; success quality then depends entirely on partners.
- Ownership: $40B talks are observational. A down round or Desktop-integration churn is possible.

**Assumptions**
- Japan entity and core partner contracts hold through 2026.
- Enterprise dedicated deploy and Japanese support continue.
- ¥150 per USD is explanatory only; contracts assumed USD-denominated.

**Unconfirmed (primary source not obtained)**
- Official Gartner MQ / Forrester Wave cell
- ISMAP registration and detailed Japan data-residency guarantees
- Official JPY invoicing / reseller price list
- Japan entity headcount and AE coverage
- Quantified outcomes for interview-named customers (e.g. Mitsubishi UFJ e-Smart Securities)
- Scope of the Toyota Tsusho partnership
- Whether the AI Productivity Guarantee has been applied on a Japan contract
- Legal location of the “brain” in VPC mode vs Japan data-residency law
- Exact Devin share in overflow (only “over 10%” published)

---

## Sources

1. Devin Japanese homepage — https://devin.ai/ja — checked 2026-08  
2. Devin pricing — https://devin.ai/pricing — checked 2026-08  
3. Devin Docs: Self-serve — https://docs.devin.ai/admin/billing/self-serve — checked 2026-08  
4. Cognition, “New self-serve plans for Devin” — https://cognition.com/blog/new-self-serve-plans-for-devin  
5. Cognition, “More Devins in More Places” (Series D) — https://cognition.com/blog/series-d — 2026-05-27  
6. Cognition, “Launching in Japan with Takumi Masai” — https://cognition.ai/blog/launching-in-japan — 2026-04  
7. Cognition, “AI should earn its keep” / Guarantee — https://cognition.com/blog/ai-guarantee , https://devin.ai/guarantee/ — 2026-06-04  
8. Cognition, “Devin can now Manage Devins” — https://cognition.ai/blog/devin-can-now-manage-devins  
9. Cognition Trust Center — https://trust.cognition.ai/  
10. TechCrunch, Cognition $40B talks — https://techcrunch.com/2026/08/12/ai-coding-startup-cognition-reportedly-already-in-talks-to-raise-at-40b-valuation/ — 2026-08-12  
11. THE DECODER, $26B round — 2026-05-27  
12. DeNA company-wide rollout — https://dena.com/jp/news/5356/  
13. DeNA Engineering Blog, Perl→Go — https://engineering.dena.com/blog/2025/12/legacy-code-migration-using-devin/ — 2025-12  
14. Devin customer story, DeNA — https://devin.ai/ja/customers/dena  
15. Nikkei xTECH, DeNA 6,000-line Perl migration — 2026  
16. ITmedia AI+, Mizuho Securities — https://www.itmedia.co.jp/aiplus/article/2601/22/1260122078/ — 2026-01-22  
17. ZDNET Japan, Mizuho Securities — https://japan.zdnet.com/article/35243082/ — 2026-01-23  
18. ZDNET Japan, Masai interview — https://japan.zdnet.com/article/35250741/  
19. ITmedia AI+, Masai “second after the U.S.” — https://www.itmedia.co.jp/aiplus/article/2608/03/2000000350/ — 2026-08  
20. IT Leaders, AI inside / YOUTRUST — https://it.impress.co.jp/articles/-/27932 — 2025-05  
21. ASCII.jp, organizational Devin adoption — https://ascii.jp/elem/000/004/279/4279015/  
22. DeNA, Kewpie engagement — https://dena.com/jp/news/5423/ — 2026-08-04  
23. SHIFT master partner — https://www.shiftinc.jp/news/20260219_cognition_ai/ — 2026-02-19  
24. CTC launch — https://www.ctc-g.co.jp/news/release/20260422-02083.html — 2026-04-22  
25. SB C&S distributor — PR TIMES — 2026-03-23  
26. overflow Offers survey — https://overflow.co.jp/news/7504 — 2025-04 (fieldwork 2025-03)  
27. MIC Research Institute (via Nikkei / IBTimes JP) — 2026-06-29  
28. IPA, *DX Trends 2025* — https://www.ipa.go.jp/  
29. METI, *IT Talent Supply-Demand Study* — 2019  
30. Teikoku Databank, *Corporate Generative AI Survey (March 2026)* — 2026-05-14  
31. Infosys–Cognition collaboration — Infosys — ~2026-01  
32. Cognizant–Cognition partnership — https://investors.cognizant.com/ — 2026-01-28  
33. GitHub Changelog, Claude and Codex in Copilot — 2026-02-26  
34. EnterpriseZine, Japan entity launch — https://enterprisezine.jp/news/detail/24123  
35. JetBrains Developer Ecosystem workplace-usage figures via secondary summaries — 2026-01  
