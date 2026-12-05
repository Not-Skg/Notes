---
title: 4 Décembre
tags:
  - ChallOsint
  - Osint
  - morse
  - Osint4fun
  - AdventOfOsint
order: 5
description: RETEX du challenge du 4 décembre de l'Advent Of Osint 2026 d'OSINT4Fun
---
> [!challmaker] ONARP
## Énoncé
> **FRANCHIR OU MOURIR**
>
> Un message vous parvient par un canal totalement improbable, que l'on croyait révolu.
> ![[4 December 2026.wav]]
> Déchiffrez l'audio, identifiez son expéditeur, puis remontez le fil de cette histoire. Il n'était pas seul là où il se trouvait.
> Quel est le nom de la mascotte, peu connue, de la garnison ?
>> *Format de réponse :* laposa

## Retex
L'audio est une suite de bips courts et longs : c'est du ==Morse==. On le voit bien en affichant la forme d'onde (ici les 6 premières secondes) :
![[4D_Morse.png|500]]
Un bip court, c'est un point, un bip long (trois fois plus long), c'est un trait. Les silences séparent les signes, les lettres et les mots. On peut décoder à la main, ou envoyer le fichier dans le [décodeur audio de morsecode.world](https://morsecode.world/international/decoder/audio-decoder-adaptive.html) avec le bouton « Upload » :
![[4D_Decodeur.png|500]]
On obtient :
> NOUS TENONS TOUJOURS MAIS NOUS SUBISSONS UNE ATTAQUE PAR LES GAZ ET LES FUMEES DANGEREUSES STOP IL Y A URGENCE A NOUS DEGAGER

En cherchant cette phrase, on tombe sur le dernier message du ==commandant Raynal==, envoyé depuis le ==fort de Vaux==, à Verdun, le 4 juin 1916. Le canal improbable, c'est le pigeon voyageur : le message a été porté par ==Vaillant==, le dernier pigeon du fort.
![[4D_Raynal.png|500]]
*Source : [Wikipédia, Sylvain Eugène Raynal](https://fr.wikipedia.org/wiki/Sylvain_Eug%C3%A8ne_Raynal)*

Vaillant est la mascotte connue de cette histoire, mais l'énoncé demande celle qui est peu connue. L'article Wikipédia du [fort de Vaux](https://fr.wikipedia.org/wiki/Fort_de_Vaux) nous apprend que Raynal avait avec lui plus de 500 hommes, quatre pigeons et un cocker, ==Quiqui==, qui appartenait à l'un des sapeurs.
![[4D_Quiqui.png|500]]
La réponse est donc **==quiqui==** (de son vrai nom Marquis, d'après [ce blog](http://varoquaux-1916-2016.blogspot.com/2016/06/quiqui-un-brave-chien.html)).

---
Je termine **13ᵉ**. J'ai flag en à peine 4 minutes et je pensais être dans les premiers, mais d'autres avaient été encore plus rapides.
![[4D_Score.png|500]]
