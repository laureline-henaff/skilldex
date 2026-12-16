# skilldex

> Qui sait faire quoi ? L’index des compétences de vos employés, en Laravel.

_Laureline_

**skilldex** est un projet d'initiation au framework Laravel (PHP). Il gère deux ensembles, des **employés** et des **compétences**, ainsi que la relation qui les lie (un employé *a* des compétences).

## Fonctionnalités

- **Accueil avec contrôle d'accès** : on saisit son nom, puis le middleware `BasicAuth` vérifie qu'il fait partie des utilisateurs connus.
- **Page « Bonjour »** : message personnalisé, avec le nom de l'utilisateur gardé en session.
- **Employés** : liste complète (matricule, nom, prénom) et recherche par nom et prénom.
- **Compétences** : liste complète et recherche par nom.
- **Création à la volée** : si une recherche ne donne rien, l'application propose de créer l'élément.
- **Interface soignée** : gabarit Blade commun (`layouts/app.blade.php`) avec barre de navigation, cartes, tableaux filtrables pendant la frappe et mise en page adaptée aux téléphones. La feuille de style est dans `public/css/style.css`.

## Modèle de données

| Table         | Colonnes                         | Rôle                                   |
|---------------|----------------------------------|----------------------------------------|
| `employes`    | `id_employe`, `nom`, `prenom`    | Les employés                           |
| `competences` | `id_competence`, `nom`           | Les compétences                        |
| `avoir`       | `id_employe`, `id_competence`    | Table pivot employé ↔ compétence (clé primaire double, suppression en cascade) |

## Routes

| URL                     | Nom de route         | Action                                  |
|-------------------------|----------------------|-----------------------------------------|
| `/`                     | `home`               | Formulaire d'accueil                    |
| `/bonjour/{nom}`        | `hello`              | Page d'accueil personnalisée            |
| `/bonjourbis`           | `welcome`            | Idem, protégée par `basicauth`          |
| `/employes`             | `employes.all`       | Liste des employés                      |
| `/employes/find`        | `employes.find`      | Recherche d'un employé                  |
| `/employes/store`       | `employes.store`     | Création d'un employé                   |
| `/competences`          | `competences.all`    | Liste des compétences                   |
| `/competences/find`     | `competences.find`   | Recherche d'une compétence              |
| `/competences/store`    | `competences.store`  | Création d'une compétence               |

## Stack

Laravel fournit Eloquent, Blade, les migrations et les middlewares. Les versions ci-dessous proviennent des fichiers de dépendances et de la configuration de la CI.

<!-- readme-sync:start -->

| Tool | Version |
| --- | --- |
| PHP (minimum déclaré) | `>=5.6.4` |
| PHP (CI) | `7.4` |
| Composer (CI) | `2` |
| Laravel | `5.4.36` |
| PHPUnit | `5.7.27` |
| MySQL (CI) | `8.4` |
| Node.js (CI) | `22` |
| Laravel Mix | `6.0.49` |
| Vue | `2.7.16` |
| Sass | `1.109.0` |
| Webpack | `5.106.2` |

<!-- readme-sync:end -->

## Installation

```bash
cd skilldex
composer install
cp .env.example .env
php artisan key:generate
# Renseigner les accès MySQL (DB_DATABASE, DB_USERNAME, DB_PASSWORD) dans .env
php artisan migrate
php artisan serve
```

L'application est ensuite accessible sur http://localhost:8000.

## Compilation des assets

Depuis `skilldex/`, avec la version de Node.js indiquée dans le tableau ou une version ultérieure :

```bash
npm ci
npm run production
```

Laravel Mix génère `public/js/app.js` et `public/css/app.css`.

## Bot de migrations

[GitHub Actions](https://github.com/laureline-henaff/skilldex/actions/workflows/migrations.yml) applique les migrations Laravel sur une base MySQL temporaire, vérifie qu'un second passage n'ajoute aucune migration, puis annule et rejoue les migrations. Le workflow utilise la version de PHP indiquée dans le tableau pour exécuter les dépendances verrouillées de Laravel.

La version de MySQL testée par la CI est définie dans [`.github/migrations/mysql-version`](.github/migrations/mysql-version). Le workflow tourne sur les pull requests, les pushs sur `main`, le lundi et lors des lancements manuels.

Quand une version candidate est configurée, le workflow peut ouvrir une pull request après la réussite des tests. La configuration actuelle ne prévoit aucune version candidate. Un lancement manuel reste en simulation par défaut. Pour publier une proposition lorsqu'une candidate est disponible, désactiver `simulation` sur `main`. La publication nécessite l'option **Allow GitHub Actions to create and approve pull requests** dans les paramètres Actions du dépôt. La fusion reste manuelle.

Le même workflow prépare chaque semaine des mises à jour Composer et npm. Il teste les dépendances Composer avec les migrations Laravel et compile les assets avec le candidat npm avant de proposer les PR. Les blocages de l’audit Composer restent actifs pendant ces mises à jour. Les changements majeurs de Laravel, de PHPUnit et de la chaîne Vue 2 restent préparés à la main. Le lancement manuel simule les mises à jour par défaut.

À chaque exécution, le bot signale aussi les alertes de sécurité des dépendances. Il lit `composer.lock` et `package-lock.json` avec `composer audit` et `npm audit`, qui interrogent la base GitHub Advisory, la même que les alertes Dependabot. Le détail apparaît dans le résumé de l’exécution, avec un avertissement par écosystème, sans bloquer la CI. Le lundi, ou lors d’un lancement manuel hors simulation sur `main`, il tient à jour l’issue « Alertes de sécurité des dépendances Skilldex », commente quand le nombre d’alertes change et la ferme quand il n’en reste plus.

Le bot suit aussi les versions des actions GitHub, avec des références épinglées à un commit. Il lui faut le secret `SKILLDEX_WORKFLOWS_TOKEN`, autorisé à écrire les contenus, les pull requests et les workflows de Skilldex, pour proposer la PR correspondante. Sans ce secret, il joint le fichier candidat à l’exécution.
