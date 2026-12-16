---
title: 13 Décembre
tags:
  - ChallOsint
  - Osint
  - googlelens
  - imint
  - Osint4fun
  - AdventOfOsint
order: 14
description: RETEX du challenge du 13 décembre de l'Advent Of Osint 2026 d'OSINT4Fun
---
> [!challmaker] Oscar Zulu
## Énoncé
> En traitant de vieilles archives, des chercheurs de l'institut IGN ont trouvé la trace du traîneau du Père Noël qui aurait été pris en photo pendant ses vacances de juin 1980 dans le Sud de la France.
>
> Placez sur la carte la position du traineau.
>
> ![[13 December 2026.jpg|500]]
>> *Format de réponse :* 48.858259, 2.294505
>> *Précision attendue :* 20 m

## Retex
La photo est une vue aérienne verticale en noir et blanc, comme celles que l'IGN prend depuis des décennies pour cartographier la France. On y voit un grand port : des portiques, des porte-conteneurs à quai, des rangées de conteneurs, et une digue en forme de crochet qui avance dans la mer.

Pour savoir de quel port il s'agit, on passe par ==Google Lens==. Le fichier est trop lourd pour lui être envoyé directement, alors on lui donne une capture d'écran de la photo. On ajoute aussi l'indice de l'énoncé, « Sud de la France », dans la recherche. L'aperçu IA reconnaît alors les bassins ouest du ==Grand Port Maritime de Marseille==, à ==Fos-sur-Mer==, avec son terminal à conteneurs.
![[13D_Lens.webp|500]]

Reste à trouver le traîneau. L'image fait ==12 654 × 11 216 pixels== pour 36 Mo : un fichier aussi lourd n'a d'intérêt que si l'on doit pouvoir zoomer sans perdre de détails. Le challenge est donc une sorte de « Où est Charlie ? », et il faut parcourir la photo en zoomant un peu partout. En longeant le bord de l'eau, on finit par repérer quelque chose d'inhabituel au bout de la digue en crochet.
![[13D_Zoom_1.webp|500]]
![[13D_Zoom_2.webp|500]]
En zoomant au maximum, pas de doute : c'est bien le ==traîneau du Père Noël==, posé sur la digue.
![[13D_Zoom_3.png|500]]

Il ne reste qu'à retrouver ce même endroit sur ==Google Maps==, en vue satellite. Le port s'est beaucoup agrandi depuis la photo, mais le terminal à conteneurs et la digue en crochet à son extrémité sont toujours reconnaissables.
![[13D_Comparaison.webp|500]]
En zoomant sur la digue, un clic droit à l'emplacement du traîneau donne ses coordonnées. Avec une précision attendue de 20 m, il suffit de cliquer au bon endroit de la digue : la capture donne 43.399614, 4.860032, à quelques mètres de la réponse que j'ai soumise.
![[13D_Maps.webp|500]]
La réponse est **==43.399543896, 4.860002360==**.

---
Je termine **3ᵉ**. C'est mon challenge préféré de ce calendrier de l'Avent pour l'instant.
![[13D_Score.png|500]]
