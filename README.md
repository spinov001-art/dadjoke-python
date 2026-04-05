# dadjoke-python 😄

A tiny Python client for the icanhazdadjoke API. Get random dad jokes, search jokes, and build humor into your apps. No API key needed.

## Quick Start

```python
from dadjoke import DadJokeClient

client = DadJokeClient()

# Random joke
joke = client.random()
print(joke)  # "I'm reading a book about anti-gravity. It's impossible to put down!"

# Search jokes
results = client.search("cat")
for j in results:
    print(j)

# Get specific joke by ID
joke = client.get("R7UfaahVfFd")
print(joke)
```

## Installation

```bash
pip install requests
```

## API Reference

| Method | Description |
|--------|-------------|
| `random()` | Get a random dad joke |
| `search(term, page=1, limit=20)` | Search jokes by keyword |
| `get(joke_id)` | Get specific joke by ID |

## Use Cases

- Slack/Discord bot that tells dad jokes
- CLI tool for daily humor
- Loading screen messages
- 404 page content
- Ice breaker generator

## Related Projects

- [iss-tracker-python](https://github.com/spinov001-art/iss-tracker-python) — ISS tracking
- [earthquake-python](https://github.com/spinov001-art/earthquake-python) — Seismic data
- [awesome-no-auth-apis](https://github.com/spinov001-art/awesome-no-auth-apis) — 50+ free APIs

## License

MIT


---

## Need a Custom Tool Built?

I build **production-ready scrapers, APIs, and data tools** — 78+ deployed on Apify, 270+ open-source repos.

📧 **[spinov001@gmail.com](mailto:spinov001@gmail.com)** — **$250 flat rate, 48h delivery.** Describe your project, get a free estimate in 2 hours.

🔧 **[Browse 78+ ready-made tools on Apify →](https://apify.com/knotless_cadence)**

