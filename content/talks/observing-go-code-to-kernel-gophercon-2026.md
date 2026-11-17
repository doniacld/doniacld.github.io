---
title: "Inside Out: Observing Go from Code to Kernel"
date: 2026-08-05
event: "GopherCon 2026"
location: "Seattle, USA"
summary: "Observing Go applications at three levels: metrics, logs and traces in your code, pprof in the Go runtime, and eBPF in the kernel. Real debugging scenarios from goroutine leaks to CPU throttling."
tags:
  - go
  - eBPF
  - observability
  - performance
slides_url: "https://speakerdeck.com/doniacld/gophercon-2026-inside-out-observing-go-from-code-to-kernel"
video_url: ""
event_url: "https://www.gophercon.com/"
featured: true
---

Presented at GopherCon 2026 in Seattle.

## Abstract

When a Go service misbehaves, where do you look? This talk walks through observability at three levels:

- **Application**: metrics, logs, and traces
- **Go runtime**: profiling with pprof
- **Kernel**: insights with eBPF

Each level is shown through practical debugging scenarios: goroutine leaks, context cancellation issues, CPU throttling, and off-CPU analysis. The code examples follow a performance problem from the application code, through the Go runtime, down to system-level constraints.

## Resources

- [Slides](https://speakerdeck.com/doniacld/gophercon-2026-inside-out-observing-go-from-code-to-kernel)
- [Demo repository](https://github.com/doniacld/gophercon26-obs-code2kernel)
