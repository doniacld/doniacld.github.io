---
title: "CodSpeed on Oxide's Rust poptrie: benchmarks to make open source faster and more sustainable 🌱"
date: 2026-12-22
slug: "benchmarking-open-source-with-codspeed"
tags:
  - performance
  - benchmarking
  - rust
  - open-source
summary: "I set up continuous benchmarking with CodSpeed on poptrie, a Rust routing library from Oxide. The first flamegraph pointed at a deep copy nobody needed: removing it cut instructions by 11% and allocations by up to 23%."
featured: false
draft: false
---

Open source code is at the core of the infrastructure organisations run worldwide. Maintaining it means keeping projects healthy and making sure each change doesn't bring a regression. Tests tell maintainers when they break something; very few projects have anything that tells them when they make it slower. And a slowdown in a widely used library isn't paid once: a wasted copy in one function is paid again by every user, on every call, on every machine.

But what if we could make open source faster by benchmarking and optimising the code, and also more sustainable by using fewer resources at the core code level?

That's the problem [CodSpeed](https://codspeed.io) solves. It runs your benchmarks from a CLI on your machine and in your CI, so regressions and optimisations show up as early as possible in the development workflow: on your laptop, then on the pull request, before anything is merged.

In this blog post, we'll cover:

1. What CodSpeed is, and why it matters for open source.
2. How to benchmark a project and integrate CodSpeed, locally and in CI.
3. A demo on [poptrie](https://github.com/oxidecomputer/poptrie), a Rust routing library from Oxide Computer, where the first flamegraph led to a one-line fix.
4. What that fix improved, and how to check the numbers are real.

This is part 1. Part 2 does the same with a Go and eBPF library, [cilium/ebpf](https://github.com/cilium/ebpf).

---

## 1. What CodSpeed is, and why it matters for open source

CodSpeed runs your benchmarks on every pull request and comments with what changed, benchmark by benchmark, before you merge. It has three ways of measuring:

- **CPU simulation.** The benchmark runs once under Valgrind, which executes it instruction by instruction and simulates the CPU cache. CodSpeed counts instructions, cache misses and memory accesses, and turns the counts into a time estimate. Because it counts work instead of timing it, the result barely moves between runs, even on noisy shared CI machines (CodSpeed quotes under 1% variance).
- **Memory.** Tracks every heap allocation: how many, how many bytes, and peak memory.
- **Walltime.** Real elapsed time, repeated many times. It's the only option for I/O, multithreading, syscalls, or languages simulation doesn't support, like Go. It needs quiet hardware to be meaningful, so CodSpeed offers [Macro runners](https://codspeed.io/docs/features/macro-runners): dedicated bare-metal machines (for example an AMD Ryzen 9 9950X at a fixed 4.3 GHz), billed per minute from usage credits (see [pricing](https://codspeed.io/pricing)).

Public repositories need no token and fit in the free Hobby plan.

Why it matters for open source specifically: a maintainer reviewing a pull request can see that the tests pass, but not that the change added 20% more allocations on a hot path. Those regressions pile up quietly over years. A benchmark check on each PR makes them visible at the one moment they are cheap to fix, and it turns "I think this is faster" into a number anyone can verify. Fewer instructions and fewer allocations are also, very literally, less CPU time and less energy spent wherever the code runs.

---

## 2. How to benchmark and integrate CodSpeed

The integration reuses the benchmark tools a project already has: Criterion or Divan in Rust, `testing.B` in Go, pytest-benchmark in Python, and others. The steps are the same for every language.

### Step 1: enable the repository

Log in at [codspeed.io](https://codspeed.io) with GitHub and install the CodSpeed GitHub App on the repository. You don't need an organization; a personal account works.

<!-- TODO screenshot
![SCREENSHOT TODO: the CodSpeed dashboard, adding the repository](step1-enable-repo.png)

*Screenshot 1: enabling `doniacld/poptrie` on CodSpeed.*
-->

### Step 2: add the benchmarks to CI

CodSpeed can open the setup pull request for you, or you write the workflow yourself. For Rust with Criterion, the code change is one line in [`Cargo.toml`](https://github.com/doniacld/poptrie/blob/main/Cargo.toml). CodSpeed's compatibility crate is renamed to `criterion`, so the benchmark code doesn't change:

```toml {title="Cargo.toml" hl_lines=[2]}
[dev-dependencies]
criterion = { version = "6.2.0", package = "codspeed-criterion-compat" }
proptest = "1"
poptrie-test-util = { path = "test-util", features = ["proptest"] }
```

Here is the complete workflow from my fork, [`.github/workflows/codspeed.yml`](https://github.com/doniacld/poptrie/blob/main/.github/workflows/codspeed.yml). It builds the benchmarks for the modes you want and runs them through the CodSpeed action:

```yaml {title=".github/workflows/codspeed.yml" hl_lines=[14,34,38,39]}
name: CodSpeed Benchmarks

on:
  push:
    branches:
      - "main"
  pull_request:
  # `workflow_dispatch` allows CodSpeed to trigger backtest
  # performance analysis in order to generate initial data.
  workflow_dispatch:

permissions:
  contents: read # required for actions/checkout
  id-token: write # required for OIDC authentication with CodSpeed

concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true

jobs:
  benchmarks:
    name: Run benchmarks
    runs-on: ubuntu-latest
    timeout-minutes: 30
    steps:
      - uses: actions/checkout@v7
      - name: Setup rust toolchain
        uses: dtolnay/rust-toolchain@stable
      - name: Install cargo-codspeed
        uses: taiki-e/install-action@v2
        with:
          tool: cargo-codspeed
      - name: Build the benchmark target(s)
        run: cargo codspeed build -m simulation,memory
      - name: Run the benchmarks
        uses: CodSpeedHQ/action@v5
        with:
          mode: simulation,memory
          run: cargo codspeed run
```

A few lines worth knowing:

- **`on`:** runs on every pull request and every push to `main`. The `main` runs are the baseline that pull requests are compared against.
- **`id-token: write`:** lets the job prove to CodSpeed which repository it comes from (OIDC), so no secret token is needed.
- **`concurrency`:** cancels an older run on the same branch when you push again.
- **`-m simulation,memory`:** Rust benchmarks must be built for the modes they'll be measured in, so the build and the action list the same modes.

<!-- TODO screenshot
![SCREENSHOT TODO: the setup pull request opened by the CodSpeed bot](step2-setup-pr.png)

*Screenshot 2: the setup pull request the CodSpeed bot opened on my fork.*
-->

### Step 3: merge to record the baseline

Merge the setup pull request. The run on `main` becomes the baseline: from then on, every pull request is compared against the latest `main`.

<!-- TODO screenshot
![SCREENSHOT TODO: the first run on main in the CodSpeed dashboard](step3-baseline.png)

*Screenshot 3: the first baseline on `main`, 25 benchmarks in CPU simulation.*
-->

### Run it locally, run it in CI, catch regressions

The same benchmarks run in three places, and each one answers a different question.

**Locally: does it still work, and is my change faster?** `cargo codspeed build` and `cargo codspeed run` build and execute every benchmark through CodSpeed's harness. On macOS that only checks the benchmarks run, since simulation and memory need Linux tools (Valgrind and eBPF); macOS supports walltime only. On Linux, the [CodSpeed CLI](https://codspeed.io/docs/cli) measures for real and uploads the result, and `--base` compares it against an earlier run, for example the latest `main`:

```sh {title="Terminal" hl_lines=[2]}
cargo codspeed build -m simulation
codspeed run -m simulation --base <run-id-of-main> -- cargo codspeed run
```

That lets you see a regression before you even push.

**In CI: on every pull request, automatically.** The workflow above runs on each pull request and on each push to `main`. Nobody has to remember to benchmark: every change is measured the same way, on the same kind of runner.

**Catching regressions: before the merge, not after.** CodSpeed compares each pull request with `main`, comments the per-benchmark changes on the pull request, and reports a **CodSpeed Performance Analysis** check. A benchmark that gets slower by more than the regression threshold (10% on this project) is flagged as a regression. To make it block merging, add that check as a [required status check](https://codspeed.io/docs/features/performance-checks) in the branch protection rules of `main`. When a slowdown is intended, a maintainer acknowledges it in CodSpeed and the check passes.

You'll see a real one in the demo below.

---

## 3. Demo: `poptrie`, from Oxide Computer

[Oxide](https://github.com/oxidecomputer) builds a whole rack-scale computer and open-sources almost every layer of it: firmware, OS, hypervisor, control plane, networking, and the Rust libraries they extracted along the way. Among roughly 200 repositories I was looking for something small, CPU-bound and benchmarkable.

[poptrie](https://github.com/oxidecomputer/poptrie) is an IP routing table. Given an address, it finds the most specific route that contains it, which is called longest-prefix match. The algorithm comes from Hirochika Asai and Yasuhiro Ohara, in [*Poptrie: A compressed trie with population count for fast and scalable software IP routing table lookup*](https://dl.acm.org/doi/10.1145/2829988.2787474) (SIGCOMM 2015). It splits the address into 6-bit chunks, stores each trie node as a 64-bit bitmap, and uses the CPU's population-count instruction (`popcnt`) to jump straight to the right child. A lookup takes a handful of steps whether the table holds a hundred routes or a hundred thousand.

![How a poptrie lookup walks an IPv4 or IPv6 address, 6 bits per level](poptrie-lookup.svg)

*Diagram 1: a poptrie lookup. IPv4 takes at most 6 levels, IPv6 at most 22, whatever the size of the table. Each level reads the next 6 bits of the address, checks one bit in the node's bitmap, and either goes one level deeper or stops at a leaf holding the next hop.*

Oxide's implementation has no dependencies and is `no_std`, so it can run inside an operating system kernel. That's where they use it: [`opte`](https://github.com/oxidecomputer/opte), the packet engine that implements virtual networks (VPCs) on each server, runs in the illumos kernel. It keeps one poptrie for IPv4 and one for IPv6 to find which [boundary tunnel endpoint](https://github.com/oxidecomputer/opte/blob/0cb5548e8b0180f5dee00225db0498cb998d035e/lib/oxide-vpc/src/engine/overlay.rs#L823-L835) a packet leaving the VPC should go to. The comment in their code sums up the trade-off: lookups "may happen millions of times per second", while the table is "rebuilt each time an update is made", on the assumption that updates are rare.

For benchmarking, it had everything I wanted: 17 files, no dependencies, and Criterion benchmarks already written.

I forked it, enabled it on CodSpeed, and let the onboarding bot open the setup pull request. Two things happened that are worth knowing:

- The bot's first workflow used `moonrepo/setup-rust`, which hung for 24 minutes installing `cargo-codspeed`. The bot pushed a fix itself (`dtolnay/rust-toolchain` plus `taiki-e/install-action`), and the job dropped to under two minutes.
- The bot also generated IPv6 benchmarks. I checked their data: only 28 to 63 out of 1,000 lookups matched any route. The rest were random addresses that missed every random prefix and exited early. Those benchmarks mostly measured the fastest possible case. Auto-generated benchmarks are a good start, but check that the data looks like real traffic.

### The baseline

| IPv4 lookup, 1,000 addresses | 100 routes | 1,000 routes | 10,000 routes |
|---|---|---|---|
| poptrie | 100.8 µs | 118.2 µs | 143.4 µs |
| naive linear scan | 1.5 ms | 14.6 ms | 112.6 ms |

poptrie barely notices the table growing; the linear scan grows with it and is about 785× slower at 10,000 routes. Memory mode added one more fact: every lookup benchmark allocates **0 bytes**. The lookup path was already in good shape.

Building the table was a different story. Here is the CPU flamegraph for building a 100-route table:

![CPU simulation flamegraph of poptrie construction, dominated by allocation](construction-flamegraph.png)

*Flamegraph 1: building a poptrie. Almost everything under `Poptrie::from` is `malloc`, `realloc`, `free` and `BTreeMap` work; `free` alone is 17%.*

For a routing table, construction is not a one-off: a full internet routing table is around a million IPv4 routes, and the table is rebuilt when routes change.

### The cause: a copy nobody used

Construction happens in the [`construct!` macro](https://github.com/oxidecomputer/poptrie/blob/5bf62f6b889c61e0608d8463ed11da28e130cb34/src/lib.rs#L431-L539) in `src/lib.rs`, used by both `construct4` (IPv4) and `construct6` (IPv6). It builds the trie one level at a time, 6 bits of the address per level:

1. It starts with a single "forest" holding the whole routing table, a `BTreeMap` of prefix → next hop ([line 433](https://github.com/oxidecomputer/poptrie/blob/5bf62f6b889c61e0608d8463ed11da28e130cb34/src/lib.rs#L433)).
2. For each node at the current level, it sorts the node's routes and decides, route by route, whether the route ends here (a leaf) or goes deeper. Routes that go deeper are inserted into a new, smaller `BTreeMap`, one per child node, collected in `subsubforest` ([line 445](https://github.com/oxidecomputer/poptrie/blob/5bf62f6b889c61e0608d8463ed11da28e130cb34/src/lib.rs#L445), [line 499](https://github.com/oxidecomputer/poptrie/blob/5bf62f6b889c61e0608d8463ed11da28e130cb34/src/lib.rs#L499)).
3. The children of all nodes at this level are gathered into `subforest`, which becomes the forest for the next level ([line 533](https://github.com/oxidecomputer/poptrie/blob/5bf62f6b889c61e0608d8463ed11da28e130cb34/src/lib.rs#L533) and [line 536](https://github.com/oxidecomputer/poptrie/blob/5bf62f6b889c61e0608d8463ed11da28e130cb34/src/lib.rs#L536)).

Here is the shape of the macro, with the per-route work of step 2 left out. Step 3 is the `extend_from_slice` line near the end:

```rust {title="src/lib.rs" hl_lines=[13,23]}
macro_rules! construct {
    ($self:ident, $tree:ident, $bits:expr, $depth:expr, $rt:ident<$t:tt>, $w:tt) => {{
        let mut forest = vec![(0, $tree)];

        let mut ioff = 1;
        for depth in 0..$depth {
            let mut subforest = Vec::<(u8, $rt<$t>)>::new();
            let mut child_offset = 0;
            for (_, $tree) in &forest {
                let mut iv = 0u64;
                let mut lv = 0u64;

                let mut subsubforest = Vec::<(u8, $rt<$t>)>::new();

                // ... step 2: sort this node's routes, record leaves, and insert
                // the routes that go deeper into one new BTreeMap per child,
                // pushed onto `subsubforest` ...

                subsubforest.sort_by(|a, b| a.0.cmp(&b.0));

                // Add this tree's children count to the offset for subsequent trees
                child_offset += subsubforest.len() as u64;
                subforest.extend_from_slice(&subsubforest); // step 3
            }
            ioff += subforest.len() as u64;
            forest = subforest;
        }
    }}
}
```

*Excerpt from [`src/lib.rs`, lines 431–539](https://github.com/oxidecomputer/poptrie/blob/5bf62f6b889c61e0608d8463ed11da28e130cb34/src/lib.rs#L431-L539), with the comments and the per-route logic shortened.*

The outer loop runs once per level (`$depth` is 6 for IPv4 and 22 for IPv6). The inner loop visits every node of the current level. `subsubforest` is created fresh for each node and is never used again after the `extend_from_slice` line.

`extend_from_slice` takes a *reference* to a slice and appends a **clone** of every element. Each element here is a child's `BTreeMap`, so every child table, with all its routes, was deep-copied into `subforest`. Then `subsubforest` went out of scope at the end of the loop iteration and the originals were freed. Every route that goes deeper was copied once per level, and the copy's source was thrown away straight after.

Is there a Rust reason to write it this way? Only if you need to keep using the source afterwards: `extend_from_slice` exists for when you can't give up ownership. Here, nothing reads `subsubforest` after that line; `child_offset` takes its length just before. My guess is that it's simply what compiled first. The line has been there since [poptrie's first commit](https://github.com/oxidecomputer/poptrie/commit/8bcf2bfe38e76afc6bf72f56d02598a357991b69) in July 2023, and nothing ever measured construction closely enough to notice.

The fix takes `subsubforest` by value, so `extend` moves the tables instead of copying them. A move only copies the small `BTreeMap` handle, not its contents:

```rust {title="src/lib.rs" hl_lines=[1]}
subforest.extend(subsubforest);
```

That's the whole [pull request](https://github.com/doniacld/poptrie/pull/3): one line, all 20 tests still passing.

### What CodSpeed measured

CodSpeed's report on the pull request:

<!-- TODO screenshot
![SCREENSHOT TODO: CodSpeed's comment on PR #3, "Merging this PR will improve performance by 13.59%"](pr3-codspeed-report.png)

*Screenshot 4: CodSpeed's report on [PR #3](https://github.com/doniacld/poptrie/pull/3): 7 improvements, 43 unchanged.*
-->

CPU simulation, construction benchmarks:

| Benchmark | Before | After | CodSpeed |
|---|---|---|---|
| IPv4, 100 routes | 447 µs | 389.4 µs | +14.8% |
| IPv4, 500 routes | 1.9 ms | 1.7 ms | +15.2% |
| IPv4, 1,000 routes | 3.5 ms | 3.1 ms | +11.9% |
| IPv4, 5,000 routes | 12.7 ms | 11.4 ms | +11.2% |
| IPv6, 100 routes | 1.4 ms | 1.2 ms | +13.7% |
| IPv6, 1,000 routes | 10.2 ms | 8.8 ms | +16.8% |

The diff flamegraph shows where the time went. Here is building a 1,000-route IPv6 table, comparing `main` with the pull request:

![Diff flamegraph of IPv6 construction, Poptrie::from improved by 17%](diff-flamegraph-construction-v6.png)

*Flamegraph 2: `Poptrie::from` for IPv6, 10.2 ms → 8.8 ms. Its own time dropped by 38%; the green blocks are the allocator and `BTreeMap` work that went away.*

Memory mode, building a 1,000-route table:

| | Before | After | Change |
|---|---|---|---|
| IPv4 allocations | 5,579 | 4,544 | −18.6% |
| IPv4 bytes allocated | 817 KB | 695 KB | −14.9% |
| IPv6 allocations | 20,036 | 15,465 | −22.8% |
| IPv6 bytes allocated | 4.16 MB | 3.02 MB | −27.4% |

Peak memory didn't move (148 KB for IPv4, 408 KB for IPv6). The fix doesn't make the finished table smaller; it removes temporary copies that were allocated and freed along the way. CodSpeed's summary lists memory as "unchanged" because its headline memory number is the peak, so the allocation counts are only in each benchmark's detail view:

<!-- TODO screenshot
![SCREENSHOT TODO: memory detail view of construction[1000], allocations and total allocated](memory-detail-construction.png)

*Screenshot 5: the memory detail view of `construction[1000]`, where the allocation count and total bytes allocated are shown.*
-->

### Is the improvement real?

CodSpeed flagged that the "before" and "after" runs landed on different CI machines (two AMD EPYC models). Simulation models the cache on the real CPU, so that deserves a closer look.

1. **The hardware didn't change the numbers.** The run before my fix and a run with identical poptrie code ran on an AMD EPYC and an Intel Xeon. Their results are identical to every decimal place.
2. **The instruction count dropped by 11%.** For `construction[1000]`, instruction time went from 1.079 ms to 0.961 ms. Instruction counts measure how much work the code does, not how fast a machine does it, so only a code change moves them. Cache misses (−10.8%) and memory accesses (−9.2%) dropped with it.
3. **One number I'm not claiming.** The IPv6 lookup benchmark at 10,000 routes also improved by 11.7%, and I didn't touch lookup code. Its instruction count is exactly the same before and after; only its memory access time changed. My guess is that with fewer temporary allocations, the finished table lands at different addresses in memory and the simulated cache behaves a little differently. That's a side effect, not a speedup.

The diff flamegraph also showed something that looked like a regression:

![Diff flamegraph showing a BTreeMap clone_subtree frame marked as a regression](diff-flamegraph-clone-subtree.png)

*Flamegraph 3: one `clone_subtree` frame marked +620%, inside a benchmark that got 17% faster.*

`clone_subtree` is recursive, so it appears as a stack of frames. Taken as a whole, it went from 1.3 ms to 110 µs, 12 times cheaper. The one frame that grew is the clone left over in the benchmark itself, which copies its input table on every iteration: with the big copy gone, all the remaining clone time collapses into that frame. Per-frame diffs of recursive functions are misleading; re-root the flamegraph at the function to see its real total. It also points at a small benchmark fix: Criterion's `iter_batched` would prepare that input copy outside the measured loop.

---

## 4. Conclusion: what improved

- **poptrie:** a one-line change found by reading one flamegraph. Building the table now runs **11% fewer instructions** and makes **19% fewer allocations for IPv4, 23% for IPv6**, with lookups unchanged and all tests passing.
- **The setup cost:** minutes, most of it done by the CodSpeed bot.

What I take away from it:

1. **Count work, not time, when you can.** Instruction and allocation counts don't care which machine ran them. They are the numbers to quote.
2. **Check your benchmark data.** A benchmark that only measures misses tells you nothing about hits.
3. **Look at the whole function, not one frame.** Recursive functions in diff flamegraphs can show a "regression" inside an improvement.
4. **Small changes add up.** This was one line in one library. Code like poptrie runs on every packet; checking every pull request keeps the next unnecessary copy from slipping in.

**Next, in part 2:** the same exercise on [cilium/ebpf](https://github.com/cilium/ebpf), the Go library for loading eBPF programs. A much bigger project, in a language that only supports walltime, on CodSpeed's bare-metal runners.

The fork, with the CodSpeed workflow and the fix, is at [github.com/doniacld/poptrie](https://github.com/doniacld/poptrie), and the results are public on [CodSpeed](https://app.codspeed.io/doniacld/poptrie).

---

## Further reading

- [CodSpeed documentation](https://codspeed.io/docs)
- [CodSpeed memory instrument](https://codspeed.io/docs/instruments/memory)
- [Poptrie: A compressed trie with population count for fast and scalable software IP routing table lookup](https://dl.acm.org/doi/10.1145/2829988.2787474), Asai and Ohara, SIGCOMM 2015
- [Criterion.rs `iter_batched`](https://docs.rs/criterion/latest/criterion/struct.Bencher.html#method.iter_batched)
