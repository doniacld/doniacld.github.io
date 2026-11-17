---
title: "Save CPU Cycles with eBPF"
date: 2026-10-29
event: "CNCF Cloud Native Sustainability Month 2026 (Cloud Native Bucharest virtual meetup)"
location: "Online"
summary: "A lightning talk on how eBPF makes the Linux kernel programmable to save CPU: XDP vs TC networking hooks, why XDP skips kernel work, and how Cilium uses XDP for load balancing and kube-proxy replacement."
tags:
  - eBPF
  - xdp
  - networking
  - performance
slides_url: "https://speakerdeck.com/doniacld/save-cpu-cycles-with-ebpf"
video_url: "https://www.youtube.com/watch?v=eBJdaY6hLoU&t=3008s"
event_url: ""
shared_recording: true
audience: 20
featured: false
source_post: "/blog/is-xdp-more-performant-than-tc/"
---

A lightning talk at the Cloud Native Bucharest virtual meetup, part of CNCF Cloud Native Sustainability Month 2026. The talk starts at 50:08 in the recording.

## Abstract

eBPF makes the Linux kernel programmable, and that includes making it do less work. This talk covers two networking hooks:

- **XDP (eXpress Data Path)**: high-performance packet processing in the driver, before the kernel builds its packet metadata
- **TC (Traffic Control)**: ingress and egress packet filtering further up the stack

It shows how XDP can save CPU cycles compared to TC by skipping unnecessary kernel work, with real examples from Cilium's XDP load balancing and kube-proxy replacement.

## Resources

- [Slides](https://speakerdeck.com/doniacld/save-cpu-cycles-with-ebpf)
- [Video recording (starts at 50:08)](https://www.youtube.com/watch?v=eBJdaY6hLoU&t=3008s)
- [Blog post: Is XDP more performant than TC?](/blog/is-xdp-more-performant-than-tc/)
- [Cilium standalone L4LB with XDP](https://cilium.io/blog/2022/04/12/cilium-standalone-L4LB-XDP/)
- [Datadog: An introduction to XDP](https://www.datadoghq.com/blog/xdp-intro/)
