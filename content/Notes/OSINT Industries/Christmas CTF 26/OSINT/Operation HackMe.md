---
title: Operation HackMe
tags:
  - ChallOsint
  - Osint
  - wigle
  - streetview
  - OsintIndustries
  - ChristmasCTF26
order: 11
description: RETEX du challenge "Operation HackMe" (OSINT, 100 pts) du Christmas CTF 2026 d'OSINT Industries
---
> [!challmaker] OSINT Industries
## Énoncé
>![[OICC_OH.webp|500]]
>
> **Rules**
> - Passive OSINT only
> - No interaction with people, places, or accounts
> - No authentication or recovery attempts
> - Reasoning and analysis only
>
> Do not publish any writeup before the end of the event (25/12/26).
>
> **Scenario**
> You are given this photo of a location. Somewhere here there is a Wi-Fi network called HackMe. Nobody has been able to find its password.
>
> **Starting Material**
> - Picture : wifi_location.png
>
> ![[OICC_OH_Photo.webp|500]]
>
> **Challenge Objective**
> Your task is to identify :
> 1. The password of the Wi-Fi using only open sources.
>
> Note : No intrusion, no hacking, no guessing, no contacting anyone. Just look closely and search.
>
>> *Flag submission format:* `OSINT{password}`
>> *Example (not the answer):* `OSINT{verystrongpwd123}`

## Retex
Avant de chercher le Wi-Fi, il faut savoir où la photo a été prise.

Plusieurs enseignes sont lisibles : **BEAUTY MILANIA**, **LaTS** et **FIZIOTERAPEITA PRAKSE**.

![[OICC_OH_Panneaux.webp]]

En les cherchant sur Google Maps, on tombe sur [Stāvā iela 21](https://www.google.com/maps/place/St%C4%81v%C4%81+iela+21,+Daugavpils,+LV-5422,+Latvia), à Daugavpils, en Lettonie. Dans la liste des commerces de l'immeuble, on retrouve bien **Beauty Milanija** et une kinésithérapeute, ce qui colle avec "Fizioterapeita prakse".

![[OICC_OH_Maps.webp]]

Street View permet de le confirmer : c'est la même colonnade, avec les mêmes commerces en bas, et on peut même voir le numéro **21** sur la façade.

![[OICC_OH_StreetView.webp]]

Maintenant que j'ai le lieu, il ne reste plus que le Wi-Fi, et c'est là que ça se complique.

Le premier réflexe est d'aller voir sur [WiGLE](https://wigle.net), qui répertorie les réseaux Wi-Fi captés par ses utilisateurs. Mais même en élargissant la recherche avec `%hackme%`, je n'ai aucun résultat dans le secteur.

![[OICC_OH_WiGLE.webp]]

J'ai aussi essayé WiFi Map : il y a bien deux réseaux verrouillés à côté de l'immeuble, mais la version web ne donne ni leur nom ni leur mot de passe.

Il me fallait donc une base qui contient aussi les mots de passe. C'est le cas de **3WiFi**, dont il existe plusieurs miroirs. Sur l'un d'eux, `wifi.itshka.rv.ua`, je retrouve enfin HackMe, pile au bon endroit ! Sauf que le mot de passe est réservé aux membres, et que l'accès est payant.

![[OICC_OH_Itshka.webp]]

C'est sur cette dernière étape que j'ai perdu le plus de temps. `3wifi.app` et son bot Telegram demandent eux aussi une invitation payante, et le site d'origine, `3wifi.stascorp.com`, n'existe plus.

J'ai fini par trouver `3wifi.dev`, un miroir gratuit et sans compte. En cherchant `HackMe` et en limitant la zone à Daugavpils, il n'y a qu'un seul résultat, avec le mot de passe en clair :

![[OICC_OH_3wifi.webp]]

Le flag était donc : **==OSINT{Alipa777Buga}==**

>[!tip] À retenir
> WiGLE et WiFi Map servent surtout à localiser un réseau. Pour un mot de passe, il faut plutôt chercher du côté de 3WiFi et de ses miroirs : si l'un d'eux est payant, un autre ne l'est peut-être pas.

---
Je termine **13ᵉ** sur ce challenge, sur 16 résolutions au moment de ma capture. Il était très sympa, même si j'ai passé vraiment beaucoup de temps sur la dernière étape.
![[OICC_OH_Score.webp|400]]
