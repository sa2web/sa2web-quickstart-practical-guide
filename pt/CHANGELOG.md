# História de revisão

## Acesso dos grupos aos recursos

- O [capítulo 7](chapters/07-users-permissions.qmd) apresenta a lista de grupos atualizada e a nova ordem dos ícones de sites internos, sites SaaS e espaços de trabalho.
- O [capítulo 3](chapters/03-saas-browser.qmd), o [capítulo 5](chapters/05-multi-account.qmd), o [capítulo 6](chapters/06-inner-sites.qmd) e o [apêndice de resolução de problemas](chapters/a-troubleshooting.qmd) indicam os botões atuais para conceder, verificar e retirar o acesso.

## Autorizações de início de sessão do Agent

- [Capítulo 7](chapters/07-users-permissions.qmd) Exemplos com o ChatGPT Dot e o Muse e capturas de ecrã para emitir, verificar e revogar ligações de utilização única, ligações temporárias e associações duradouras a dispositivos.
- [Capítulo 11](chapters/11-mcp.qmd) Como definir o URL completo em `SA2_LOGIN_URL`, conservar a pasta do dispositivo e resolver erros de início de sessão.

## 2.0.0

- Foram revistos 14 capítulos com base na [avaliação pedagógica](REVIEW.md). Foi acrescentada uma página de consulta de encomendas com três capturas de ecrã.

- Foram acrescentados os capítulos 16–23. Mantêm-se os caminhos dos capítulos 1–15 e os quatro formatos de saída do Quarto.
- Os passos de instalação estão separados por plataforma. Foram atualizadas as credenciais iniciais, as licenças, as portas e a gestão das versões do navegador. Incluem-se verificações dos pontos de montagem dos contentores e um exercício de recuperação em ambiente isolado.
- O sistema de encomendas distingue utilizadores, categorias de contas e identidades profissionais. Os exercícios abrangem a ordenação de itens partilhados, as permissões de vários grupos, a vista dividida e a reprodução por recurso.
- Novos exemplos de isolamento de rede, DLP, chat, fluxos de trabalho, gateway de IA, bases de conhecimento, revisão humana e WebAgents. Foram revistos o MCP, a API de scripts e as chaves de acesso.
- Foram incluídas capturas da documentação oficial, revistas a capa e as sugestões de leitura e melhoradas as quebras de linha nas tabelas e nos comandos longos do PDF.

### Ámbito de aplicação da verificação

- O `sa_doc/docs/zh` baseia-se na documentação local, a linha de base da versão é o `26ba073`.
- `sa_admin` é a linha de base para `2a23e49`, verificar a porta padrão de Machines.vue, acesso à página inicial do utilizador e WebAgents autorização, CleanupUserSessionJob prazo de repetição.
- `redom` é a base para `ec0e19b` e verifica SplitViewPanel, casos de teste de ecrã dividida e interfaces de partilha de páginas AI.

## 1.0.0

- O projeto é construir um projeto de Quarto Book.
- O documento oficial chinês Sa2web é reorganizado em 15 capítulos principais.
- Adicionou a arquitetura SVG, a configuração HTML/PDF/DOCX/EPUB e o seguinte:
