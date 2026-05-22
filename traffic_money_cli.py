#!/usr/bin/env python3
import argparse
import os
import random
import textwrap
import urllib.parse
from datetime import datetime, timezone


def make_tracking_link(base_url: str, campaign: str, region: str) -> str:
    params = {
        "campaign": campaign,
        "region": region,
        "source": "cli",
        "ts": datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S"),
        "rid": random.randint(100000, 999999),
    }
    return f"{base_url.rstrip('/')}/?{urllib.parse.urlencode(params)}"


def estimate_revenue(visitors: int, cpm: float, ctr: float, cpc: float) -> float:
    impressions = visitors
    clicks = int(visitors * ctr)
    ad_revenue = impressions * (cpm / 1000.0)
    click_revenue = clicks * cpc
    return ad_revenue + click_revenue


def run_generate(args):
    link = make_tracking_link(args.base_url, args.campaign, args.region)
    print("Tracking link:")
    print(link)


def run_estimate(args):
    revenue = estimate_revenue(args.visitors, args.cpm, args.ctr, args.cpc)
    print(f"Estimated revenue: ${revenue:.2f}")
    print(f"Visitors: {args.visitors}")
    print(f"CPM: ${args.cpm:.2f}")
    print(f"CTR: {args.ctr * 100:.2f}%")
    print(f"CPC: ${args.cpc:.2f}")
    print(f"Clicks: {int(args.visitors * args.ctr)}")


def run_simulate(args):
    print("Campaign simulation")
    for campaign in args.campaigns:
        revenue = estimate_revenue(args.visitors, args.cpm, args.ctr, args.cpc)
        print(f"- {campaign}: ${revenue:.2f} from {args.visitors} visitors")


def run_compare(args):
    print("Traffic revenue comparison")
    for campaign in args.campaigns:
        revenue = estimate_revenue(campaign['visitors'], campaign['cpm'], campaign['ctr'], campaign['cpc'])
        print(
            f"{campaign['name']}: visitors={campaign['visitors']} cpm={campaign['cpm']} ctr={campaign['ctr']:.2%} cpc=${campaign['cpc']:.2f} => revenue=${revenue:.2f}"
        )


def parse_campaign_value(raw: str):
    try:
        name, visitors, cpm, ctr, cpc = raw.split(',')
        return {
            'name': name,
            'visitors': int(visitors),
            'cpm': float(cpm),
            'ctr': float(ctr),
            'cpc': float(cpc),
        }
    except ValueError:
        raise argparse.ArgumentTypeError(
            'Campaign must be name,visitors,cpm,ctr,cpc'
        )


def make_free_site_html(title: str, headline: str, description: str, button_text: str, button_url: str) -> str:
    return f"""<!doctype html>
<html lang=\"en\">
<head>
    <meta charset=\"utf-8\">
    <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">
    <title>{title}</title>
    <link rel=\"stylesheet\" href=\"style.css\">
</head>
<body>
    <header class=\"hero\">
        <div class=\"hero-content\">
            <h1>{title}</h1>
            <p>{headline}</p>
            <a class=\"cta\" href=\"{button_url}\">{button_text}</a>
        </div>
    </header>
    <section class=\"info\">
        <div class=\"container\">
            <h2>Free Traffic Landing Page</h2>
            <p>{description}</p>
            <ul>
                <li>Generate a free website landing page</li>
                <li>Deploy on GitHub Pages, Netlify, or Vercel</li>
                <li>Use the tracking link for affiliates or campaigns</li>
            </ul>
        </div>
    </section>
</body>
</html>
"""


def make_free_site_css() -> str:
    return textwrap.dedent('''
        body {
            margin: 0;
            font-family: Inter, system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            background-color: #0f172a;
            color: #f8fafc;
        }
        .hero {
            min-height: 100vh;
            display: grid;
            place-items: center;
            padding: 2rem;
            background: linear-gradient(135deg, #0f172a 0%, #3b82f6 100%);
        }
        .hero-content {
            max-width: 800px;
            text-align: center;
        }
        h1 {
            font-size: clamp(2.5rem, 5vw, 4.5rem);
            margin: 0 0 1rem;
        }
        p {
            font-size: 1.25rem;
            line-height: 1.8;
            margin: 0 0 1.75rem;
        }
        .cta {
            display: inline-block;
            background: #f97316;
            color: white;
            padding: 1rem 2rem;
            border-radius: 999px;
            text-decoration: none;
            font-weight: 700;
            transition: transform .15s ease, box-shadow .15s ease;
        }
        .cta:hover {
            transform: translateY(-2px);
            box-shadow: 0 12px 24px rgba(0,0,0,.12);
        }
        .info {
            padding: 3rem 1.5rem;
            background: #111827;
        }
        .container {
            max-width: 900px;
            margin: 0 auto;
        }
        ul {
            list-style: none;
            padding: 0;
            margin: 1.5rem 0 0;
        }
        li {
            margin-bottom: .75rem;
            padding-left: 1.5rem;
            position: relative;
        }
        li::before {
            content: '✓';
            position: absolute;
            left: 0;
            color: #34d399;
        }
    ''')


def make_deploy_instructions(service: str, output_dir: str) -> str:
    if service == 'github-pages':
        service_text = textwrap.dedent(f'''
            # Deploy to GitHub Pages

            1. Create a GitHub repository and push the contents of `{output_dir}`.
            2. In repository settings, enable GitHub Pages from the `main` branch or `gh-pages` branch.
            3. Set the publish directory to `/` or `/docs` depending on your repository layout.
            4. Your site will be available at `https://<your-username>.github.io/<repo-name>/`.
        ''')
    elif service == 'netlify':
        service_text = textwrap.dedent(f'''
            # Deploy to Netlify

            1. Create a Netlify account at https://app.netlify.com.
            2. Drag and drop the `{output_dir}` folder into the Deploy panel.
            3. Netlify will publish your free site automatically.
        ''')
    elif service == 'vercel':
        service_text = textwrap.dedent(f'''
            # Deploy to Vercel

            1. Create a Vercel account at https://vercel.com.
            2. Import the project or use the CLI to deploy the `{output_dir}` folder.
            3. Vercel will give you a free URL for the site.
        ''')
    else:
        service_text = '# Free Website Generated\n\nOpen index.html in your browser to preview the landing page.'

    return service_text


def run_website(args):
    if args.base_url and args.campaign:
        button_url = make_tracking_link(args.base_url, args.campaign, args.region)
    elif args.button_url:
        button_url = args.button_url
    else:
        raise SystemExit('Error: provide --button-url or both --base-url and --campaign to generate a tracking link.')

    output_dir = args.output_dir
    os.makedirs(output_dir, exist_ok=True)

    html = make_free_site_html(
        title=args.site_title,
        headline=args.headline,
        description=args.description,
        button_text=args.button_text,
        button_url=button_url,
    )

    css = make_free_site_css()
    instructions = make_deploy_instructions(args.service, output_dir)

    with open(os.path.join(output_dir, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(html)

    with open(os.path.join(output_dir, 'style.css'), 'w', encoding='utf-8') as f:
        f.write(css)

    with open(os.path.join(output_dir, 'README.md'), 'w', encoding='utf-8') as f:
        f.write(instructions)

    print(f'Free website created in {output_dir}/')
    print(f'Open {output_dir}/index.html in your browser or deploy using {args.service}.')


def main():
    parser = argparse.ArgumentParser(
        description='CLI helper for global traffic monetization and affiliate tracking'
    )
    subparsers = parser.add_subparsers(dest='command', required=True)

    generate = subparsers.add_parser('generate', help='Create a tracking/affiliate link')
    generate.add_argument('--base-url', required=True, help='Base destination URL')
    generate.add_argument('--campaign', required=True, help='Campaign name')
    generate.add_argument('--region', default='global', help='Traffic region code')
    generate.set_defaults(func=run_generate)

    estimate = subparsers.add_parser('estimate', help='Estimate earnings from traffic')
    estimate.add_argument('--visitors', type=int, required=True, help='Number of visitors')
    estimate.add_argument('--cpm', type=float, default=5.0, help='Revenue per 1000 impressions')
    estimate.add_argument('--ctr', type=float, default=0.02, help='Click-through rate (0.02 = 2%%)')
    estimate.add_argument('--cpc', type=float, default=0.50, help='Revenue per click')
    estimate.set_defaults(func=run_estimate)

    simulate = subparsers.add_parser('simulate', help='Simulate revenue for campaigns')
    simulate.add_argument('--campaigns', nargs='+', required=True, help='Campaign names')
    simulate.add_argument('--visitors', type=int, default=10000, help='Visitors per campaign')
    simulate.add_argument('--cpm', type=float, default=4.0, help='CPM estimate')
    simulate.add_argument('--ctr', type=float, default=0.015, help='CTR estimate')
    simulate.add_argument('--cpc', type=float, default=0.40, help='CPC estimate')
    simulate.set_defaults(func=run_simulate)

    compare = subparsers.add_parser('compare', help='Compare multiple campaigns')
    compare.add_argument(
        '--campaign',
        action='append',
        required=True,
        type=parse_campaign_value,
        help='Campaign in format name,visitors,cpm,ctr,cpc',
    )
    compare.set_defaults(func=run_compare)

    website = subparsers.add_parser('website', help='Generate a free landing page website')
    website.add_argument('--output-dir', default='free_site', help='Destination folder for the website files')
    website.add_argument('--site-title', default='Free Traffic Landing Page', help='Landing page title')
    website.add_argument('--headline', default='Convert traffic into clicks, leads and revenue with a free website.', help='Page headline')
    website.add_argument('--description', default='Use this free site to promote your traffic offer, collect conversions, and deploy instantly to free hosting.', help='Page description')
    website.add_argument('--button-text', default='Get Started', help='CTA button text')
    website.add_argument('--button-url', help='CTA button URL if not using a tracking link')
    website.add_argument('--base-url', help='Base destination URL for tracking link generation')
    website.add_argument('--campaign', help='Campaign name for tracking link generation')
    website.add_argument('--region', default='global', help='Traffic region code for tracking link')
    website.add_argument('--service', choices=['github-pages', 'netlify', 'vercel', 'none'], default='github-pages', help='Free hosting service to target for instructions')
    website.set_defaults(func=run_website)

    args = parser.parse_args()
    args.func(args)


if __name__ == '__main__':
    main()
