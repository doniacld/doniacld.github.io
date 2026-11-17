---
title: "Who's Watching the Agents? What AI Code Does in Production"
date: 2026-10-28
event: "GitHub Universe 2026"
location: "San Francisco, USA"
summary: "Coding agents write, commit, and deploy code on their own. Code review only sees code at rest. How eBPF runtime observability with Tetragon shows what AI-generated code actually does in production."
tags:
  - eBPF
  - tetragon
  - security
  - AI
slides_url: "https://speakerdeck.com/doniacld/github-universe-2026-whos-watching-the-agents-what-ai-code-does-in-production-tetragon"
video_url: "https://www.youtube.com/watch?v=q1V-2LDCQC4"
event_url: "https://reg.githubuniverse.com/flow/github/universe26/attendee-portal/page/sessioncatalog/session/1777489666868001IyxA"
repos:
  - "doniacld/gh26-tetragon"
audience: 120
featured: true
---

Presented at GitHub Universe 2026 in San Francisco.

## Abstract

GitHub Copilot and coding agents can now write, commit, and deploy code on their own. GitHub gives you control over how software is created and shipped, but once that code runs in production, seeing what it does gets much harder. Static analysis and pull request reviews look at code at rest. Neither can watch a running process.

This session shows how eBPF-based runtime observability with **Tetragon** gives kernel-level visibility into the processes, file access, and network activity of AI-generated workloads while they run. When agent-written code connects to an unexpected endpoint or touches a restricted file, you see it.

You'll leave with practical ways to close the security gaps AI introduces: watching not only what agents write, but what their code actually does in a live environment.

## Resources

- [Slides](https://speakerdeck.com/doniacld/github-universe-2026-whos-watching-the-agents-what-ai-code-does-in-production-tetragon)
- [Video recording](https://www.youtube.com/watch?v=q1V-2LDCQC4)
- [Session page](https://reg.githubuniverse.com/flow/github/universe26/attendee-portal/page/sessioncatalog/session/1777489666868001IyxA)
- [Tetragon](https://tetragon.io/)
