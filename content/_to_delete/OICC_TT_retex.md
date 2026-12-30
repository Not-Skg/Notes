## Retex
Le challenge était sorti depuis **2 jours** quand je m'y suis mis, je l'avais tout simplement oublié.

La vidéo montre un jet privé qui décolle. Il faut d'abord savoir d'où : une recherche Lens sur la tour de contrôle ressort surtout l'aéroport de **Chambéry**.

![[OICC_TT_Lens_Tour.webp]]

Je le confirme sur Street View, avec la même tour, la même aérogare et les mêmes falaises derrière :

![[OICC_TT_SV.webp]]

Vient ensuite l'avion. Lens propose plusieurs modèles d'**Embraer** qui se ressemblent beaucoup (Legacy 450, Legacy 500, Praetor 500, Praetor 600), souvent aux couleurs de **Flexjet** :

![[OICC_TT_Lens_Avion.webp]]

Deux détails permettent de trancher :
- **Les hublots** : j'en compte 7 par côté. Les Legacy 450 et Praetor 500, plus courts, n'en ont que 6. Il reste le Legacy 500 et le Praetor 600.
- **Les winglets** : ils sont grands. Les Praetor en ont des plus larges et plus hauts que les Legacy.

![[OICC_TT_Hublots.webp]]

C'est donc un **Praetor 600**.

Pour l'immatriculation, impossible de la lire sur la vidéo. Je passe par **ADS-B Exchange**, en remontant au 2 février 2026 vers 10:55 UTC autour de Chambéry. Le Praetor 600 au départ est le **9H-PFX** (9H pour Malte, où Flexjet immatricule ses avions en Europe).

![[OICC_TT_ADSBx.webp]]

La même capture donne le premier point reçu, à 10:55:01 UTC : **5350 ft**. Attention, d'autres agrégateurs (airplanes.live, adsb.lol, adsb.fi) ne démarrent la trace qu'à 10:55:02, à 5425 ft, et ce flag-là est refusé.

J'ai mon flag : **==OSINT{9H-PFX_5350ft}==**

>[!tip] À retenir
> Tous les agrégateurs ADS-B n'ont pas les mêmes récepteurs. Quand la question porte sur le **premier** message reçu, il faut comparer les sources, et ne pas oublier ADS-B Exchange.

---
Je termine **24ᵉ** sur ce challenge, sur 55 résolutions au moment de ma capture.
![[OICC_TT_Score.webp|400]]
