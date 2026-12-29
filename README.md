<a id="profile-top"></a>

<p align="center">
  <picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/primevishnu/primevishnu/main/assets/mobile/hero-banner.svg" /><img src="./assets/hero-banner.svg" width="100%" alt="primevishnu · DevOps and cloud engineer in Hyderabad · Linux, databases and personal software projects" /></picture>
</p>

<p align="center">
  <a href="#featured-builds">Projects</a> &nbsp;·&nbsp;
  <a href="#production-pipeline">Infra</a> &nbsp;·&nbsp;
  <a href="#live-telemetry">Activity</a> &nbsp;·&nbsp;
  <a href="#live-repo-radar">Releases</a>
</p>

I’m Vishnu, based in Hyderabad. I look after Linux servers, deployment pipelines and databases. I learn new tools by building things I want to use.

One debugging session started on page 1,800. I jumped there in a long book and the reader froze. Now one of my BookForge tests stops the renderer mid-read and checks that I can still turn the page.

<a id="featured-builds"></a>

## Featured builds

<p align="center">
  <a href="https://github.com/primevishnu/BookForge"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/primevishnu/primevishnu/main/assets/mobile/bookforge.svg" /><img src="./assets/bookforge.svg" width="18%" alt="BookForge, Windows e-book reader" /></picture></a>
  <a href="https://github.com/primevishnu/RoadThrash"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/primevishnu/primevishnu/main/assets/mobile/roadthrash.svg" /><img src="./assets/roadthrash.svg" width="18%" alt="RoadThrash, Windows motorcycle racer" /></picture></a>
  <a href="https://github.com/primevishnu/Local-Playlist-Length-Calculator-player"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/primevishnu/primevishnu/main/assets/mobile/playlist.svg" /><img src="./assets/playlist.svg" width="18%" alt="Playlist Analyzer, local video player" /></picture></a>
  <a href="https://github.com/primevishnu/wayfarer"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/primevishnu/primevishnu/main/assets/mobile/wayfarer.svg" /><img src="./assets/wayfarer.svg" width="18%" alt="Wayfarer, shared Android compass" /></picture></a>
  <a href="https://github.com/primevishnu/mirrorcall"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/primevishnu/primevishnu/main/assets/mobile/mirrorcall.svg" /><img src="./assets/mirrorcall.svg" width="18%" alt="MirrorCall, Android video calling" /></picture></a>
</p>

**[BookForge](https://github.com/primevishnu/BookForge)** · A Windows reader that opens 67 file formats. Resume where you stopped, search a book or export to one of nine formats while you read. [Windows release](https://github.com/primevishnu/BookForge/releases/latest)

**[RoadThrash](https://github.com/primevishnu/RoadThrash)** · An offline motorcycle racer for Windows. Ride through six landscapes, dodge traffic and race up to 120 AI rivals. [Screenshots](https://github.com/primevishnu/RoadThrash#screenshots) · [Build instructions](https://github.com/primevishnu/RoadThrash#build--verify)

**[Playlist Analyzer](https://github.com/primevishnu/Local-Playlist-Length-Calculator-player)** · Pick a local video folder, set the speed for each lesson and see how much to watch each day to finish on time. [Open the player](https://primevishnu.github.io/Local-Playlist-Length-Calculator-player/)

**[Wayfarer](https://github.com/primevishnu/wayfarer)** · A compass for two people. Each person chooses when to share, and the needle shows the direction and distance to the other phone. [Android release](https://github.com/primevishnu/wayfarer/releases/latest)

**[MirrorCall](https://github.com/primevishnu/mirrorcall)** · A two-person Android video calling app. Flip the outgoing camera feed mid-call to change what the other person sees. [Android release](https://github.com/primevishnu/mirrorcall/releases/latest)

<details>
<summary><b>Inside the builds</b> · Five engineering decisions</summary>

- **BookForge** runs page rendering in a separate Python process. If the renderer stops, the next page request can start a fresh one. SQLite keeps the reading position and bookmarks.
- **RoadThrash** runs its simulation at 120 Hz. The Rust renderer interpolates between updates and uses wgpu and WGSL shaders for the road, weather and lighting.
- **Playlist Analyzer** reads videos from the selected folder. The browser version stores progress in IndexedDB, and the Python desktop version uses SQLite.
- **Wayfarer** encrypts the coordinates on each phone. The self-hosted service keeps only the latest position from each person.
- **MirrorCall** feeds Android Camera2 frames into WebRTC. Applying the flip before transmission makes it visible to the other caller.

</details>

<a id="production-pipeline"></a>

## How I run services

When an API slows down, I start with the request in Nginx, check the JVM and host metrics for the same time window, then compare them with database activity.

<p><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/primevishnu/primevishnu/main/assets/mobile/pipeline-architecture.svg" /><img src="./assets/pipeline-architecture.svg" width="100%" alt="A pull request goes through GitHub Actions, SonarQube, packaging, deployment and monitoring in Grafana." /></picture></p>

<details>
<summary><b>From pull request to production</b></summary>

1. **Build and check.** Self-hosted Linux runners execute GitHub Actions workflows. SonarQube checks the code before packaging.
2. **Package and deploy.** Depending on the service, I ship a Docker image, a Spring Boot JAR or a React bundle. Cloudflare handles DNS, Nginx routes requests and systemd manages services.
3. **Observe.** Node Exporter reports host metrics. Actuator and Micrometer expose application metrics. Prometheus collects both so I can compare them in Grafana.

<a id="terminal-whoami"></a>

<p><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/primevishnu/primevishnu/main/assets/mobile/terminal-whoami.svg" /><img src="./assets/terminal-whoami.svg" width="100%" alt="My infrastructure tools and the services I use to build, route and monitor deployments." /></picture></p>

</details>

<a id="tech-arsenal"></a>

## Tools I use

<p><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/primevishnu/primevishnu/main/assets/mobile/tech-orbit.svg" /><img src="./assets/tech-orbit.svg" width="100%" alt="Azure, AWS, Terraform, GitHub Actions, Linux, Docker, Prometheus, Grafana, Couchbase, PostgreSQL, Python, JavaScript, Java and Rust." /></picture></p>

<details>
<summary><b>Cloud, networking and data platforms</b></summary>

- **Azure** · Virtual machines, virtual networks, peering, network security groups, Azure Firewall, Entra ID and privileged access.
- **AWS** · EC2, VPC, security groups and IAM.
- **Networking** · OpenVPN, Nginx, Cloudflare DNS and TCP/IP.
- **Databases** · Couchbase Server and Capella, YugabyteDB, PostgreSQL, MySQL, Oracle, Redis, Aerospike and Cassandra.
- **Change data capture** · Debezium and Kafka.

</details>

<a id="live-telemetry"></a>

## GitHub activity

<p><a href="https://github.com/primevishnu?tab=repositories"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/primevishnu/primevishnu/main/assets/mobile/live-telemetry.svg" /><img src="./assets/live-telemetry.svg" width="100%" alt="Language share by bytes and 12 weeks of default-branch commits across my original public projects." /></picture></a></p>

<a id="live-repo-radar"></a>

### Repositories and releases

<!-- LIVE_ACTIVITY:START -->

| Project | Release | Pushed |
| :-- | :-- | --: |
| [BookForge](https://github.com/primevishnu/BookForge) | [v1.0.3](https://github.com/primevishnu/BookForge/releases/tag/v1.0.3) | 2026-12-29 |
| [RoadThrash](https://github.com/primevishnu/RoadThrash) | — | 2026-12-29 |
| [Playlist Analyzer](https://github.com/primevishnu/Local-Playlist-Length-Calculator-player) | [Web app](https://primevishnu.github.io/Local-Playlist-Length-Calculator-player/) | 2026-12-15 |
| [Wayfarer](https://github.com/primevishnu/wayfarer) | [v1.0.0](https://github.com/primevishnu/wayfarer/releases/tag/v1.0.0) | 2026-12-14 |
| [MirrorCall](https://github.com/primevishnu/mirrorcall) | [v2.1.0](https://github.com/primevishnu/mirrorcall/releases/tag/v2.1.0) | 2026-11-16 |
| [ArraySort](https://github.com/primevishnu/ARRAYSORT) | — | 2021-06-03 |

<!-- LIVE_ACTIVITY:END -->

[All repositories](https://github.com/primevishnu?tab=repositories) · [How the dashboard updates](./scripts/update_stats.py)

<details>
<summary>What the numbers cover</summary>

The daily workflow reads my original public repositories, excluding forks and this profile. Language percentages use GitHub’s byte counts. The weekly chart counts commits on each default branch in seven-day periods ending today in UTC. The contribution calendar below follows GitHub’s own contribution rules.

</details>

<a id="contribution-snake"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/primevishnu/primevishnu/output/github-contribution-grid-snake-dark.svg" />
  <img alt="Snake tracing my GitHub contributions" src="https://raw.githubusercontent.com/primevishnu/primevishnu/output/github-contribution-grid-snake.svg" width="100%" />
</picture>

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=primevishnu&amp;label=Profile%20views&amp;color=66e3c4&amp;labelColor=141724&amp;style=flat-square" alt="Profile views" />
</p>

<p><a href="#profile-top"><img src="./assets/footer-wave.svg" width="100%" alt="Back to the top" /></a></p>
