---
title: 23 Décembre
tags:
  - ChallOsint
  - Osint
  - what3words
  - Osint4fun
  - AdventOfOsint
order: 24
description: RETEX du challenge du 23 décembre de l'Advent Of Osint 2026 d'OSINT4Fun
---
> [!challmaker] SOFIA SANTOS
## Énoncé
> Coordinates are not the only way to indicate a precise location; you can also use three words.
>
> When ordered correctly, the one word answers from Sofia's challenges will lead you to a street sign.
>
> What does the English text on the sign say?

## Retex
Indiquer un lieu précis avec trois mots, c'est le principe de [what3words](https://what3words.com). Ce site est très connu et on est habitué à en voir dans les CTF : il découpe le monde en carrés de 3 mètres, et chaque carré a sa propre adresse, faite de ==trois mots==.

La particularité de ce challenge, c'est qu'il fallait avoir fait les trois autres de Sofia Santos : chacun donne un des trois mots.
- ==forceful==, le [[15 December 2026|15 décembre]] ;
- ==dinosaurs==, le [[17 December 2026|17 décembre]] ;
- ==redundancy==, le [[19 December 2026|19 décembre]].

Reste à les mettre dans le bon ordre. Avec trois mots, il n'y a que ==six possibilités==, donc on peut toutes les tester dans la barre de recherche de what3words. Sous l'adresse, le site affiche une ville proche.

| Adresse                                                                               | Ville proche                      |
| ------------------------------------------------------------------------------------- | --------------------------------- |
| [forceful.dinosaurs.redundancy](https://what3words.com/forceful.dinosaurs.redundancy) | Halls Creek, Western Australia    |
| [dinosaurs.forceful.redundancy](https://what3words.com/dinosaurs.forceful.redundancy) | Tennant Creek, Northern Territory |
| [dinosaurs.redundancy.forceful](https://what3words.com/dinosaurs.redundancy.forceful) | Daly Waters, Northern Territory   |
| [redundancy.forceful.dinosaurs](https://what3words.com/redundancy.forceful.dinosaurs) | Kalumburu, Western Australia      |
| [redundancy.dinosaurs.forceful](https://what3words.com/redundancy.dinosaurs.forceful) | Charters Towers, Queensland       |
| [forceful.redundancy.dinosaurs](https://what3words.com/forceful.redundancy.dinosaurs) | aucune                            |

Les cinq premières adresses sont en Australie. 
La dernière, ==forceful.redundancy.dinosaurs==, est la seule sans ville proche. En l'ouvrant et en dézoomant un peu, on voit que le carré est au bord d'un carrefour, juste à côté du ==Christmas Island International Airport==, l'aéroport de l'île Christmas. Pour un 23 décembre, ça ne peut pas être un hasard.
![[23D_W3W_Christmas.webp|500]]

On ouvre donc [Street View](https://www.google.com/maps/@?api=1&map_action=pano&pano=loSAQzBwDDS4kzaILK6k6g&heading=150&pitch=-8&fov=60) à ce carrefour. À l'endroit du carré, au pied de trois mâts, un panneau souhaite la bienvenue sur l'île. Il est écrit en ==trois langues==, c'est pour ça que l'énoncé précise « the English text » : « **==Welcome to CHRISTMAS ISLAND==** ».
![[23D_StreetView.webp|500]]

---
Je termine **3ᵉ**. Ça fait du bien de faire des petits challenges comme ça, qui plus est quand ça nous fait replonger dans les précédents le temps de quelques secondes.
![[23D_Score.png|500]]
