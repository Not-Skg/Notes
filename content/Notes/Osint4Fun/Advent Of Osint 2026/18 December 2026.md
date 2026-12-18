---
title: 18 Décembre
tags:
  - ChallOsint
  - Osint
  - streetview
  - Osint4fun
  - AdventOfOsint
order: 19
description: RETEX du challenge du 18 décembre de l'Advent Of Osint 2026 d'OSINT4Fun
---
> [!challmaker] OSINT-FR & OSINT4FUN
## Énoncé [1/2]
> **STICKERS IN PARIS**
>
> Dans le quartier parisien popularisé par cette chanson, nous pouvons identifier un lieu particulier grâce à cette autre chanson : 434.905.
> ![[18 December 2026.mp3]]
> **SOUS L'ŒIL DE GOOGLE**
>
> Depuis 2008, les voitures Google Street View sont passées à plusieurs reprises devant la devanture de ce lieu et en ont photographié chaque recoin. Le dernier passage remonte à avril 2026.
>
> Retrouvez le jour et l'heure (format HH:mm UTC+0) de cette capture.
>> *Format de réponse :* 02 12:45

## Retex [1/2]
L'audio joint est un vieil enregistrement chanté en arabe. On le passe dans [SongFinder](https://songfinder.gg), un site de reconnaissance musicale qui accepte les fichiers audio. Il reconnaît ==Salma Ya Salama (1920)==, de ==Sayed Darwish==, tiré de l'album *History of Arabic Song: Recordings 1920-1923*.
![[18D_SongFinder.webp|500]]

L'« autre chanson » n'a pas de titre, seulement un numéro : 434.905. On le tape tel quel dans Google : `434.905`. 
Tous les résultats parlent du même disque, de Discogs à eBay en passant par [Wikipédia](https://fr.wikipedia.org/wiki/Les_Mauvais_Garçons) : la référence ==Philips 434.905 BE== est le super 45 tours ==Les Mauvais Garçons== de Johnny Hallyday, sorti en 1964.
![[18D_Google_434905.webp|500]]

Reste le quartier « popularisé par cette chanson ». 
La [page Wikipédia de Salma Ya Salama](https://fr.wikipedia.org/wiki/Salma_Ya_Salama_(single)) explique que la chanson a été composée par Sayed Darwich en 1919, puis reprise en 1977 par ==Dalida== : son 45 tours s'est vendu à plus de 300 000 exemplaires en France.
![[18D_Wikipedia_Salma.webp|500]]

On cherche donc le quartier parisien lié à Dalida : `quartier populaire Dalida paris`. 
Le 1er résultat, [Wikipédia](https://fr.wikipedia.org/wiki/Place_Dalida), présente la place Dalida, « une place de ==Montmartre==, dans le 18e arrondissement de Paris ». Plus bas, le site officiel de la chanteuse a même une page « Dalida et Montmartre ».
![[18D_Google_Dalida.webp|500]]

On croise donc les deux chansons dans Google Maps : `les mauvais garçons montmarte`. 
Le 1er résultat est ==Le Petit Moulin==, au ==17 rue Tholozé==, « vin et amuse-bouches, petit restaurant convivial », dans le 18e arrondissement. Le 2e, le restaurant Les Mauvais Garçons, est un bouchon lyonnais du 4 rue des Mauvais Garçons, près des Halles : il est loin de Montmartre.
![[18D_Maps.webp|500]]

Sur Street View, la devanture du Petit Moulin fait l'angle de la rue Durantin, sous la plaque du 17 rue Tholozé. Au-dessus de la porte, l'enseigne porte le nom de la chanson : « ==DES MAUVAIS GARÇONS== ». La porte vitrée est couverte d'==autocollants==, les « stickers » du titre. 
En haut à gauche, Google Maps date le dernier passage : ==avr. 2026==.
![[18D_StreetView.webp|500]]

Google Maps n'affiche que le mois et l'année du passage. Pour avoir l'heure, on copie le lien du panorama dans [Street View Date Finder](https://streetviewdate.com/). 
Comme l'explique sa section « How it finds the exact second », l'outil interroge Google avec un filtre de date (« photoAge ») et resserre la fenêtre jusqu'à trouver la seconde où le panorama apparaît. 
Il affiche l'heure locale de la scène, « April 16, 2026 at 10:46:51 AM GMT+2 », et la ligne « UTC (ISO 8601) » donne `2026-04-16T08:46:51.000Z` : la capture a été prise le **==16==** avril 2026 à **==08:46==** UTC.
![[18D_StreetViewDate.png|500]]

## Énoncé [2/2]
> **LE PATRON OFFICIEUX**
>
> Ce bar fait aussi restaurant et sert une cuisine du terroir. Dans les avis, les clients remercient sans cesse un homme qu'ils présentent comme le patron... sans qu'il le soit forcément.
>
> Il a aussi une autre activité, qui attire des visiteurs venus du monde entier. En mai 2026, un participant à cette autre activité a publié en ligne la carte que le restaurant lui avait proposée.
>
> Quelle était la deuxième entrée sur cette carte ?
>> *Format de réponse :* onctueux pain d'épice

## Retex [2/2]
Dans la fiche Google Maps du Petit Moulin, on cherche `patron` dans les avis. Le mot revient sans cesse : « le patron lui propose directement des boissons adaptées », « le patron (et quel patron) en cuisine », « Le patron est très sympa ». 
Un avis lui donne un nom : « ==JP== le patron sait accueillir ses hôtes ». 
Au passage, la carte montre que la ==tombe de Dalida==, au cimetière de Montmartre, est à quelques rues du Petit Moulin.
![[18D_Avis.webp|500]]

L'avis l'appelle « JP ». En inversant les initiales, la recherche `"PJ" Montmartre` tombe sur lui. 
Les 4 premiers résultats, sur TripAdvisor, Viator, Instagram et Cookly, parlent de la même chose : la ==visite gastronomique de Montmartre du chef PJ==. Dans les images, la 1re photo montre la devanture du Petit Moulin. 
Une visite vendue sur des sites de réservation pour touristes : c'est l'autre activité, celle qui attire des visiteurs venus du monde entier.
![[18D_Google_PJ.webp|500]]

J'ai ensuite perdu du temps sur le 1er résultat, [TripAdvisor](https://www.tripadvisor.fr/AttractionProductReview-g187147-d27721348-Chef_PJ_s_Montmartre_Food_Tour-Paris_Ile_de_France.html). La visite y a 128 avis et 176 photos, et j'y ai cherché la carte de mai 2026 sans la trouver.
![[18D_TripAdvisor.webp|500]]

Même chose sur Google Maps. La visite y a sa propre fiche, « The Chef Tours », au ==17 rue Tholozé== : c'est l'adresse du Petit Moulin, et les deux repères se superposent sur la carte. Je n'ai pas trouvé la carte dans ses avis et ses photos non plus.
![[18D_ChefTours_Maps.webp|500]]

La carte était sur le 2e résultat, la [fiche Viator de la visite](https://www.viator.com/fr-FR/tours/Paris/Chef-PJs-Tour/d479-475435P1), « Par The Chef Tours ». Elle compte ==172 avis==, contre 128 sur TripAdvisor, et promet que « vous terminerez la visite par un festin ».
![[18D_Viator.webp|500]]

Plus bas, la section « Photos de voyageurs » s'ouvre sur une ardoise de menu. Juste en dessous, Viator précise que son total réunit les « avis et notes sur Viator et Tripadvisor » : d'où l'écart avec TripAdvisor, qui n'affiche pas les avis laissés sur Viator.
![[18D_Viator_Photos.webp|500]]

En cliquant sur l'ardoise, la galerie « Photos de voyageurs (167) » s'ouvre sur la photo 1/167. Elle a été publiée par ==BREANN_L== en ==mai 2026==, avec l'avis « Préparez-vous pour une journée incroyable ! ». 
Sous « Entrées », l'ardoise liste « Escargots : 6 pcs », puis « **==Soupe à l'Oignion==** », puis « Tarama à la truffe ».
![[18D_Viator_BREANN.webp|500]]


---
Je termine **18ᵉ**. 
Le challenge était sympa, et il m'a appris qu'on peut dater une image Street View bien plus précisément que le mois et l'année affichés par Google Maps : au jour, à l'heure, et même à la seconde près.
![[18D_Score.png|500]]
