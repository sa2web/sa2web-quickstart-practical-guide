# 中文版修订记录

## 分组资源授权

- [第 7 章](chapters/07-users-permissions.qmd)更新分组列表截图，按内部站点、SaaS 站点、工作空间的顺序说明三个授权按钮，并列出图标和中英文提示。
- 同步修订[第 3 章](chapters/03-saas-browser.qmd)、[第 5 章](chapters/05-multi-account.qmd)、[第 6 章](chapters/06-inner-sites.qmd)的授权与撤权步骤，以及[排错附录](chapters/a-troubleshooting.qmd)的入口说明。

## Agent 登录授权

- [第 7 章](chapters/07-users-permissions.qmd) 以 ChatGPT Dot 直接操作浏览器和 Muse 通过 MCP 查单为例，说明如何签发、验证和撤销一次性链接、限时链接与长期设备授权。更新 Agent 列表截图，新增登录授权弹窗截图。
- [第 11 章](chapters/11-mcp.qmd) 将 `SA2_LOGIN_URL` 示例改为完整授权链接，补充首次登录、设备目录和授权错误排查。
- 核对本地官方文档 `admin/users.md`、`appendix/mcp.md` 和 `appendix/cli.md`，以及 `sa_admin` 的 AgentLoginGrants、AgentGrantService 和 `redom` 的 AgentWindowGrant。

## 2.0.0

- 根据[学习体验评审](REVIEW.md)重写或调整 14 章，新增独立的订单查询练习页和三张浏览器实测截图。

- 保留前 15 章的文件路径，增加第 16～23 章。沿用 Quarto 的四种输出格式。
- 按平台区分安装步骤，更新初始凭据、许可证、机器端口及浏览器版本管理。补充升级前的旧容器挂载检查和隔离恢复演练。
- 以订单系统区分平台用户、帐户分类和业务登录身份，补充协作项目排序、多组授权、分屏和按资源回放。
- 新增隔离网络、DLP、聊天、工作流、AI 网关、知识库、人工审核和 WebAgents 实例。更新外部 MCP、脚本 API 和 Passkey。
- 使用官方文档截图，更新封面和阅读路线，改善 PDF 长命令与表格换行。

### 核对范围

- `sa_doc/docs/zh` 采用本地中文文档，版本基线为 `26ba073`。
- `sa_admin` 以 `2a23e49` 为基线，核对 Machines.vue 默认端口、用户主页入口与 WebAgents 授权、CleanupUserSessionJob 回放期限。
- `redom` 以 `ec0e19b` 为基线，核对 SplitViewPanel、分屏测试用例和页面帧 AI 接口。

## 1.0.0

- 建立 Quarto Book 工程。
- 按 15 个核心章节重组 Sa2web 官方中文文档。
- 增加 SVG 架构图、HTML/PDF/DOCX/EPUB 配置。
