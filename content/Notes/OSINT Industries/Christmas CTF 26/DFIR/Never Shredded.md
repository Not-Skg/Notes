---
title: Never Shredded
tags:
  - ChallOsint
  - Osint
  - DFIR
  - photorec
  - OsintIndustries
  - ChristmasCTF26
order: 2
description: RETEX du challenge "Never Shredded" (DFIR, 50 pts) du Christmas CTF 2026 d'OSINT Industries
---
> [!challmaker] OSINT Industries
## Énoncé
>![[OICC_NS.webp|500]]
>
> **Rules**
> - Passive OSINT only
> - No interaction with people, places, or accounts
> - No authentication or recovery attempts
> - Reasoning and analysis only
>
> **Scenario**
> On 20 November 2026 at 06:00, investigators raided the apartment of a man suspected of breaching a health insurer's customer portal and selling the stolen data online. The suspect was arrested on site.
> His laptop was found powered off. Before the raid, the suspect apparently realised what was coming and wiped his drive. He seemed confident: during questioning he said "you won't find anything."
> The forensic lab made a bit-for-bit copy of the laptop's Linux partition. You've been given that image.
>
> **Starting Material**
> - `evidence_laptop.img`
>
> **Challenge Objective**
> Your task is to find the proof that the suspect had access to the victim's systems. The suspect's buyers were sent this proof before they paid. Once you find it, you will notice what you need to submit as a flag.
>
>> *Flag format:* `OSINT{flag}`
>> *Example (not the answer):* `OSINT{fl4g3d_4nd_s0lv3d}`

## Retex
On nous donne une image de la partition Linux du suspect, qui affirme qu'on ne trouvera rien. Le titre du challenge met déjà sur la voie : reste à voir ce qu'il a vraiment effacé.

On commence par identifier l'image :
```bash
file evidence_laptop.img
```
![[OICC_NS_Identification.webp]]
C'est une partition ext4, que `7z` sait ouvrir comme une archive. On liste son contenu :
```bash
7z l evidence_laptop.img
```
![[OICC_NS_Liste.webp|600]]
On y trouve un utilisateur `mathis` et, à première vue, rien de compromettant : des factures, une recette de carbonara, un CV, des photos. On note quand même que l'ordinateur a été éteint le 20 novembre à 05h47, treize minutes avant la perquisition.

On extrait le tout :
```bash
7z x evidence_laptop.img -oextrait
```
![[OICC_NS_Extraction.webp|600]]
L'historique Firefox est bien plus bavard que le reste :
```bash
sqlite3 extrait/home/mathis/.mozilla/firefox/k2m9x0de.default-esr/places.sqlite "select url from moz_places"
```
![[OICC_NS_Firefox.webp]]
Il a cherché comment vider une table avec `sqlmap`, comment mettre un mot de passe sur un zip, à quelle heure la police peut perquisitionner, puis comment effacer un disque, jusqu'à ==shred takes too long==. S'il a trouvé `shred` trop long, les fichiers supprimés sont sûrement encore là.

Un fichier supprimé avec `rm` disparaît de l'arborescence, mais son contenu reste sur le disque tant que rien n'a été écrit par-dessus. On lance donc PhotoRec, qui récupère les fichiers à partir de leur contenu :
```bash
photorec evidence_laptop.img
```
![[OICC_NS_PhotoRec.webp]]
Il ressort notamment un zip, `f0017192_proof.zip`, qui n'apparaissait nulle part dans la liste. Les images, elles, ne sont que des rectangles de couleur.
![[OICC_NS_Photo.webp|300]]
On lit ensuite les fichiers texte :
```bash
cat recup_dir.1/*.txt
```
![[OICC_NS_Textes.webp|600]]
On y trouve trois choses : son historique bash, son annonce de vente et `auth.log`.

L'historique raconte toute l'affaire. Le 15 novembre, il exploite avec `sqlmap` le portail `extranet.orvalis-health.com` et vide la table `members`, puis il en tire un échantillon. Le 16 novembre, il crée l'archive avec le mot de passe écrit en clair dans la commande :
```bash
zip -P 'Nyx#Orv4l1s-2611' proof_of_access.zip proof.txt sample.csv
```
Les lignes `#17…` sont des dates au format Unix, que l'on convertit avec `date -r 1794868600`.

L'annonce propose la base de 48 213 membres pour 0,35 BTC, avec la mention `sample + proof of access available (zip, pw via DM)`. C'est donc bien ce zip qui était envoyé aux acheteurs avant paiement.

On liste son contenu, puis on l'ouvre avec le mot de passe :
```bash
unzip -l recup_dir.1/*.zip
unzip recup_dir.1/*.zip -d preuve
cat preuve/proof.txt
```
![[OICC_NS_Flag.webp|500]]
Le flag est donc **==OSINT{n0th1ng_1s_3v3r_r34lly_d3l3t3d}==**.

L'archive contient aussi `sample.csv`, l'échantillon des données volées :
![[OICC_NS_Sample.webp|500]]

>[!tip] À retenir
> `rm` n'efface pas le contenu d'un fichier. Et un mot de passe tapé dans une commande reste dans l'historique du shell.

---
Je termine **7ᵉ** sur ce challenge, qui compte 70 résolutions au moment de ma capture. Il était vraiment sympa pour un premier challenge, et la DFIR ça change un peu !
![[OICC_NS_Score.webp|400]]

