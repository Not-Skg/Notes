> [!challmaker] OSINT Industries
## Énoncé
>![[OICC_TT.webp|500]]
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
> On 2 February 2026 at 10:54:00 UTC (11:54:00 CET), a private jet departed from an undisclosed airport.
> Something was off about the departure. The aircraft left the runway, but there was no trace of it on the radar. It only showed up a few minutes later, already climbing.
>
> **Starting Material**
> - `takeoff.mov`
>
> ![[OICC_TT_Video.mp4]]
>
> **Challenge Objective**
> Your task is to identify:
> 1. The aircraft's registration number.
> 2. At what altitude (in feet) was the aircraft when its first position report was received?
>
>> *Flag format:* `OSINT{reg_alt}`
>> *Example (not the answer):* `OSINT{1T-XYZ_8125ft}`

## Retex
La vidéo montre un jet privé qui décolle. Le décor permet de situer la scène : les roseaux, les falaises en arrière-plan, l'aérogare et sa tour de contrôle correspondent à l'aéroport de **Chambéry-Savoie** (LFLB), près du lac du Bourget.

![[OICC_TT_Aeroport.webp]]

L'avion est un **Embraer Praetor 600** aux couleurs de **Flexjet**. L'immatriculation est peinte sur le réacteur, mais la qualité ne permet pas de tout lire avec certitude : je distingue **9H-?FX** (9H, c'est Malte).

![[OICC_TT_Immat.webp]]

Il n'y a que 26 lettres à essayer. En testant de `9H-AFX` à `9H-ZFX` sur [hexdb.io](https://hexdb.io), je récupère les immatriculations qui existent et leur code hexadécimal. Je charge ensuite leurs trajectoires du 2 février 2026, et le replay du trafic autour de Chambéry ne montre qu'un jet au départ à cette heure-là : **9H-PFX** (code `4d2152`).

Reste l'altitude, et c'est là que ça se complique. airplanes.live, adsb.lol et adsb.fi donnent tous le même premier point, à 10:55:02 UTC, à **5425 ft**. Le flag est refusé, comme celui avec l'altitude GPS (5225 ft).

La solution vient d'**ADS-B Exchange**, qui a capté un message un peu plus tôt. Sur la [trace du vol](https://globe.adsbexchange.com/?icao=4d2152&showTrace=2026-02-02), un passage par la console du navigateur permet de lire les tout premiers points :

```js
const t=g.planes['4d2152'].fullTrace; JSON.stringify(t.trace.slice(0,6).map(p=>[new Date(((t.timestamp||0)+p[0])*1000).toISOString().slice(11,22),p[1],p[2],p[3],p[10],p[9]]))
```

| Source | Premier point (UTC) | Altitude |
| --- | --- | --- |
| airplanes.live, adsb.lol, adsb.fi | 10:55:02 | 5425 ft |
| ADS-B Exchange | 10:55:01 | **5350 ft** |

J'ai mon flag : **==OSINT{9H-PFX_5350ft}==**

>[!tip] À retenir
> Tous les agrégateurs ADS-B n'ont pas les mêmes récepteurs. Quand la question porte sur le **premier** message reçu, il faut comparer les sources, et ne pas oublier ADS-B Exchange.
