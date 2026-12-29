---
date: 2026-12-18
topic: Homelab
---
# Drawing a map of my homelab

A box labelled “server” tells me very little when a page won’t load. The question I want my diagram to answer is much smaller. What has to happen for a laptop on the sofa to open the dashboard?

Here’s a tiny example. I draw the lookup separately because the DNS server doesn’t forward the page request.

```
laptop  ── name lookup ──> DNS resolver
laptop  ── HTTPS ────────> reverse proxy ──> dashboard
```

## Label the arrows

For each arrow I write down the destination name, the port, and the file that controls the connection. The last one is easy to forget. Six months later, knowing where to change a setting is often more useful than knowing its current value.

Then I try reading the drawing backwards. If I move the dashboard to another machine, which labels must change? In this example, the answer might be just the upstream address in the proxy configuration.

That’s my test for whether a diagram is worth keeping. It should help me plan the next change.
