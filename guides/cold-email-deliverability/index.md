# Cold email deliverability: the rules inboxes enforce.

URL: https://gtmmanagers.com/guides/cold-email-deliverability/
Publisher: GTM Managers (https://gtmmanagers.com/)
Updated: 2026-12-09

To reach the inbox in 2026, authenticate every sending domain with SPF, DKIM and DMARC, keep spam complaints below Google's 0.3% limit, honour unsubscribes quickly, and send modest volumes from separate, warmed domains. Google and Yahoo have enforced these rules for bulk senders since 2024, and Microsoft Outlook since 2025.

## What the big inbox providers require

| Provider | Applies from | Key requirements |
|---|---|---|
| Google (Gmail) | February 2024 | All senders: SPF or DKIM, valid reverse DNS, TLS, spam rate under 0.3%. Bulk senders (5,000+ messages a day to Gmail): SPF and DKIM, DMARC, aligned From domain, one-click unsubscribe for marketing mail. |
| Yahoo | February 2024 | Similar to Google: authentication, DMARC for bulk senders, low complaint rates and easy unsubscribe. |
| Microsoft (Outlook.com, Hotmail, Live) | May 2025 | High-volume senders (5,000+ messages a day): SPF, DKIM and DMARC (at least p=none, aligned); non-compliant mail is filtered and can be rejected. |

Cold email programs rarely hit bulk volumes from a single domain, but meeting the bulk rules anyway is the safest standard.

## How we set up cold email infrastructure

- Buy separate sending domains so your primary domain never sends cold email.
- Configure SPF, DKIM and DMARC on each, plus a custom tracking domain if tracking is used.
- Warm mailboxes gradually before any campaign.
- Verify every contact to keep bounces low.
- Keep daily volume per mailbox modest and send in the recipient's working hours.
- Write plain, relevant messages: complaints, not keywords, are what hurt deliverability.
- Process opt-outs and bounces on every campaign.

## Rules are not only technical

Inbox rules sit alongside the law: CAN-SPAM in the US, and PECR, GDPR and national ePrivacy laws in the UK and Europe. See [Is cold email legal under GDPR?](https://gtmmanagers.com/guides/gdpr-cold-email/)

## Can GTM Managers run this for you?

Check your own domain first with the free [cold email domain checker](https://gtmmanagers.com/free-tools/cold-email-domain-checker/). Deliverability is built into our [cold email service](https://gtmmanagers.com/cold-email-agency/), for the [US](https://gtmmanagers.com/b2b-lead-generation-usa/), [UK](https://gtmmanagers.com/b2b-lead-generation-uk/) and [Europe](https://gtmmanagers.com/b2b-lead-generation-europe/).

## Frequently asked questions

### What is the spam rate limit for Gmail?

Google asks senders to keep the spam rate reported in Postmaster Tools below 0.3%, and recommends staying under 0.1%.

### Do I need DMARC for cold email?

Google, Yahoo and Microsoft require DMARC for bulk senders, and it is good practice for every sending domain. A policy of p=none is the minimum.

### Should I send cold email from my main domain?

No. Use separate domains created and warmed for outreach, so your primary domain's reputation, and your transactional and team email, are never at risk.

### How many cold emails can I send per day?

There is no single safe number. Keep volume per mailbox modest, spread sending across warmed mailboxes and domains, and watch complaint and bounce rates closely.
