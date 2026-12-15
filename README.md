# Awesome Python Reasoning

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

A curated list of Python libraries, tools, and resources for structured reasoning, mental models, and decision-making.

> **Mental models** are cognitive frameworks that help humans and AI agents interpret problems, make decisions, and reason about complex systems. This list focuses on **executable tools** — libraries, SDKs, and platforms that let you apply mental models programmatically, not just read about them.

## Contents

- [Python Libraries](#python-libraries)
- [Claude Code Skills](#claude-code-skills)
- [Curated Lists](#curated-lists)
- [LLM Reasoning Research](#llm-reasoning-research)
- [Neurosymbolic & Logic Reasoning](#neurosymbolic--logic-reasoning)
- [Decision-Making Tools](#decision-making-tools)
- [Content & Learning Resources](#content--learning-resources)
- [Contributing](#contributing)

---

## Python Libraries

Libraries that provide programmatic access to mental models or reasoning operators.

- [base120](https://github.com/hummbl-io/base120) (internal repo — fleet members only) - 120 reasoning operators across 6 transformation families (Perspective, Inversion, Composition, Decomposition, Recursion, Systems). Stdlib-only Python SDK, CLI, MCP server, append-only ledger. Zero dependencies. ![Stars](https://img.shields.io/github/stars/hummbl-io/base120) (internal repo — fleet members only)
- [pyreason](https://github.com/lab-v2/pyreason) - Explainable inference software supporting annotated, real-valued, graph-based and temporal logic. Neurosymbolic reasoning framework. ![Stars](https://img.shields.io/github/stars/lab-v2/pyreason)
- [semantic-router](https://github.com/aurelio-labs/semantic-router) - Superfast AI decision making and intelligent processing of multi-modal data. Route inputs to decisions using semantic similarity. ![Stars](https://img.shields.io/github/stars/aurelio-labs/semantic-router)

## Claude Code Skills

Mental model and reasoning skill packs for Claude Code and other Agent Skills-compatible tools.

- [cc-thinking-skills](https://github.com/tjboudreaux/cc-thinking-skills) - 28 eval-informed mental models and critical-thinking skills for Claude Code, GitHub Copilot, Codex, Cursor. ![Stars](https://img.shields.io/github/stars/tjboudreaux/cc-thinking-skills)
- [mental-models-os](https://github.com/darnoux/mental-models-os) - 80 operational mental models as Claude Code skills with model chaining. ![Stars](https://img.shields.io/github/stars/darnoux/mental-models-os)
- [claude-skills-mental-models](https://github.com/cyperx84/claude-skills-mental-models) - Mental models and cognitive frameworks as Claude Code skills for better decision-making. ![Stars](https://img.shields.io/github/stars/cyperx84/claude-skills-mental-models)
- [premortem](https://github.com/AndyShaman/premortem) - Premortem skill for Claude Code — finds the concrete ways a plan could fail before commitment. Multi-agent silent scan, mitigation triplets. ![Stars](https://img.shields.io/github/stars/AndyShaman/premortem)

## Curated Lists

Awesome-lists of mental models, cognitive biases, and thinking tools.

- [awesome-concepts](https://github.com/lukasz-madon/awesome-concepts) - Awesome list about all kinds of interesting topics: Laws, Principles, Mental Models, Cognitive Biases. ![Stars](https://img.shields.io/github/stars/lukasz-madon/awesome-concepts)
- [awesome-mental-models](https://github.com/AdrienLemaire/awesome-mental-models) - Curated list of awesome mental models, heuristics, intuition pumps, atomic habits, tools for thought. ![Stars](https://img.shields.io/github/stars/AdrienLemaire/awesome-mental-models)

## LLM Reasoning Research

Libraries for LLM reasoning research (training, inference, evaluation). These are in a different category from mental-models libraries but are often relevant.

- [llm-reasoners](https://github.com/maitrix-org/llm-reasoners) - A library for advanced large language model reasoning. Includes reasoning algorithms, evaluation frameworks, and training tools. ![Stars](https://img.shields.io/github/stars/maitrix-org/llm-reasoners)
- [RAT-retrieval-augmented-thinking](https://github.com/Doriandarko/RAT-retrieval-augmented-thinking) - Improves AI responses by leveraging DeepSeek's reasoning capabilities to guide other models through a structured thinking process. ![Stars](https://img.shields.io/github/stars/Doriandarko/RAT-retrieval-augmented-thinking)
- [thinkchain](https://github.com/martinbowling/thinkchain) - Advanced Claude streaming interface with interleaved thinking, dynamic tool discovery, and MCP integration. ![Stars](https://img.shields.io/github/stars/martinbowling/thinkchain)

## Neurosymbolic & Logic Reasoning

Libraries that combine neural networks with symbolic logic for reasoning.

- [pyreason](https://github.com/lab-v2/pyreason) - Explainable inference software supporting annotated, real-valued, graph-based and temporal logic. (Also listed in Python Libraries.) ![Stars](https://img.shields.io/github/stars/lab-v2/pyreason)
- [KAG](https://github.com/OpenSPG/KAG) - Logical form-guided reasoning and retrieval framework based on OpenSPG engine and LLMs. ![Stars](https://img.shields.io/github/stars/OpenSPG/KAG)

## Decision-Making Tools

Tools for structured decision-making, planning, and risk analysis.

- [semantic-router](https://github.com/aurelio-labs/semantic-router) - Superfast AI decision making and intelligent processing of multi-modal data. (Also listed in Python Libraries.) ![Stars](https://img.shields.io/github/stars/aurelio-labs/semantic-router)
- [PageIndex](https://github.com/VectifyAI/PageIndex) - Document index for vectorless, reasoning-based RAG. ![Stars](https://img.shields.io/github/stars/VectifyAI/PageIndex)

## Content & Learning Resources

Non-executable resources for learning about mental models and reasoning.

- [Farnam Street - Mental Models](https://fs.blog/mental-models/) - Detailed explanations of ~100 mental models with examples and application guidance.
- [Poor Charlie's Almanack](https://www.poorcharliesalmanack.com/) - Charlie Munger's wisdom on building a "latticework of mental models."
- [Thinking, Fast and Slow](https://en.wikipedia.org/wiki/Thinking,_Fast_and_Slow) - Daniel Kahneman's framework for System 1 and System 2 thinking.

---

## Contributing

Contributions are welcome! Please read the [contribution guidelines](CONTRIBUTING.md) before submitting a pull request.

### Criteria for inclusion

- **Python libraries**: Must be installable via `pip` or source, with a public GitHub repo. Mental-models or reasoning-focused.
- **Claude Code skills**: Must be a skill pack that includes mental models or reasoning frameworks.
- **Curated lists**: Must focus on mental models, cognitive biases, or thinking tools.
- **LLM reasoning research**: Must be a Python library for LLM reasoning (training, inference, or evaluation).
- **Content resources**: Must be freely accessible and high-quality.

### How to add a project

1. Fork this repository
2. Add your project to the appropriate section, sorted by star count (descending)
3. Include the project name, link, and a one-line description
4. Include the star badge: `![Stars](https://img.shields.io/github/stars/owner/repo)`
5. Submit a pull request

---

## License

[![CC0](https://mirrors.creativecommons.org/presskit/buttons/88x31/svg/cc-zero.svg)](https://creativecommons.org/publicdomain/zero/1.0/)

To the extent possible under law, the contributors of this list have waived all copyright and related or neighboring rights to this work.


## HUMMBL Ecosystem

This repo is part of the [HUMMBL](https://github.com/hummbl-io) AI governance architecture.

| Repo | Purpose |
|------|---------|
| [hummbl-governance](https://github.com/hummbl-io/hummbl-governance) (internal repo — fleet members only) | Governance runtime — kill switch, circuit breaker, cost governor, 34 primitives |
| [mcp-server](https://github.com/hummbl-io/mcp-server) (internal repo — fleet members only) | MCP server for Base120 mental models — 120 reasoning operators for Claude/Cursor |
| [base120](https://github.com/hummbl-io/base120) (internal repo — fleet members only) | 120 mental models for structured reasoning — stdlib-only Python library |
| [crab](https://github.com/hummbl-io/crab) (internal repo — fleet members only) | CRAB protocol — Check, Reason, Act, Bus for multi-agent turn execution |
| [docs](https://github.com/hummbl-io/docs) (internal repo — fleet members only) | Canonical public documentation — Mintlify-powered |
| [hummbl-toolkit](https://github.com/hummbl-io/hummbl-toolkit) (internal repo — fleet members only) | HUMMBL utility toolkit |

Learn more at [hummbl.io](https://www.hummbl.io).

---

## Author

**Reuben Bowlby** — Founder, [HUMMBL](https://github.com/hummbl-io)

- GitHub: [@hummbl-io](https://github.com/hummbl-io)
- X/Twitter: [@ReubenBowlby](https://x.com/ReubenBowlby)
- LinkedIn: [reuben-bowlby](LinkedIn: reuben-bowlby)
- Website: [hummbl.io](https://www.hummbl.io)
