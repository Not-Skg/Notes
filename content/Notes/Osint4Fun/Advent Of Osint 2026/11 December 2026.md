---
title: 11 Décembre
tags:
  - ChallOsint
  - Osint
  - googlelens
  - instagram
  - Osint4fun
  - AdventOfOsint
order: 12
description: RETEX du challenge du 11 décembre de l'Advent Of Osint 2026 d'OSINT4Fun
---
> [!challmaker] OSINT4FUN
## Énoncé
> **JOURNAL #2**
>
> Me voilà arrivé à destination. Dire que j'étais encore à Nantes ce matin.
> Je dois retrouver l'un des fondateurs sur le campus, la route n'est pas très bonne et il fait très chaud.
> Je ne suis pas loin de l'hôtel, retour rapide pour une petite douche, j'en profite pour m'arrêter à la NSIA en face.
> L'hôtel est vraiment très beau, j'ai une petite pensée pour les copains en découvrant la mascotte de l'entrée.
> ![[11 December 2026.jpg|500]]
> Sur l'Instagram de l'hôtel, quel compte a posté une photo de la mascotte fin juillet 2026 ?
>> *Format de réponse :* enigmas

## Retex
C'est la suite du [[01 December 2026|JOURNAL #1]] : on a pris le vol Nantes → Dakar, et on est maintenant au Sénégal.

Sur la photo, quatre hommes tiennent un maillot « Le football passion, moteur de l'éducation ». Une recherche Google Lens sur l'image les reconnaît tout de suite : ce sont Patrick Vieira, Jimmy Adjovi-Boco, Saër Seck et Bernard Lama, les quatre fondateurs de ==Diambars==. Cette association utilise le football comme levier éducatif, et le campus de son institut au Sénégal est sur la ==route de Saly==, au sud de Dakar.
![[11D_Diambars.webp|500]]

Le texte dit qu'on s'arrête à la NSIA, en face de l'hôtel. Une recherche « Rte de Saly NSIA » sur Google Maps donne deux agences dans le coin : NSIA Banque, sur la route de Saly, et Nsia, rue du Port à Ngaparou.
![[11D_Maps_NSIA.webp|500]]
Celle de Ngaparou est à un carrefour, sans hôtel en face.
![[11D_Maps_Ngaparou.webp|500]]
Celle de la route de Saly, si : de l'autre côté de la rue se trouve ==The Rhino Resort Hotel & Spa==, un hôtel 5 étoiles.
![[11D_Maps_Saly.webp|500]]
Ce nom a tout de suite retenu mon attention : une équipe très connue de l'OSINT français est liée aux rhinocéros, les ==Oscar Zulu==. Ça colle avec la « petite pensée pour les copains » du texte. L'hôtel tient d'ailleurs son nom de la statue de rhinocéros de son entrée : c'est la ==mascotte== dont parle le texte.

Reste à trouver « l'Instagram de l'hôtel ». L'hôtel n'a pas de compte Instagram à proprement parler. Mais en cherchant « The Rhino Resort Hotel & Spa instagram » sur Google, on trouve une ==page de lieu== Instagram : elle répertorie toutes les publications liées à la localisation de l'hôtel.
![[11D_Google.png|500]]
Une fois connecté, cette page propose un onglet ==Récent==, qui classe les publications de la plus récente à la plus ancienne. Sans compte, on ne voit que quelques publications populaires, toutes anciennes.
![[11D_Lieu.webp|500]]
En descendant jusqu'à fin juillet 2026, on tombe sur la photo d'un couple qui pose avec la statue de rhinocéros.
![[11D_Recent.webp|500]]
Elle a été publiée le ==30 juillet== par le compte ==carcamusass==.
![[11D_Publication.webp|500]]
La réponse est donc **==carcamusass==**.

---
Je termine **8ᵉ**. Le challenge était sympa, il m'a rappelé que les pages Instagram liées à des lieux existaient.
![[11D_Score.png|500]]
