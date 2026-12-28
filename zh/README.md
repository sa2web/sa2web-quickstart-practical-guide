# Sa2web 快速入门与实战指南（中文版第二版）

从[第二版导读](index.qmd)开始，以客服访问订单系统为例，学习部署、授权、审计、自动化和智能体协作。书中提供普通用户和组外用户的对照测试，也说明如何收回访问权和演练恢复。

## 随书练习

打开[订单查询练习页](labs/orders.html)，分别查询 A100、B200、Z999。页面只使用虚构数据，刷新会清空草稿。需要使用 Sa2web 的录制、智能体或站点配置功能时，请按[导读](index.qmd)把页面放到浏览器系统可访问的测试网站。

[学习体验评审](REVIEW.md)记录了逐章评审结论和试读建议。

## 阅读路线

| 部分 | 章节 | 实践任务 |
|---|---|---|
| 部署与业务访问 | 1～7 | [部署主程序](chapters/01-install-deploy.qmd)，连接 Keeper，分配客服账号和工作空间 |
| 访问保护与站点定制 | 8～13 | 保护地址、设置水印、[查找回放](chapters/10-record-replay.qmd)、配置外部 MCP 和插件 |
| 开发参考与身份验证 | 14～15 | [查阅脚本 API](chapters/14-script-api.qmd)，验证 Passkey |
| 网络、数据保护与团队协作 | 16～18 | 核对代理出口、[测试 DLP](chapters/17-dlp.qmd)、开通聊天与设备通知 |
| 自动化与智能体 | 19～22 | [录制工作流](chapters/19-workflow.qmd)，接入模型、引用知识库和[验收跨站目标](chapters/22-webagents.qmd) |
| 运维与附录 | 23、排错、术语表 | [备份、恢复和升级](chapters/23-operations.qmd)，定位故障 |

第一版读者请先确认安装目录和实际 Keeper 端口。新部署默认使用 `6061`。主程序支持 Linux amd64/arm64、macOS 和 Windows WSL2，具体环境要求见第 1 章。

## 校验与构建

在 `zh/` 下运行以下命令。完整构建由 Quarto 生成 HTML、PDF、DOCX 和 EPUB，输出到 `_book/`。PDF 需要 XeLaTeX、xeCJK、fvextra 和 Noto CJK 字体（含等宽字体）。

```bash
bash scripts/render.sh
```

只生成网页可执行 `quarto render --to html`。分次构建并保留已有格式时，在命令后加 `--no-clean`。本地预览使用 `quarto preview`。

## 资料来源

正文和新版截图选编自 [Sa2web 官方中文文档](https://www.sa2web.com/docs/zh/)，按练习步骤重组。管理端和浏览器系统的源码核对范围见[修订记录](CHANGELOG.md)。图片存放在 `images/` 和 `images/v2/`，构建无需相邻源码仓库。
