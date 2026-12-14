---
title: 14 Décembre
tags:
  - ChallOsint
  - Osint
  - avis
  - Osint4fun
  - AdventOfOsint
order: 15
description: RETEX du challenge du 14 décembre de l'Advent Of Osint 2026 d'OSINT4Fun
---
> [!challmaker] OSINT-FR
## Énoncé
> Un avis laissé sur Internet peut parfois en révéler bien plus que ce que son auteur avait initialement prévu.
>
> Votre enquête commence avec Chantal, une cliente qui a laissé un avis particulièrement positif après une prestation dans un salon de coiffure situé en région parisienne.
>
> L'avis date de la fin de l'année 2021. Elle y explique notamment avoir été « bien accueillie comme toujours » et être ravie du résultat.
>
> Rien de bien inhabituel... en apparence.
>
> Mais une pièce jointe associée à cet avis pourrait bien contenir quelques informations supplémentaires permettant d'en apprendre davantage sur cette visite.
>
> À partir des informations publiquement accessibles, retrouvez les différents éléments permettant de reconstituer cette histoire.
>
> Vous devrez notamment identifier le prénom de la personne ayant réalisé la prestation, l'établissement bancaire associé au moyen de paiement, et la ville dans laquelle se trouve le salon.
>> *Format de réponse :* Vanessa BPGO Joué-lès-Tours

## Retex
L'énoncé donne des termes exactes de l'avis : « bien accueillie comme toujours ». Entre guillemets dans Google, avec le contexte (salon de coiffure, région parisienne), on trouve en premier résultat : un avis sur ==UnBonCoiffeur.fr== pour le salon ==Jacques Dessange de Mantes-la-Jolie==, publié le 27 décembre 2021 par chantal-mfz1s.
![[14D_Google.png|500]]

La page de l'avis donne deux des trois réponses. Le badge ==« Coiffé par Benedicte »== indique qui a réalisé la prestation, et l'encart du salon donne son adresse : 5 rue Henri Rivière, 78200 ==Mantes-la-Jolie==. Sous l'avis, on trouve aussi la pièce jointe dont parle l'énoncé.
![[14D_Avis.png|500]]

Cette pièce jointe est la photo d'un ==ticket de carte bancaire== : le paiement de 62 € fait le 22 décembre 2021 chez Jacques Dessange, à Mantes-la-Jolie. C'est là que l'avis en révèle plus que prévu : le ticket affiche le numéro de carte en entier. Pour la banque, deux lignes nous intéressent : ==BANQUE POPULAIRE== en en-tête, et le ==code banque 18707==.
![[14D_Ticket.webp|500]]

Une recherche Google « établissement Banque populaire 18707 » montre que ce code correspond à la ==Banque Populaire Val de France== (BPVF).
![[14D_Google_18707.webp|500]]
L'exemple du format, « BPGO », est le sigle de la Banque Populaire Grand Ouest, une autre banque populaire régionale. BPVF semblait donc logique. Pourtant, `Benedicte BPVF Mantes-la-Jolie` est refusé, et la version avec accent, `Bénédicte BPVF Mantes-la-Jolie`, aussi.

Le problème venait donc de la banque. Une recherche « code banque 18707 » fait ressortir, parmi les résultats, un document d'ECMA dont l'extrait associe ce code à la Banque Populaire Val de France et à ==BPCE==.
![[14D_Code_Banque.webp|500]]
Ce document est la [liste des banques de jedeclare.com](https://ressources.ecma-solutions.com/plezi_file/64e70a33d59cbc0732fe1a88/liste-banques-jedeclare.com.pdf). Sur la ligne du code 18707, la colonne « Groupe bancaire » indique ==BPCE==. C'était l'établissement attendu.
![[14D_Jedeclare.webp|500]]
Pour comprendre le piège, il faut savoir comment sont organisées les Banques Populaires :
- ==BPCE== (Banque Populaire Caisse d'Épargne) est le ==groupe bancaire==. Il est né en 2009 du rapprochement des Banques Populaires et des Caisses d'Épargne, et il chapeaute toutes ces banques.
- ==BPVF== (Banque Populaire Val de France) est l'une des ==Banques Populaires régionales== de ce groupe, avec son siège à Montigny-le-Bretonneux, dans les Yvelines, le département de Mantes-la-Jolie. Chaque banque régionale a son propre code banque : 18707 pour BPVF.
- La BPGO de l'exemple est une autre de ces banques régionales, voisine de BPVF dans le même groupe.

Le code 18707 du ticket mène donc à BPVF, mais l'énoncé attendait le groupe, BPCE.
La réponse est **==Benedicte BPCE Mantes-la-Jolie==**.

> [!tip] À retenir
> Sur un ticket de carte bancaire, l'en-tête et le code banque désignent la banque du commerçant. Or l'énoncé parle de la banque « associée au moyen de paiement », donc de la carte du client. Elle se lit sur les six premiers chiffres du numéro de carte, le ==BIN== (*Bank Identification Number*), qui identifie l'émetteur de la carte. On peut le vérifier sur [binlist.net](https://binlist.net), en n'entrant que ces six chiffres. Pour 4978 14, binlist.net renvoie une Visa Gold émise en France par ==BPCE== : on retombe sur la réponse attendue. Pour les cartes Banque Populaire et Caisse d'Épargne, ces bases ne donnent d'ailleurs en général que le groupe, pas la banque régionale.
> ![[14D_Binlist.png|500]]

---
Je termine **2ᵉ**. Mes deux réponses refusées avec BPVF m'ont coûté la première place.
![[14D_Score.png|500]]
