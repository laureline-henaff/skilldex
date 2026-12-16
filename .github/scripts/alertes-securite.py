#!/usr/bin/env python3
"""Résume les alertes de sécurité Composer et npm de Skilldex en Markdown.

Les deux audits interrogent la base GitHub Advisory, la même que les alertes
Dependabot, sans rien installer : seuls composer.lock et package-lock.json sont lus.

Usage : alertes-securite.py COMPOSER_JSON NPM_JSON RAPPORT_MD
Écrit le rapport, puis les compteurs dans $GITHUB_OUTPUT s'il est défini.
"""

import json
import os
import sys
from pathlib import Path

GRAVITES = ["critical", "high", "moderate", "low", "info"]
LIBELLES = {
    "critical": "critique",
    "high": "élevée",
    "moderate": "moyenne",
    "low": "faible",
    "info": "info",
    "unknown": "inconnue",
}
LIMITE_LIGNES = 60


def normaliser(gravite):
    gravite = (gravite or "unknown").lower()
    return "moderate" if gravite == "medium" else gravite


def rang(gravite):
    return GRAVITES.index(gravite) if gravite in GRAVITES else len(GRAVITES)


def charger(chemin):
    try:
        return json.loads(Path(chemin).read_text(encoding="utf-8") or "{}")
    except (OSError, ValueError):
        return None


def cellule(texte):
    return str(texte).replace("|", "\\|").replace("\n", " ")


def compteurs(gravites):
    totaux = {}
    for gravite in gravites:
        totaux[gravite] = totaux.get(gravite, 0) + 1
    return totaux


def resume_gravites(totaux):
    if not totaux:
        return "aucune"
    ordre = sorted(totaux, key=rang)
    return ", ".join(f"{totaux[g]} {pluriel(LIBELLES.get(g, g), totaux[g])}" for g in ordre)


def pluriel(mot, nombre):
    return mot + "s" if nombre > 1 and mot != "info" else mot


def tableau(entete, lignes):
    sortie = ["| " + " | ".join(entete) + " |", "|" + " --- |" * len(entete)]
    for ligne in lignes[:LIMITE_LIGNES]:
        sortie.append("| " + " | ".join(cellule(c) for c in ligne) + " |")
    if len(lignes) > LIMITE_LIGNES:
        sortie.append(f"\n_… et {len(lignes) - LIMITE_LIGNES} autres, voir le journal du job._")
    return sortie


def composer(donnees):
    if donnees is None:
        return None, ["_L'audit Composer n'a pas pu être lu._"]
    avis = []
    for paquet, liste in (donnees.get("advisories") or {}).items():
        valeurs = liste.values() if isinstance(liste, dict) else liste
        for a in valeurs:
            avis.append((normaliser(a.get("severity")), paquet, a))
    avis.sort(key=lambda x: (rang(x[0]), x[1]))
    totaux = compteurs(g for g, _, _ in avis)
    lignes = []
    for gravite, paquet, a in avis:
        ident = a.get("cve") or a.get("advisoryId") or "avis"
        lien = f"[{ident}]({a['link']})" if a.get("link") else ident
        lignes.append([LIBELLES.get(gravite, gravite), f"`{paquet}`", a.get("title", ""), lien])
    sortie = [f"**{len(avis)} {pluriel('alerte', len(avis))}** ({resume_gravites(totaux)}).", ""]
    if lignes:
        sortie += tableau(["Gravité", "Paquet", "Alerte", "Référence"], lignes)
    abandonnes = donnees.get("abandoned") or {}
    if abandonnes:
        sortie += ["", f"Paquets abandonnés : {len(abandonnes)}", ""]
        for paquet, remplacant in sorted(abandonnes.items()):
            suite = f" → `{remplacant}`" if remplacant else ""
            sortie.append(f"- `{paquet}`{suite}")
    return totaux, sortie


def npm(donnees):
    if donnees is None or "vulnerabilities" not in donnees:
        return None, ["_L'audit npm n'a pas pu être lu._"]
    lignes, gravites = [], []
    vues = set()
    for paquet, v in sorted(donnees["vulnerabilities"].items()):
        for via in v.get("via", []):
            if not isinstance(via, dict):
                continue
            cle = (paquet, via.get("url"))
            if cle in vues:
                continue
            vues.add(cle)
            gravite = normaliser(via.get("severity"))
            gravites.append(gravite)
            correctif = v.get("fixAvailable")
            if correctif is True:
                correction = "`npm audit fix`"
            elif isinstance(correctif, dict):
                majeure = " (version majeure)" if correctif.get("isSemVerMajor") else ""
                correction = f"`{correctif.get('name')}@{correctif.get('version')}`{majeure}"
            else:
                correction = "aucune"
            url = via.get("url")
            alerte = f"[{via.get('title', 'avis')}]({url})" if url else via.get("title", "avis")
            portee = "directe" if v.get("isDirect") else "transitive"
            lignes.append((rang(gravite), [LIBELLES.get(gravite, gravite), f"`{paquet}`", portee, alerte, correction]))
    lignes.sort(key=lambda x: (x[0], x[1][1]))
    totaux = compteurs(gravites)
    sortie = [f"**{len(gravites)} {pluriel('alerte', len(gravites))}** ({resume_gravites(totaux)}).", ""]
    if lignes:
        sortie += tableau(["Gravité", "Paquet", "Dépendance", "Alerte", "Correction"], [l for _, l in lignes])
    return totaux, sortie


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    total_c, rapport_c = composer(charger(sys.argv[1]))
    total_n, rapport_n = npm(charger(sys.argv[2]))

    rapport = ["## Alertes de sécurité", ""]
    rapport += ["### Composer (`composer.lock`)", ""] + rapport_c
    rapport += ["", "### npm (`package-lock.json`)", ""] + rapport_n
    rapport += [
        "",
        "_Source : base GitHub Advisory (celle des alertes Dependabot). Les alertes de "
        "`laravel/framework` 5.4 ne se corrigent qu'en changeant de version majeure de Laravel._",
    ]
    Path(sys.argv[3]).write_text("\n".join(rapport) + "\n", encoding="utf-8")

    def somme(totaux, gravites=None):
        if totaux is None:
            return -1
        return sum(n for g, n in totaux.items() if gravites is None or g in gravites)

    sorties = {
        "composer": somme(total_c),
        "npm": somme(total_n),
        "graves": somme(total_c or {}, {"critical", "high"}) + somme(total_n or {}, {"critical", "high"}),
        "resume_composer": resume_gravites(total_c or {}),
        "resume_npm": resume_gravites(total_n or {}),
    }
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as f:
            for cle, valeur in sorties.items():
                f.write(f"{cle}={valeur}\n")
    print(json.dumps(sorties, ensure_ascii=False))


if __name__ == "__main__":
    main()
