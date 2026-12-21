---
title: 21 Décembre
tags:
  - ChallOsint
  - Osint
  - easteregg
  - Osint4fun
  - AdventOfOsint
order: 22
description: RETEX du challenge du 21 décembre de l'Advent Of Osint 2026 d'OSINT4Fun
---
> [!challmaker] OSINT4FUN
## Énoncé
> ![[21 December 2026.gif|500]]
>> *Format de réponse :* [Phrase en anglais]

## Retex
L'énoncé ne pose aucune question : il n'y a que le GIF et le format de réponse, une phrase en anglais.

Je reconnais tout de suite ==GTA San Andreas== et son héros, CJ. Pour le vérifier, on cherche des images du jeu dans Google : `gta san andreas cj gameplay`. 
On retrouve le même personnage en débardeur blanc et en jean, avec la même mini-carte ronde en bas à gauche.
![[21D_Google_GTA.webp|500]]

Le GIF passe d'une image à l'autre en fondu. Au début, la voiture derrière CJ est en feu et il n'a plus un dollar (==$00000000==). 
À la fin, la voiture est comme neuve, CJ a ==$00250000== et deux barres pleines s'affichent à côté de son poing, une blanche et une rouge.
![[21D_Avant_Apres.webp|500]]

Gagner 250 000 dollars d'un coup, avec une voiture réparée, ça ressemble à un code de triche. On cherche donc ces effets dans Google : `GTA San Andreas cheat health armor 250000`. 
Les résultats donnent tous le même code, ==HESOYAM==. 
![[21D_Google_HESOYAM.webp|500]]

Comme il n'y avait pas de question, j'ai d'abord pensé qu'il fallait donner le code ou ce que dit CJ à ce moment-là. J'ai proposé HESOYAM, puis des phrases autour du code et de la scène (« Cheat activated », « Ah shit, here we go again »…) : tout est refusé.

Ça me fait alors repenser au [[17 December|challenge du 17 décembre]] de l'an dernier, où il y avait aussi un code de triche à taper sur la page du challenge : le Konami code. 
Je tape donc ==HESOYAM== directement sur la page du challenge, et une question apparaît par-dessus le GIF : « ==Quelle est la question rhétorique dont la réponse devrait être 'Obviously yes' ?== »
![[21D_Question.webp|500]]

Reste à trouver la question rhétorique de GTA San Andreas dont la réponse est « Obviously yes » : `GTA San Andreas Obviously yes to a rethoric question`.
![[21D_Google_Question.webp|500]]

Le 1er résultat est un [fil Reddit de r/GTASA](https://www.reddit.com/r/GTASA/comments/1khwtyt/new_pope_announced_which_brings_the_question/). Dans les commentaires, on apprend que c'est une réplique de CJ, quand « ==Cesar asked CJ if he wanted to participate in an illegal street race== » (Cesar a demandé à CJ s'il voulait participer à une course de rue illégale). 
Elle mélange deux expressions, « ==Is the Pope Catholic?== » (est-ce que le pape est catholique ?) et « ==Does a bear shit in the woods?== » (est-ce qu'un ours fait ses besoins dans les bois ?), des questions rhétoriques qu'on pose quand la réponse est un « Yes » évident.
![[21D_Reddit.webp|500]]

Plus bas, [l'article de ScreenRant](https://screenrant.com/grand-theft-auto-san-andreas-funniest-quotes-cj/) sur les répliques les plus drôles de CJ donne la phrase dans une de ses parties : « ==Does The Pope S--- In The Woods?== ». 
CJ utilise cette question rhétorique plusieurs fois dans le jeu (« He uses this rhetorical question several times throughout San Andreas »), et « The obvious answer to both questions is "Yes" » : la réponse évidente aux deux questions est « oui ».
![[21D_ScreenRant.webp|500]]

ScreenRant censure le gros mot, mais on le déduit de l'expression d'origine, écrite en entier sur Reddit (« Does a bear shit in the woods? ») : **==Does the Pope shit in the woods?==**

---
Je termine **14ᵉ**. Le challenge était sympa, mais j'ai été un peu long à la détente pour comprendre qu'il était du même style que le Konami code de l'an dernier.
![[21D_Score.png|500]]
