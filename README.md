# Design For Beauty

`design-for-beauty` is a standard `SKILL.md`-based skill package that wraps the full `DESIGN.md` collection under `awesome-design-md/design-md` into a reusable, installable library for both Codex and Claude.

It gives agents a single shared entrypoint:

- `SKILL.md` for the skill logic
- `references/catalog.md` for lightweight discovery
- `references/design-md/**/DESIGN.md` for the full bundled references

## Features

- Cross-platform skill packaging for both Codex and Claude
- Ships all bundled `DESIGN.md` references inside this repository
- Uses a catalog-first workflow so agents do not need to load the full reference library into context
- Includes a one-command installer for Codex, Claude, or both
- Keeps license terms aligned with the upstream `awesome-design-md` repository

## Quick Start

Install to both Codex and Claude:

```bash
./scripts/install.sh --target all
```

Install only to Codex:

```bash
./scripts/install.sh --target codex
```

Install only to Claude:

```bash
./scripts/install.sh --target claude
```

Use copy mode instead of symlinks:

```bash
./scripts/install.sh --target all --mode copy --force
```

## Installed Locations

By default the installer uses user-level skill directories:

- Codex: `${CODEX_HOME:-~/.codex}/skills/design-for-beauty`
- Claude: `${CLAUDE_HOME:-~/.claude}/skills/design-for-beauty`

The default install mode is `symlink`, so updates in this repository are reflected immediately.

## Example Prompts

- `参考 Stripe 和 Linear，给我做一个开发者产品首页。`
- `Make this dashboard feel closer to Apple, but keep the existing information density.`
- `Give me 3 visual directions for an AI coding product using bundled DESIGN.md references.`

## Repository Layout

```text
design-for-beauty/
├── SKILL.md
├── README.md
├── LICENSE
├── agents/
│   └── openai.yaml
├── references/
│   ├── catalog.md
│   ├── catalog.json
│   └── design-md/
│       └── <slug>/DESIGN.md
└── scripts/
    ├── install.sh
    └── sync_from_awesome.py
```

## Refreshing The Bundled References

If your local `awesome-design-md` checkout has changed, rebuild the bundled references:

```bash
python3 ./scripts/sync_from_awesome.py \
  --source-root /Users/cc/Documents/GitHub/awesome-design-md
```

This updates:

- `references/design-md/**/DESIGN.md`
- `references/catalog.md`
- `references/catalog.json`

## DESIGN.md Reference Source

The bundled `DESIGN.md` files in this repository are derived from:

- Upstream repository: [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md)
- Upstream source directory: [`design-md/`](https://github.com/VoltAgent/awesome-design-md/tree/main/design-md)
- Local source snapshot used for the initial packaging: `/Users/cc/Documents/GitHub/awesome-design-md/design-md`

This repository does not claim ownership of any referenced brand identity. It packages the public `DESIGN.md` collection into an installable skill format for agent workflows.

## License

This repository keeps the same license as `awesome-design-md`: MIT. See [LICENSE](/Users/cc/Documents/GitHub/design-for-beauty/LICENSE).
