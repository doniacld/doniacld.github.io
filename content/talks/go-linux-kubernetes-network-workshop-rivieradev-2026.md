---
title: "Go, Linux et Kubernetes : comprendre le réseau de bout en bout"
date: 2026-07-06
event: "RivieraDev 2026 (Deep Dive Workshop)"
location: "Sophia Antipolis, France"
summary: "A 3-hour hands-on workshop with David Calvert: trace packets from a Go app down to the Linux kernel, and build observability tools with Go, eBPF, and bpftrace."
tags:
  - go
  - eBPF
  - networking
  - linux
  - workshop
slides_url: "https://docs.google.com/presentation/d/1UV80qwr0bwbs4OHTqgx-5i9XXpyb6LviZE3R2YLLyqU/edit"
video_url: ""
event_url: "https://rivieradev.fr/talks"
audience: 12
format: "workshop"
cover_image: "/images/talks/rivieradev-2026-workshop-cover.jpg"
featured: false
---

Atelier deep dive de 3 heures, co-animé avec David Calvert à RivieraDev 2026.

## Abstract

On utilise tous `net/http` en Go… mais que se passe-t-il vraiment entre votre code et le réseau ? Dans cet atelier, on hacke le réseau en construisant des outils de diagnostic qui voient ce que vos applications ne peuvent pas voir.

Au programme :

- tracer des paquets de l'application jusqu'au kernel Linux, couche par couche ;
- comprendre où les paquets peuvent être bloqués, droppés ou ralentis ;
- construire un outil d'observabilité avec eBPF et Go : mesurer les latences, compter les échecs, détecter les retransmissions ;
- observer avec `bpftrace` les connexions TCP que votre application ne voit jamais.

Go sert pour les outils applicatifs et eBPF donne des « rayons X » sur le kernel. Pas besoin d'être expert eBPF ! L'objectif n'est pas de devenir expert réseau en 3 heures, mais de développer une intuition concrète : comprendre les erreurs réseau, savoir où chercher quand ça plante, et voir comment le code applicatif dialogue réellement avec le kernel.

Le tout dans un esprit exploratoire et ludique : on casse, on observe, on mesure. À la fin, vous ne verrez plus jamais un timeout de la même manière.

## Resources

- [Workshop page](https://rivieradev.fr/talks)
