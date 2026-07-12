---
title: "What is gVisor? (Sandboxed Container Runtime)"
slug: gvisor-sandboxed-container-runtime
domain: agent-engineering
subtopic: sandboxing
source_type: documentation
institution: "Google (gVisor project)"
authors: ["gVisor maintainers", "Google"]
url: "https://gvisor.dev/docs/"
published: 2026
retrieved: 2026-07-12
evidence_grade: A1
grounds: [fleet-eng, synthex]
tags: [gvisor, sandboxing, security, container-runtime, untrusted-code, syscall-interception]
status: verified
---

# What is gVisor? (Sandboxed Container Runtime)

> **Source:** Google (gVisor project) · documentation · [link](https://gvisor.dev/docs/) · retrieved 2026-07-12
> **Evidence grade:** A1 — primary, official project documentation from the maintaining organization (Google); technically precise architectural description confirmed by the project's own source and cross-referenced coverage (Google Cloud Blog, Wikipedia).

## Why this matters
gVisor is the leading open-source answer to "how do you run untrusted or agent-generated code with strong isolation but without full-VM overhead" — directly relevant to any fleet policy on executing agent-authored code (e.g., generated scripts, sandboxed tool calls) safely, and a concrete alternative to plain Docker isolation when the code being run is not fully trusted.

## Key claims
- **Definition.** gVisor "provides a strong layer of isolation between running applications and the host operating system," implemented as an application kernel written in Go — a memory-safe language — running entirely in userspace.
- **Third approach to isolation.** Explicitly positioned as neither a syscall filter (like seccomp-bpf) nor a traditional hardware VM (like QEMU/VirtualBox); it intercepts application system calls and acts as a guest kernel without virtualized-hardware translation.
- **Sentry component.** The Sentry is the core kernel component that intercepts and services system calls from the sandboxed application — handling memory management, signals, and threading — without passing them through to the host kernel.
- **Gofer component.** A separate host process mediates all filesystem access via the 9P protocol; the Sentry itself runs in a restricted seccomp container and cannot touch files directly, adding a second isolation boundary.
- **runsc runtime.** gVisor ships an OCI-compatible runtime (`runsc`) that plugs directly into existing Docker and Kubernetes tooling, so sandboxing can be adopted without changing how containers are launched.
- **Security/performance tradeoff claim.** The project states this design achieves "many security benefits of VMs while maintaining the lower resource footprint, fast startup, and flexibility of regular userspace applications."

## Durable principles (the teaching)
1. Container namespaces alone (plain Docker/runc) are not a strong security boundary against untrusted code, since containers share the host kernel — an additional interception layer (gVisor) or hardware virtualization (Firecracker/microVMs) is needed for genuinely adversarial workloads.
2. A userspace-implemented guest kernel can approximate VM-grade isolation without VM-grade startup latency, by intercepting syscalls rather than virtualizing hardware — a useful middle tier between "plain container" and "full VM" when choosing how to run agent-generated code.
3. Layering isolation boundaries (Sentry for syscalls, Gofer for filesystem, seccomp for the Sentry itself) is a defense-in-depth pattern worth replicating in any custom sandbox design.

## Applicability
- **Fleet engineering** — Directly informs how to safely execute agent-authored or agent-fetched code (e.g., scripts generated during a build task) with stronger isolation than a bare Docker container, if/when the fleet needs to run less-trusted code paths; also a reference point for evaluating any managed sandbox (e.g., Claude API's Managed Agents / code execution sandbox) against a known-good open design.
- **Synthex** — Relevant if Synthex's media-processing pipeline (ffmpeg on user-supplied media) is ever treated as an untrusted-input surface — gVisor-style syscall interception is the standard mitigation for sandboxing file-format parsers against malicious input.

## Links & further reading
- [What is gVisor? — gvisor.dev](https://gvisor.dev/docs/)
- [Introduction to gVisor security — gvisor.dev](https://gvisor.dev/docs/architecture_guide/intro/)
- [Open-sourcing gVisor — Google Cloud Blog](https://cloud.google.com/blog/products/identity-security/open-sourcing-gvisor-a-sandboxed-container-runtime)
