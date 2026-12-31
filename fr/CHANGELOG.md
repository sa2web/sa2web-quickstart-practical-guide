# Historique de la révision

## Accès des groupes aux ressources

- Le [chapitre 7](chapters/07-users-permissions.qmd) présente la nouvelle liste des groupes et les icônes des sites internes, des sites SaaS et des espaces de travail dans leur nouvel ordre.
- Les procédures d’attribution, de vérification et de retrait des accès ont été actualisées dans le [chapitre 3](chapters/03-saas-browser.qmd), le [chapitre 5](chapters/05-multi-account.qmd), le [chapitre 6](chapters/06-inner-sites.qmd) et l’[annexe de dépannage](chapters/a-troubleshooting.qmd).

## Autorisations de connexion des comptes Agent

- [Chapitre 7](chapters/07-users-permissions.qmd) Exemples avec ChatGPT Dot et Muse et captures d’écran pour créer, vérifier et révoquer les liens à usage unique, les liens temporaires et les liaisons à long terme.
- [Chapitre 11](chapters/11-mcp.qmd) Configuration de l’URL complète dans `SA2_LOGIN_URL`, conservation du répertoire de l’appareil et diagnostic des erreurs de connexion.

## 2.0.0

- La [revue pédagogique](REVIEW.md) a conduit à la révision de 14 chapitres. Un exercice autonome de recherche de commandes et trois captures de ses résultats ont été ajoutés.

- Ajout des chapitres 16 à 23 sans modifier les chemins des chapitres 1 à 15 ni les quatre formats de sortie de Quarto.
- Les instructions d’installation sont organisées par plateforme. Les identifiants initiaux, les licences, les ports et les versions du navigateur ont été mis à jour. La procédure inclut le contrôle des montages des conteneurs et un exercice de restauration en environnement isolé.
- Le système de commandes distingue les utilisateurs, les catégories de comptes et les identités métier. Les exercices couvrent le classement des éléments partagés, les droits de plusieurs groupes, la vue fractionnée et la lecture par ressource.
- Nouveaux exemples sur l’isolation réseau, la DLP, le chat, les flux de travail, la passerelle IA, les bases de connaissances, la validation humaine et WebAgents. Mise à jour de MCP, de l’API de scripts et des clés d’accès.
- Ajout de captures issues de la documentation officielle, mise à jour de la couverture et des parcours de lecture, amélioration des retours à la ligne dans les tableaux et les commandes du PDF.

### Département de vérification

- `sa_doc/docs/zh` est basé sur la documentation locale, la version de base est `26ba073`.
- `sa_admin` est la ligne de base pour `2a23e49`, vérifiez le port par défaut de Machines.vue, accédez à la page d'accueil de l'utilisateur et WebAgents autorisation, CleanupUserSessionJob date limite de lecture.
- `redom` est la base de `ec0e19b` et vérifie les interfaces SplitViewPanel, test à écran partagé et page-sharing AI.

## 1.0.0

- Le projet est de construire un projet Quarto Book.
- Le document chinois officiel Sa2web est réorganisé en 15 chapitres.
- L'architecture SVG a été ajoutée, la configuration HTML/PDF/DOCX/EPUB et les éléments suivants:
