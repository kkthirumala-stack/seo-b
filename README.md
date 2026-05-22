# Traffic Monetization CLI

A complete CLI tool for generating tracking links, estimating traffic revenue, comparing campaigns, and creating a free landing page website.

## Files

- `traffic_money_cli.py` - main CLI script
- `free_site/` - generated free website output
- `README.md` - instructions and usage

## Installation

Requires Python 3.8+.

```bash
python --version
```

## Usage

Generate a tracking/affiliate link:

```bash
python traffic_money_cli.py generate --base-url https://example.com --campaign demo --region world
```

Estimate revenue from traffic:

```bash
python traffic_money_cli.py estimate --visitors 50000 --cpm 5.0 --ctr 0.02 --cpc 0.45
```

Simulate campaigns:

```bash
python traffic_money_cli.py simulate --campaigns asia europe america --visitors 25000 --cpm 4.0 --ctr 0.015 --cpc 0.40
```

Compare multiple campaigns:

```bash
python traffic_money_cli.py compare --campaign alpha,10000,5.0,0.02,0.50 --campaign beta,20000,4.0,0.015,0.40
```

Generate a free static landing page website:

```bash
python traffic_money_cli.py website --base-url https://example.com --campaign demo --service github-pages
```

This creates the website files in `free_site/`.

## Deploying the free website

The generated `free_site/README.md` includes instructions for deploying to GitHub Pages, Netlify, or Vercel.

## Notes

- The CLI is a starting point for monetization workflows.
- Real revenue requires traffic, proper ad/affiliate accounts, and compliance.
