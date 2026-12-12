# MyDev Design (`mydev-design`)

> **Part of [MyDev Studio](https://github.com/mydev-studio)** — 6 Modular AI Agent Plugins for Solo Software Developers.

`mydev-design` adalah plugin **Tahap 2 (Pragmatic Architecture, Schema & API Contracts, Anti-AI-Slop UI/UX, Wireframe → High-Fidelity, Maker–Checker Design Audit, & Atomic `TASKS.md`)** untuk **Antigravity** dan **Claude Code** (`plugin.json` + `.claude-plugin/plugin.json`).

Menjembatani langsung **`docs/01-plan/<slug>/`** (output `mydev-plan`) menjadi **`docs/02-design/<slug>/`** yang siap dieksekusi oleh **`mydev-build`** (Tahap 3) — tanpa *overengineering*, tanpa *AI slop*, dan tanpa *context drift*.

---

## Fitur Utama

- **Pragmatic Monolith + ADR-Lite + Threat Model Lite (`ARCH.md`):** Mencegah jebakan *microservices* prematur sekaligus mengunci kontrol keamanan V1 (`TM-01..`) sebelum coding.
- **Hybrid Bridge UI (Anti-Konflik):**
  - Jika **`figcraft-studio`** terpasang, `detect_design_tools.py` otomatis mendeteksinya dan memanfaatkan `ui-ux-pro-max` + **FigCraft MCP** (`Page 1: Wireframes 5-State` → `Page 2: Design System` → `Page 3: High-Fidelity` → `canvas/design.figcraft`).
  - Jika tidak terpasang, tetap jalan penuh secara mandiri dengan **Anti-Slop Design System** + **Stitch MCP / Excalidraw MCP / Markdown 5-State Blueprint**.
- **Maker–Checker Design Audit & Improvement Loop:** Memisahkan **`ui-design-builder`** (Maker) dan **`design-auditor`** (Checker, 100-Point Anti-Slop & Usability Rubric, ambang lulus `>= 85/100`) — berlaku untuk **desain baru** maupun **redesign/improve desain eksisting** (`.figcraft`, screenshot, atau komponen UI lama).
- **Agent-Optimized Atomic `TASKS.md`:** Menurunkan `SLICES.md` (`S-01..`) menjadi task atomik (`T-01..`) dengan **Dependency Graph**, **Path Anchoring (`<= 5` file/task)**, dan **Verification Command** wajib per task.
- **Zero-MCP Core:** Skrip Python 3.9+ stdlib (`detect_design_tools.py`, `validate_design.py`) berjalan tanpa API key (tersedia `mcp_config.optional.json` untuk Context7, Excalidraw, Postgres, Figma).

---

## Struktur Komponen

### 1. 8 Skills Modular (`skills/`)
1. **`design-orchestrator`** *(Entry Point Utama)* — Menjalankan 6 fase penuh hingga lolos Quality Gate.
2. **`pragmatic-arch-adr`** — Arsitektur Modular Monolith, diagram Mermaid, folder layout per domain, `ADR-01..`, dan `Threat Model Lite`.
3. **`schema-designer`** — ERD Mermaid, indeks berbasis *access pattern*, migrasi Day-1, dan RLS/keamanan data.
4. **`api-contract-first`** — Kontrak REST/tRPC/CLI (`C-01..`), format error standar, validasi Zod/Pydantic, dan webhook idempotency.
5. **`anti-slop-design-system`** — `DESIGN_SYSTEM.md`: Aesthetic Read, 3 Design Dials, 3-layer tokens, optical precision, & ban filter Anti-AI-Slop.
6. **`wireframe-to-hifi`** — Alur 2 langkah *Low-Fi 5-State Wireframe → High-Fidelity* (FigCraft MCP / Stitch / Excalidraw / Markdown).
7. **`design-audit-improve`** — *(Bisa dipakai mandiri untuk redesign)* Audit 100-Point Rubric + loop perbaikan otomatis bersama `ui-design-builder`.
8. **`writing-plans`** — Menghasilkan `TASKS.md` (`T-01..`) dan `HANDOFF.md` untuk `mydev-build`.

### 2. 4 Subagents Spesialis (`agents/`)
- **`complexity-critic`** — Red-team anti-overengineering & security gate (`PRAGMATIC` / `OVER-ENGINEERED` / `SECURITY-GAP`).
- **`ui-design-builder`** *(Maker)* — Implementasi `DESIGN_SYSTEM.md`, wireframe 5-state, Hi-Fi canvas, dan eksekusi perbaikan audit.
- **`design-auditor`** *(Checker)* — Auditor 100-Point Anti-Slop & Usability untuk desain baru maupun desain eksisting.
- **`plan-task-auditor`** — Auditor `TASKS.md` & `HANDOFF.md` (cek `S-xx → T-xx`, file ceiling `<= 5`, dan 0 *Out-of-Scope* leakage).

---

## Konvensi Output di Project (`docs/02-design/`)

```text
<project-root>/docs/02-design/<slug>/
├── notes/
│   ├── 00-tool-scan.md
│   ├── 01-complexity-audit.md
│   └── 02-design-audit.md
├── canvas/                    # Opsional: design.figcraft, screenshots, wireframes
├── ARCH.md
├── DATA_MODEL.md
├── CONTRACTS.md
├── DESIGN_SYSTEM.md
├── TASKS.md
└── HANDOFF.md
```

---

## Instalasi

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
