---
title: "Dual-Stack pour toujours ? La réalité d'IPv6 dans Kubernetes"
date: 2026-07-08
event: "RivieraDev 2026"
location: "Sophia Antipolis, France"
summary: "Is dual-stack a transition step or a long-term trap? What IPv6 in Kubernetes really looks like today, its hidden costs, and how Cilium treats IPv6 as a first-class citizen. (In French)"
tags:
  - kubernetes
  - networking
  - ipv6
  - cilium
slides_url: ""
video_url: "https://www.youtube.com/watch?v=nsA0XVygyLk"
event_url: "https://rivieradev.fr/talks"
audience: 50
featured: false
---

Talk en français à RivieraDev 2026, à la SKEMA Business School de Sophia Antipolis.

## Abstract

Le réseau dual-stack est souvent présenté comme la réponse par défaut à l'adoption d'IPv6 dans Kubernetes. Mais est-ce une étape transitoire ou un piège à long terme ? Kubernetes prend en charge IPv6 et on parle de plus en plus de clusters IPv6-only, pourtant la plupart des environnements de production reposent encore sur le dual-stack, avec la complexité opérationnelle de deux familles d'adresses IP à gérer.

Cette session explore ce que le dual-stack signifie en pratique pour les équipes plateforme et DevOps :

- pourquoi les équipes l'adoptent et les défis qu'il introduit ;
- les coûts cachés en matière de debug, de politiques de sécurité et d'observabilité ;
- pourquoi de nombreux services externes, y compris de grandes plateformes SaaS, restent IPv4-only, ce qui impose NAT64 et DNS64 ;
- comment Cilium traite IPv6 comme un citoyen de première classe, et ce que cela permet en réseau et en sécurité.

Vous repartirez avec une vision claire et réaliste de l'état d'IPv6 dans Kubernetes aujourd'hui.

## Resources

- [Video recording](https://www.youtube.com/watch?v=nsA0XVygyLk)
- [Session page](https://rivieradev.fr/talks)
