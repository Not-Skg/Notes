import os
D=os.path.dirname(os.path.abspath(__file__))
titles=["Never Shredded","The Evidence","Infostealer Logs","The Mountains","The Shadows","The Takeoff","The Number","The Backtrack","Ether Talk","Operation HackMe","New Account","Package Dropoff"]
main="OSINT Industries Christmas CTF"
for t in titles+[main]:
    hits=[os.path.join(r,f) for r,_,fs in os.walk(os.path.dirname(os.path.dirname(D))) for f in fs if f.lower()==(t+".md").lower()]
    if hits: raise SystemExit("collision: %s"%hits)
def nav(cur=None):
    return "***Les différentes parties du CTF :***\n"+"\n".join(" · | · "+(t if t==cur else f"[[{t}]]") for t in titles)+"\n"
for i,t in enumerate(titles,1):
    open(f"{D}/{t}.md","w").write(f'''---
title: {t}
tags:
  - Osint
  - Chall
  - OSINTIndustriesChristmasCTF
order: {i+1}
draft: true
description: RETEX du challenge "{t}" du Christmas CTF d'OSINT Industries
---
![[OICC_{i:02d}.webp|500]]

>[!info] Notes
> Voici le retex du challenge "{t}" ({i}/12) du Christmas CTF 2026 d'OSINT Industries.

{nav(t)}
---
## {t}

### Énoncé

### RETEX

---
{nav(t)}''')
open(f"{D}/{main}.md","w").write(f'''---
title: {main}
tags:
  - CTF
  - Osint
  - OSINTIndustriesChristmasCTF
order: 1
draft: true
description: Ressenti, participation et résultat à ma participation au Christmas CTF d'OSINT Industries
---
![[OICC_grille.webp]]

Le **Christmas CTF** d'OSINT Industries est un calendrier de l'Avent version investigation : en décembre 2026, un nouveau challenge se débloquait tous les deux jours jusqu'au 23, pour un total de 12 enquêtes indépendantes. Les 15 premiers du classement remportaient 30 crédits OSINT Industries.

J'ai résolu les 12 challenges et j'ai terminé **14ᵉ** au classement, avec **2 765 points**. J'ai aussi décroché le first blood sur [[The Mountains]].

![[OICC_classement.webp|600]]

{nav()}''')
