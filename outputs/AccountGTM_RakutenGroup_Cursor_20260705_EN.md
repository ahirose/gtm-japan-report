# Account GTM Plan: Rakuten Group × Cursor
Date: 2026-07-05 / Perspective: Neutral third-party analysis (reference for Cursor-side GTM) / Audience: Leadership, account sales, SE leads / Sources: Public information only (no internal CRM)

## Executive Summary

Rakuten Group operates ~6,000 engineers (Jan 2025, annual report) and names **AI acceleration** as one of three 2026 strategic priorities, targeting **¥31.5B in AI-driven profit contribution** in 2026. With deep insourcing, English as the official language, and open release of **Rakuten AI 3.0**, adopting an external AI coding SaaS as a group standard faces **strong build-and-sovereignty headwinds**. Yet public cases—e.g. the points platform team cutting frontend tool work from **months to days** with AI—show high willingness to invest in engineering productivity.

**Land (first move)**: Run a **50–150 seat Copilot-comparison PoC** with one platform/business-unit team already demonstrating AI-in-dev wins. Entry point: multi-file agents + `.cursor/rules` for consistent Rakuten coding standards.

**Expand**: After quantified success, scale via Corporate IT / Technology Management (dev productivity focus) across business units, then pursue group Enterprise (pooled usage, SCIM).

**Top risk**: Chief AI & Data Officer Ting Cai’s org concludes “Rakuten AI is enough” and blocks Cursor strategically. Pre-design the **complement story (model layer ≠ IDE/agent layer)** and enterprise governance (model/repo controls) for CAIO and InfoSec.

---

━━━━━━━━━━━━━━━━━━━━━━━━━━
Part 1 | Account analysis (cited)
━━━━━━━━━━━━━━━━━━━━━━━━━━

## 1. Company profile

Rakuten Group is an **ecosystem technology company** spanning e-commerce (Rakuten Ichiba), fintech, mobile (Rakuten Mobile), logistics, and more.

| Item | Detail | Source |
|---|---|---|
| Consolidated employees | 29,419 | Securities report FY29, Dec 2025 |
| Group engineers | ~6,000 | Annual Report 2024, Jan 2025 |
| Tech division (official) | 4,000+ engineers & researchers | developers.rakuten.com |
| Revenue | ¥2.49T (+9.5%) | FY2025 results, Feb 2026 |
| 2026 priorities | ① Mobile×ecosystem ②**AI acceleration** ③ Talent | AGM deck, Mar 2026 |

CEO Mickey Mikitani drives **“AI-nization.”** FY2025 AI profit impact: ¥25.5B (beat ¥21B target). FY2026 target: ¥31.5B (3× vs FY2024). **CAIOs** appointed across all businesses in 2026.

FY2026 plans **¥200B+ capex** for mobile network quality—software tool budgets must be framed in **AI ROI language** but may compete with mobile investment.

---

## 2. IT / DX status

### Traits
- **Heavy insourcing**: Core platforms (points, security) built in-house; security “almost entirely insourced” (UNITIS interview).
- **English official language** since 2012—strong fit for Cursor.
- **Microservices & IaC**: Points platform uses distributed DB, microservices, IaC (RNN, Apr 2026).
- **Own LLM**: Rakuten AI 3.0 (~700B params, Apache 2.0, code generation cited). Base model later acknowledged as DeepSeek-derived (press, Mar 2026).
- **Partners**: OpenAI, Google; deep Google Cloud tie via Rakuten Symphony (edge/storage).
- **Dev productivity**: Naoji Hisada (TMS / Corporate IT Director) spoke at Dev Productivity Conference 2025 on Four Keys / SPACE (Findy PR).

### Public AI×dev example
Incentive Platform Dept publicly cited AI shortening frontend tool work from **1–2 months to a few days** (RNN, Apr 2026)—strong **internal analogy** for Cursor PoC design.

### Stack (partially unverified)
Likely **GitHub-centric** workflow (inferred from Findy Team+ context). Group-wide GitHub Copilot deployment **not confirmed** in this research.

---

## 3. Decision structure

| Role | Actor | Involvement | Stance (est.) |
|---|---|---|---|
| Executive sponsor | Mickey Mikitani, Chairman & CEO | Final AI investment | ROI-driven, aggressive on AI |
| AI gatekeeper | Ting Cai, Chief AI & Data Officer | Group AI, Rakuten AI, RIT | Likely **in-house AI first** |
| Business CAIOs | Per division (2026) | Divisional AI | Champion candidates |
| Corp IT / productivity | Naoji Hisada, TMS / Corp IT Director | Cross-tool standards | Metrics-driven (est.) |
| Security gatekeeper | Security org (GM Kanno public interview) | Insourced AppSec, TLPT | Strict; Privacy Mode required |
| Eng leadership | BU GMs / EMs | Tool selection, PoC | Experiment-friendly |
| Procurement | Group procurement | RFP, contracts | vs Copilot / Google stack |

### Buying pattern (Rakuten-specific)
Bottom-up pilots → proven metrics → group standard (similar to SOMPO, MonotaRO patterns elsewhere). **English business cases** for CAIO/C-suite. Security early; don’t position Bugbot as replacing insourced red team testing.

### Ecosystem
Microsoft/GitHub (Copilot), Google Cloud (Gemini), OpenAI, **Rakuten AI**. Cursor = new US vendor (Anysphere) requiring review.

---

## 4. Cursor relationship

| Item | Status |
|---|---|
| Known commercial relationship | **Not confirmed** publicly |
| Official Japan case at Rakuten | **None** (Kakaku.com, Money Forward exist) |
| Community touchpoints | Possible Meetup attendance—**unconfirmed** |
| Pipeline | Unknown (no CRM in this exercise) |

**Recommended**: Scan LinkedIn / GitHub for Rakuten employees mentioning Cursor before outreach (PLG / rogue Pro detection).

---

## 5. Competition & alternatives (inside account)

| Alternative | Threat |
|---|---|
| GitHub Copilot | **High** (default if GH-native) |
| Rakuten AI + internal tooling | **High** (strategic) |
| Claude Code / Gemini CLI | Medium |
| VS Code without AI | Medium (conservative teams) |
| SI outsourcing | Low (insourcing trend) |

---

━━━━━━━━━━━━━━━━━━━━━━━━━━
Part 2 | Account strategy
━━━━━━━━━━━━━━━━━━━━━━━━━━

## 6. Use cases, entry points, prioritization

| ID | Use case | Pain | Cursor approach |
|---|---|---|---|
| U1 | Platform lead-time reduction | Points / shared platforms | Agents + repo context |
| U2 | Coding standards via `.cursor/rules` | Inconsistent English codebase quality | Team marketplace / Project Rules in repos |
| U3 | Legacy / microservices migration | EC, fintech systems | Large refactors, tests, Plan mode |
| U4 | Security review load | Security + dev | Bugbot + human review (complement insourced testing) |
| U5 | Mobile / network automation code | Mobile segment AI×ops | IaC, runbooks |
| U6 | Group-wide 6,000-engineer IDE | TMS / CAIO | Enterprise pool, SCIM, audit |

### Scoring

| UC | Attractiveness | Ability to win | Tier | Land/Expand |
|---|---|---|---|---|
| U1 Platform LT | 4.8 | 4.0 | **Tier 1** | **Land** |
| U2 Rules | 4.2 | 4.5 | **Tier 1** | With Land |
| U3 Legacy | 4.5 | 3.5 | Tier 2 | Year 2 |
| U4 Security | 3.5 | 3.0 | Tier 2 | After Sec buy-in |
| U5 Mobile NW | 4.0 | 2.8 | Tier 2 | Via mobile CAIO |
| U6 Group standard | 5.0 | 2.0 | Tier 2 | **Expand** (12–24 mo) |

**Land**: U1+U2, **90-day PoC, 50–150 Teams seats**, Copilot in parallel.

**Expand**: Quantified Four Keys / lead-time gains → TMS-led rollout → Enterprise.

---

## 7. Stakeholder map

```
                 [Mickey Mikitani CEO]
                         │
              [Ting Cai CAIDO] ← key: complement narrative
                    │      │
        [Business CAIOs]  [Hisada TMS/Corp IT] ← champion target
              │              │
    [Platform Eng VP]   [InfoSec / Procurement]
         Land start          Gatekeepers
              │
    [EM / Tech leads] ← daily champions
              │
    [Security GM] ← engage early
```

**Nemawashi sequence**: EM + senior engineers → BU CAIO/VP → Security (parallel) → Ting Cai exec brief (English) → Procurement / Enterprise.

---

## 8. Positioning (Rakuten-specific)

For platform / BU engineering, Cursor is the **engineering layer that extends AI-nization from customer-facing AI into developer productivity**. vs Copilot’s line-level completion and native GitHub flow, Cursor wins on **repo-wide agents, team rules, and MCP**—same vector as Rakuten’s public “months → days” platform story.

**Limits upfront**:
- May conflict with Rakuten AI self-sufficiency narrative.
- Code paths through US cloud frontier models—strict security review.
- Weak Japan entity / Japanese support vs Microsoft/Google.
- Strategic ties to Google/Microsoft may favor Gemini/Copilot as default.

---

## 9. Differentiation (5 axes, account context)

| Axis | Cursor | GitHub Copilot (est. default) | Rakuten AI in-house |
|---|---|---|---|
| Technology | Multi-agent, MCP, Plan, VS Code fork | GH Issue→PR, unlimited completions (2026 billing) | JP-optimized; IDE integration = build yourself |
| People | Global Cursor community | GH/Microsoft ecosystem | 6,000 engineers, RIT |
| Service | Enterprise SOC2, SCIM, audit | Microsoft JP support depth | Fully custom, high cost |
| ROI | MF ref: 15–20 hrs/wk (peer). Align to Rakuten platform story | MS/GitHub 55% faster study | Up to 90% cost cut narrative (Rakuten AI PR) |
| Proof | **None at Rakuten**. Peers: Kakaku 500, MF official | ~60% JP survey share | 70+ AI products (earnings) |

**Win path**: Don’t replace Copilot—**add agent layer** + Rules for Rakuten quality. Split roles with Rakuten AI (validate custom model endpoint in PoC).

---

## 10. Engagement plan

| Phase | Activity | Sequence | Metrics |
|---|---|---|---|
| 0 Intel | Rogue usage scan; read RNN / tech blogs | Now | Contact list |
| 1 Relate | Meetup speakers; English intro to platform/RIT | After 0 | Meetings |
| 2 Discovery | 90-day PoC proposal (50 seats); DORA / lead-time KPIs | Champion secured | PoC agreement |
| 3 Value | English CAIO brief; Trust Center for security | Parallel 2 | Exec touch |
| 4 PoC | 2 squads; Copilot side-by-side; Rules via PR | After 3 | Usage, Four Keys |
| 5 Approval | ROI vs ¥31.5B AI target; DPA/MSA | PoC success | Approval |
| 6 Close | 150 Teams → Enterprise (pool, invoice) | After 5 | ACV |
| 7 Expand | CAIO rollout per BU | Post-close | NRR, seats |

No SIer ride-along; optionally align metrics with Findy Team+.

---

## 11. Motion acceleration

**PLG**: Detect rogue Pro among ~6,000 engineers; publish Rakuten-style rule templates; English office hours.

**Enterprise**: CAIO brief with finger math on dev productivity vs ¥31.5B target; Privacy Mode, model/repo controls, CMEK; land-expand contract (150 seats + option for 500).

**Product-Led Sales**: PQL from agent usage spikes → Teams normalization pitch.

---

## 12. Account KPIs

| KPI | Guidance | Source |
|---|---|---|
| Stakeholder touches | 8+/quarter | CRM |
| Champion | 1 VP or EM | CRM |
| PoC agreement | Within 90 days of land start | CRM |
| PoC success | 20%+ lead-time improvement | DORA / Findy |
| Pipeline Year 1 | $150k–300k ACV | CRM |
| Seats | Land 100–200; Year 2 500+ | Billing |
| Multi-threading | 3+ departments concurrently | CRM |

---

## 13. Cursor-side team (indicative)

| Role | Count | Notes |
|---|---|---|
| Enterprise AE (English) | 1 | Mega-account |
| SA/SE (K8s, monorepo, security) | 2 | Not Copilot-only profiles |
| AI governance SME | 0.5 | Rakuten AI coexistence |
| Executive sponsor | 0.1 | Peer refs (Kakaku, MF) |
| CSM | 1 | Post-close |

---

## 14. Execution challenges

| Challenge | Mitigation | Timing |
|---|---|---|
| Rakuten AI strategy clash | Complement + custom endpoint PoC | Phase 2 |
| Copilot default | Side-by-side; agent tasks on Cursor | Now |
| Long security review | Trust Center upfront; repo blocklist | Phase 1 |
| CAIO focus on customer AI | Frame dev productivity inside ¥31.5B goal | English deck |
| Mobile capex absorbs budget | Small land; vendor-funded PoC (sales call) | Land |
| No Rakuten reference | Peer JP cases; build Rakuten story post-PoC | 6+ months |

---

## 15. Risks, assumptions, unknowns

- **Assumption**: Rakuten allows some external AI coding SaaS (not 100% in-house).
- **Risks**: Anysphere M&A noise; Google Gemini push.
- **Unknowns**: Copilot/IDE standard; rogue Cursor scale; Ting Cai view on coding tools; Rakuten AI × Cursor integration; vendor list rules.

---

## References

Same sources as Japanese report (Rakuten IR, AGM deck, Rakuten AI PR, RNN, Annual Report, securities report, Impress, UNITIS, Findy PR, overflow survey, cursor.com/docs/enterprise).
