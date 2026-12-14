<div align="center">

  <a href="https://github.com/primevishnu">
    <img src="./assets/hero-banner.svg" width="100%" alt="Vishnu Sai Samudrala (@primevishnu) — DevOps & Cloud Engineer Animated Banner" />
  </a>

  <br/>

  <!-- Quick-Jump Interactive Navigation -->
  <p>
    <a href="#terminal-whoami"><code>Terminal</code></a> ·
    <a href="#production-pipeline"><code>CI/CD Pipeline</code></a> ·
    <a href="#live-telemetry"><code>Live Telemetry</code></a> ·
    <a href="#contribution-snake"><code>Contribution Snake</code></a> ·
    <a href="#featured-builds"><code>Featured Builds</code></a> ·
    <a href="#tech-arsenal"><code>Tech Arsenal</code></a> ·
    <a href="#certifications--education"><code>Certifications</code></a>
  </p>

  <!-- Social & Live Profile Badges -->
  <p>
    <a href="https://www.linkedin.com/in/vishnu-sai-s-772332202" target="_blank">
      <img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" />
    </a>
    <a href="mailto:vishnusamudrala.work@gmail.com">
      <img src="https://img.shields.io/badge/Email-vishnusamudrala.work%40gmail.com-0EA5E9?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" />
    </a>
    <a href="https://github.com/primevishnu?tab=repositories">
      <img src="https://img.shields.io/badge/Repositories-primevishnu-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub Repositories" />
    </a>
    <a href="https://github.com/primevishnu?tab=followers">
      <img src="https://img.shields.io/github/followers/primevishnu?label=Followers&style=for-the-badge&color=10B981&labelColor=0F172A" alt="GitHub Followers" />
    </a>
  </p>

</div>

---

<a id="terminal-whoami"></a>

<div align="center">
  <img src="./assets/terminal-whoami.svg" width="100%" alt="Interactive Terminal Session — primevishnu" />
</div>

<details>
<summary><b>⚡ Expand Engineering Profile &amp; Operating Philosophy</b></summary>

<br/>

- **Role:** DevOps & Cloud Engineer (`Associate Engineer`, Database Center of Excellence @ TechStar Group · Hyderabad, India)
- **Scope:** End-to-end infrastructure across **10 RHEL/Ubuntu Linux nodes**, **Microsoft Azure**, and **AWS** — keeping **25+ services** continuously live, monitored, and cost-efficient.
- **Mindset:** *"I like to understand how a tool works under the hood before I rely on it, which helps me troubleshoot faster and design setups that hold up."*
- **What I Build Outside Work:** Privacy-first P2P Android apps ([MirrorCall](https://github.com/primevishnu/mirrorcall), [Wayfarer](https://github.com/primevishnu/wayfarer)) and offline-first web/desktop utilities ([Playlist Analyzer](https://github.com/primevishnu/Local-Playlist-Length-Calculator-player)).

</details>

---

<a id="production-pipeline"></a>

## ⚙️ Production CI/CD &amp; Hybrid Cloud Flow

<div align="center">
  <img src="./assets/pipeline-architecture.svg" width="100%" alt="Animated DevOps CI/CD and Observability Pipeline" />
</div>

<details>
<summary><b>🛠️ Inspect Production Infrastructure Breakdown (Click to expand)</b></summary>

<br/>

| Layer | Implementation &amp; Measurable Impact |
| :--- | :--- |
| **CI/CD &amp; Runners** | GitHub Actions workflows backed by a fleet of **self-hosted runners** — **$0 tooling cost**, **~60% faster deployments**, and **~50% shorter build queues**. |
| **Code Quality Gates** | Integrated **SonarQube** static analysis on pull requests, reducing bugs and security issues reaching production by **~30%**. |
| **Hosting &amp; Edge Routing** | **Nginx** reverse proxy paired with **Cloudflare DNS routing** (no static public IPs exposed) + self-healing `systemd` services for **25+ apps &amp; APIs**. |
| **Observability Stack** | **Prometheus**, **Grafana**, **PromQL**, **Node Exporter**, **Spring Boot Actuator**, &amp; **Micrometer** — **~50% faster MTTR** and **~25% faster avg response times**. |
| **Cloud &amp; IaC** | **Terraform** provisioning across **Azure** (VMs, VNets, VNet peering, NSGs, Azure Firewall, Entra ID, RBAC, PIM) and **AWS** (EC2, VPC, IAM, **OpenVPN** private access). |
| **Linux &amp; Automation** | End-to-end administration of **10 RHEL &amp; Ubuntu servers**; **Bash &amp; Python** automation reducing routine admin toil by **~40%**. |

</details>

---

<a id="live-telemetry"></a>

## 📊 Live Telemetry &amp; GitHub Metrics

<div align="center">
  <img src="./assets/live-telemetry.svg" width="100%" alt="Prometheus-Inspired Live GitHub Telemetry Dashboard" />
</div>

---

<a id="contribution-snake"></a>

## 🐍 Contribution Activity Snake

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/primevishnu/primevishnu/output/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/primevishnu/primevishnu/output/github-contribution-grid-snake.svg" />
    <img alt="Animated GitHub Contribution Snake" src="https://raw.githubusercontent.com/primevishnu/primevishnu/output/github-contribution-grid-snake-dark.svg" width="100%" />
  </picture>
  <br/>
  <sub>Auto-generated daily from live GitHub contributions via <a href="./.github/workflows/update-profile.yml"><code>update-profile.yml</code></a>.</sub>
</div>

---

<a id="featured-builds"></a>

## 🚀 Featured Builds &amp; Open Source

<div align="center">
  <img src="./assets/featured-builds.svg" width="100%" alt="Animated Showcase of Featured Builds by primevishnu" />
</div>

<details>
<summary><b>📱 MirrorCall — Private P2P Android Video Calling (Native libwebrtc + Camera2)</b></summary>

<br/>

- **Repository:** [`primevishnu/mirrorcall`](https://github.com/primevishnu/mirrorcall) · [Latest Release](https://github.com/primevishnu/mirrorcall/releases/latest)
- **What it solves:** Private two-person Android video calls with **on-the-fly camera flip / mirroring** — no accounts, phone numbers, or root required.
- **Under the hood:**
  - Native Google `libwebrtc` + custom `Camera2` capturer sustaining high-FPS capture (`H.264` preferred / `VP8` fallback, `DTLS-SRTP` encrypted media &amp; data channel).
  - Supports serverless manual `MC1` code exchange OR optional self-hosted signaling via **Node/Docker (`coturn` + Caddy)** or **Cloudflare Worker Durable Objects + TURN**.
  - Android Picture-in-Picture, audio-output routing, notification call actions, and bounded diagnostics logs.

</details>

<details>
<summary><b>🧭 Wayfarer — End-to-End Encrypted Private Atlas for Two (~45 KB APK)</b></summary>

<br/>

- **Repository:** [`primevishnu/wayfarer`](https://github.com/primevishnu/wayfarer) · [Latest Release](https://github.com/primevishnu/wayfarer/releases/latest)
- **What it solves:** Private two-person location sharing styled like a vintage chart room — parchment UI, serif typography, and a live compass needle pointing toward your companion.
- **Under the hood:**
  - Pure Java Android client (~45 KB, zero external libraries) + shared `server/core.mjs` running on **Node** or **Cloudflare Workers**.
  - Every coordinate is encrypted on-device with **AES-256-GCM** using a key shared only inside a single-use 15-minute invitation.
  - Keys protected with **Android Keystore**; server stores zero location history and deletes the latest encrypted payload immediately when sharing stops.

</details>

<details>
<summary><b>🎬 Playlist Analyzer — Local-First Video Player &amp; Study Scheduler (7 Themes)</b></summary>

<br/>

- **Repository:** [`primevishnu/Local-Playlist-Length-Calculator-player`](https://github.com/primevishnu/Local-Playlist-Length-Calculator-player)
- **What it solves:** Instant local course folder scanning, custom playback speed studio (`0.25x–16x` with per-video speed pinning), study schedule forecasts, and cinema-grade playback with zero uploads.
- **Under the hood:**
  - Dual-mode persistence: Python stdlib HTTP server (`server.py`) backed by **SQLite 3 WAL**, with automatic **Browser IndexedDB** fallback when opened directly via `file://`.
  - Picks up `yt-dlp` `.info.json` metadata sidecars, flags likely duplicate videos, and ships 7 built-in visual themes (*Leonardo, Sistine, Orbit, Afterglow, Folio, Signal, Pearl*).

</details>

<details>
<summary><b>🗄️ Couchbase Server 8.0 Cluster Sizing Engine (Database CoE)</b></summary>

<br/>

- **Scope:** Internal capacity planning engine built for Couchbase Server 8.0 workloads.
- **What it does:** Translates workload metrics (data volume, traffic, active services) into Multi-Dimensional Scaling (MDS) node topologies, hardware specs, matching cloud instance estimates with monthly cost, and 1-year growth projections.
- **Impact:** Cut cluster sizing from days of manual math to minutes (**~90% faster**) with explainable, internals-driven calculations.

</details>

<details>
<summary><b>🤝 Open Source Contributions — pingdotgg/t3code</b></summary>

<br/>

Authored pull requests in [`pingdotgg/t3code`](https://github.com/pingdotgg/t3code) focusing on provider runtime diagnostics, pipe-draining safety, and auth probe reliability:
- [`#38416`](https://github.com/pingdotgg/t3code/pull/38416) / [`#38185`](https://github.com/pingdotgg/t3code/pull/38185) — `fix(provider): show diagnostics for failed runtime verification`
- [`#37936`](https://github.com/pingdotgg/t3code/pull/37936) — `fix(provider-core): bound status probe output while draining pipes`
- [`#37896`](https://github.com/pingdotgg/t3code/pull/37896) — `fix(server): report managed runtime verification timeouts`
- [`#37890`](https://github.com/pingdotgg/t3code/pull/37890) — `fix(kiro): validate whoami output before reporting authentication`
- [`#37608`](https://github.com/pingdotgg/t3code/pull/37608) — `fix(cursor): keep completed sign-ins when access checks are unavailable`

</details>

---

<a id="tech-arsenal"></a>

## 🧰 Engineering Arsenal

<div align="center">
  <img src="./assets/tech-orbit.svg" width="100%" alt="Animated Technology Stack Matrix" />
</div>

<details>
<summary><b>🔍 View Complete Skill &amp; Database Ecosystem</b></summary>

<br/>

- **Cloud &amp; Networking:** Microsoft Azure (VMs, VNets, VNet Peering, NSGs, Azure Firewall, Entra ID, RBAC, PIM), AWS (EC2, VPC, Security Groups, IAM), Terraform, OpenVPN, Nginx, Cloudflare DNS &amp; routing, TCP/IP.
- **CI/CD &amp; Containers:** GitHub Actions, Self-Hosted Runners, Docker, SonarQube, Spring Boot &amp; React artifact packaging, `systemd`.
- **Observability &amp; OS:** Prometheus, Grafana, PromQL, Node Exporter, Spring Boot Actuator, Micrometer, RHEL, Ubuntu, Bash, Python.
- **Databases &amp; Data Platforms:** Couchbase Server 8.0 &amp; Capella (multi-node setup, MDS sizing, administration), YugabyteDB, PostgreSQL, MySQL, Oracle, Redis, Aerospike, Cassandra / Debezium / Kafka CDC pipelines.
- **Application Development:** Python, Java, JavaScript, C++ (`libwebrtc` / Android `Camera2`), HTML/CSS, SQLite, IndexedDB.

</details>

---

<a id="certifications--education"></a>

## 🏅 Verified Certifications &amp; Education

<details open>
<summary><b>📜 Credentials &amp; Academic Background</b></summary>

<br/>

- **Couchbase Certified Professional Administrator** *(Server)*
- **Couchbase Certified Associate** &amp; **Capella Administrator Certificate**
- **YugabyteDB Administrator:** DBA Fundamentals
- **YugabyteDB Practitioner:** Basics of Distributed SQL
- **HackerRank:** Problem Solving (Basic) &amp; Python (Basic)
- **B.Tech in Computer Science** — Narayana Engineering College *(2018 – 2022)*

</details>

---

## 📡 Live Repository Radar

<!-- LIVE_ACTIVITY:START -->
| Repository | Primary Stack | Summary | Stars | Updated |
| :--- | :--- | :--- | :---: | :---: |
| [**Local-Playlist-Length-Calculator-player**](https://github.com/primevishnu/Local-Playlist-Length-Calculator-player) | `JavaScript` | calculates playlist lengths, plays videos and tracks progress. | 0 | `2026-12-14` |
| [**t3code**](https://github.com/primevishnu/t3code) | `Multi / Docs (Fork)` | The best way to control Claude Code, Codex and more from any computer or phone | 0 | `2026-11-19` |
| [**mirrorcall**](https://github.com/primevishnu/mirrorcall) | `JavaScript` | Private, two-person Android video calls with on-the-fly camera flip/mirroring for the ones who are chopped when viewed mirrored. | 0 | `2026-11-16` |
| [**wayfarer**](https://github.com/primevishnu/wayfarer) | `Java` | A private atlas for two - encrypted, peer-to-peer location sharing Android app and private server. | 0 | `2026-11-16` |
| [**ARRAYSORT**](https://github.com/primevishnu/ARRAYSORT) | `HTML` | Experimental utility repository. | 0 | `2021-06-03` |

<sub>Last live telemetry sync: <code>2026-12-14 04:49 UTC</code> · Auto-updated by GitHub Actions</sub>
<!-- LIVE_ACTIVITY:END -->

---

<div align="center">
  <img src="./assets/footer-wave.svg" width="100%" alt="Animated Signal Footer Banner" />
</div>
