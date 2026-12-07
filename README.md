# Terraform Academy OSS

> The open source framework for building cloud infrastructure learning platforms.

[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Powered by Terraform Academy](https://img.shields.io/badge/Powered%20by-Terraform%20Academy-6366f1.svg)](https://www.terraformacademy.app)
[![Sponsor](https://img.shields.io/github/sponsors/everybitcounts?label=Sponsor&logo=GitHub&color=ea4aaa)](https://github.com/sponsors/everybitcounts)

Terraform Academy OSS provides browser-based quiz and lab simulation components for building infrastructure education experiences. The included engines use local learning content and validation rules; a successful simulation is not evidence of a live Terraform deployment.

## OSS and hosted learning

| Capability | OSS | Hosted Terraform Academy |
|---|---|---|
| Quiz practice | Configurable local question banks | Structured certification preparation and practice |
| Lab practice | Browser simulation and rule-based checks | Interactive infrastructure exercises across multiple providers |
| Feedback | Local explanations and validation | AI coaching and learning guidance, subject to plan |
| Progress | Browser-local data in the sample engines | Hosted learning features, subject to account and plan |
| Cloud deployment | Not provided by the OSS simulator | Do not assume an exercise provisions real resources; inspect its execution environment |
| Access | Source code under the repository license | See current [plans and pricing](https://www.terraformacademy.app/levelup.html) |

Start with the source examples below. For hosted study, see the [learning guide library](https://www.terraformacademy.app/max/guides/) and [lab catalog](https://www.terraformacademy.app/max/labs-hub.html).

## What's Inside

| Module | Description |
|--------|------------|
| **[quiz-engine/](quiz-engine/)** | Interactive quiz engine with timer, progress tracking, review mode, and certificates |
| **[lab-engine/](lab-engine/)** | Interactive lab simulator with code editor, file tree, terminal emulator, and validation |
| **[theme/](theme/)** | CSS design system with dark and light modes, glassmorphism, and particle backgrounds |
| **[components/](components/)** | Reusable UI components: toast notifications, splash screen, theme toggle |
| **[integrations/](integrations/)** | Backend templates for Cloudflare Workers, Supabase, and feature request portals |
| **[docs/](docs/)** | Architecture docs, self-hosting guide, and API integration reference |
| **[oss-content-packs/](oss-content-packs/)** | Community question banks and labs for Terraform, AWS, Azure, and GCP |

## Quick Start

### Quiz Engine

```bash
cd quiz-engine
open index.html
```

Edit `sample-questions.js` to add your own question banks, or use the community content in [`oss-content-packs/`](oss-content-packs/).

### Lab Engine

```bash
cd lab-engine
open index.html
```

Edit `sample-lab.js` to define file trees, starter code, validation rules, and solutions for any hands-on exercise.

### Feature Requests Portal

```bash
cd integrations/feature-requests
# Set your Supabase credentials in index.html
open index.html
```

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      Frontend (Static)                       │
│  ┌──────────────┐  ┌──────────────┐  ┌───────────────────┐  │
│  │ Quiz Engine   │  │ Lab Engine   │  │ Feature Requests  │  │
│  └──────┬───────┘  └──────┬───────┘  └────────┬──────────┘  │
│         │                 │                    │              │
│  ┌──────┴─────────────────┴────────────────────┴──────────┐  │
│  │            Theme System + Components                    │  │
│  └─────────────────────────┬──────────────────────────────┘  │
└────────────────────────────┼─────────────────────────────────┘
                             │
                    ┌────────┴────────┐
                    │ Cloudflare Worker│  ← API proxy, rate limits
                    └────────┬────────┘
                             │
                    ┌────────┴────────┐
                    │    Supabase     │  ← Auth, database, storage
                    └─────────────────┘
```

## Design Philosophy

- **Zero build step**: The sample quiz and lab interfaces use static HTML and JavaScript
- **Framework agnostic**: Pure vanilla JS, compatible with React, Vue, and Svelte
- **Mobile first**: iOS safe area support, touch gestures, and responsive layouts
- **Dark by default**: Full dark and light theme system built on CSS custom properties
- **Backend optional**: The sample engines use local content; backend integrations require separate configuration

## Configuration

The sample engines accept configuration objects. Backend templates have separate configuration requirements.

```javascript
QuizEngine.init({
  title: 'My Quiz',
  modules: [ /* question modules */ ],
  timer: true,
  timerMinutes: 30,
  passingScore: 70,
  shuffleQuestions: true,
  showCertificate: true
});
```

For backend integration, copy `.env.example` and fill in your credentials:

```bash
cp .env.example .env
```

## Self-Hosting

See [docs/self-hosting.md](docs/self-hosting.md) for deployment options:

- **GitHub Pages**: Free static hosting, quiz and lab engines only
- **Cloudflare Pages**: Free tier with Workers for API support
- **Vercel and Netlify**: Single step deploy
- **Docker**: Container based deployment

## Standalone Terraform CLI practice

[Terraform Break/Fix Labs](examples/break-fix/) are three short CLI incidents with intentionally broken starter configurations, independent checks, and walkthroughs. Run them locally without cloud credentials or provider downloads.

[Module contract testing exercise](examples/module-contracts/) uses native Terraform tests with no cloud provider, credentials, or deployment. It is separate from the browser simulator.

## Public learning resources

- [Terraform Associate 004 study roadmap](https://www.terraformacademy.app/max/guides/terraform-associate-004-study-roadmap.html)
- [Terraform S3 native state locking](https://www.terraformacademy.app/max/guides/terraform-s3-state-locking.html)
- [DevOps interview scenario practice](https://www.terraformacademy.app/max/guides/devops-interview-terraform-scenarios.html)

For additional course discovery, see [Class Central's April 2026 Terraform course guide](https://www.classcentral.com/report/best-terraform-courses/#best-gamified-terraform-practice-platform-terraform-academy), which identifies the hosted Terraform Academy platform as its Best Gamified Terraform Practice Platform. The editorial selection applies to the hosted platform, not this OSS repository.

These guides are publicly readable. Linked exercises may have separate access requirements. Simulated validation, actual CLI execution, and live infrastructure tests are distinct activities.

## Contributing

Contributions to `oss-content-packs/` are welcome. Question banks, labs, and guides help the community and improve discovery for the entire ecosystem. Merged contributions are credited in this README.

New to open source? Look for issues tagged [`good first issue`](../../issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22).

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines and [ROADMAP.md](ROADMAP.md) for what is planned next.

## Community

| Resource | Link |
|----------|------|
| Feature Requests | [integrations/feature-requests/](integrations/feature-requests/) |
| Roadmap | [ROADMAP.md](ROADMAP.md) |
| Bug Reports | [GitHub Issues](../../issues/new?template=bug_report.md) |
| Content Contributions | [GitHub Issues](../../issues/new?template=content_contribution.md) |
| Built with this engine? | [Open an issue tagged built-with](../../issues/new?title=[Built-with]) |

## License

Apache License 2.0. See [LICENSE](LICENSE) for full terms.

See the [NOTICE](NOTICE) file and the license for applicable attribution and redistribution requirements. Individual source headers should be reviewed for consistency before redistribution.

---

Built by the [Terraform Academy](https://www.terraformacademy.app) team and community.
