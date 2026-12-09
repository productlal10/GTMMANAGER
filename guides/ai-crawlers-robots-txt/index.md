# AI crawlers and robots.txt: which to allow.

URL: https://gtmmanagers.com/guides/ai-crawlers-robots-txt/
Publisher: GTM Managers (https://gtmmanagers.com/)
Updated: 2026-12-09

OpenAI, Anthropic and Google each separate AI search from AI training. To be cited in ChatGPT, allow OAI-SearchBot and ChatGPT-User. To be cited in Claude, allow Claude-SearchBot and Claude-User. For Gemini and AI Overviews, allow Googlebot. GPTBot, ClaudeBot and Google-Extended control training use, and you can decide about them separately.

## The crawlers that matter

| Company | User agent | Used for | Affects being cited? |
|---|---|---|---|
| OpenAI | OAI-SearchBot | ChatGPT search results | Yes |
| OpenAI | ChatGPT-User | Pages fetched for a user's request | Yes |
| OpenAI | GPTBot | Model training | No (training only) |
| Anthropic | Claude-SearchBot | Claude search result quality | Yes |
| Anthropic | Claude-User | Pages fetched for a user's request | Yes |
| Anthropic | ClaudeBot | Model training | No (training only) |
| Google | Googlebot | Google Search, AI Overviews, AI Mode | Yes |
| Google | Google-Extended | Gemini training and grounding in some Gemini products (a token, not a separate crawler) | Does not affect Google Search |

Names and behaviour come from each company's published crawler documentation; check it again before making a decision, because the lists change.

## A robots.txt that allows AI search

```
# Allow search and user fetches from AI assistants
User-agent: OAI-SearchBot
User-agent: ChatGPT-User
User-agent: Claude-SearchBot
User-agent: Claude-User
User-agent: Googlebot
Allow: /

# Training crawlers: allow or disallow, your choice
User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
Allow: /

Sitemap: https://example.com/sitemap.xml
```
To opt out of training but stay citable, change the second block to `Disallow: /`. See ours at [gtmmanagers.com/robots.txt](https://gtmmanagers.com/robots.txt).

## Check more than robots.txt

- **CDN and firewall rules**: bot protection can block AI crawlers even when robots.txt allows them.
- **JavaScript rendering**: keep main text in the HTML; not every AI fetcher runs scripts.
- **Server logs**: look for the user agents above to confirm they are reaching you and getting 200 responses.

## Part of the AI search guide

This guide is part of [AI search optimization: the complete guide](https://gtmmanagers.com/ai-search/), which covers ChatGPT, Claude and Gemini step by step. To have it done for you, see [AI search optimization (GEO and AEO)](https://gtmmanagers.com/ai-search-optimization/).

## Sources

Checked on 2026-12-09 against each company's own documentation:

- OpenAI: Overview of OpenAI crawlers
- Anthropic: Does Anthropic crawl data from the web, and how can site owners block the crawler?
- Google: List of Google's common crawlers
- Google: How the Google-Extended product token works

## Frequently asked questions

### Should I block GPTBot?

It depends on whether you are comfortable with your public content being used to train OpenAI models. Blocking GPTBot does not remove your site from ChatGPT search; that is controlled by OAI-SearchBot.

### Which robots.txt user agent controls ChatGPT search?

OAI-SearchBot. OpenAI says sites that block it will not be shown in ChatGPT search answers, apart from plain navigational links.

### Which user agents does Anthropic use?

ClaudeBot for training, Claude-SearchBot for search result quality and Claude-User for pages fetched at a user's request. Anthropic says they respect robots.txt.

### Does Google-Extended block AI Overviews?

No. Google states that Google-Extended does not affect inclusion or ranking in Google Search, and AI Overviews are part of Search.
