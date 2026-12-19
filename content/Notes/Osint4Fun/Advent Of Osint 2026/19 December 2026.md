---
title: 19 Décembre
tags:
  - ChallOsint
  - Osint
  - audio
  - Osint4fun
  - AdventOfOsint
order: 20
description: RETEX du challenge du 19 décembre de l'Advent Of Osint 2026 d'OSINT4Fun
---
> [!challmaker] Sofia Santos
## Énoncé
> The audio file contains a clip from an interview with a professional jockey, recorded in January 1979.
>
> What was the name of the horse he rode to victory 1085 days earlier?
>
> ![[19 December 2026.mp3]]
>> *Format de réponse :* princevictor

## Retex
L'énoncé ne donne que l'extrait audio : 39 secondes d'une interview en anglais, sans nom ni source. On le transcrit en local avec [whisper.cpp](https://github.com/ggml-org/whisper.cpp), qui lit directement les fichiers mp3 : `whisper-cli -m ~/whisper-models/ggml-small.bin -l auto -f fichier.mp3`. 
`-m` donne le modèle de reconnaissance vocale (ici le modèle « small »), `-l auto` laisse whisper détecter la langue (« en », l'anglais), et `-f` donne le fichier audio.

Deux phrases donnent des indices sur le jockey. Il dit d'abord qu'il monte « ==depuis cinq ans et demi== » (« I've been riding five and a half years now »). 
À la fin, il veut finir premier du meeting, comme « l'an dernier et l'année d'avant », pour être « ==leading rider at Gulfstream Park== » (le jockey le plus victorieux de Gulfstream Park) trois ans de suite. Whisper a écrit « in a road », mais avec « last year and the year before that », il faut entendre « in a row », de suite. 
L'interview date de janvier 1979 (d'après l'énoncé) : le jockey a donc déjà fini en tête à Gulfstream Park en ==1977 et 1978==.
![[19D_Whisper.png|500]]

On cherche dans Google les jockeys qui ont dominé Gulfstream Park trois ans de suite : `Gulfstream jockey standings "three consecutive years" 1979`. 
Les guillemets imposent l'expression exacte, « three consecutive years », la formule des articles de presse pour « three years in a row ». On ajoute 1979, l'année de l'interview, celle du troisième titre que le jockey espère. 
L'[article de The Pressbox](https://thepressboxlts.com/irad-set-for-another-run-at-gulfstream-parks-championship-meet-title/), l'information : « ==Jeff Fell (1977-79)== ».
![[19D_Google_Fell.webp|500]]

Il présente Irad Ortiz Jr. (2021-2022) comme l'un des quatre seuls jockeys en tête du classement de Gulfstream trois années de suite, « along with ==Jeff Fell (1977-79)==, Jorge Chavez (1999-2001) and Javier Castellano ». 
Seul Jeff Fell a fini en tête en 1977 et en 1978, comme le jockey de l'interview (et une troisième fois en 1979).
![[19D_Pressbox.webp|500]]

On cherche ensuite l'interview, pour s'assurer qu'on est sur la bonne piste et trouver le jour exact : `Jeff Fell jockey interview 1979`. 
Le 1er résultat s'appelle « Jeffrey Fell Interview (==January 24, 1979==) » : une vidéo YouTube de 54 secondes, publiée le 20 octobre 2023 par la chaîne Foggy Melson Sports.
![[19D_Google_Interview.webp|500]]

On retrouve à 0:32 de [la vidéo](https://www.youtube.com/watch?v=w36zvvkkzkM), datée du ==24 janvier 1979==, l'extrait audio de l'énoncé.
![[19D_YouTube.webp|500]]

Pour remonter de 1085 jours sans erreur de comptage, on utilise le [calculateur de dates de timeanddate.com](https://www.timeanddate.com/date/dateadded.html?d1=24&m1=1&y1=1979&type=sub&ad=1085) : on part du 24 janvier 1979 et on soustrait (« Subtract ») 1085 jours. 
L'outil donne le ==mercredi 4 février 1976==.
![[19D_Timeanddate.webp|500]]

Aux États-Unis, les dates s'écrivent au format mois/jour/année : le 4 février 1976 devient « 02/04/1976 ». On cherche cette date avec le nom du jockey, chacun entre guillemets : `"02/04/1976" "Jeff Fell"`. 
Google ne renvoie qu'un résultat : la page « [Columbiana Handicap](https://www.equibase.com/profiles/Results.cfm?type=Stakes&stkid=13392) » du site Equibase. 
![[19D_Google_Equibase.webp|500]]

Sur [la page d'Equibase](https://www.equibase.com/profiles/Results.cfm?type=Stakes&stkid=13392), l'onglet « Past Winners » liste les gagnants de la course depuis 1976, avec la date (Date), le cheval (Horse), l'entraîneur (Trainer) et le jockey (Jockey). 
La dernière ligne, la plus ancienne, est celle du ==02/04/1976== : le gagnant est ==Redundancy==, entraîné par Thomas F. Root, Jr. et monté par ==Jeff Fell==.
![[19D_Equibase.webp|500]]

Pour confirmer la victoire, on cherche le cheval avec le nom de la course : `Redundancy "Columbiana Handicap" 1976`. 
[BloodHorse](https://www.bloodhorse.com/horse-racing/articles/243275/graded-stakes-winning-trainer-root-jr-dies-at-87), dans un article sur l'entraîneur Root Jr., présente le cheval comme « winner of the 1976 Gallorette Handicap (G3T) and ==Columbiana Handicap== (G3T) ». 
La [liste des courses de groupe de 1976 de SportsBetting3](https://www.sportsbetting3.com/horse-races/1976-grade-all-races) écrit la date en toutes lettres, ce qui confirme le format mois/jour/année : « Columbiana Handicap G3, ==Feb 4, 1976==, HIA, […] **==Redundancy==** », qu'on écrit en minuscules comme l'exemple du format.
![[19D_Google_Redundancy.webp|500]]


---
Je termine **19ᵉ**.
![[19D_Score.png|500]]
