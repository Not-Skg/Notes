---
title: 16 Décembre
tags:
  - ChallOsint
  - Osint
  - geologie
  - Osint4fun
  - AdventOfOsint
order: 17
description: RETEX du challenge du 16 décembre de l'Advent Of Osint 2026 d'OSINT4Fun
---
> [!challmaker] Oscar Zulu
## Énoncé
> Cette année, le père Noël a eu du retard dans son voyage d'essai préparant la tournée 2026. Il refuse d'expliquer ce retard, prétextant que c'est lui le chef après tout, et qu'il n'a pas à donner d'explication à des simples elfes ou lutins.
>
> Le boss oubliant bien vite qu'une entreprise ne performe que grâce à sa main d'oeuvre, l'USEL (Union Syndicale des Elfes et Lutins) décide de révéler les lieux secrets fréquentés par le Père Noël sur son temps de travail. Les techniciens du CATAPAR (Centre Aéronautique des Traineaux à Propulsion à Rennes) ont récolté du sable collé au patin arrière gauche du traîneau et l'ont fait analyser.
>
> ```
> LABORATOIRE CENTRAL DES ELFES / ANALYSE ÉCHANTILLON PN-2512
>
> Prélèvement : résidu sur patin arrière gauche, traîneau immatriculé RUDOLPH-1
>
> Granulométrie : sable fin à moyen, médiane 0,25 mm, bien trié
> Couleur : blanc crème
>
> Fluorescence X (% massique) :
> CaO 45,5 | SiO2 12,3 | Al2O3 2,9 | Na2O 1,2 | MgO 0,9
> Fe2O3 0,8 | K2O 0,5 | TiO2 0,12 | P2O5 0,08 | MnO 0,02
> Perte au feu 35,7 | Total 100,0
> Traces : Sr 1 650 ppm, Cl élevé
>
> Diffraction X : aragonite (dominante), calcite magnésienne,
> quartz, plagioclase, hornblende et biotite en traces
>
> Loupe binoculaire : fragments coquilliers dominés par
> Cerastoderma edule (coque commune), plaques de balanes,
> absence de coraux et de foraminifères tropicaux
>
> GC-MS : traces multiples et récurrentes de Jet A
> ```
>
> Pourrez-vous trouver le nom du lieu où s'est posé le père Noël ?
>> *Format de réponse :* Baden York

## Retex
L'analyse a l'air très technique, mais trois lignes suffisent pour démarrer :
- la loupe binoculaire trouve surtout des fragments de coquilles de ==coques== (*Cerastoderma edule*), sans coraux ni foraminifères tropicaux : c'est un sable de coquillages, qui ne vient pas des tropiques ;
- le sable est ==blanc crème== ;
- le GC-MS trouve des « traces multiples et récurrentes de ==Jet A== ».

Que fait du Jet A dans du sable ? Une recherche Google sur `Jet A` répond : c'est un ==carburant aviation de type kérosène==. [Le Figaro](https://www.lefigaro.fr/conjoncture/kerosene-qu-est-ce-que-le-jet-a-ce-carburant-americain-que-l-ue-envisage-d-utiliser-20260508) le présente comme un kérosène, et [TotalEnergies](https://aviation.totalenergies.com/fr/carburants-et-services-aviation/carburant-aviation/jet-a1) précise que ce type de carburant sert aux aéronefs à réacteurs. Si on en retrouve des traces récurrentes dans le sable, c'est que des avions s'y posent régulièrement. Le Père Noël s'est donc posé sur une ==plage qui sert de piste d'atterrissage==.
![[16D_Google_JetA.webp|500]]

On cherche maintenant une plage de coques où se posent des avions. En français, `plage coques piste atterrissage avion` donne bien des plages liées à des avions : Saint-Martin aux Antilles, et une ==île d'Écosse== qui, selon [Capital](https://www.capital.fr/conso/decouvrez-en-video-le-seul-aeroport-a-etre-situe-sur-une-plage-1373818), est le seul endroit au monde où une plage sert de piste d'atterrissage. Mais aucun de ces résultats ne parle de coques.
![[16D_Google_Plage_FR.webp|500]]

Puisqu'une de ces plages est en Écosse, on refait la recherche en anglais : `beach runway cockles` (« plage, piste, coques »). Cette fois, les cinq premiers résultats parlent tous de la même plage : ==Traigh Mhor==, sur l'île de ==Barra==, en Écosse. [TripSCOT](https://tripscot.co.uk/beaches/traigh-mhor-barra) la décrit comme une « vaste plage blanche de coquilles de coques » qui sert de piste aux vols de Loganair depuis Glasgow. [Undiscovered Scotland](https://www.undiscoveredscotland.co.uk/barra/airport/index.html) précise qu'elle était surtout connue pour ses coques jusqu'à ce que les avions commencent à s'y poser, le 14 juin 1933. Le premier résultat, une [publication Facebook de Pawprints Wales](https://www.facebook.com/PawprintsAcrossWales/posts/did-you-know-that-the-cockle-strand-traigh-mh%C3%B2r-on-barra-is-the-only-place-in-th/122296573766189865/), rappelle que c'est le seul aéroport au monde où des vols réguliers atterrissent sur une plage.
![[16D_Google_Plage_EN.webp|500]]

Pour vérifier, on cherche le nom de la plage avec les mots de l'analyse, en anglais : `Traigh Mhor creamy white shell sand` (« sable coquillier blanc crème »). Une page du Scottish Geology Trust, « [Eoligarry, Barra, Western Isles](https://geoguide.scottishgeologytrust.org/p/gcr28/gcr28_eoligarry) », décrit Tràigh Mhór comme « une vaste plage ==blanc crème== de sable coquillier ».
![[16D_Google_Sable.webp|500]]

Sur cette page, on retrouve tout l'échantillon : « une vaste plage ==blanc crème== de sable coquillier », connue pour ses ==coques== et pour sa « spectaculaire ==piste d'atterrissage== ». Plus bas, les grains de sable mesurent en moyenne ==0,3 mm en haut de la plage et 0,2 mm en bas== : la médiane de 0,25 mm de l'analyse est entre les deux.
![[16D_GeoGuide_Traigh_Mhor.webp|500]]

Reste l'orthographe, car les accents changent d'un site à l'autre : Traigh Mhor, Tràigh Mhór, Tràigh Mhòr… La recherche `Traigh Mhor Barra Wikipédia` donne l'[article de Wikipédia en anglais](https://en.wikipedia.org/wiki/Traigh_Mh%C3%B2r) : « Tràigh Mhòr », littéralement « grande plage » en gaélique écossais.
![[16D_Google_Wikipedia.webp|500]]

J'ai soumis le nom avec les accents de Wikipédia : la réponse est **==Tràigh Mhòr==**.

> [!tip] À retenir
> Quand une recherche en français ne fait pas ressortir l'élément clé (ici, les coques), il faut la refaire dans la langue du pays concerné.

---
Je termine **42ᵉ**. Le challenge sortait à 4h30 et je n'étais pas disponible dans la nuit : je n'ai pu le commencer que le matin.
![[16D_Score.png|500]]
