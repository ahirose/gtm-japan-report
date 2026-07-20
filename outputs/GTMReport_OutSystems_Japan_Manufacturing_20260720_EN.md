# Japan Manufacturing GTM Strategy Report: OutSystems

| Field | Detail |
|---|---|
| Date | 2026-07-20 |
| Product | OutSystems (enterprise low-code / AI app & agent platform) |
| Industry | Manufacturing (Scope B: vertical) |
| Perspective | Seller strategy (OutSystems and Japan partners) |
| Audience | Japan leadership / manufacturing sales, marketing, partner owners |
| Format | Markdown (this file = English. Japanese version is separate) |

---

## Executive Summary

In Japanese manufacturing, OutSystems wins not as “factory OT itself,” but as a **mission-critical peripheral / business-application / in-house development (CoE) platform**. Priority segments: (1) large automotive & transport OEMs/suppliers building an in-house platform, (2) semiconductor equipment & precision manufacturers modernizing SAP add-ons, (3) construction/industrial machinery makers refreshing production and adjacent systems (all Tier 1).

Core positioning:

> **A governed platform to build and change mission-critical business apps fast.** Not MES/SCADA, and not the cheapest departmental Excel-replacement tool.

First moves: (a) vertical reference packs for automotive and equipment clusters, (b) joint-proposal playbooks with Dentsu Soken, CTC, NTT DATA, BlueMeme, Toyota Systems, etc., (c) frame ODC + Mentor / Agent Workbench as the governed answer to shadow generative-AI development for IT.

Key risks: Microsoft Power Apps on price and reach; Siemens Mendix on PLM/OT adjacency; AO licensing opacity; O11/ODC migration anxiety (official messaging now emphasizes extended O11 support and a unified offering—verify contract details); and a sales-led motion with only limited PLG.

---

# Part 1 | Research (facts with sources)

## 1. Product status (including manufacturing credentials)

### 1.1 Category and claim
- **Category**: Enterprise low-code application platform (LCAP), expanding into AI-powered apps and agents.
- **Value claim**: Build, deploy, and maintain mission-critical software faster while using gen AI to accelerate delivery and reduce technical debt (OutSystems 2025–2026 messaging).

### 1.2 Recent releases / roadmap (2025–2026)
- **Gartner MQ 2025**: Leader for the **ninth consecutive year** in Enterprise Low-Code Application Platforms; OutSystems states highest Ability to Execute (Gartner, 28 Jul 2025; OutSystems BusinessWire 30 Jul 2025).
- **Agentic Systems Engineering**: Enterprise Context Graph + next-gen Mentor for governed apps and agents (OutSystems / BusinessWire, 2026).
- **Mentor**: GA support for agentic apps and libraries (OutSystems product update, 25 Jun 2026).
- **O11 and ODC**: Earlier market talk of O11 end-of-support (~2029); conference reporting indicates **indefinite O11 support** and a unified O11/ODC offering (e.g., Diginomica). **Customer-specific contract terms remain to be verified.**

### 1.3 Pricing
- Subscription primarily driven by **Application Objects (AOs)** (screens + entities + API methods), **end users**, and add-ons (OutSystems Pricing; CTC Japan explainers, 2025).
- List prices are quote-based. Partner guidebooks exist (e.g., Dentsu Soken license guide as of Jun 2025) without public list prices.
- Personal Edition available; production use requires paid licensing.

### 1.4 Analyst view, funding, ownership
- Gartner LCAP Leader (above). Forrester Wave materials also position OutSystems as a Leader-class vendor (vendor-distributed).
- **Forrester TEI (commissioned, 2025)**: Composite organization **363% 3-year ROI**, payback **<6 months**, **60%** faster development, **$1.3M** legacy costs avoided (Forrester TEI commissioned by OutSystems). **Commissioned / synthetic—not a Japan manufacturing guarantee.**
- **Ownership**: Private. ~$800M raised. Investors include KKR, Tiger Global, Goldman Sachs, Abdiel, etc. ~$9.5B valuation reported in 2021; later marks vary/unconfirmed (Tracxn / Notice.co). **Current fair value not public.**
- **Leadership**: Global CEO Woodson Martin (appointed 2025); founder Paulo Rosado as Chairman. Japan entity: OutSystems Japan K.K. (est. 2017), Representative Tomohiro Mieno (company registry-style releases).

### 1.5 Japan delivery and manufacturing references
- Japan subsidiary plus partners such as **Dentsu Soken, CTC, NTT DATA, BlueMeme, ABeam, Toyota Systems**.
- **Selected manufacturing (and adjacent) public cases**:

| Company | Use summary | Source |
|---|---|---|
| Mazda | Standard IT framework; legacy migration; some core + indirect + shop-floor apps | OutSystems case |
| DENSO | Company-wide web app standard; e.g., ~35% effort reduction on CRM rebuild | CTC / Toyota Systems |
| Toyota Industries / TIIS | Standard web app platform + CoE | OutSystems case |
| Hitachi Construction Machinery | Production management refresh via BlueMeme | BlueMeme case |
| Tokyo Electron | SAP S/4HANA peripherals/add-ons on OutSystems | Dentsu Soken case |
| Takasago Thermal Engineering | 600+ functions for construction-ops parts of core modernization (Azure + SAP) | OutSystems / Nikkei CrossTech |

**Implication**: Japan manufacturing proof points cluster around **in-house platforms and ERP-adjacent business systems**, not plant control.

---

## 2. Competitive landscape (inside manufacturing)

### 2.1 Key players

| Competitor / alternative | One-line position | Strengths | Limits | Japan manufacturing presence |
|---|---|---|---|---|
| **Microsoft Power Apps** | M365-centric departmental-to-enterprise apps | Price, reach, Teams/Dataverse | Scale/complexity/governance boundaries | Very high (estimated) |
| **Siemens Mendix** | Manufacturing DX / PLM-adjacent low-code | Siemens ecosystem, CAD/IoT/PLM | Pure LCAP brand still building in Japan | CTC launched manufacturing offer (Nikkei, 2025) |
| **Salesforce / ServiceNow / Appian** | CRM / ITSM / BPM-leaning | Domain dominance | Not a general in-house platform | Coexist in large enterprises |
| **Domestic low-code / BPM** (e.g., intra-mart) | Japan process fit | Localization, SI affinity | Different analyst framing | Strong in mid-to-large accounts |
| **Status quo / custom / SI delivery** | “Keep doing it this way” | Relationships, fit | Speed, talent, debt | **Largest de facto competitor** |
| **In-house high-code** | Java/.NET control | Full control | Talent and lead time | Advanced manufacturers |

### 2.2 Recent moves
- CTC × Mendix manufacturing launch emphasizes PLM integration and templates (2025)—**direct vertical pressure**.
- Power Platform + Copilot expands departmental adoption (general trend; share varies by study).
- OutSystems differentiates with governed agents (Agent Workbench / Mentor).

### 2.3 Evidence notes for 5-axis comparison (detail in Part 2 §8)
- **Technology**: OS = full lifecycle, performance, enterprise governance; Mendix = Siemens data models; Power Apps = ecosystem glue.
- **People**: OS claims 800k+ community / 500+ partners globally; Japan execution is partner-heavy.
- **Service**: Partner PS + CoE support decides outcomes.
- **ROI**: TEI 363% is commissioned; Power Apps often wins on entry cost.
- **Proof**: Relatively strong public Japan cases in auto/equipment/machinery; thin in process/OT core.

---

## 3. Manufacturing market context (Japan)

### 3.1 Market size and investment
- **Factory digitalization (Yano Research, 2025)**: FY2023 JPY 1.767T → FY2024 forecast **JPY 1.842T** (+4.2%). Auto-centric transport equipment, electronic components, semiconductor fab investment, and reshoring are tailwinds; some caution on policy risk (Yano press No.3794, 30 Apr 2025).
- **DX investment – manufacturing (Fuji Chimera via secondary sources)**: Manufacturing is the largest DX investment segment; ~**JPY 2.98T** by FY2030 cited in multiple summaries. **Definitions differ—and this is not the low-code market.**
- **Japan low-code/no-code**: ITR Market View reports FY2024 revenue **JPY 99.4B** (+15.1%), FY2025 ~+14.9% (ITR report page). MIC Economic Research publishes larger figures under broader definitions—treat carefully.

### 3.2 Macro drivers for manufacturing
- **Legacy / “2025 cliff”**: METI DX Report (2018) framing persists; Nikkei CrossTech notes legacy still common. METI modernization committee summary (May 2025) stresses visualization, in-house capability, executive commitment, and vendor accompaniment.
- **Labor shortage**: White Paper / JILPT themes—fewer workers; large firms often start from shop-floor requests, SMEs from executives.
- **Gen AI / agents**: Procurement and SCM agent discussions rising (e.g., DENSO SCM + cloud/AI coverage, 2026). Demand grows for **governed** app/agent platforms vs shadow AI.
- **Reshoring / semiconductors / auto transformation**: Supports factory DX spend (Yano), with cyclical pause risk.

### 3.3 SI / partner structure
- Large manufacturing deals typically involve **group IT subsidiaries + major SIs + product vendors**.
- OutSystems relies on Toyota Systems, Dentsu Soken, CTC, NTT DATA, BlueMeme, etc.
- Mendix is explicitly aligning Siemens + CTC for manufacturing vertical plays.

**Realistic low-code TAM slice**: Exclude OT hardware/works/MES cores. OutSystems’ obtainable demand sits nearer **ERP-adjacent apps, in-house platforms, shop-floor business apps, and SAP add-on alternatives**.

---

## 4. Manufacturing software buying: criteria and process

### 4.1 Shared Japan B2B + manufacturing pattern
- **Ringi, nemawashi, PoC** are normal. Stakeholders: IT (architecture/security gate), business/plant (problem owner), executives (large spend), procurement (competitive quotes).
- Criteria weight: (1) **same-industry/same-scale references**, (2) Japanese support/partners, (3) vendor continuity, (4) security, (5) TCO, (6) **ERP/MES/SI fit**, (7) gemba fit.

### 4.2 Manufacturing specifics
- Gemba fit and multi-site/global rollout.
- Legacy production systems (incl. AS/400-class), quality/safety culture, **OT/IT boundary** (OT often separate vendors).
- Tension between shop-floor improvement speed and IT standardization/governance.
- Group standards (e.g., Toyota-group low-code pushes) can unlock land-and-expand.

### 4.3 By company size

| Size | Buying pattern | Implication for OutSystems |
|---|---|---|
| **Enterprise** | Long cycles, large PoCs, SI involvement, references mandatory | **Primary battlefield**; CoE/platform proposals |
| **Mid-market** | Budget-sensitive, partner-dependent, ROI-focused | Needs packaged partner offers |
| **SMB** | Price and low ops burden | Power Apps / packages win; **deprioritize** |

### 4.4 Sub-vertical buying nuances
- **Automotive**: group standards, in-house capability, change velocity; partners like Toyota Systems matter.
- **Semiconductor equipment**: SAP adjacency and global quality; Dentsu Soken-style accompaniment works.
- **Construction/industrial machinery**: production-system refresh and in-sourcing (Hitachi Construction Machinery pattern).
- **Process/materials**: OT/MES vendors dominate; pure LCAP enters via peripheral apps.

---

# Part 2 | Strategy

## 5. In-industry segmentation

Axes: **sub-vertical × size × job-to-be-done**.

| ID | Sub-segment | Who / pain / how they buy |
|---|---|---|
| S1 | Large auto/transport: platform + CoE | IT / group IT picks a standard platform for legacy exit and speed; SI + exec approval |
| S2 | Semi equipment & precision: SAP add-ons / business apps | ERP renewal plus low-code for add-ons; partner-led |
| S3 | Machinery majors: production / procurement / finance adjacency | Reduce offshore dependency; refresh production-adjacent systems |
| S4 | Mid-market discrete: shop-floor & back-office apps | Department-led; regional SI; price sensitive |
| S5 | Process/materials: MES/OT-adjacent business apps | OT + IT joint proposals; LCAP alone is peripheral |
| S6 | Smart-factory OT core (MES/SCADA/PLC) | Equipment/control vendors; **not LCAP’s core arena** |
| S7 | SMB departmental apps | Cheap and immediate; Power Apps / domestic tools |

### Example target accounts (public-info based)

**Tier 1 automotive cluster**: Mazda, DENSO, Toyota Industries, Toyota-group IT (via Toyota Systems), related Tier-1 suppliers.  
**Tier 1 equipment/precision**: Tokyo Electron and peers.  
**Tier 1 machinery**: Hitachi Construction Machinery and peers.  
**Adjacent reference pattern**: Takasago Thermal Engineering (useful core-modernization pattern).

Internal CRM relationship data is intentionally excluded.

---

## 6. Targeting and prioritization

Scored with `prioritize.py` (threshold 3.0; manufacturing weights emphasize references).

| Rank | Segment | Attractiveness | Ability to win | Combined | Tier |
|---|---|---|---|---|---|
| 1 | S1 Auto platform / CoE | 4.80 | 4.85 | 4.82 | **Tier 1** |
| 2 | S2 Semi/precision SAP adjacency | 4.75 | 4.25 | 4.50 | **Tier 1** |
| 3 | S3 Machinery production adjacency | 4.00 | 4.00 | 4.00 | **Tier 1** |
| 4 | S4 Mid-market discrete | 3.80 | 3.25 | 3.52 | **Tier 1** (conditional) |
| 5 | S6 OT core | 4.25 | 1.85 | 3.05 | Tier 2* |
| 6 | S5 Process/materials | 3.70 | 2.25 | 2.98 | Tier 2 |
| 7 | S7 SMB | 2.80 | 1.70 | 2.25 | **Tier 4** |

\*S6 is attractive but category-mismatched. Do **not** invest to “win MES”; only opportunistically attach peripheral apps.

### Evidence links to Part 1
- **S1 first**: densest public references (Mazda, DENSO, Toyota Industries); auto leads factory DX spend (Yano); group expansion potential.
- **S2**: Tokyo Electron case + semiconductor investment tailwinds.
- **S3**: Hitachi Construction Machinery production refresh proof.
- **S4**: Broad market but win-rate depends on partners → Tier 1 only with partner-led motion.
- **S5–S7**: Structurally favor Mendix/OT vendors/Power Apps.

---

## 7. Vertical positioning (honesty first)

### Tier 1 statement
> For **IT organizations and group IT subsidiaries at large automotive, equipment, and industrial machinery companies**,  
> **OutSystems** is an **enterprise low-code / AI application platform** that delivers  
> **governed in-house capacity to build and change ERP-adjacent and business apps quickly**.  
> Versus **Power Apps / custom SI delivery / Mendix**, it wins on  
> **mission-critical lifecycle management, performance, governance, and same-pattern Japan manufacturing references**.  
> Proof: **Mazda, DENSO, Tokyo Electron, Hitachi Construction Machinery**, Gartner Leader status, and (commissioned) TEI.  
> Limits: **not MES/SCADA, not the cheapest departmental tool; AO-based quoting requires design discipline**.

### Messaging rules
1. Lead with limits (not OT core; not cheap; needs CoE skills).
2. Then claim the winning use (standard platform + ERP adjacency + in-house).
3. Speak manufacturing language: gemba improvement speed, legacy exit, SAP add-on bloat control, group rollout, auditable change.

---

## 8. Competitive differentiation (5 axes) — manufacturing

Perspective: priority segments S1–S3. ◎ strong ○ average △ weak — out of scope / disadvantaged.

| Axis | OutSystems | Power Apps | Mendix (Siemens) | Custom / SI |
|---|---|---|---|---|
| **Technology** | ◎ Full LCAP, performance, ODC, Mentor/Agent | ○ Deep M365. Complexity ceiling | ◎ Manufacturing data/PLM adjacency | ○ Max freedom; weak standardization |
| **People** | ○ Global community + Japan partners | ◎ Massive citizen-dev base | ○ Siemens channel + CTC | ◎ Incumbent SI relationships |
| **Service** | ◎ CoE / PS / certified partners | ○ MS + many SIs | ○ Siemens + SI | ◎ Hands-on but costly/person-dependent |
| **ROI** | ○ TEI 363% (commissioned); AO can escalate | ◎ Often wins entry TCO | ○ Can claim manufacturing integration ROI | △ Person-month stacking |
| **Proof (JP manufacturing)** | ◎ Auto / equipment / machinery cases | ○ Many departmental apps (est.) | △–○ Manufacturing push underway | ◎ Installed base |

**Honest losing zones**: light departmental apps → Power Apps; CAD/PLM-tight vertical → Mendix/Siemens; OT control → specialists. OutSystems wins **standard in-house platform + ERP-adjacent systems**.

---

## 9. Vertical motion plan (what / sequence / measurement)

Focus: Tier 1 S1→S2→S3; S4 via partners.

| Phase | Activities | Sequence | Leading KPIs | Lagging KPIs | Source |
|---|---|---|---|---|---|
| **0 Foundation** | Vertical reference packs (auto/equipment/machinery), security Q&A kit, AO estimating worksheet, partner joint-proposal playbook, Mentor/Agent manufacturing demos | Before demand gen | Content count, certified manufacturing partners, usable references | — | Shared drive / CRM |
| **1 Demand** | Industry events, partner seminars, peer webinars, ABM, honest bylined articles | After 0 | Manufacturing leads, MQLs, webinar attendance, ABM engagement | — | MA / events / web |
| **2 Evaluation** | Vertical PoCs with quantified success criteria, peer reference calls, architecture reviews, TCO vs Power/Mendix/custom | After MQL→SQL | PoC count/success, proposals, security pass rate | SQL conversion | CRM |
| **3 Close** | Ringi pack (label TEI as commissioned), executive sponsor, land = one domain → expand = standard | After successful PoC | Stage progression | Win rate, ACV, cycle time | CRM |
| **4 Expand** | CoE adoption, new domains, case creation, group rollout, agent use cases | After go-live | Apps in production, product-usage signals | NRR, expansion ARR, new cases | CS / CRM |

**Vertical KPIs**: conversion within target account list; new peer references; partner-sourced deal share.

---

## 10. Accelerating GTM motions (PLG / enterprise)

### Primary motion
**Enterprise sales-led (+ partners)**. Personal Edition/community can seed interest, but manufacturing enterprise contracts run through PoC, IT, and procurement—**not pure PLG**. Product-Led Sales helps expand existing accounts.

### PLG accelerators (limited but useful)
- Faster time-to-value via manufacturing templates (approvals, shop-floor reports, SAP-adjacent screens).
- DevRel / user groups to grow champions.
- Detect departmental usage and normalize into governed standards (PQL-like ops).
- Mentor for rapid prototypes (with production quality gates).

### Enterprise-selling accelerators
- Executive business case tying legacy risk, labor shortage, and delivery speed to ROI/TCO (disclose TEI commissioning).
- Security/procurement preemption: answer banks, architecture diagrams, Japan contracting.
- Champion enablement: comparison sheets and peer references.
- MEDDICC + multithreading (IT × plant × procurement × execs).
- Land & expand: one domain → CoE standard → group companies.
- **Manufacturing partners** to scale delivery and keiretsu access.

### Combined (Product-Led Sales)
Rising Mentor/Agent usage inside an account → SE governance play → platform standardization. New logos remain mostly sales/partner-sourced.

---

## 11. KPI system

| Layer | Examples | Goal logic | Source |
|---|---|---|---|
| Leading | Vertical content, certified partners, MQLs, PoCs, ABM coverage | Quarterly coverage of Tier 1 list | MA / CRM |
| Mid | SQLs, PoC success, security clearance, partner-sourced mix | PoC success ≥ agreed criteria | CRM |
| Lagging | Win rate, ACV, cycle, NRR, new cases | Review Tier 1 wins with Power/Mendix loss reasons | CRM / CS |
| Vertical | Peer references, group rollouts | Additional logos in auto cluster | CRM |

---

## 12. Operating model (roles, skills, headcount) — indicative

Core Japan manufacturing vertical team. Headcount is **indicative** and scales with concurrent enterprise deals.

| Role | Skills / experience | Indicative headcount | Phases |
|---|---|---|---|
| Manufacturing AE | Manufacturing IT deals, ringi, group dynamics | 1–2 | 0–4 |
| SA/SE | OutSystems architecture, SAP integration, security answers; peer-level dialogue with elite in-house teams | 1–2 | 1–3 (heavy) |
| Industry SME | Automotive/equipment process language | 0.5–1 (can share) | 0–2 |
| Partner manager | Dentsu Soken / CTC / NTT DATA / BlueMeme / Toyota Systems | 1 | 0–4 |
| Delivery (mostly partners) | CoE standup, production cutover | 2–6 per deal | 2–4 |
| CSM | Adoption, expansion, casing | 0.5–1 | 4 |
| Field marketing (mfg) | Case seminars, ABM, events | 0.5–1 | 0–1 |
| Executive sponsor | Customer CxO access | as needed | 3–4 |

---

## 13. Execution challenges and remedies

| Challenge | Remedy | Owner / timing |
|---|---|---|
| Losing price comparisons vs Power Apps | Separate use cases (departmental ≠ ERP-adjacent); 3-year TCO including change volume | AE/SE ongoing |
| Mendix + Siemens vertical push | Prioritize non-Siemens stacks and CoE/SAP-adjacent plays; compete by use case | PM/AE foundation |
| AO estimate opacity | Standardize worksheets + measure AOs in PoC | SE phases 0–2 |
| O11/ODC anxiety | Explain unified-platform messaging from primary sources; migrate on customer pace | SE evaluation |
| Delivery talent shortage | Partner certification, joint CoEs, reusable templates | Partner manager |
| Being pulled into OT bids | Keep scope on business apps; partner OT specialists | SME/SE |
| Mid-market price sensitivity | Productize partner packs for S4; keep direct capacity on S1–S3 | Marketing/PM |

(Residual risks/unknowns are in the next section.)

---

## 14. Risks, assumptions, unknowns

**Assumptions**
- Strategy hypothesis based on public information; internal pipeline not included.
- “Manufacturing DX market” ≠ OutSystems obtainable market; exclude OT/hardware-heavy spend.

**Risks**
- Macro/policy pauses in factory investment (Yano notes some caution).
- AI-native coding tools may force repositioning of low-code value.
- Channel conflict where partners also sell Mendix (CTC appears in both narratives).

**Unknowns**
- Primary vendor share statistics for Japan manufacturing low-code (ITR detail is paid).
- OutSystems current valuation and Japan revenue.
- Full contractual detail of O11/ODC support terms.
- Transferability of Forrester TEI to Japan manufacturing.

---

## Sources (selected)

1. OutSystems cases (Mazda, Toyota Industries, Takasago, etc.) — https://www.outsystems.com/ja-jp/case-studies/  
2. CTC DENSO case — https://www.ctc-g.co.jp/report/case-study/denso3/  
3. Toyota Systems OutSystems case — https://www.toyotasystems.com/product-service/case-studies/outsystems/202302/  
4. BlueMeme Hitachi Construction Machinery case — https://www.bluememe.jp/outsystems/product/case-studies-Hitachikenki.html  
5. Dentsu Soken Tokyo Electron case — https://itsol.dentsusoken.com/outsystems/casestudy/  
6. Gartner MQ LCAP 2025 (OutSystems / BusinessWire, 30 Jul 2025)  
7. Forrester TEI of OutSystems (commissioned, 2025) — https://www.outsystems.com/1/low-code-roi-tei  
8. OutSystems Pricing — https://www.outsystems.com/pricing-and-editions/  
9. CTC license explainer — https://www.ctc-g.co.jp/solutions/outsystems/column/2506_licence.html  
10. Yano Research factory digitalization press No.3794 (30 Apr 2025) — https://www.yano.co.jp/press-release/show/press_id/3794  
11. ITR Market View low-code/no-code 2026 page — https://www.itr.co.jp/report-library/m-26000400  
12. Fuji Chimera DX investment forecasts (secondary summaries, 2025–2026)  
13. METI legacy modernization committee (May 2025) — https://www.meti.go.jp/press/2025/05/20250528003/20250528003.html  
14. CTC Mendix manufacturing launch (Nikkei, 2025) — https://www.nikkei.com/article/DGXZRSP700239_T01C25A2000000/  
15. OutSystems CEO appointment / Japan entity releases (2025)  
16. Diginomica reporting on O11 support extension / unified platform  
17. OutSystems Agentic Systems Engineering / Mentor GA (2026)  

---

*This report aims to be decision material, not marketing copy. It states where OutSystems can win—and where it should not compete.*
