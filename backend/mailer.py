#!/usr/bin/env python3
"""GTM Managers form mailer: replaces the Apps Script (Code.gs) on the AWS server.

Listens on 127.0.0.1:8081; nginx proxies POST /api/lead to it. Sends through Gmail SMTP
(smtp.gmail.com:465) as ghanshyam@gtmmanagers.com using an app password read from the
environment (/etc/gtm-mailer.env, root-only). Never commit the password.

 - Internal email -> TO LEAD_TO, CC the team, Reply-To = the person who submitted
 - Confirmation   -> TO the person only (skipped above MAX_CLIENT_PER_HOUR per hour)
 - type=testimonial gets a feedback subject and a short thank-you instead of the lead confirmation
"""
import html, json, os, re, smtplib, ssl, threading, time
from datetime import datetime, timezone, timedelta
from email.message import EmailMessage
from email.utils import formataddr
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs

USER = os.environ["GMAIL_USER"]
PASSWORD = os.environ["GMAIL_APP_PASSWORD"]
LEAD_TO = os.environ.get("LEAD_TO", USER)
LEAD_CC = [x for x in os.environ.get("LEAD_CC", "albin@lal10.com,maneet@lal10.com,alan@lal10.com,ghanshyam@lal10.com").split(",") if x]
SENDER_NAME = "GTM Managers"
SITE_URL = "https://gtmmanagers.com/"
MAX_CLIENT_PER_HOUR = 30
IST = timezone(timedelta(hours=5, minutes=30))
HERE = os.path.dirname(os.path.abspath(__file__))
EMAIL_RE = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")

def _tpl(name):
    try:
        return open(os.path.join(HERE, "templates", name), encoding="utf-8").read()
    except OSError:
        return None

LEAD_HTML, CLIENT_HTML = _tpl("lead.html"), _tpl("client.html")
_lock = threading.Lock()
_recent = {}   # email -> last submit time (60 s per-email rate limit)
_hour = {}     # "YYYYMMDDHH" -> client confirmations sent

def clean(v, n, multiline=False):
    s = str(v or "").replace("\r", "").replace("\x00", "")
    if not multiline:  # single-line fields go into email headers: no line breaks or control characters
        s = re.sub(r"[\x00-\x1f\x7f]+", " ", s)
    return s.strip()[:n]

_ip_hits = {}  # ip -> list of recent submit times (max IP_MAX per IP_WINDOW seconds)
IP_MAX, IP_WINDOW = 5, 600

def ip_allowed(ip):
    now = time.time()
    with _lock:
        hits = [t for t in _ip_hits.get(ip, []) if now - t < IP_WINDOW]
        if len(hits) >= IP_MAX:
            _ip_hits[ip] = hits
            return False
        hits.append(now)
        _ip_hits[ip] = hits
        if len(_ip_hits) > 5000:
            for k in [k for k, v in _ip_hits.items() if not v or now - v[-1] > IP_WINDOW]:
                del _ip_hits[k]
        return True

def fill(tpl, vars):
    return re.sub(r"\{\{(\w+)\}\}", lambda m: vars.get(m.group(1), m.group(0)), tpl)

def send(to, subject, text, html_body=None, cc=None, reply_to=None, from_name=SENDER_NAME):
    msg = EmailMessage()
    msg["From"] = formataddr((from_name, USER))
    msg["To"] = to
    if cc:
        msg["Cc"] = ", ".join(cc)
    if reply_to:
        msg["Reply-To"] = reply_to
    msg["Subject"] = subject
    msg.set_content(text)
    if html_body:
        msg.add_alternative(html_body, subtype="html")
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=ssl.create_default_context(), timeout=30) as s:
        s.login(USER, PASSWORD)
        s.send_message(msg)

def handle(p):
    if p.get("website"):           # honeypot
        return {"ok": True}
    lead = {k: clean(p.get(k), n) for k, n in (("name", 120), ("email", 200), ("company", 160), ("market", 80), ("type", 20))}
    lead["message"] = clean(p.get("message"), 4000, multiline=True)
    lead["email"] = lead["email"].lower()
    if not lead["name"] or not lead["company"] or not EMAIL_RE.match(lead["email"]):
        return {"ok": False, "error": "Please add your name, a valid work email and your company."}
    now = time.time()
    with _lock:
        if now - _recent.get(lead["email"], 0) < 60:
            return {"ok": True}
        _recent[lead["email"]] = now
        hk = time.strftime("%Y%m%d%H", time.gmtime())
        _hour[hk] = _hour.get(hk, 0) + 1
        send_client = _hour[hk] <= MAX_CLIENT_PER_HOUR
        for k in [k for k in _hour if k != hk]:
            del _hour[k]
    testimonial = lead["type"] == "testimonial"
    at = datetime.now(IST).strftime("%-d %b %Y, %-I:%M %p") + " IST"
    text = (("" if send_client else "[Hourly cap reached: no confirmation was sent]\n\n") +
            ("New testimonial / client feedback\n\n" if testimonial else 'New signup from the "Book a GTM call" form\n\n') +
            f"Name: {lead['name']}\nEmail: {lead['email']}\nCompany: {lead['company']}\nTarget market: {lead['market'] or 'Not specified'}\n"
            f"Submitted: {at}\n\nMessage:\n{lead['message'] or '(left blank)'}")
    vars = {"name": html.escape(lead["name"]), "email": html.escape(lead["email"]), "company": html.escape(lead["company"]),
            "market": html.escape(lead["market"] or "Not specified"),
            "message": html.escape(lead["message"]).replace("\n", "<br>") if lead["message"] else '<span style="color:#6B7280;">(left blank)</span>',
            "submitted_at": html.escape(at), "site_url": SITE_URL}
    subject = (("New testimonial / client feedback: " if testimonial else "New lead: ") +
               f"{lead['name']}, {lead['company']} ({lead['market'] or 'n/a'})")
    send(LEAD_TO, subject, text, None if testimonial or not LEAD_HTML else fill(LEAD_HTML, vars),
         cc=LEAD_CC, reply_to=lead["email"], from_name=SENDER_NAME + " Website")
    if send_client:
        try:
            if testimonial:
                send(lead["email"], "Thank you for your feedback | GTM Managers",
                     f"Thanks, {lead['name']}. The team has your feedback. If you agreed to let us publish it, we will email you "
                     "the exact wording for approval before anything goes live.\n\nThe GTM Managers team", reply_to=USER)
            else:
                send(lead["email"], "We received your request | GTM Managers",
                     f"Thanks, {lead['name']}. We have your request. A GTM manager will email you to arrange a time.\n\n"
                     f"Company: {lead['company']}\nTarget market: {lead['market'] or 'Not specified'}\n\n"
                     "Want to add something before the call? Just reply to this email.\n\nThe GTM Managers team",
                     fill(CLIENT_HTML, vars) if CLIENT_HTML else None, reply_to=USER)
        except Exception as e:   # the team already has the lead; a bad client address must not fail the request
            print("client confirmation failed:", e, flush=True)
    return {"ok": True}

class H(BaseHTTPRequestHandler):
    def _json(self, code, obj):
        b = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        self._json(200, {"ok": True, "service": "gtmmanagers-form"})

    def do_POST(self):
        try:
            ip = self.headers.get("X-Real-IP") or self.client_address[0]
            if not ip_allowed(ip):
                self._json(429, {"ok": False, "error": "Too many requests. Please try again in a few minutes or email ghanshyam@gtmmanagers.com."})
                return
            n = min(int(self.headers.get("Content-Length") or 0), 20000)
            raw = self.rfile.read(n).decode("utf-8", "replace")
            p = {k: v[0] for k, v in parse_qs(raw).items()}
            self._json(200, handle(p))
        except Exception as e:
            print("error:", repr(e), flush=True)
            self._json(200, {"ok": False, "error": "Something went wrong. Please email ghanshyam@gtmmanagers.com."})

    def log_message(self, *a):
        pass

if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", 8081), H).serve_forever()
