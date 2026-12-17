---
title: Operation Horizon
tags:
  - ChallOsint
  - Osint
  - awk
  - jq
  - UKOsint
  - OperationSerpiente
order: 2
description: RETEX du challenge Operation Horizon de la série Operation Serpiente (UK Osint)
---
## Énoncé
> Word around the office is that you know your way around a Python script. Because of that, the boss just dumped a massive social media scrape on your desk. Doing this manually would take weeks, but we need answers today.
>
> We are tracking a coordinated network. We need to find a specific target who is interacting with multiple distinct authors.
>
> Task: Parse the provided social_media_scrape.jsonl file. Find the user_id of the person who commented the exact phrase "project horizon" on posts originating from exactly 5 distinct authors.
>> *Format de réponse :* osintuk{USR-9482}

## Retex
Le fichier `social_media_scrape.jsonl` fait 20 000 lignes, et un simple `head` montre qu'il est illisible à l'œil : chaque ligne contient une publication entière au format JSON, avec son auteur et tous ses commentaires.
```bash
wc -l social_media_scrape.jsonl
head -2 social_media_scrape.jsonl
```
![[OH_OPH_1.webp|500]]

L'outil adapté est `jq`, qui lit le JSON en ligne de commande. En lui donnant une seule ligne, `jq .` la remet en forme (le point veut dire « tout, tel quel ») :
```bash
head -n 1 social_media_scrape.jsonl | jq .
```
![[OH_OPH_2.webp|500]]
On y voit la structure : l'auteur de la publication dans `author_id`, puis une liste `comments` où chaque commentaire a un `user_id` (celui qui commente) et un `text`. Ce sont les trois seuls champs utiles.

Avant de filtrer, on vérifie que la phrase n'existe pas sous plusieurs formes, puisque l'énoncé insiste sur la phrase exacte. `jq -r '.comments[].text'` sort le texte de chaque commentaire, un par ligne (`-r` donne du texte brut, sans guillemets). `grep -i` garde ceux qui contiennent « horizon », majuscules comprises, et `sort | uniq -c | sort -rn` compte chaque forme différente :
```bash
jq -r '.comments[].text' social_media_scrape.jsonl | grep -i "horizon" | sort | uniq -c | sort -rn
```
![[OH_OPH_3.png|500]]
Il n'y a qu'une seule forme : les ==400 commentaires== sont tous exactement `project horizon`.

Il faut ensuite savoir sous quelle publication chaque commentaire a été posté. Le problème, c'est que `author_id` est au niveau de la publication : une fois descendu dans `.comments[]`, `jq` ne le voit plus. On le met donc de côté dans une variable avec `.author_id as $auteur`, avant d'entrer dans les commentaires. `select(.text == "project horizon")` ne garde que les commentaires exacts, et `"\(.user_id) \($auteur)"` fabrique une ligne « commentateur auteur ». Le `select` doit se trouver après `.comments[]`, là où `.text` existe, et avant la fabrication du texte, après laquelle il ne reste plus aucun champ.
```bash
jq -r '.author_id as $auteur | .comments[] | select(.text == "project horizon") | "\(.user_id) \($auteur)"' social_media_scrape.jsonl | head -10
```
![[OH_OPH_4.png|500]]

Pour compter les auteurs distincts de chaque commentateur, on enchaîne les outils classiques. `sort -u` supprime les couples en double (commenter trois fois le même auteur ne compte qu'une fois), `cut -d' ' -f1` ne garde que le commentateur, et `sort | uniq -c` compte combien d'auteurs différents chacun a commentés. Enfin, `awk '$1 == 5'` garde ceux qui en ont exactement cinq, et `wc -l` les compte :
```bash
jq -r '.author_id as $auteur | .comments[] | select(.text == "project horizon") | "\(.user_id) \($auteur)"' social_media_scrape.jsonl | sort -u | cut -d' ' -f1 | sort | uniq -c | sort -rn | awk '$1 == 5' | wc -l
```
![[OH_OPH_5.png|500]]
==76 utilisateurs== remplissent le critère de l'énoncé, qui ne suffit donc pas à désigner une seule personne.

C'est l'ordre du fichier qui donne la réponse. Sur la capture des dix premiers couples, les cinq premières lignes viennent toutes de ==USR-1102==, alors qu'ensuite le commentateur change à chaque ligne. Pour voir comment les autres sont rangés, on cherche le commentateur de la sixième ligne avec `grep -n`, qui affiche le numéro de chaque ligne trouvée ; le `^` limite la recherche au début de la ligne, donc au commentateur :
```bash
jq -r '.author_id as $auteur | .comments[] | select(.text == "project horizon") | "\(.user_id) \($auteur)"' social_media_scrape.jsonl | grep -n "^USR-2196 "
```
![[OH_OPH_6.png|500]]
Il revient toutes les ==80 lignes==. On fait de même avec le commentateur de la septième ligne, USR-2175 :
```bash
jq -r '.author_id as $auteur | .comments[] | select(.text == "project horizon") | "\(.user_id) \($auteur)"' social_media_scrape.jsonl | grep -n "^USR-2175 "
```
![[OH_OPH_7.png|500]]
Même écart de 80 lignes, avec un cran de décalage. Des lignes 6 à 400, 80 leurres sont distribués à tour de rôle, et presque tous tombent eux aussi sur cinq auteurs. USR-1102, lui, n'apparaît que sur les lignes 1 à 5 : la cible a été insérée à part, en tête du fichier.

La réponse est **==osintuk{USR-1102}==**.

> [!tip] À retenir
> Quand un filtre renvoie plusieurs candidats là où on en attend un seul, il faut regarder comment le fichier a été fabriqué : l'ordre des lignes, les regroupements, les répétitions régulières.

---
***Les autres challenges de la série [[Operation Serpiente]] :***
 · | · Operation Horizon
 · | · [[Low and Slow]]
 · | · [[The Scenic Route]]
 · | · [[The Failed Scrub]]
 · | · [[Hardware Pivot]]
