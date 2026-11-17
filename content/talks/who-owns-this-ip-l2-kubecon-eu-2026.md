---
title: "Who Owns This IP? Debugging L2 in Kubernetes"
date: 2026-03-24
event: "KubeCon + CloudNativeCon Europe 2026 (Isovalent Booth Session)"
location: "Amsterdam, Netherlands"
summary: "Why LoadBalancer IPs on bare-metal Kubernetes don't answer from outside the cluster, and how Cilium L2 Announcements fix it with ARP/NDP and leader election."
tags:
  - cilium
  - kubernetes
  - networking
slides_url: "https://speakerdeck.com/doniacld/kubecon-eu-2026-isovalent-booth-session-who-owns-this-ip-debugging-l2-in-kubernetes"
video_url: ""
event_url: ""
repos:
  - "doniacld/kc26-cilium-1-19-ipv6-l2-announcement"
audience: 30
audience_estimate: true
featured: false
---

A short booth session at the Isovalent booth during KubeCon + CloudNativeCon Europe 2026.

## Abstract

You deploy a LoadBalancer service on a bare-metal cluster, it gets an external IP, and nothing outside the cluster can reach it. Cloud providers hide this problem from you. On-premises, a LoadBalancer service IP means nothing until something on the L2 network claims it.

This session explains how address resolution works for service IPs (ARP for IPv4, NDP for IPv6), and how **Cilium L2 Announcements** use leader election to pick a node that claims the IP and answers resolution requests, with no external load balancer needed.

## Resources

- [Slides](https://speakerdeck.com/doniacld/kubecon-eu-2026-isovalent-booth-session-who-owns-this-ip-debugging-l2-in-kubernetes)
