# Sa2web Quickstart and Practical Guide

The second edition of *Sa2web Quickstart and Practical Guide* follows a support team as it sets up a self-hosted browser system, grants access to an order site and checks what employees, guests and AI agents can do.

Employees sign in from their own devices. Browser instances on the server access the business sites. Administrators manage account sessions, cookies, permissions and audit records centrally.

## Second edition

Each edition includes 23 chapters, two appendices and a standalone order lookup exercise. Open the exercise locally to try A100, B200 and Z999. For automation and agent tasks, follow the introduction to host the page on a test site accessible to the browser instance.

| Edition | Guide | Exercise |
|---|---|---|
| English | [Start reading](en/README.md) | [Order lookup](en/labs/orders.html) |
| 简体中文 | [开始阅读](zh/README.md) | [订单查询](zh/labs/orders.html) |
| 日本語 | [読み始める](ja/README.md) | [注文検索](ja/labs/orders.html) |
| हिन्दी | [पढ़ना शुरू करें](hi/README.md) | [ऑर्डर खोजें](hi/labs/orders.html) |
| Tiếng Việt | [Bắt đầu đọc](vi/README.md) | [Tra cứu đơn hàng](vi/labs/orders.html) |
| 한국어 | [읽기 시작](ko/README.md) | [주문 조회](ko/labs/orders.html) |
| Español | [Leer en español](es/README.md) | [Consulta de pedidos](es/labs/orders.html) |
| Français | [Lire en français](fr/README.md) | [Recherche de commandes](fr/labs/orders.html) |
| Deutsch | [Auf Deutsch lesen](de/README.md) | [Bestellsuche](de/labs/orders.html) |
| Português | [Ler em português](pt/README.md) | [Consulta de encomendas](pt/labs/orders.html) |
| Русский | [Читать на русском](ru/README.md) | [Поиск заказов](ru/labs/orders.html) |

After deployment to GitHub Pages, the landing page links to all online books:

- `site/index.html` -> landing page
- `en/` -> English book
- `zh/` -> Chinese book
- `hi/` -> Hindi book
- `vi/` -> Vietnamese book
- `ko/` -> Korean book
- `ja/` -> Japanese book
- `es/` -> Spanish book
- `fr/` -> French book
- `de/` -> German book
- `pt/` -> Portuguese book
- `ru/` -> Russian book

Spanish, French and Russian editions link to the corresponding official documentation. German and European Portuguese editions use the English documentation. Installation examples select English prompts with `--lang en_US`.

## Why Sa2web?

Traditional enterprise web access usually happens on employees' local devices. SaaS accounts, internal system entries, cookies, sessions, copy/download behavior, and operation traces are scattered across endpoints. When employees join, change roles, leave, or when a company needs to grant access to contractors, customers, suppliers, temporary users, or AI Agents, administrators need clear answers to questions such as:

- Who can access which systems?
- Which account and browser environment is a user actually using?
- Are sensitive pages, real target URLs, or business parameters exposed?
- Can users copy, download, or leak sensitive data?
- Can the access process be traced after an incident?

Sa2web turns "opening a web page" from an individual device action into a controlled enterprise access process that can be authorized, isolated, audited, and handed over.

## How This Book Helps

Chapter 1 covers Linux amd64/arm64, macOS and Windows with WSL2. Choose your installation method, check Docker and register a license before setting up browser instances.

The learning path covers:

- Deploying Sa2web and completing the minimum usable configuration.
- Enabling cloud browsers for controlled employee browsing.
- Configuring SaaS site access without handing over raw account credentials.
- Using workspaces for multiple accounts, stores, customers, or regions.
- Creating collaboration links for customers, contractors, or temporary users.
- Configuring users, administrators, roles, groups, and feature permissions.
- Enabling target URL protection, watermarks, sensitive content controls, recording, and replay.
- Using site scripts, API scripts, and page controls to adapt complex business pages.
- Configuring Sa2web MCP so Codex, Claude Code, Cursor, and other AI clients can use the browser system within permission boundaries.
- Troubleshooting deployment, certificates, access, permissions, Passkey, and MCP issues.

## What You Will Build

After reading the book, you should be able to build an enterprise browser system suitable for real team use:

- A deployable and maintainable Sa2web service.
- A set of cloud browsers, SaaS sites, inner sites, and workspaces that can be authorized to employees.
- An access model based on users, groups, roles, and permissions.
- A protection and audit strategy for sensitive business systems, including URL hiding, watermarks, copy/download restrictions, recording, and replay.
- A controlled browser access entry for AI Agents.

## Book Structure

| Part | Chapters |
|---|---|
| Deployment and business access | 1–7 |
| Access controls and site customization | 8–13 |
| Developer reference and authentication | 14–15 |
| Networking, data protection and teamwork | 16–18 |
| Automation and agents | 19–22 |
| Operations and appendices | 23, troubleshooting and glossary |

## Build Locally

For HTML, PDF, DOCX and EPUB together, run the edition’s build script, for example `bash en/scripts/render.sh`. See each edition’s README for font requirements. To build only the website, choose a command below.

Choose the edition directory, for example `pt` for European Portuguese.

```bash
quarto render pt --to html
```

To check all editions locally, run the following from the repository root.

```bash
for lang in en zh hi vi ko ja es fr de pt ru; do
  python3 "$lang/scripts/check_project.py" || exit 1
done
```

GitHub Pages uses [.github/workflows/pages.yml](.github/workflows/pages.yml) to render all language editions and publish:

- `publish/index.html`
- `publish/en/`
- `publish/zh/`
- `publish/hi/`
- `publish/vi/`
- `publish/ko/`
- `publish/ja/`
- `publish/es/`
- `publish/fr/`
- `publish/de/`
- `publish/pt/`
- `publish/ru/`

### Multilingual search metadata

Each edition’s `book.site-url` sets the base for Quarto’s canonical links. After all editions and the landing page have been copied into `publish/`, the workflow runs `python3 site/prepare.py publish` to add localized descriptions, social previews and reciprocal language links. It also generates the root and per-edition sitemaps.

When adding or renaming a chapter or exercise, update its path and translations in [site/descriptions.json](site/descriptions.json). Use the same relative HTML path for all editions. The language selector is the fallback for book introductions. Other pages fall back to the matching English page.

## Keywords

Sa2web, Sa2web tutorial, Sa2web guide, Sa2web quickstart, browser system, cloud browser, browser bastion, enterprise browser, SaaS access control, internal site access, workspace browser, browser audit, record and replay, watermark, target URL protection, MCP browser, AI Agent browser access, enterprise browser system, cloud browser governance, controlled browser access, browser security, Sa2web 教程, Sa2web 快速入门, 浏览器系统, 云浏览器, 浏览器堡垒, Sa2web मार्गदर्शिका, Sa2web त्वरित आरंभ, Sa2web hướng dẫn, Sa2web khởi đầu nhanh, Sa2web 가이드, Sa2web 빠른 시작, Sa2web ガイド, Sa2web クイックスタート.
