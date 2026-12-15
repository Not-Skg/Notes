---
title: Low and Slow
tags:
  - ChallOsint
  - Osint
  - csv
  - UKOsint
  - OperationHorizon
order: 3
description: RETEX du challenge Low and Slow de la série Operation Horizon (UK Osint)
---
## Énoncé
> The SOC team just handed you 200,000 lines of firewall logs spanning three days. A standard spreadsheet will choke on the time analysis required for this, so it's time to script it out.
>
> We suspect a threat actor executed a highly specific, low-and-slow brute force attack that briefly slipped past the automated alerts.
>
> Task: Analyse firewall_logs.csv. Find the single IP address that had exactly 14 failed login attempts, followed immediately by 1 successful login, all occurring within a 3.5-second window.
>> *Format de réponse :* osintuk{255.255.255.255}

## Retex
Cette fois, c'est un vrai CSV. `wc -l` annonce 200 132 lignes, et `head` montre trois colonnes séparées par des virgules : `timestamp` (à la milliseconde), `ip_address` et `action`. La première ligne est un en-tête, et les événements sont rangés dans l'ordre chronologique.
```bash
wc -l firewall_logs.csv
head -n 5 firewall_logs.csv
```
![[OH_LAS_1.png|500]]

L'énoncé décrit 14 échecs suivis d'un succès, soit 15 événements en 3,5 secondes. Une IP qui ne vient que pour attaquer devrait donc apparaître très peu dans le fichier. On compte les lignes de chaque IP avec le « tableau croisé » : `cut -d',' -f2` garde la colonne des IP, `tail -n +2` retire l'en-tête, `sort | uniq -c` compte chaque IP, et `sort -n` classe le résultat de la plus rare à la plus fréquente. Attention à l'ordre des deux `sort` : le premier regroupe les IP identiques pour que `uniq -c` puisse les compter, le second classe les comptages, et c'est sur lui que porte le `-n`.
```bash
cut -d',' -f2 firewall_logs.csv | tail -n +2 | sort | uniq -c | sort -n | head -5
```
![[OH_LAS_2.png|500]]
Deux IP se détachent : ==188.167.99.231== et ==40.180.58.2== n'ont que 15 lignes chacune, quand toutes les autres en ont au moins 159.

Il reste à vérifier l'enchaînement des actions de ces deux IP. `grep ",40.180.58.2,"` ne garde que les lignes de cette IP (les virgules évitent d'attraper aussi une IP comme 40.180.58.21), `cut -d',' -f3` garde l'action, et `uniq -c`, employé sans `sort`, compte les lignes identiques qui se suivent : il montre donc les séquences, dans l'ordre du fichier.
```bash
grep ",40.180.58.2," firewall_logs.csv | cut -d',' -f3 | uniq -c
grep ",188.167.99.231," firewall_logs.csv | cut -d',' -f3 | uniq -c
```
![[OH_LAS_3.png|500]]
Les deux IP suivent exactement le schéma de l'énoncé : 14 `LOGIN_FAILED` consécutifs, puis 1 `LOGIN_SUCCESS`. C'est la durée qui va les départager. On affiche, pour chacune, la première ligne (le premier échec) avec `head -1` et la dernière (le succès) avec `tail -1` :
```bash
grep ",188.167.99.231," firewall_logs.csv | head -1
grep ",188.167.99.231," firewall_logs.csv | tail -1
```
![[OH_LAS_4.png|500]]
Pour 188.167.99.231, la séquence va de 13:17:19.132 à 13:17:21.310, soit ==2,178 secondes==. On fait de même pour 40.180.58.2 :
```bash
grep ",40.180.58.2," firewall_logs.csv | head -1
grep ",40.180.58.2," firewall_logs.csv | tail -1
```
![[OH_LAS_5.png|500]]
Elle va de 23:43:31.397 à 23:43:36.356, soit ==4,959 secondes== : c'est le leurre, hors de la fenêtre de 3,5 secondes.

La réponse est **==osintuk{188.167.99.231}==**.

> [!tip] À retenir
> `sort | uniq -c` donne des totaux et perd l'ordre, alors que `uniq -c` seul compte les lignes identiques qui se suivent. Sur un fichier trié par date, c'est un moyen simple de voir des séquences.

---
***Les autres challenges de la série [[Operation Horizon]] :***
 · | · [[Operation Horizon (chall)|Operation Horizon]]
 · | · Low and Slow
 · | · [[The Scenic Route]]
 · | · [[The Failed Scrub]]
 · | · [[Hardware Pivot]]
