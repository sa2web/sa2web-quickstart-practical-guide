# Sa2web Guide pratique de démarrage rapide · Deuxième édition

Commencez par l’[introduction](index.qmd). Suivez le service client pour configurer l’accès aux commandes, comparer les droits, contrôler les sessions et automatiser la recherche.

## Recherche de commandes

Ouvrez la [page d’exercice](labs/orders.html) et recherchez A100, B200 et Z999. Les données sont fictives. Actualiser la page efface le brouillon. Pour enregistrer des actions ou utiliser des agents, hébergez la page sur un site de test accessible depuis l’instance du navigateur.

## Parcours de lecture

| Partie | Chapitres | Exercices et références |
|---|---|---|
| Déploiement et accès aux applications | 1–7 | [Installer Sa2web et enregistrer la licence](chapters/01-install-deploy.qmd) · [Connecter Keeper et activer la navigation cloud](chapters/02-cloud-browser.qmd) · [Donner accès aux commandes au service client](chapters/03-saas-browser.qmd) |
| Contrôle des accès et personnalisation | 8–13 | [Protéger les URL de destination](chapters/08-target-url-protection.qmd) · [Enregistrer et consulter les sessions](chapters/10-record-replay.qmd) · [Connecter un agent externe via MCP](chapters/11-mcp.qmd) |
| Développement et authentification | 14–15 | [Référence de l’API de scripts](chapters/14-script-api.qmd) · [Utiliser une clé d’accès et changer d’appareil](chapters/15-passkey.qmd) |
| Réseau, protection des données et collaboration | 16–18 | [Vérifier les réseaux isolés et le routage par proxy](chapters/16-network.qmd) · [Prévenir les fuites de données avec la DLP](chapters/17-dlp.qmd) · [Activer le chat et les notifications](chapters/18-chat.qmd) |
| Automatisation et agents | 19–22 | [Enregistrer des flux de travail et créer des automatisations](chapters/19-workflow.qmd) · [Connecter la passerelle IA et agir sur la page active](chapters/20-agent.qmd) · [Rédiger une réponse à partir de la base de connaissances et demander sa validation](chapters/21-knowledge.qmd) · [Comparer les annonces de deux sites avec WebAgents](chapters/22-webagents.qmd) |
| Exploitation et annexes | 23 + A, B | [Supervision, sauvegardes et tests de mise à niveau](chapters/23-operations.qmd) · [Dépannage](chapters/a-troubleshooting.qmd) · [Glossaire](chapters/b-glossary.qmd) |

Pour une installation existante, vérifiez le répertoire d’installation et le port de Keeper. Les nouvelles installations utilisent le port `6061` par défaut.

## Vérifier et générer le livre

Dans le dossier `fr/`, exécutez la commande ci-dessous. Quarto génère les fichiers HTML, PDF, DOCX et EPUB dans `_book/`. Le PDF nécessite XeLaTeX, fvextra, Noto Sans et Noto Sans Mono.

```bash
bash scripts/render.sh
```

Pour générer uniquement le HTML, utilisez `quarto render --to html`. Ajoutez `--no-clean` pour conserver les autres formats. Lancez `quarto preview` pour un aperçu local.

## Sources et révision

[Documentation originale](https://www.sa2web.com/docs/zh/) · [Évaluation pédagogique](REVIEW.md) · [Historique des modifications](CHANGELOG.md)
