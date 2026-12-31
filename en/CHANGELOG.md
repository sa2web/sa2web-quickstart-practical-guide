# Revision history

## Group access to resources

- [Chapter 7](chapters/07-users-permissions.qmd) shows the updated group list and identifies the buttons for internal sites, SaaS sites and workspaces in their new order.
- [Chapter 3](chapters/03-saas-browser.qmd), [Chapter 5](chapters/05-multi-account.qmd), [Chapter 6](chapters/06-inner-sites.qmd) and the [troubleshooting appendix](chapters/a-troubleshooting.qmd) use the current button names for granting, revoking and checking access.

## Agent login grants

- [Chapter 7](chapters/07-users-permissions.qmd) Issue, check and revoke one-time links, timed links and long-term device grants for assistants such as ChatGPT Dot and Muse. Both screenshots show the new controls.
- [Chapter 11](chapters/11-mcp.qmd) Configure `SA2_LOGIN_URL` with a full grant link, preserve the device directory and troubleshoot sign-in.

## 2.0.0

- Revised 14 chapters after the [learning review](REVIEW.md). Added a standalone order lookup exercise with three screenshots of its results.

- Added Chapters 16–23 while preserving the file paths for Chapters 1–15 and all four Quarto output formats.
- Separated installation instructions by platform. Updated initial credentials, licensing, host ports and browser version management. Added checks for existing container mounts and a recovery exercise in an isolated environment.
- Used the order system to distinguish platform users, account categories and business identities. Added exercises on ordering shared items, group permissions, split views and replay by resource.
- Added examples for network isolation, DLP, chat, workflows, the AI gateway, knowledge bases, human review and WebAgents. Updated external MCP, script APIs and passkeys.
- Included official documentation screenshots, updated the cover and reading paths, and improved PDF wrapping in tables and long commands.

### Scope of verification

- `sa_doc/docs/zh` is based on the local documentation, version baseline is `26ba073`.
- `sa_admin` is the baseline for `2a23e49`, verify the default port of Machines.vue, access to the user's homepage and WebAgents authorization, CleanupUserSessionJob replay deadline.
- `redom` is the basis for `ec0e19b` and verifies SplitViewPanel, split screen test cases and page-sharing AI interfaces.

## 1.0.0

- The project is to build a Quarto Book project.
- The official Chinese document Sa2web is reorganized in 15 core chapters.
- Added SVG architecture, HTML/PDF/DOCX/EPUB configuration and the following:
