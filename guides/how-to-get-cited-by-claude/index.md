# How to get cited by Claude: be the source Claude quotes.

URL: https://gtmmanagers.com/guides/how-to-get-cited-by-claude/
Publisher: GTM Managers (https://gtmmanagers.com/)
Updated: 2026-12-09

To be cited by Claude, allow Anthropic's Claude-SearchBot and Claude-User crawlers in robots.txt, publish pages that answer one buyer question clearly in the first paragraph, support claims with sources and numbers, and keep your company described the same way on independent sites. When Claude searches the web, it quotes and links the pages that answer the question most directly.

## How Claude finds pages

Claude can search the web and fetch pages when a user asks a question that needs current information, and it cites the sources it uses. Anthropic documents three crawlers:

| User agent | What it does | Allow it? |
|---|---|---|
| Claude-SearchBot | Crawls pages to improve the quality of Claude's search results | Yes, if you want to be cited |
| Claude-User | Fetches a page when a Claude user asks a question that needs it | Yes |
| ClaudeBot | Collects public web content that may be used to train Anthropic's models | Your choice; separate from search |

Anthropic says its crawlers respect robots.txt, including `Crawl-delay`. Blocking Claude-SearchBot or Claude-User can reduce your site's visibility in Claude's answers. See [AI crawlers and robots.txt](https://gtmmanagers.com/guides/ai-crawlers-robots-txt/).

## Steps to get cited by Claude

- **Allow Claude-SearchBot and Claude-User**, and check that your CDN or bot protection does not challenge them.
- **Write for retrieval:** one question per page, the answer in the first paragraph, and question-style headings that each work on their own.
- **Be precise.** Claude tends to quote specific, verifiable statements; vague marketing lines are rarely quoted.
- **Cite your sources** and date your pages, so the content can be checked and is visibly current.
- **Use tables** for comparisons and lists for steps; they are easy to extract accurately.
- **Publish a plain-text summary** such as [llms.txt](https://gtmmanagers.com/guides/llms-txt/) and a clean text version of key pages, so a fetch returns your key facts quickly.
- **Be consistent off-site.** Use the same company description, services and markets on directories, profiles and partner pages.
- **Test in Claude** with web search on: ask your buyers' questions monthly and record whether and how you are cited.

## What Claude is unlikely to cite

- Pages that need JavaScript to show their main text.
- Pages behind logins, cookie walls that hide content, or aggressive bot challenges.
- Thin pages that repeat a keyword without answering anything.

## Part of the AI search guide

This guide is part of [AI search optimization: the complete guide](https://gtmmanagers.com/ai-search/), which covers ChatGPT, Claude and Gemini step by step. To have it done for you, see [AI search optimization (GEO and AEO)](https://gtmmanagers.com/ai-search-optimization/).

## Sources

Checked on 2026-12-09 against each company's own documentation:

- Anthropic: Does Anthropic crawl data from the web, and how can site owners block the crawler?
- llmstxt.org: The /llms.txt file (proposal by Jeremy Howard, 2024)

## Frequently asked questions

### How do I get my website cited by Claude?

Allow Claude-SearchBot and Claude-User in robots.txt, answer buyer questions directly on clear, well-sourced pages, and keep your company described consistently on independent sites. Claude cites the pages that answer a question most directly.

### What is ClaudeBot?

ClaudeBot is Anthropic's crawler for collecting public web content that may be used to train its models. It is separate from Claude-SearchBot, which supports Claude's search results, and Claude-User, which fetches pages for users.

### Does blocking ClaudeBot stop Claude from citing my site?

Not by itself. Search and user fetches use Claude-SearchBot and Claude-User. Blocking those can reduce your visibility in Claude's answers.

### Does Claude use llms.txt?

Anthropic has not said that Claude uses llms.txt to rank or cite sites. It is still a useful plain-text summary when Claude or another assistant fetches your site, and it costs little to publish.
