# Plan for a missing GPU host

Explore a sanitized home lab design with always-on storage and optional GPU compute. Simulate outages without connecting to any device.

```mermaid
flowchart TD
  A[Always-on hub] --> B[Storage]
  A --> C[Preferred GPU worker]
  A --> D[Local fallback]
```

## Run the example

Use Python 3.9+. Edit topology.json to add services. Each alternative lists all roles it needs, in preference order. The model checks dependency availability only. Rehearse recovery and verify restored data separately.

```sh
python3 simulate.py gpu
```

![Example run](example.png)

[Field guide](https://thomasphall.github.io/posts/home-lab-overview/) · [Thomas Hall](https://github.com/thomasphall)

Personal project. Linked articles and excerpts by Thomas Hall are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
