# GitHub Profile Redesign Plan (`viyuka13/viyuka13`)

## 1. Section Order
1. **Hero (`assets/hero.svg`)** + centered link row (`Portfolio`, `LinkedIn`, `Email`, `GitHub`)
2. **Terminal (`assets/terminal.svg`)** — static editorial-terminal card with `whoami`, `interests`, `focus`, `philosophy`, `mission`
3. **Selected Work** — 3 compact case studies (`ResortSphere`, `Patient Radiology Companion`, `Halo CME Detection`) with Mermaid diagrams and `<details>` blocks, followed by a compact table for `LexiSimplify` and `ClauseIQ` (in development, no link)
4. **Engineering Journal** — `<!-- JOURNAL:START -->` ... `<!-- JOURNAL:END -->` rendered from `data/journal.json` via `scripts/render_journal.py`
5. **Experience & Credentials** — compact timeline for the 4 roles (role + company only), Oracle Certified Java SE 21 Developer (94%, with verification link), and B.E. ECE (expected 2028, CGPA 8.3/10)
6. **Technology Ecosystem** — grouped table (`Languages`, `Backend`, `Frontend`, `Data`, `AI/ML`, `DevOps & Tooling`)
7. **GitHub Activity** — restrained static/generated language & repository summary (no third-party Vercel stat cards; no fake streaks)
8. **Contact** — Portfolio, LinkedIn, Email (`viyuka1309@gmail.com`), GitHub

---

## 2. Copy Deck

### Hero (`assets/hero.svg`)
- **Name:** `Viyuka S S`
- **Role:** `Software Development Engineer · Java & Spring Boot · Applied Python ML`
- **Tagline:** `Backend systems in Java. Intelligence in Python.`
- **Link Row:** `Portfolio` (`https://viyuka.netlify.app`) · `LinkedIn` (`https://www.linkedin.com/in/viyuka-s-s-458289326/`) · `Email` (`mailto:viyuka1309@gmail.com`) · `GitHub` (`https://github.com/viyuka13`)

### Terminal (`assets/terminal.svg`)
- `whoami`: `Viyuka S S — Software Development Engineer (SDE) · Chennai, India`
- `interests`: `Distributed backend services, relational data modeling, applied ML pipelines`
- `focus`: `Spring Boot multi-module architecture & production-grade Java systems`
- `philosophy`: `Write boring, readable backend code; let data and tests prove the rest.` *(proposed — confirm or edit)*
- `mission`: `Build reliable software that bridges solid backend engineering with practical intelligence.`

### Selected Work
- **Case Study 1: ResortSphere** (`github.com/viyuka13/ResortSphere` — currently private)
  - **Problem:** Resort operations often fragment across disconnected tools for reservations, billing, inventory, and staff.
  - **Solution:** Multi-module resort management system built on Spring Boot unifying booking, billing, inventory, HR, pricing, and role-based access control.
  - **Stack:** `Java`, `Spring Boot`, `Spring Security`, `Spring Data JPA`, `MySQL/PostgreSQL` *(kept to verified Spring Boot + RBAC scope)*
  - **Diagram:** Mermaid flowchart showing API Gateway/Auth (RBAC) -> Booking, Billing, Inventory, HR, Pricing modules.
- **Case Study 2: Patient Radiology Companion** (`github.com/viyuka13/Patient-Radiology-Companion` — currently private)
  - **Problem:** Radiology reports are dense with clinical jargon and often lack clear completeness checks for patients.
  - **Solution:** AI-powered chest X-ray report understanding, completeness checking, and plain-language explanation pipeline.
  - **Stack:** `Python`, `NLP`, `RAG`
  - **Diagram:** Mermaid pipeline: `X-Ray Report Input -> Completeness Check -> Plain-Language Simplification -> Patient Summary`.
- **Case Study 3: Halo CME Detection** (`github.com/viyuka13/Halo-CME-Detection` — currently private)
  - **Problem:** Detecting halo coronal mass ejections from raw solar wind instrument telemetry requires automated signal analysis.
  - **Solution:** Solar event detection pipeline built on Aditya-L1 SWIS-ASPEX data.
  - **Stack:** `Python`, `scikit-learn` / `ML`
  - **Diagram:** Mermaid pipeline: `Aditya-L1 SWIS-ASPEX Data -> Preprocessing -> Event Detection -> Halo CME Classification`.
- **Compact Table (Other Projects):**
  - `LexiSimplify` | NLP-based text simplification application | `Python`, `NLP` | [Repository](https://github.com/viyuka13/LexiSimplify)
  - `ClauseIQ` | AI-based contract contradiction and risk analysis | `In development` | —

### Engineering Journal (`data/journal.json`)
- Seeded with verified items only (e.g., `ClauseIQ` in development, Oracle Java SE 21 certification, profile redesign) and clearly labelled placeholders for future entries.

### Experience & Credentials
- **AI Engineer Intern** — Astraalis AI
- **AI/ML Intern** — ESG Sentinel Pvt Ltd
- **DevOps Intern** — BICS Global
- **HCLTech Campus Ambassador** — Selected from 8,000+ applications
- **Oracle Certified Java SE 21 Developer** — Score: 94% ([Verify](https://catalog-education.oracle.com/ords/certview/sharebadge?id=BF1DDBB9C590747979217DB215FAE6B3ED1A882211C20016ACF449ADAF473AE7))
- **B.E. Electronics and Communication Engineering** — Saveetha Engineering College, expected 2028, CGPA 8.3/10

### Technology Ecosystem
- **Languages:** Java, Python, JavaScript, C
- **Backend:** Spring Boot, Spring MVC, Spring Data JPA, Spring Security, Hibernate, FastAPI, Flask, Node.js
- **Frontend:** React, HTML, CSS
- **Data:** MySQL, PostgreSQL, MongoDB
- **AI/ML:** scikit-learn, XGBoost, Isolation Forest, PyTorch, OpenCV, NLP, RAG
- **DevOps & Tooling:** Git, GitHub, Maven, Docker, GitHub Actions, Linux

---

## 3. Colour Tokens (Dark-Panel Editorial Terminal)
- **Background:** `#0E1110`
- **Surface:** `#161A18`
- **Rule / Border:** `#2A302D`
- **Primary Text:** `#E6E8E3` (high contrast ~14.5:1 on `#0E1110`)
- **Muted Text:** `#8C938E` (~5.3:1 on `#0E1110`)
- **Accent (Muted Lime):** `#B5C96A` (~10.5:1 on `#0E1110`)

---

## 4. Typography Choices
- **Editorial Headings (inside SVGs):** `Georgia, 'Times New Roman', serif`
- **Terminal / Metadata / Labels (inside SVGs):** `ui-monospace, SFMono-Regular, Menlo, Consolas, monospace`
- **Body (GitHub Markdown):** GitHub's native system font stack.

---

## 5. Asset List & Dimensions
| Asset | Dimensions | Purpose | Target Size |
| :--- | :--- | :--- | :--- |
| `assets/hero.svg` | `1000 x 260` | Self-contained dark hero panel with name, role, tagline, accent rule | `< 15 KB` |
| `assets/terminal.svg` | `1000 x 290` | Static terminal illustration (`whoami`, `interests`, `focus`, `philosophy`, `mission`) | `< 15 KB` |
| `assets/generated/github-stats.svg` | `1000 x 220` | Static fallback / Action-generated language & repo summary | `< 20 KB` |

---

## 6. Risk List
1. **Private Project Links:** `ResortSphere`, `Patient-Radiology-Companion`, `Halo-CME-Detection`, and `LexiSimplify` are currently private (HTTP 404 to visitors). Until made public, visitors clicking those links will see a 404.
2. **Fork-Heavy Public Profile:** 47 of 56 public repos are coursework/lab forks; pinning the 4 core projects (once public) in the GitHub UI is required for recruiter first-impression quality.
3. **Portfolio Title Mismatch:** `viyuka.netlify.app` currently shows `AI/ML & DevOps Engineer`; you confirmed you will update it to SDE.
4. **GitHub SVG Rendering:** External fonts are stripped in `<img>`-embedded SVGs; using system `Georgia` + `ui-monospace` stacks ensures consistent rendering.
