---
title: "When an IPv6-Only Cluster Meets the Real Internet"
date: 2026-03-24
event: "KubeCon + CloudNativeCon Europe 2026 (Isovalent Booth Session)"
location: "Amsterdam, Netherlands"
summary: "IPv6-only clusters still need to reach IPv4-only services like GitHub and Docker Hub. A comparison of NAT64/DNS64 and Cilium dual-stack."
tags:
  - cilium
  - kubernetes
  - networking
  - ipv6
slides_url: "https://speakerdeck.com/doniacld/kubecon-eu-2026-isovalent-booth-session-when-ipv6-only-cluster-meets-the-real-internet"
video_url: ""
event_url: ""
repos:
  - "doniacld/kc26-cilium-1-19-ipv6-networking"
audience: 30
audience_estimate: true
featured: false
---

A short booth session at the Isovalent booth during KubeCon + CloudNativeCon Europe 2026.

## Abstract

IPv6 gives you all the addresses you could want, and cloud providers now charge for IPv4. But many services your cluster depends on are still IPv4-only: GitHub, Docker Hub, legacy APIs, and third-party integrations.

This session compares two ways to bridge the gap:

- **NAT64/DNS64**: more complex to set up, but applications don't notice it.
- **Cilium dual-stack**: run IPv6 and IPv4 side by side with a simple Cilium configuration, and move to IPv6 gradually.

It also covers what Cilium supports for IPv6: single-stack IPv6, dual-stack, Hubble observability, NAT46/64, BGP IPv6 advertisement, BIG TCP, and Segment Routing v6 (SRv6).

## Resources

- [Slides](https://speakerdeck.com/doniacld/kubecon-eu-2026-isovalent-booth-session-when-ipv6-only-cluster-meets-the-real-internet)
