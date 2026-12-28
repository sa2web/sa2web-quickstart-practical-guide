# Sa2web Quickstart and Practical Guide, second edition

Start with the [second edition introduction](index.qmd). Follow a support team as it sets up access to an order system, tests permissions, audits activity and automates routine tasks. Compare results for a team member and an outsider, revoke access and practice recovery.

## Order lookup exercise

Open the [practice page](labs/orders.html) and search for A100, B200 and Z999. It uses fictional data and clears your draft on refresh. To record actions, use an agent or configure the site in Sa2web, follow the [introduction](index.qmd) to host the page where your browser instance can reach it.

The [learning review](REVIEW.md) lists chapter-level findings and recommendations for trial readers.

## Reading paths

| Part | Chapters | Exercises |
|---|---|---|
| Deployment and business access | 1–7 | [Install Sa2web](chapters/01-install-deploy.qmd), connect Keeper and assign accounts and workspaces |
| Access controls and site customization | 8–13 | Protect URLs, add watermarks, [find a recording](chapters/10-record-replay.qmd) and configure MCP and plugins |
| Developer reference and authentication | 14–15 | [Look up script APIs](chapters/14-script-api.qmd) and test passkeys |
| Networking, data protection and teamwork | 16–18 | Verify the outbound proxy, [test DLP](chapters/17-dlp.qmd) and enable chat and device notifications |
| Automation and agents | 19–22 | [Record a workflow](chapters/19-workflow.qmd), connect a model, use a knowledge base and [verify results across sites](chapters/22-webagents.qmd) |
| Operations and appendices | 23 and appendices | [Back up, restore and upgrade](chapters/23-operations.qmd), troubleshoot problems and check terms |

If you used the first edition, check your installation directory and actual Keeper port. New deployments use `6061` by default. Chapter 1 covers Linux amd64/arm64, macOS and Windows with WSL2.

## Check and build the book

Run the following command in `en/`. Quarto writes HTML, PDF, DOCX and EPUB to `_book/`. For PDF, install XeLaTeX, fvextra, Noto Sans and Noto Sans Mono.

```bash
bash scripts/render.sh
```

For HTML only, use `quarto render --to html`. Add `--no-clean` to keep previously rendered formats. Use `quarto preview` for local previews.

## Source of the data

The second edition adapts material and screenshots from the [official Chinese documentation](https://www.sa2web.com/docs/zh/). See the [revision history](CHANGELOG.md) for the admin console and browser code reviewed. Images are included in `images/` and `images/v2/`. Building the book requires no sibling repositories.
