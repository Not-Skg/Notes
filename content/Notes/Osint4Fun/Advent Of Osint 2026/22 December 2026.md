---
title: 22 Décembre
tags:
  - ChallOsint
  - Osint
  - youtube
  - Osint4fun
  - AdventOfOsint
order: 23
description: RETEX du challenge du 22 décembre de l'Advent Of Osint 2026 d'OSINT4Fun
---
> [!challmaker] LES BRHACKEUSES
## Énoncé
> **HAVE GUN, WILL TRAVEL**
>
> En parcourant de vieux souvenirs sur mon téléphone, je suis tombée sur cette photo que j'avais prise lors d'une visite d'un sous-marin de l'US Navy...
> ![[22 December 2026.jpg|500]]
> Je ne me rappelle plus où exactement. Je me souviens toutefois qu'un incident est intervenu dans ce sous-marin dans la salle des sonars lors de la première plongée à l'immersion d'essai. La réparation ingénieuse de cet incident a donné lieu à une plaque commémorative.
>
> Aidez-moi à me rafraîchir la mémoire en me donnant les éléments suivants :
> - Dans quel sous-marin se trouve cette affiche ?
> - Quel est le nom de la salle qui se trouve juste en face de l'affiche ?
> - Qu'est-il écrit sur la plaque commémorative ?
>
>> *Format de réponse :* USS Portman Sick bay Dream big explore far stay curious

## Retex
L'affiche est une consigne sur les appareils respiratoires à oxygène (« Oxygen Breathing Apparatus »), tirée d'un manuel de la Navy comme on peut le voir en bas à gauche de l'affiche. Elle ne dit pas dans quel sous-marin elle se trouve. 
L'énoncé, par contre, donne plusieurs indices : il parle d'un ==incident dans la salle des sonars==, pendant la ==première plongée à l'immersion d'essai==, et d'une réparation qui a donné lieu à une ==plaque commémorative==.

On traduit donc ces éléments en anglais et on les cherche dans Google : `submarine "sonar room" leak first test depth dive repair plaque`. 

Les trois premiers résultats parlent du même sous-marin, l'==USS Growler==.
![[22D_Google_Incident.png|500]]

La [page de navysite.de](https://www.navysite.de/ssg/ssg577.htm) raconte le même incident que l'énoncé : en novembre 1958, pendant sa « ==first test-depth dive== », le Growler « experienced flooding in her ==sonar room== » (de l'eau est entrée dans sa salle des sonars). 
Il est aujourd'hui ouvert au public à l'Intrepid Museum, à New York : c'est donc sur l'**==USS Growler==** que la photo a été prise.
![[22D_Navysite.webp|500]]

Reste à trouver la plaque. [Google Arts & Culture](https://artsandculture.google.com/) permet de chercher directement dans les collections des musées, avec la loupe en haut à droite.
![[22D_Arts_Culture_Accueil.webp|500]]

La recherche [`Growler plaque`](https://artsandculture.google.com/search?q=Growler%20plaque) ne donne qu'un seul objet, qui vient justement de l'Intrepid Museum. 
[Sa fiche](https://artsandculture.google.com/asset/most-inexpensive-conversion-plaque/BgEN6J5B2ai3Pg) explique la réparation ingénieuse : l'équipage a bouché le trou avec « ==two nickels and a rubber gasket== », deux pièces de 5 cents et un joint en caoutchouc. Les deux pièces sont fixées sur la plaque, au-dessus du texte « ==THE MOST INEXPENSIVE CONVERSION IN THE HISTORY OF THE U.S.NAVY== » (la conversion la moins chère de l'histoire de l'US Navy).
![[22D_Arts_Culture.webp|500]]

Il faut maintenant savoir où se trouve l'affiche à bord. Comme le sous-marin se visite, on trouve sur YouTube beaucoup de vidéos tournées à l'intérieur. 
Dans [celle-ci](https://www.youtube.com/watch?v=FJGcW_tXwFo&t=290s), filmée en juillet 2026, une affiche apparaît à ==4:50==, à droite du couloir, au fond d'un renfoncement.
![[22D_Affiche.webp|500]]

En la mettant à côté de la photo de l'énoncé, on voit que c'est bien ==la même affiche== : le titre est en rouge, les blocs de texte sont disposés pareil, il y a une vis à chaque coin, et on retrouve la même poignée ronde à gauche, sur une porte en métal.
![[22D_Affiches_Comparaison.webp|500]]

La caméra se tourne ensuite de l'autre côté du couloir. À ==5:01==, elle est devant une pièce remplie d'appareils, avec un panneau à l'entrée : **==Sonar room==**. La salle en face de l'affiche est donc celle de l'incident.
![[22D_Sonar_Room.webp|500]]

On a donc les trois éléments. J'ai d'abord proposé le texte gravé sur la plaque : `USS Growler Sonar room The most inexpensive conversion in the history of the US Navy`, mais c'est refusé. 
J'ai ensuite essayé avec le texte tel que l'écrit la fiche de Google Arts & Culture, `USS Growler Sonar room Most Inexpensive Conversion in the History of the U.S. Navy` : refusé aussi.

Étant donné que le sous-marin et la salle collent avec l'énoncé, le problème vient sûrement du texte de la plaque. 
Je change donc d'approche et je cherche d'où vient l'anecdote, en reprenant les mots de l'énoncé avec le nom du sous-marin : `USS Growler "first test depth dive" "sonar room" plaque`. 
Il ne reste que deux résultats : navysite.de, que j'ai déjà lu, et « ==A Short History of the USS Growler== », qui était déjà dans les résultats de la première recherche.
![[22D_Google_Recit.png|500]]

Cette [page](http://www.wa3key.com/stumpf.html) est un extrait du livre *Regulus: The Forgotten Weapon*, de David K. Stumpf. Elle raconte l'incident avec les mots de l'énoncé, « the ==first test depth dive== », puis la réparation avec les deux pièces. 
Mais elle ne donne pas le même texte pour la plaque. D'après le livre, le bouchon a été retiré au chantier naval, puis monté sur une plaque avec l'inscription « **==The Cheapest Repair in Shipyard History==** » (la réparation la moins chère de l'histoire du chantier naval).
![[22D_Stumpf.webp|500]]

L'autre méthode, donnée par l'autrice du challenge dans son explication, était de passer par une [visite guidée du Growler](https://www.youtube.com/watch?v=OmUy7gktfu0&t=2343s) filmée en direct. Le guide raconte l'anecdote à partir de 39:03, et à ==39:52==, il cite la même phrase.
![[22D_Visite_Guidee.webp|500]]

L'autrice précise aussi que le titre du challenge était un indice : « Have gun, will travel » a été détourné en « ==Have missile, will travel== », la devise du Growler telle que la disait l'équipage. L'Intrepid Museum la cite dans [une publication Facebook](https://www.facebook.com/IntrepidMuseum/photos/our-submarine-the-former-uss-growler-ssg-577-celebrates-its-63rd-commissioning-a/10160038414737642/).
![[22D_Facebook_Devise.webp|500]]

---
Je termine **19ᵉ**. Le challenge était sympa.
![[22D_Score.png|500]]
