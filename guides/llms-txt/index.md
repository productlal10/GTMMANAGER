# What is llms.txt? Format, example and value.

URL: https://gtmmanagers.com/guides/llms-txt/
Publisher: GTM Managers (https://gtmmanagers.com/)
Updated: 2026-12-09

llms.txt is a plain Markdown file at the root of a website (/llms.txt) that gives large language models a short summary of the site and links to its most useful pages. It was proposed in September 2024 by Jeremy Howard of Answer.AI. It is a proposal, not an official standard, and no major AI provider has said it uses llms.txt to rank or cite sites, but it is cheap to publish and helps whenever an assistant fetches it.

## The format

The proposal uses Markdown in a fixed order: an H1 with the site or company name, a short blockquote summary, optional notes, then H2 sections that list links with a one-line description each. An `## Optional` section marks links that can be skipped when context is short. A companion file, `llms-full.txt`, often holds the full text.

```
# GTM Managers

> Go-to-market and B2B lead generation agency. A senior GTM manager runs outbound email, LinkedIn outreach and AI search optimization for B2B companies selling into the US, UK, Europe, Japan and the Middle East.

## Services
- [Go-to-market agency](https://gtmmanagers.com/go-to-market-agency/): done-for-you GTM
- [AI search optimization](https://gtmmanagers.com/ai-search-optimization/): GEO and AEO

## Optional
- [Full detail](https://gtmmanagers.com/llms-full.txt)
```
See ours live at [gtmmanagers.com/llms.txt](https://gtmmanagers.com/llms.txt) and [llms-full.txt](https://gtmmanagers.com/llms-full.txt).

## llms.txt vs robots.txt vs sitemap.xml

| File | Audience | Purpose |
|---|---|---|
| robots.txt | All crawlers | Allow or block crawling |
| sitemap.xml | Search engines | List every URL to crawl, with dates |
| llms.txt | Language models and AI agents | Summarise the site and point to the best pages, in Markdown |

## Does llms.txt help SEO or AI rankings?

Not directly, as far as anyone has confirmed. OpenAI, Anthropic and Google do not list llms.txt in their crawler or AI search documentation, and Google's guide to AI features says no special files or markup are needed. Its value is practical: when an agent or assistant does fetch it, it gets your key facts in one small, clean file. Treat it as a low-cost extra, after crawler access, answer-first pages and independent mentions.

## How to create one

- Write a one-paragraph description of the company: what you do, for whom, where.
- List your most important pages by section, each with a one-line description.
- Save it as `/llms.txt` at the root of your domain, served as plain text.
- Optionally publish `/llms-full.txt` with the main answers from each page.
- Regenerate both whenever pages change; ours are built automatically with the site.

## Part of the AI search guide

This guide is part of [AI search optimization: the complete guide](https://gtmmanagers.com/ai-search/), which covers ChatGPT, Claude and Gemini step by step. To have it done for you, see [AI search optimization (GEO and AEO)](https://gtmmanagers.com/ai-search-optimization/).

## Sources

Checked on 2026-12-09 against each company's own documentation:

- llmstxt.org: The /llms.txt file (proposal by Jeremy Howard, 2024)
- Google Search Central: AI features and your website

## Frequently asked questions

### What is llms.txt used for?

llms.txt gives AI models and agents a short Markdown summary of a website with links to its key pages, so they can understand the site quickly when they fetch it.

### Is llms.txt an official standard?

No. It is a proposal published in September 2024 by Jeremy Howard of Answer.AI. Many sites publish one, but it is not an official web standard.

### Does Google use llms.txt?

Google does not mention llms.txt in its guidance for AI features. It says AI Overviews and AI Mode use pages that are indexed and eligible for a snippet in Google Search, with no special markup required.

### Where do I put llms.txt?

At the root of your domain, for example https://example.com/llms.txt, served as plain text.
