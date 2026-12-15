---
title: The Scenic Route
tags:
  - ChallOsint
  - Osint
  - awk
  - UKOsint
  - OperationHorizon
order: 4
description: RETEX du challenge The Scenic Route de la série Operation Horizon (UK Osint)
---
## Énoncé
> We recovered a raw GPS tracker dump containing over 15,000 pings. The suspect tried to obscure their actual route by flooding the dataset with spoofed global coordinates.
>
> Your manual mapping tools will freeze if you try to plot all of this at once. You need to programmatically filter the noise before visualizing the data.
>
> Task: Filter tracker_coordinates.csv to only include points within the UK mainland bounding box. Plot the remaining coordinates on a map to reveal a hidden 5-letter word.
>> *Format de réponse :* osintuk{ABCDE}

## Retex
Le fichier compte 16 141 lignes : un en-tête `latitude,longitude` et 16 140 positions. `cat -v`, qui rend visibles les caractères cachés, révèle aussi un `^M` au bout de chaque ligne. C'est la fin de ligne Windows (`\r`), qu'on supprimera pour produire un fichier propre.
```bash
wc -l tracker_coordinates.csv
head -3 tracker_coordinates.csv | cat -v
```
![[OH_TSR_1.png|500]]

Avant de filtrer, on regarde à quoi ressemble le fichier brut en plaçant tous les points sur une carte. Pour le faire sans installer de logiciel, on fait écrire à `awk` une image SVG, un format d'image décrit en texte où chaque point est un cercle. `BEGIN` s'exécute avant la première ligne et ouvre l'image avec sa fenêtre (`viewBox`) : les quatre nombres donnent le coin en haut à gauche, puis la largeur et la hauteur, et `-180 -90 360 180` couvre le monde entier. Chaque point devient ensuite un cercle placé à sa longitude (`$2`) et à sa latitude inversée (`(-$1)`), car dans une image l'axe vertical descend, alors que sur une carte le nord est en haut. Les parenthèses autour de `-$1` sont indispensables : sans elles, `awk` comprend une soustraction. `END` ferme l'image, et `open` l'affiche. En entrée, `tr -d '\r'` supprime les `^M`.
```bash
tr -d '\r' < tracker_coordinates.csv | awk -F',' 'BEGIN {print "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"-180 -90 360 180\">"} NR>1 {print "<circle cx=\"" $2 "\" cy=\"" (-$1) "\" r=\"0.4\"/>"} END {print "</svg>"}' > monde.svg
open monde.svg
```
![[OH_TSR_2.webp|500]]
Les fausses coordonnées couvrent toute la planète. Seule une petite tache plus dense ressort, noyée parmi environ 15 000 points.

Pour avancer, il faut une boîte autour du Royaume-Uni. Une recherche Google `extreme points of the United Kingdom` mène à la page Wikipédia du même nom :
![[OH_TSR_3.png|500]]
Sa partie « Extreme points within the UK » donne les points extrêmes de la Grande-Bretagne et de l'Irlande du Nord, sans les îles : c'est le « mainland » de l'énoncé. La Grande-Bretagne fournit le nord (Dunnet Head, 58°40′N), le sud (Lizard Point, 49°57′N) et l'est (Lowestoft Ness, 1°46′E) :
![[OH_TSR_4.webp|500]]
L'Irlande du Nord fournit l'ouest (comté de Fermanagh, 8°10′39″W) :
![[OH_TSR_5.png|500]]
On passe en degrés décimaux en divisant les minutes par 60 et les secondes par 3 600 (58°40′ = 58 + 40/60 = 58,67), puis on arrondit vers l'extérieur pour ne pas couper la côte : latitude de 49.9 à 58.7, longitude de -8.2 à 1.8. À l'ouest du méridien de Greenwich, les longitudes sont négatives. Les valeurs exactes comptent peu : avec la Grande-Bretagne seule (ouest à -6.3), on garde exactement les mêmes points.

`awk` filtre avec ces quatre comparaisons, reliées par `&&` (ET). Pour garder l'en-tête dans le fichier de sortie, on place `NR == 1 ||` (« la ligne numéro 1, OU ») devant le bloc de conditions, mis entre parenthèses. Comme pour la carte, `tr -d '\r'` supprime les `^M` en entrée, et en sortie, `>` écrit le résultat dans `uk.csv` au lieu de l'afficher :
```bash
tr -d '\r' < tracker_coordinates.csv | awk -F',' 'NR == 1 || ($1 >= 49.9 && $1 <= 58.7 && $2 >= -8.2 && $2 <= 1.8)' > uk.csv
wc -l uk.csv
head -3 uk.csv | cat -v
```
![[OH_TSR_6.png|500]]
Il ne reste que ==1 141 points== sur 16 140, plus l'en-tête, et les `^M` ont disparu.

On les trace avec la même commande, sans `tr` puisque `uk.csv` est déjà propre. La fenêtre devient notre boîte : coin en haut à gauche à -8.2 de longitude et 58.7 de latitude, 10 degrés de large et 8,8 de haut. Les points sont plus petits, puisque la zone est 36 fois moins large que le monde entier :
```bash
awk -F',' 'BEGIN {print "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"-8.2 -58.7 10 8.8\">"} NR>1 {print "<circle cx=\"" $2 "\" cy=\"" (-$1) "\" r=\"0.03\"/>"} END {print "</svg>"}' uk.csv > carte.svg
open carte.svg
```
![[OH_TSR_7.png|500]]
![[OH_TSR_8.png|400]]
Cinq lettres apparaissent en diagonale, de l'Écosse jusqu'à Londres. Le point isolé, en bas, est une fausse coordonnée tombée par hasard dans la boîte, en pleine Manche. Ce n'est pas un mot du dictionnaire, mais c'est bien la réponse attendue.

La réponse est **==osintuk{VQXRM}==**.

---
***Les autres challenges de la série [[Operation Horizon]] :***
 · | · [[Operation Horizon (chall)|Operation Horizon]]
 · | · [[Low and Slow]]
 · | · The Scenic Route
 · | · [[The Failed Scrub]]
 · | · [[Hardware Pivot]]
