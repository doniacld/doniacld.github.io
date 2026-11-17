---
title: "eBPF Meets the GPU: Future of AI Infra Observability"
date: 2026-05-21
event: "KCD Czech & Slovak 2026"
location: "Prague, Czech Republic"
summary: "GPUs are the new black box. How eBPF takes observability past the CPU boundary to trace GPU runtimes and AI inference workloads, with zero code changes."
tags:
  - eBPF
  - observability
  - AI
  - kubernetes
slides_url: "https://speakerdeck.com/doniacld/kcd-czech-ebpf-meets-the-gpu-future-of-ai-infra-observability"
video_url: "https://www.youtube.com/watch?v=3bVnCTvxnUY"
event_url: ""
audience: 100
audience_estimate: true
featured: false
---

Presented at Kubernetes Community Days (KCD) Czech & Slovak 2026.

## Abstract

GPUs are the new black box. As AI workloads take over production, SREs are left blind: the observability stack stops at the CPU boundary. When an inference job degrades during an on-call incident, there is little to look at on the GPU side.

This talk explores how eBPF extends observability past that boundary:

- GPU runtime tracing with zero code changes
- Injecting eBPF into GPU kernels
- Current research directions in AI infrastructure monitoring
- Three observability layers: GPU runtime, inference-aware, and infrastructure correlation
- Tools to try today: GPUprobe, eInfer, eACGM, and the emerging eGPU work

## Resources

- [Slides](https://speakerdeck.com/doniacld/kcd-czech-ebpf-meets-the-gpu-future-of-ai-infra-observability)
- [Video recording](https://www.youtube.com/watch?v=3bVnCTvxnUY)
