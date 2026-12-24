---
title: 24 Décembre
tags:
  - ChallOsint
  - Osint
  - wayback
  - Osint4fun
  - AdventOfOsint
order: 25
description: RETEX du challenge du 24 décembre de l'Advent Of Osint 2026 d'OSINT4Fun
---
> [!challmaker] OSINT4FUN
## Énoncé [1/4]
> **FIESTA !**
>
> **MUSÉES ET ARTISTES**
>
> ![[24 December 2026.jpg|500]]
> Cette photo de Guzmán est étroitement liée à un musée, qui proposait début 2018 une exposition temporaire sur un homonyme.
>
> Quel était le nom de l'exposition temporaire visible fin mai 2015 ?
>> *Format de réponse :* Mode Intense

## Retex [1/4]
Dans un premier temps, une recherche inversée de la photo mène au site du [Museo Tamayo](https://www.museotamayo.org/coleccion/tamayo-junto-a-una-escultura-maya-2), à Mexico.
![[24D_Lens.webp|500]]

On y apprend que la photo s'appelle « Tamayo junto a una escultura maya » (Tamayo à côté d'une sculpture maya), et qu'elle a été prise en 1950 par ==Juan Guzmán==. L'homme de la photo est donc l'artiste ==Rufino Tamayo==.
![[24D_Museo_Tamayo.webp|500]]

J'ai donc cherché l'exposition dans ce musée, et j'ai proposé des résultats liés, mais tout est refusé.

Étant donné que rien ne passe, le problème vient sûrement du musée. En revenant sur la recherche inversée, on voit d'ailleurs un autre musée dans les résultats : le ==Museo de Arte Prehispánico de México Rufino Tamayo==, qui se trouve à Oaxaca. 
Il y a surtout un indice que je n'avais pas utilisé : l'==homonyme==. Le seul nom cité dans l'énoncé est Guzmán, donc on cherche un autre artiste qui s'appelle Guzmán. On croise les deux : `museo Rufino Tamayo Oaxaca exposición temporal Guzmán 2018`.
![[24D_Google_Guzman.webp|500]]

Le 1er résultat est le [site du musée](https://museotamayooaxaca.wixsite.com/museotamayooaxaca). Sur sa page d'accueil, on retrouve la photo de l'énoncé.
![[24D_Musee_Oaxaca.webp|500]]

Un peu plus bas, il annonce l'exposition temporaire « La vida de las imágenes », de ==Nicolás Guzmán==, visible jusqu'au ==5 avril 2018==. On a donc le bon musée et l'homonyme.
![[24D_Expo_Guzman.webp|500]]

Il ne reste plus qu'à ouvrir la page [Eventos](https://museotamayooaxaca.wixsite.com/museotamayooaxaca/eventos), qui liste les expositions passées. Une seule date de 2015 : « **==Alfa Vírginis==** », de Sonia Félix Cherit, le ==22 mai 2015==.
![[24D_Eventos.webp|500]]

## Énoncé [2/4]
> **DU COLLECTIF...**
>
> Hier soir le musée était sûrement fermé, mais la ville offrait bien mieux à admirer.
>
> Un « short » d'il y a 4 ans se termine par un homme de dos portant le tee-shirt d'un collectif.
>
> Quel est le nom de ce collectif ?
>> *Format de réponse :* Auto Universidad

## Retex [2/4]
Le musée est à Oaxaca et le challenge est sorti un 24 décembre, donc « hier soir » désigne le ==23 décembre==. La recherche `Oaxaca 23 décembre` donne tout de suite l'événement : la [Nuit des radis](https://fr.wikipedia.org/wiki/Nuit_des_radis), ou ==Noche de Rábanos==, un concours et une exposition en plein air.
![[24D_Google_Radis.png|500]]

Un « short », c'est une vidéo verticale de YouTube, et il y a 4 ans, on était en 2022. On cherche donc `noche de rabanos 2022` sur YouTube, avec le ==filtre « Shorts »==.
![[24D_YouTube.webp|500]]

Il ne reste plus qu'à regarder la fin des vidéos qui ont à peu près cette date. [Celle-ci](https://www.youtube.com/shorts/iNJCN2w1-oQ), encadrée au-dessus, a été mise en ligne le 24 décembre 2022, c'est pour ça que YouTube affiche encore « il y a 3 ans ». Elle se termine sur un homme de dos, et son tee-shirt porte le nom **==Vixi Escuela==**.
![[24D_Short.webp|400]]

## Énoncé [3/4]
> **... AUX PERSONNES**
>
> Des recherches sur ce collectif permettent d'identifier deux personnes, un homme et une femme, particulièrement impliqués.
>
>> **LES DEUX QUESTIONS RESTANTES PORTENT SUR DES PERSONNES RÉELLES :
>>
>> VOUS NE DEVEZ EN AUCUN CAS INTERAGIR AVEC CES PERSONNES, LEUR FAMILLE OU LEURS AMIS.**
>
> La femme est mexicaine et sportive accomplie.
>
> Quel est son nom complet, dans quelle petite localité est-elle née et quand (format AAAAMMJJ) ?
>> *Format de réponse :* Valentina Vega Villalobos San Cristóbal Verde 19920226

## Retex [3/4]

On commence par chercher le collectif : `Vixi Escuela`. C'est une ==école de vélo== d'Oaxaca, qui a une page [Facebook](https://www.facebook.com/VixiEscuelaOficial).
![[24D_Google_Vixi.png|500]]

Sur cette page, une publication du ==25 juillet 2023== fête l'anniversaire de deux membres, une femme et un homme : ==Lucy Arroyo== et ==Pascal Rastoul==.
![[24D_Anniversaire.webp|500]]

On cherche ensuite `"Lucy Arroyo" Vixi Escuela`. Parmi les résultats, un [article de NVI Noticias](https://www.nvinoticias.com/boxeo/deportes/lucy-arroyo-abrio-brecha-en-ciclismo-de-montana/88211) la présente comme une pionnière du VTT à Oaxaca, donc c'est bien notre sportive. Il donne son nom complet, **==Lucila Arroyo Lavariega==**, et le village d'où elle vient, Santa Maria Roalo. Pascal Rastoul apparaît lui aussi dans le comité du collectif.
![[24D_Journal.webp|600]]

La même recherche donne une [interview](https://reciclarseenlaciudad.com/en/lucy-arroyo/) dans laquelle elle dit être née à **==Santa María Roaló==**, cette fois avec les accents.

Pour la date, on revient à la publication d'anniversaire. Je me suis demandé si les nombres entre parenthèses n'étaient pas leur âge, mais c'est le ==jour== de leur anniversaire. Comme le texte dit « en este mes » (ce mois-ci), Lucy est née un **==22 juillet==**. 
Une autre publication le confirme : le ==23 juillet 2025==, le collectif écrit « Ayer festejamos el cumpleaños » (hier, nous avons fêté l'anniversaire).
![[24D_Anniversaire_2025.webp|500]]

Reste l'année. Dans son interview, elle parle d'une course vers 1994, quand elle avait environ 17 ans. J'en ai déduit ==1977==, puis ==1976==, et les deux sont refusés.

Je change donc d'approche : il suffit de trouver un endroit où son ==âge est donné à une date précise==, et un site de course peut très bien garder l'âge de ses participants. 
Un [article d'El Imparcial](https://imparcialoaxaca.mx/super-deportivo/destacan-ciclistas-oaxaquenos-en-el-maraton-popobike-2018/) d'==octobre 2018== la classe 5ᵉ du marathon Popobike, dans la catégorie « ==Femenil 30== ». D'après le [site de la course](https://popobike.com/carrera-2/), cette catégorie va de ==31 à 40 ans==. Elle est donc née en 1978 au plus tôt, ce qui explique les deux refus.
![[24D_Imparcial.webp|500]]

En plus, elle a un compte sur [Bikemap](https://www.bikemap.net/fr/u/lucysbike78/), un site de tracés vélo. La page ne donne pas sa date de naissance, mais l'adresse contient son pseudo : `lucysbike78`. Le ==78== fait penser à **==1978==**, et ça colle avec la course : elle aurait eu 40 ans, la limite de la catégorie.
![[24D_Bikemap.webp|500]]

## Énoncé [4/4]
> L'homme est un expatrié français qui a de la famille en France.
>
> Quelle fanfare et quelle artiste de rap son frère aurait-il pu écouter début mai 2010 ?
>> *Format de réponse :* [2 noms de groupe/artiste]

## Retex [4/4]
L'homme est donc ==Pascal Rastoul==. Il a donné une [interview](https://reciclarseenlaciudad.com/en/pascal-rastoul-2/) au même site que Lucy : il est né à ==Sorèze==, dans le Tarn, et il parle de son frère.
![[24D_Interview_Pascal.webp|500]]

Son profil [Facebook](https://www.facebook.com/pascal.rastoul) indique la même ville.
![[24D_Facebook_Pascal.webp|500]]

Dans l'onglet « À propos », la partie « Liens » donne plusieurs sites, dont un de ses anciens [blogs](https://traverseedesalpes.blogspot.com/2009/04/le-journal-de-la-traversee.html).
![[24D_Facebook_Liens.webp|500]]

C'est le journal d'une traversée des Alpes en 2009, et on y apprend que son frère s'appelle ==Olivier==.
![[24D_Blog.png|500]]

J'ai ensuite perdu du temps à chercher Olivier sur les réseaux, et je n'ai rien trouvé sur 2010.

Mais l'énoncé dit « ==aurait-il pu== écouter » : il n'y a donc pas besoin de savoir où il était, il faut trouver un festival près de Sorèze, début mai 2010. 
On cherche avec les éléments de l'énoncé, en ajoutant l'Aude, le département voisin : `festival mai 2010 Tarn Aude concerts rap fanfare`. Dans les vidéos, un résultat a la bonne date : ==Chapiteuf==, à Carcassonne, les ==7 et 8 mai 2010==.
![[24D_Google_Festival.webp|500]]

[Toulouseblog](https://www.toulouseblog.fr/chapiteuf-2010-a-carcassonne/) donne les horaires des concerts. J'y ai pris Rambalh pour la fanfare et ==Karimouche== pour l'artiste de rap, mais `Rambalh Karimouche` est refusé.
![[24D_Toulouseblog.webp|500]]

J'ai alors cru que ce n'était pas le bon festival, et j'en ai cherché un autre dans la presse locale de l'époque. 
Mais au bout d'un bon moment, je me suis mis à faire marche arrière et à chercher les programmes officiels.

Le site du festival, chapiteuf.com, n'est plus en ligne, mais la [Wayback Machine](https://web.archive.org/web/20100427143322/http://www.chapiteuf.com/) en garde une capture du ==27 avril 2010==, dix jours avant les concerts. Dans le menu, « Programme » ouvre un [PDF](https://web.archive.org/web/20100601101640/http://www.chapiteuf.com/chapiteuf10.pdf).
![[24D_Wayback.png|500]]

Sur la 1re page, en petit sous les têtes d'affiche, on trouve enfin une fanfare : « **==Les Lapins Superstars==** ». Le programme indique aussi que Castres, dans le Tarn, est à environ une heure de route : Olivier aurait donc bien pu y aller.
![[24D_Programme_1.webp|500]]

La 2e page donne les détails. Les Lapins Superstars sont une « Fanfare Funk Rock en déambulation », présente les deux soirs. Elle n'a pas d'horaire de concert, et Toulouseblog n'en parle pas. **==Karimouche==** est classée « Chanson Rap », le samedi à 18h. Et Rambalh, que j'avais pris pour la fanfare, est en fait un « Grand Bal de l'Aude ».
![[24D_Programme_2.webp|500]]

---
Je termine **9ᵉ**. Le challenge était sympa, mais contrairement aux premiers, je me suis un peu trop précipité et j'ai oublié les bases, à savoir ==vérifier les sources primaires==. Du coup, j'ai souvent perdu du temps en omettant des pistes. Mais ça fait un bon challenge de fin.
![[24D_Score.png|500]]
