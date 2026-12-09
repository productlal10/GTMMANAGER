# Cold email domain checker: is your domain ready to send?

URL: https://gtmmanagers.com/free-tools/cold-email-domain-checker/
Publisher: GTM Managers (https://gtmmanagers.com/)
Updated: 2026-12-09

Enter a domain to check its four email authentication basics: MX records, one valid SPF record, a DKIM key and a DMARC policy. Gmail and Yahoo require SPF, DKIM and DMARC from bulk senders, and missing records are a common reason cold email lands in spam. The check runs in your browser using public DNS; nothing is stored.

## Check a domain

DomainCheck domain →

## What each check means

| Record | What it does | What good looks like |
|---|---|---|
| MX | Tells the internet which servers receive mail for the domain | At least one MX record, so replies and bounces arrive |
| SPF | Lists the services allowed to send as the domain | Exactly one TXT record starting v=spf1, ending ~all or -all, under 10 DNS lookups |
| DKIM | Signs each email so receivers can verify it was not altered | A published key for the selector your email provider uses |
| DMARC | Tells receivers what to do when SPF or DKIM fail, and where to send reports | One record at _dmarc with p=none at minimum, moving to quarantine or reject, plus a rua report address |

## Why authentication is not enough

Passing these checks is the minimum. Inbox placement for cold email also depends on sending from **separate domains** rather than your main one, warming new mailboxes, verifying lists, keeping volume per mailbox low and writing messages people want to reply to. See the [cold email deliverability guide](https://gtmmanagers.com/guides/cold-email-deliverability/) and [email warm-up guide](https://gtmmanagers.com/guides/email-warmup/).

## Frequently asked questions

### How do I check if my domain has SPF, DKIM and DMARC?

Enter the domain in the checker above. It looks up the MX, SPF and DMARC records and tries common DKIM selectors through public DNS, then tells you what is missing and how to fix it.

### What are the Gmail and Yahoo bulk sender requirements?

Since February 2024, Gmail and Yahoo require bulk senders to authenticate with SPF and DKIM, publish a DMARC policy (p=none is the minimum), make unsubscribing easy and keep spam complaints low.

### Why does the checker not find my DKIM key?

DKIM keys sit under a selector chosen by your email provider. The checker tries common selectors such as google, selector1 and selector2. If your provider uses a custom selector, check its admin console.

### Should I send cold email from my main domain?

No. Use separate sending domains so that any deliverability problem from outbound cannot affect your main domain's everyday email.
