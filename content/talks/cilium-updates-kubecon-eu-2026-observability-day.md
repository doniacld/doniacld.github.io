---
title: "Cilium Updates: What's New in Cilium 1.19"
date: 2026-03-23
event: "KubeCon + CloudNativeCon Europe 2026 (Observability Day)"
location: "Amsterdam, Netherlands"
summary: "Four new observability and networking features in Cilium 1.19, the release marking the project's 10th anniversary: IP tracing, flow log aggregation, encryption status filtering, and VRRP/IGMP support."
tags:
  - cilium
  - hubble
  - observability
  - kubernetes
slides_url: "https://speakerdeck.com/doniacld/kubecon-eu-2026-observability-day-cilium-updates"
video_url: "https://www.youtube.com/watch?v=XpMWqeAey1Q"
event_url: ""
shared_recording: true
repos:
  - "doniacld/kc26-obs-day-cilium-1-19"
audience: 200
featured: false
---

A project update at Observability Day, co-located with KubeCon + CloudNativeCon Europe 2026. Cilium 1.19 is the release that marks the project's 10th anniversary.

## Abstract

Four Cilium 1.19 updates for networking and observability:

- **IP Tracing**: inject a trace ID through IP Option type 136 so Hubble can follow a specific packet across nodes, NAT translations, and network hops.
- **Flow log aggregation**: Hubble writes flows to files with rotation and filtering, and aggregates repeated flows to cut log volume by 10 to 100x without losing the signal.
- **Encryption status filtering**: filter traffic by encryption status (`hubble observe --encrypted`) for WireGuard and IPsec compliance and security audits.
- **VRRP and IGMP support**: the host firewall now shows and enforces policy on protocols that sit below the transport layer and that firewall rules didn't cover before.

## Resources

- [Slides](https://speakerdeck.com/doniacld/kubecon-eu-2026-observability-day-cilium-updates)
- [Demos on GitHub](https://github.com/doniacld/kc26-obs-day-cilium-1-19)
- [Video recording: Observability Project Updates (CNCF)](https://www.youtube.com/watch?v=XpMWqeAey1Q)
