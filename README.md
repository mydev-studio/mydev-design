# MyDev Design (`mydev-design` v2.2)

> **Part of [MyDev Studio](https://github.com/mydev-studio)** — Modular AI Agent Plugins for Solo Software Developers.

`mydev-design` adalah plugin **Tahap 2 (Phase-Gated Interactive Architecture, STRIDE Threat Modeling, Production SQL & API Contracts, De-Conflicted Anti-AI-Slop UI, Wireframe → High-Fidelity, Maker–Checker Design Audit, & Atomic `TASKS.md`)** untuk **Antigravity** dan **Claude Code** (`plugin.json` + `.claude-plugin/plugin.json`).

---

## Yang Baru di `v2.2.0`

- **Modular 5-Page HTML Design Studio (`templates/html-studio/` — Pengganti Redrawing FigCraft):**
  - Buka **`canvas/index.html`** di browser (`file://`-ready, 0 server) untuk tampilan workspace 5-Page ala Figma/FigCraft:
    1. **Overview & Flows** — Aesthetic Read, 3 Design Dials, & kartu Screen Map (`SCR-01..`) klik langsung lompat ke Low-Fi / Hi-Fi.
    2. **Explorations** *(opsional)* — Arsip perbandingan 2–3 mini varian vibe (`explorations/vibe-*.html`) + badge `SELECTED`.
    3. **Wireframes (Low-Fi 5-State)** — `canvas/wireframe.html` struktural grayscale + switcher 5-state.
    4. **Design System (Mini Storybook)** — `canvas/design-system.html` + `canvas/tokens.css` berisi Color Swatches (WCAG AA + Copy CSS Var), Typography (`tabular-nums`), Concentric Radius, Live Component Kit (Buttons, Inputs, Domain Badges, Feedback + Copy HTML), dan 24px SVG Icon Gallery (Copy SVG).
    5. **High-Fidelity Prototype** — `canvas/prototype.html` yang mengonsumsi `tokens.css` yang sama (klik navigasi layar, 5-State, Light/Dark, Mobile `375px`).
- **Studio-Aware Audit (`audit_html_prototype.py` & `validate_design.py`):**
  - `audit_html_prototype.py <canvas-dir>` otomatis memverifikasi seluruh 5 file Studio, kontras WCAG 2.1 AA pada `tokens.css`, kelengkapan section reusable di `design-system.html`, dan parity `SCR-xx` di `prototype.html`.

## Yang Baru di `v2.1.0`

- **Pilihan Bebas Medium Prototyping UI di Fase 3 (HTML Workbench vs FigCraft Canvas vs Hybrid):**
  - **Interactive HTML Workbench (`html-prototype-workbench`):** `canvas/explorations/` (opsional 2–3 mini varian vibe) → `canvas/wireframe.html` (Low-Fi) → `canvas/prototype.html` + `canvas/tokens.css` (Hi-Fi mandiri `file://`-ready dengan switcher Screen `SCR-xx`, 5-State, Light/Dark, dan Mobile `375px`).
  - **FigCraft MCP Canvas (`figcraft-studio`):** tetap tersedia penuh untuk papan kanvas multi-screen, presentasi klien, mobile native, atau aset App Icon/Logo (`figcraft-icon-craft`, `remove-bg`), maupun **Hybrid**.
- **Audit HTML 2-Lapis Hemat Token & Presisi:**
  - **Lapis 1 (`scripts/audit_html_prototype.py` — ~150 token, 0.1 dtk, stdlib):** hitung matematika kontras **WCAG 2.1 AA** asli pada `:root` & `[data-theme="dark"]`, cek parity `SCR-xx` terhadap `USER_FLOWS.md`, kelengkapan 5-State, dan detector Anti-Slop (`h-screen`, emoji UI, Lorem Ipsum).
  - **Lapis 2 (`scripts/check_html_geometry.mjs` — ~200 token JSON, opsional Playwright):** cek `getBoundingClientRect()` horizontal overflow di Desktop (`1440px`) & Mobile (`375px`), text clipping, touch target `< 44px`, console errors, dan simpan screenshot lokal tanpa dump DOM ke LLM.

## Yang Baru di `v2.0.0`

1. **No Silent Decisions — Interview Before Lock:**
   Setiap fase (Fase 1 Arsitektur/STRIDE, Fase 2 DB/API/Complexity, Fase 3 Creative Direction UI & Low-Fi Wireframe Gate, Fase 4 Granularitas & DAG `TASKS.md`) **wajib berdiskusi & konfirmasi ke user lewat `ask_question`** sebelum dokumen di-lock.
2. **Strict Plugin De-Conflict (*Delegate-If-Installed, Fallback-If-Absent*):**
   `detect_design_tools.py` menghasilkan tabel `active_skill_resolution`:
   - Jika **`figcraft-studio`** terpasang → seluruh design intelligence (`ui-ux-pro-max`), visual/optical/motion/microcopy craft, canvas FigCraft MCP, dan `ui-critic-audit` didelegasikan penuh ke `figcraft-studio` (**TIDAK** memuat `references/anti-slop-reference.md` sehingga 0 konflik!).
   - Jika skill spesialis lain (`impeccable`, `supabase-postgres-best-practices`, `threat-modeling-toolkit`) terpasang → otomatis didelegasikan ke sana.
   - Jika **Standalone (tidak ada plugin eksternal)** → otomatis memuat `references/anti-slop-reference.md` (*Text-First Copy*, font/palette pairings terkurasi, optical precision, motion laws) & aturan produksi bawaan `mydev-design`.
3. **Engineering Depth Upgrade:**
   - Fase 1: **C4 Lite + Trust Boundaries + 6-Kategori STRIDE (`TM-01..TM-06`)**.
   - Fase 2: **Production SQL/Postgres Best Practices** (composite index order, pooling, RLS, Expand-safe migrations) & **Modern API Standards** (cursor pagination, idempotency, rate limit).
   - Fase 4: Pilihan granularitas **Micro-Atomic (`<= 2` file/task)** vs **Standard Atomic (`<= 5` file/task)** + preview DAG sebelum lock.

---

## Struktur Komponen

### 1. 9 Skills Modular (`skills/`)
1. **`design-orchestrator`** *(Entry Point Utama)* — Menjalankan 6 fase interaktif dengan *Pre-Phase Interview* & *Phase Lock Gate* di setiap fase.
2. **`pragmatic-arch-adr`** — Arsitektur Modular Monolith, C4 Lite + Trust Boundaries, `ADR-01..`, dan **STRIDE Threat Model (`TM-01..TM-06`)**.
3. **`schema-designer`** — ERD Mermaid, composite indexing, connection pooling, migrasi Expand-safe, & RLS (*delegasi ke `supabase-postgres-best-practices` jika ada*).
4. **`api-contract-first`** — Kontrak REST/tRPC/CLI (`C-01..`), error envelope standar, cursor pagination, validasi Zod/Pydantic, & webhook idempotency.
5. **`anti-slop-design-system`** — Creative Direction & Medium Interview + `DESIGN_SYSTEM.md` (*delegasi ke `figcraft-studio`/`impeccable` jika ada; fallback `references/anti-slop-reference.md` jika standalone*).
6. **`html-prototype-workbench`** *(NEW in v2.1)* — Interactive HTML prototyping (`explorations/` → `wireframe.html` → `prototype.html` + `tokens.css`) dengan Screen/5-State/Theme/375px switcher & 2-layer deterministic audit.
7. **`wireframe-to-hifi`** — Alur 2 langkah *Low-Fi 5-State Wireframe → User Confirmation → High-Fidelity* (HTML Workbench / FigCraft MCP / Hybrid / Stitch / Excalidraw / Markdown).
8. **`design-audit-improve`** — *(Bisa dipakai mandiri untuk redesign)* Audit 2-Lapis hemat token (HTML) + 100-Point Rubric (*delegasi ke `ui-critic-audit` jika `figcraft-studio` ada*) + Maker–Checker loop perbaikan.
9. **`writing-plans`** — Granularity Interview + DAG Preview → `TASKS.md` (`T-01..`) & `HANDOFF.md` untuk `mydev-build`.

### 2. 4 Subagents Spesialis (`agents/`)
- **`complexity-critic`** — Red-team anti-overengineering, SQL/API hygiene, & STRIDE gate.
- **`ui-design-builder`** *(Maker)* — Implementasi `DESIGN_SYSTEM.md`, wireframe 5-state, Hi-Fi canvas, & eksekusi perbaikan audit.
- **`design-auditor`** *(Checker)* — Auditor Anti-Slop & Usability (de-conflicted) untuk desain baru maupun desain eksisting.
- **`plan-task-auditor`** — Auditor `TASKS.md` & `HANDOFF.md` (cek `S-xx → T-xx`, file ceiling, & 0 *Out-of-Scope* leakage).

---

## Konvensi Output di Project (`docs/02-design/`)

```text
<project-root>/docs/02-design/<slug>/
├── 00-INDEX.md                # Start Here: peta urutan baca (1 -> 6) + link klik langsung
├── notes/
│   ├── 00-tool-scan.md        # Termasuk tabel active_skill_resolution (de-conflict)
│   ├── 01-complexity-audit.md
│   └── 02-design-audit.md
├── canvas/                    # Opsional: HTML Design Studio (index.html, tokens.css, design-system.html, wireframe.html, prototype.html, explorations/, screenshots/) dan/atau design.figcraft
├── ARCH.md
├── DATA_MODEL.md
├── CONTRACTS.md
├── DESIGN_SYSTEM.md
├── TASKS.md
└── HANDOFF.md
```

---

## Instalasi & Update

### Windows (PowerShell)
```powershell
irm https://raw.githubusercontent.com/mydev-studio/mydev-design/main/install.ps1 | iex
```

### macOS / Linux / WSL / Git Bash
```bash
curl -fsSL https://raw.githubusercontent.com/mydev-studio/mydev-design/main/install.sh | bash
```

### Verifikasi Script Lokal
```bash
python -m unittest discover -s scripts -p "test_*.py" -v
```
