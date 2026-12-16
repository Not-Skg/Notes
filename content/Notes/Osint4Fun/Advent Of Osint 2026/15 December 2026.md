---
title: 15 Décembre
tags:
  - ChallOsint
  - Osint
  - exif
  - awk
  - dork
  - Osint4fun
  - AdventOfOsint
order: 16
description: RETEX du challenge du 15 décembre de l'Advent Of Osint 2026 d'OSINT4Fun
---
> [!challmaker] Sofia Santos
## Énoncé
> On 26 July 2012, the French Livestock Institute created a document containing details of anomalies.
>
> What word can be found in cell A4948?
>> *Format de réponse :* meanings

## Retex
L'énoncé est en anglais, mais l'organisme est français : une recherche Google « French Livestock Institute » donne l'==Institut de l'Élevage==, dont le site est ==idele.fr==.
![[15D_Google.png|500]]

Une cellule repérée comme A4948 indique un ==tableur== d'au moins 4 948 lignes. Un dork Google cherche ce type de fichier directement sur le site : `site:idele.fr filetype:xlsx`. Google ne renvoie qu'un seul résultat, « Viande bovine », mais il prévient qu'il a ==omis des entrées très similaires==.
![[15D_Dork.png|500]]

En cliquant sur « relancer la recherche pour inclure les résultats omis », d'autres fichiers apparaissent. Pour un tableur, Google n'affiche pas le titre d'une page mais le ==nom de la feuille== : le 2ᵉ résultat s'appelle « Feuil1 », le nom par défaut d'une feuille Excel. Le 3ᵉ s'appelle ==Anomaliejuil12==, au chemin Documents › Anomalies_juil12 : des anomalies, en juillet 2012, comme dans l'énoncé.
![[15D_Dork_Omis.png|500]]

Pour vérifier que ==Anomalies_juil12.xlsx== est bien le document de l'énoncé, on regarde sa date de création. Un xlsx la garde dans ses métadonnées, et `exiftool` la lit : ==26 juillet 2012==, à 12 h 14 (UTC).
![[15D_Date.png|500]]

Pour lire la cellule, pas besoin d'ouvrir ce gros fichier dans un tableur. On le convertit en CSV avec `in2csv`, de la suite ==csvkit==, puis `awk` lit la case :
```
in2csv Anomalies_juil12.xlsx | awk -F',' 'NR==4948 {print $1}'
```
`-F','` indique que les colonnes sont séparées par des virgules, `NR==4948` garde la ligne 4948 et `print $1` affiche sa première colonne, la colonne A. La ligne 1 du CSV est l'en-tête, comme la ligne 1 de la feuille : les numéros de ligne sont les mêmes que dans Excel. La cellule A4948 contient ==FORCEFUL==.
![[15D_Cellule.png|500]]
Pour voir le reste de la ligne avec l'en-tête, on demande aussi la ligne 1 à `awk` (`||` veut dire « ou ») :
```
in2csv Anomalies_juil12.xlsx | awk 'NR==1 || NR==4948'
```
![[15D_Ligne.png|500]]
Les autres colonnes décrivent un taureau :
- Numéro : FR6290021714, son numéro d'identification ;
- Année naissance : 1990 ;
- Pays/ES : 959 (pour les taureaux étrangers, cette colonne donne le pays : US, CA, NL…) ;
- Génotype : ==TL==, le code « testé non porteur » du ==BLAD==, une anomalie génétique héréditaire de la race Holstein qui affaiblit les défenses immunitaires des veaux ;
- Org. : IE01, le code de l'organisme ;
- Mise à jour : 27APR2001, soit le 27 avril 2001.

L'exemple du format est en minuscules : la réponse est **==forceful==**.

> [!tip] À retenir
> Google masque parfois les résultats qu'il juge trop proches de ceux déjà affichés. Pour les voir, on clique sur « relancer la recherche pour inclure les résultats omis », ou on ajoute `&filter=0` à la fin de l'URL de la recherche. Avec un dork `filetype:`, les fichiers d'un même site se ressemblent souvent : le bon peut se cacher dans ces résultats omis.

---
Je termine **24ᵉ**. Le challenge sortait à 3h30 et je n'étais pas disponible dans la nuit : je n'ai pu le commencer que le matin.
![[15D_Score.png|500]]
