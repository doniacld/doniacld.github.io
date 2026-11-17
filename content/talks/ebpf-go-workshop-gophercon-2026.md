---
title: "eBPF + Go: Build the tools your team actually needs"
date: 2026-08-03
event: "GopherCon 2026 (Workshop)"
location: "Seattle, USA"
format: "workshop"
summary: "A hands-on workshop with Chris Tarazi: what eBPF is, how it hooks into the kernel, why it matters for Kubernetes, and how to build your own eBPF tools in Go."
tags:
  - eBPF
  - go
  - kubernetes
  - workshop
slides_url: "https://docs.google.com/presentation/d/1qGdNhF4ARRdwXmm5CrrTMasfMCBvbrX5uKzfKdBW_AA/edit"
video_url: ""
event_url: "https://www.gophercon.com/"
cover_image: "/images/talks/gophercon-2026-ebpf-go-workshop-cover.jpg"
repos:
  - "doniacld/gc26-ebpf-go"
featured: false
---

A hands-on workshop at GopherCon 2026 in Seattle, co-led with Chris Tarazi.

## Abstract

eBPF makes the Linux kernel programmable: it lets you run small, safe programs inside the kernel that observe, modify or act on what happens there. In this workshop, we build the tools your team actually needs with eBPF and Go:

- **What eBPF is** and how programs attach to kernel events: tracepoints, kprobes, uprobes, TC and XDP
- **Why eBPF for Kubernetes:** one kernel shared by every container, and how tools like Cilium use it to replace iptables
- **Hands-on labs** to go further: eBPF for networking, eBPF + Go development, and building your own eBPF observability tool

## Resources

- [Slides](https://docs.google.com/presentation/d/1qGdNhF4ARRdwXmm5CrrTMasfMCBvbrX5uKzfKdBW_AA/edit)
- [Workshop repository](https://github.com/doniacld/gc26-ebpf-go)
- [Isovalent eBPF labs](/writing/#labs)
