<p align="center">
  <a href="#terminal-whoami"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/primevishnu/primevishnu/main/assets/mobile/hero-banner.svg" /><img src="./assets/hero-banner.svg" width="100%" alt="primevishnu · DevOps &amp; Cloud Engineer · 25+ services across 10 Linux nodes, self-hosted CI and Android apps" /></picture></a>
</p>

<p align="center">
  <a href="#terminal-whoami">Terminal</a> &nbsp;·&nbsp;
  <a href="#featured-builds">Projects</a> &nbsp;·&nbsp;
  <a href="#production-pipeline">CI/CD</a> &nbsp;·&nbsp;
  <a href="#tech-arsenal">Stack</a> &nbsp;·&nbsp;
  <a href="#live-telemetry">Activity</a> &nbsp;·&nbsp;
  <a href="#contribution-snake">Snake</a> &nbsp;·&nbsp;
  <a href="#live-repo-radar">Repos</a>
</p>

<a id="terminal-whoami"></a>

I run Linux services, build deployment pipelines and look after databases. My side projects usually start with a question like *can a compass point to a friend?*

<p><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/primevishnu/primevishnu/main/assets/mobile/terminal-whoami.svg" /><img src="./assets/terminal-whoami.svg" width="100%" alt="Terminal showing my cloud, Linux, database and app tools alongside a map of the services in my delivery pipeline" /></picture></p>

<details>
<summary><b>Inside my setup</b> · Cloud, databases and automation</summary>

I work across Azure and AWS, with 10 RHEL and Ubuntu nodes running more than 25 services. I use Terraform for infrastructure, Bash and Python for routine maintenance, and self-hosted runners for builds.

I like to understand how a tool works before I depend on it. For a slow API, that means following a request from Nginx to the application, checking JVM metrics and comparing those with what the database is doing.

</details>

<a id="featured-builds"></a>

## Featured builds

<p align="center">
  <a href="https://github.com/primevishnu/mirrorcall"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/primevishnu/primevishnu/main/assets/mobile/mirrorcall.svg" /><img width="32%" src="./assets/mirrorcall.svg" alt="MirrorCall · Explore the Android video calling app on GitHub" /></picture></a>
  <a href="https://github.com/primevishnu/wayfarer"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/primevishnu/primevishnu/main/assets/mobile/wayfarer.svg" /><img width="32%" src="./assets/wayfarer.svg" alt="Wayfarer · Explore the private compass app on GitHub" /></picture></a>
  <a href="https://primevishnu.github.io/Local-Playlist-Length-Calculator-player/"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/primevishnu/primevishnu/main/assets/mobile/playlist.svg" /><img width="32%" src="./assets/playlist.svg" alt="Launch Playlist Analyzer in your browser" /></picture></a>
</p>

<p align="center">
  <a href="https://github.com/primevishnu/mirrorcall/releases">MirrorCall releases</a> &nbsp;·&nbsp;
  <a href="https://github.com/primevishnu/wayfarer/releases">Wayfarer releases</a> &nbsp;·&nbsp;
  <strong><a href="https://primevishnu.github.io/Local-Playlist-Length-Calculator-player/">Launch Playlist Analyzer ↗</a></strong>
</p>

<details>
<summary><b>MirrorCall</b> · Flip the video the other person sees</summary>

A two-person Android calling app. You can mirror your outgoing video mid-call, switch cameras or move the call into picture-in-picture.

- **Media** · A custom Camera2 capturer feeds native WebRTC. The app prefers H.264 and falls back to VP8.
- **Pairing** · Exchange an `MC1` code by hand or run your own signaling service with Node and Docker, or Cloudflare Workers.
- **Transport** · DTLS-SRTP for media, with TURN for calls that need a relay.

[Source code](https://github.com/primevishnu/mirrorcall) · [Android releases](https://github.com/primevishnu/mirrorcall/releases)

</details>

<details>
<summary><b>Wayfarer</b> · A compass for two people</summary>

While two people share their locations, a compass needle points toward the other person. I built the map like an old paper atlas.

- **Android** · A Java client with no external libraries and an APK of about 45 KB.
- **Sharing** · A single-use invitation expires after 15 minutes. The phone encrypts coordinates with AES-256-GCM and protects keys with Android Keystore.
- **Backend** · Node and Cloudflare Workers share the same server code. It keeps the latest encrypted reading and deletes it when sharing stops.

[Source code](https://github.com/primevishnu/wayfarer) · [Android releases](https://github.com/primevishnu/wayfarer/releases)

</details>

<details>
<summary><b>Playlist Analyzer</b> · Local video player, study planner and seven themes</summary>

[Open the player](https://primevishnu.github.io/Local-Playlist-Length-Calculator-player/) and pick a video folder. Choose a playback speed to see how much time is left, then set a deadline or a daily study goal.

- **Playback** · Pin speeds per video, resume from a bookmark and keep notes alongside your playlist.
- **Library** · Scan nested folders, read `yt-dlp` metadata and flag likely duplicates.
- **Storage** · Videos stay on your device. The web app saves progress in this browser using IndexedDB. The desktop version uses Python and SQLite.
- **Themes** · Leonardo, Sistine, Orbit, Afterglow, Folio, Signal and Pearl.

[Launch in browser](https://primevishnu.github.io/Local-Playlist-Length-Calculator-player/) · [Source and desktop setup](https://github.com/primevishnu/Local-Playlist-Length-Calculator-player)

</details>

<a id="production-pipeline"></a>

## CI/CD pipeline

<p><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/primevishnu/primevishnu/main/assets/mobile/pipeline-architecture.svg" /><img src="./assets/pipeline-architecture.svg" width="100%" alt="Git pull requests flow through GitHub Actions, SonarQube, Docker or JAR packaging, Nginx and Grafana. Monitoring informs the next release." /></picture></p>

<details>
<summary><b>Follow a deployment</b> · From a pull request to a running service</summary>

1. **Build** · GitHub Actions runs on self-hosted Linux runners. SonarQube checks the pull request before packaging.
2. **Package** · Build a Docker image, a Spring Boot JAR or a React bundle depending on the service.
3. **Deploy** · Cloudflare handles DNS, Nginx routes requests and `systemd` restarts failed services.
4. **Observe** · Node Exporter collects host metrics. Spring Boot Actuator and Micrometer expose application metrics. Prometheus collects them and Grafana shows both views together.

**What changed** · On this setup, self-hosting cut build queues by about half and reduced deployment time by roughly 60%. The monitoring changes cut recovery time by about half.

</details>

<a id="tech-arsenal"></a>

## Tech stack

<p><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/primevishnu/primevishnu/main/assets/mobile/tech-orbit.svg" /><img src="./assets/tech-orbit.svg" width="100%" alt="Azure, AWS, Terraform, GitHub Actions, Docker, Linux, Prometheus, Grafana, databases, Java, Python and WebRTC" /></picture></p>

<details>
<summary><b>More tools</b> · Networking, data platforms and development</summary>

- **Cloud** · Azure VMs, VNets, peering, NSGs, Azure Firewall, Entra ID, RBAC and PIM. AWS EC2, VPC, security groups and IAM.
- **Networking** · OpenVPN, Nginx, Cloudflare DNS and TCP/IP.
- **Databases** · Couchbase Server 8.0, Capella, YugabyteDB, PostgreSQL, MySQL, Oracle, Redis, Aerospike and Cassandra.
- **Data pipelines** · Debezium and Kafka for change data capture.
- **Development** · Python, Bash, Java, JavaScript, C++, Android Camera2, WebRTC, HTML, CSS, SQLite and IndexedDB.

</details>

<a id="live-telemetry"></a>

## GitHub activity

<p><a href="https://github.com/primevishnu?tab=repositories"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/primevishnu/primevishnu/main/assets/mobile/live-telemetry.svg" /><img src="./assets/live-telemetry.svg" width="100%" alt="GitHub statistics, language share by bytes and weekly commits on the default branches of my original public projects" /></picture></a></p>

<a id="contribution-snake"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/primevishnu/primevishnu/output/github-contribution-grid-snake-dark.svg" />
  <img alt="Snake tracing my GitHub contributions" src="https://raw.githubusercontent.com/primevishnu/primevishnu/output/github-contribution-grid-snake.svg" width="100%" />
</picture>

<details>
<summary><b>How the charts work</b> · Data sources and updates</summary>

The dashboard uses GitHub’s language byte counts and groups commits on the default branches into seven-day periods ending today (UTC). It excludes forks and this profile repository. The snake follows the separate contribution calendar on my GitHub account.

[Stats generator](./scripts/update_stats.py) · [Daily workflow](./.github/workflows/update-profile.yml) · [Followers](https://github.com/primevishnu?tab=followers)

</details>

<a id="live-repo-radar"></a>

## Recently updated

<!-- LIVE_ACTIVITY:START -->

| Repository | Language | Last push |
| :-- | :-- | --: |
| [Playlist Analyzer](https://github.com/primevishnu/Local-Playlist-Length-Calculator-player) | JavaScript | 2026-12-14 |
| [MirrorCall](https://github.com/primevishnu/mirrorcall) | JavaScript | 2026-11-16 |
| [Wayfarer](https://github.com/primevishnu/wayfarer) | Java | 2026-11-16 |
| [ArraySort](https://github.com/primevishnu/ARRAYSORT) | HTML | 2021-06-03 |

<!-- LIVE_ACTIVITY:END -->

[All repositories →](https://github.com/primevishnu?tab=repositories)

<p><a href="#terminal-whoami"><img src="./assets/footer-wave.svg" width="100%" alt="Thanks for stopping by · Back to the terminal" /></a></p>
