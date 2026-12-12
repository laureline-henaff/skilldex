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

- PHP ≥ 5.6.4
- Laravel 5.4 (Eloquent, Blade, migrations, middleware)
- MySQL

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

Depuis `skilldex/`, avec Node.js 22 ou une version ultérieure :

```bash
npm ci
npm run production
```

Laravel Mix génère `public/js/app.js` et `public/css/app.css`.

## Bot de migrations

[GitHub Actions](https://github.com/laureline-henaff/skilldex/actions/workflows/migrations.yml) applique les migrations Laravel sur une base MySQL temporaire, vérifie qu'un second passage n'ajoute aucune migration, puis annule et rejoue les migrations. Le workflow utilise PHP 7.4 pour exécuter les dépendances verrouillées de Laravel 5.4.

La version MySQL de référence de la CI est définie dans `.github/migrations/mysql-version`. Le workflow tourne sur les pull requests, les pushs sur `main`, le lundi et lors des lancements manuels. La CI teste aussi MySQL 8.4 tant que la référence est 8.0. Le passage à 8.4 concerne la CI. Le workflow n'accède à aucune base déployée.

Après le passage des tests, le workflow planifié peut ouvrir une pull request MySQL. Un lancement manuel reste en simulation par défaut. Pour publier une proposition manuellement, désactiver `simulation` sur `main`. La publication nécessite l'option **Allow GitHub Actions to create and approve pull requests** dans les paramètres Actions du dépôt. La fusion reste manuelle.

Dependabot propose chaque semaine des mises à jour pour Composer, npm et les actions GitHub. Le workflow vérifie les migrations MySQL et la compilation de production des assets.
