# Sa2web Guia de início rápido e prática · Segunda edição

Comece pela [introdução](index.qmd). Acompanhe a equipa de apoio na configuração do acesso às encomendas, na comparação de permissões, na revisão de sessões e na automatização de pesquisas.

## Consulta de encomendas

Abra a [página de exercícios](labs/orders.html) e pesquise A100, B200 e Z999. Os dados são fictícios. Ao atualizar a página, o rascunho é apagado. Para gravar ações ou usar agentes, aloje a página num site de testes acessível a partir da instância do navegador.

## Roteiro de leitura

| Parte | Capítulos | Exercícios e referências |
|---|---|---|
| Instalação e acesso às aplicações | 1–7 | [Instalar o Sa2web e registar a licença](chapters/01-install-deploy.qmd) · [Ligar o Keeper e ativar a navegação na nuvem](chapters/02-cloud-browser.qmd) · [Dar à equipa de apoio acesso às encomendas](chapters/03-saas-browser.qmd) |
| Controlo de acesso e personalização | 8–13 | [Proteger os URL de destino](chapters/08-target-url-protection.qmd) · [Gravar e rever sessões](chapters/10-record-replay.qmd) · [Ligar um agente externo através do MCP](chapters/11-mcp.qmd) |
| Desenvolvimento e autenticação | 14–15 | [Referência da API de scripts](chapters/14-script-api.qmd) · [Iniciar sessão com uma chave de acesso e mudar de dispositivo](chapters/15-passkey.qmd) |
| Redes, proteção de dados e colaboração | 16–18 | [Verificar redes isoladas e rotas de proxy](chapters/16-network.qmd) · [Evitar fugas de dados com DLP](chapters/17-dlp.qmd) · [Ativar o chat e as notificações](chapters/18-chat.qmd) |
| Automatização e agentes | 19–22 | [Gravar fluxos de trabalho e criar automatizações](chapters/19-workflow.qmd) · [Ligar o gateway de IA e trabalhar na página atual](chapters/20-agent.qmd) · [Redigir respostas com a base de conhecimento e pedir aprovação](chapters/21-knowledge.qmd) · [Comparar anúncios de dois sites com o WebAgents](chapters/22-webagents.qmd) |
| Operações e apêndices | 23 + A, B | [Monitorização, cópias de segurança e testes de atualização](chapters/23-operations.qmd) · [Resolução de problemas](chapters/a-troubleshooting.qmd) · [Glossário](chapters/b-glossary.qmd) |

Nas instalações existentes, verifique a pasta de instalação e a porta do Keeper. As novas instalações usam a porta `6061` por predefinição.

## Verificar e gerar o livro

Execute o comando na pasta `pt/`. O Quarto gera HTML, PDF, DOCX e EPUB em `_book/`. O PDF requer XeLaTeX, fvextra, Noto Sans e Noto Sans Mono.

```bash
bash scripts/render.sh
```

Para gerar apenas HTML, use `quarto render --to html`. Acrescente `--no-clean` para manter os restantes formatos. Para pré-visualizar, use `quarto preview`.

## Fontes e revisão

[Documentação original](https://www.sa2web.com/docs/zh/) · [Avaliação pedagógica](REVIEW.md) · [Histórico de alterações](CHANGELOG.md)
