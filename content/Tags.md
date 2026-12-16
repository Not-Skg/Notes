---
title: Tags
draft: true
---
> [!note]
> Page interne (non publiée, `draft: true`). Sert de mémo pour savoir quels tags ont un vrai effet sur le site et lesquels ne servent qu'à l'organisation/visuel dans Obsidian.

## Tags essentiels au fonctionnement

Ces tags sont lus par le code (`HomeExplorer.tsx`, pages `/tags/...` de Quartz). Les retirer ou les mal orthographier casse une fonctionnalité.

- **`CTF`** : marque la page principale (top-level) d'un CTF. Alimente la card "CTF" de la homepage et la page `/tags/CTF`.
- **`ChallOsint`** : marque un challenge OSINT autonome (pas un sous-chall d'un CTF). Alimente la card "Chall OSINT" de la homepage, groupée par plateforme. Ne jamais le mettre sur un sous-chall de CTF (sinon il apparaîtrait en double).
- **`AutreChall`** : marque un challenge autonome hors OSINT (SOC, DFIR, CTI...). Alimente la card "Autres challenges" de la homepage.
- **`Toolbox`** : marque une ressource/outil. Alimente la card "Toolbox" de la homepage.
- **Tags de plateforme** pour le regroupement dans la card "Chall OSINT" : `Osint4fun`, `TryHackMe`, `OSINT-FR`, `IsFred`, `OSINTOPIA`, `YouArePlayer`, `OsintIndustries`, `UKOsint`. Ils doivent figurer dans `platformRegistry` de `HomeExplorer.tsx` (mêmes noms que `PlatformProfiles.tsx`). Une note `ChallOsint` avec une plateforme absente du registre est groupée sous "Autres".

### Ajouter une nouvelle plateforme

1. Donner le tag de la plateforme aux notes concernées (frontmatter), en plus de `ChallOsint`.
2. Ajouter une entrée `{ tag, label }` dans `platformRegistry` (`HomeExplorer.tsx`) pour avoir un joli nom d'affichage.

La comparaison tag ↔ registre se fait en minuscules (`Osint4fun` et `Osint4Fun` matchent la même entrée), mais la casse du tag reste utilisée pour construire le lien vers la page `/tags/<tag>`, qui, elle, est sensible à la casse. Mieux vaut donc garder partout la même casse.

### Frontmatter (pas des tags, mais même logique de dépendance)

- **`order`** (nombre) : fixe la position dans l'Explorer (sidebar) et sert à désigner la page d'accueil d'un dossier (`Foo/Foo.md`). Voir `explorerSortFn` / `explorerMapFn` dans `quartz.layout.ts`.
- **`draft: true`** : exclut la page de la publication (plugin RemoveDrafts). Cette page en est un exemple.

## Tags décoratifs (organisation / graphe uniquement)

Tout le reste : `Osint`, `Chall`, `DFIR`, `CTI`, `GEOINT`, les tags d'événement (`Medileak3`, `BleuetV5`, `LeCaire`, `LAF`, `Bellatrix`, `DeepThreats`...), les tags d'outil/technique (`sherlock`, `crypto`, `nmap`, `gobuster`, `overpassturbo`, `enola`, `googlelens`, `exif`...). Ils n'ont aucun effet sur la homepage ni sur le tri. Ils servent uniquement à :
- Regrouper visuellement des notes proches dans le Graph View
- Générer une page `/tags/<tag>` (utile pour naviguer, mais rien d'automatisé n'en dépend)

Les retirer, les renommer ou les typo ne casse rien de fonctionnel, seulement l'esthétique du graphe et les pages de tags correspondantes.

### Conventions de nommage

- **Événements / plateformes / CTF** : PascalCase (`BleuetV5`, `LeCaire`, `UKOsint`). Un seul tag par événement, repris sur la page principale **et** tous ses sous-challs.
- **Outils / techniques** : minuscules (`googlelens`, `exif`, `wayback`, `streetview`, `reverse_shell`).
- **Acronymes** : majuscules (`RSA`, `XSS`, `IDOR`, `LFI`, `AI`, `GEOINT`, `DFIR`, `CTI`).
- Catégorie générale : toujours `Osint` (pas `OSINT`), et `Chall` sur les sous-challs de CTF.
- Un outil cité dans un RETEX doit avoir son tag sur la note, et être listé dans la Toolbox s'il est récurrent.
