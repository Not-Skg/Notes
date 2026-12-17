---
title: 17 Décembre
tags:
  - ChallOsint
  - Osint
  - dork
  - Osint4fun
  - AdventOfOsint
order: 18
description: RETEX du challenge du 17 décembre de l'Advent Of Osint 2026 d'OSINT4Fun
---
> [!challmaker] Sofia Santos
## Énoncé
> This screenshot shows a footnote on the first page of a document.
>
> What is the one word title of that document?
>
> ![[17 December 2026.png|500]]
>> *Format de réponse :* universe

## Retex
La capture est une note de bas de page qui présente l'auteur du document : ==Raymond Gozzi, Jr.==, professeur associé au département TV-Radio de l'Ithaca College. 
Elle cite son livre le plus récent, *The Power of Metaphor in the Age of Electronic Media* (Hampton Press, 1999), « disponible auprès de l'ISGS ». 
En bas à droite, la page porte le numéro ==351== : le document ne commence pas à la page 1, il fait donc partie d'un ensemble plus grand, comme une revue ou un livre.

On cherche la fin de la note entre guillemets dans Google : `"is available from ISGS"`. 
Les guillemets imposent la phrase exacte. Plusieurs résultats sont des articles de « R Gozzi », sur JSTOR et sur kglmeridian.com. Le 1er, A BRIEF HISTORY OF INTERNET TIME, a la même fin de note que la capture, « Hampton Press (1999), is available from ISGS », suivie du numéro ==470==. 
La ==même note revient donc dans plusieurs articles== : elle ne suffit pas, il faut aussi le ==numéro de page==. Le 5ᵉ résultat contient justement « is available from ISGS . 351 », mais son titre, METAPHORS IN ACTION, fait trois mots.
![[17D_Google_Note.png|500]]

On relance la recherche avec une phrase plus longue de la note, suivie de 351 : `"Hampton Press (1999), is available from ISGS" 351`. 
Le 2ᵉ résultat, A BRIEF HISTORY OF INTERNET TIME, est un faux ami : son 351 vient d'une référence (« Hampton Press, 351-378 »), pas d'un numéro de page. 
Le 3ᵉ, sur JSTOR, s'appelle ==DINOSAURS==, et son extrait enchaîne la fin de la note avec « 351. Page 2. 352. » : la note est en bas de la page 351, et l'article continue page 352. Le 4ᵉ, sur [kglmeridian.com](https://igs.kglmeridian.com/view/journals/etc/58/3/article-p351.xml), donne le même titre, « DINOSAURS in: ETC: A Review of General Semantics Volume 58 », avec « Page Range : 351 – 355 ».
![[17D_Google_351.png|500]]

La [page JSTOR de l'article](https://www.jstor.org/stable/42578126) donne la référence complète : « DINOSAURS », de Raymond Gozzi, Jr., dans la revue *ETC: A Review of General Semantics*, vol. 58, n° 3 (automne 2001), ==pages 351 à 355==. 
JSTOR affiche gratuitement un aperçu de la première page. En haut, le bandeau « Metaphors in Action », avec « Editor: Raymond Gozzi, Jr. », explique le titre METAPHORS IN ACTION vu dans Google : c'est le nom de la rubrique, pas le titre de l'article. 
Le titre vient juste en dessous et tient en un mot, **==DINOSAURS==**, qu'on écrit en minuscules comme l'exemple du format. En bas de l'aperçu, on retrouve la note de la capture mot pour mot, avec les mêmes coupures de mots (« Col-lege », « Me-dia ») et le numéro 351.
![[17D_JSTOR.webp|500]]


---
Je termine **38ᵉ**. Le challenge sortait à 5h30 et je n'étais pas disponible dans la nuit : je n'ai pu le commencer que le matin.
![[17D_Score.png|500]]
