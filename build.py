"""
Build the shareable case studies.

    python build.py

These describe systems I designed and operate, at the level of engineering
decisions. They deliberately contain no employer data: no client name, no real
figures beyond rounded scale, no table or workflow names, no colleagues, no
rendered reports. What is here is the design reasoning, which is mine and is the
part a hiring manager actually wants.

The systems generalise: every one of them solves a problem any multi-site
food-service operation has.
"""
import html
import os

HERE = os.path.dirname(os.path.abspath(__file__))
E = html.escape

CSS = """
*{box-sizing:border-box}
:root{
  --parchment:#fef9ef; --card:#f5eee1; --ink:#111111; --body:#333333;
  --soft:#515151; --line:rgba(17,17,17,.16); --cyan:#5ac1e5; --cyan-soft:#e8f3f8;
  --dark:#2b2622; --bad:#b91c1c;
  --sans:"Space Grotesk",-apple-system,BlinkMacSystemFont,"Segoe UI",system-ui,sans-serif;
  --mono:"Space Mono","Courier New",ui-monospace,monospace;
}
html{scroll-behavior:smooth}
body{margin:0;background:var(--parchment);color:var(--body);font:16px/1.65 var(--sans);
  -webkit-font-smoothing:antialiased}
.wrap{max-width:820px;margin:0 auto;padding:64px 32px}
.eyebrow{font-family:var(--mono);font-size:.76rem;letter-spacing:.20em;text-transform:uppercase;
  color:var(--cyan);font-weight:700;margin-bottom:16px}
h1{font-size:clamp(1.9rem,4.6vw,2.9rem);line-height:1.08;margin:0 0 16px;letter-spacing:-.02em;
  color:var(--ink);font-weight:700}
h2{font-family:var(--mono);font-size:.92rem;font-weight:700;letter-spacing:.20em;text-transform:uppercase;
  color:var(--cyan);margin:48px 0 14px;padding-bottom:7px;border-bottom:1px solid var(--line)}
h3{font-size:1.08rem;color:var(--ink);margin:30px 0 8px;font-weight:700}
.tagline{font-size:1.2rem;color:var(--ink);margin:0 0 10px}
.role{font-family:var(--mono);font-size:.8rem;color:var(--soft);margin-bottom:34px}
p{margin:0 0 15px;max-width:40em}
.lede{font-size:1.06rem;color:var(--ink)}
ul{margin:0 0 15px;padding-left:20px;max-width:40em}li{margin-bottom:9px}
strong{color:var(--ink)}
code{font-family:var(--mono);font-size:.85em;background:var(--card);color:var(--ink);
  padding:1px 6px;border-radius:4px;border:1px solid var(--line)}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:12px;margin:26px 0}
.stat{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:15px}
.stat b{display:block;font-family:var(--mono);font-size:1.55rem;line-height:1.15;color:var(--ink)}
.stat span{font-size:.71rem;color:var(--ink);text-transform:uppercase;letter-spacing:.09em;font-weight:600}
.flow{display:flex;flex-wrap:wrap;gap:9px;margin:24px 0}
.step{flex:1 1 150px;background:var(--card);border:1px solid var(--line);
  border-left:3px solid var(--cyan);border-radius:8px;padding:14px}
.step b{display:block;font-family:var(--mono);font-size:.68rem;text-transform:uppercase;
  letter-spacing:.12em;color:var(--cyan);margin-bottom:6px}
.step span{font-size:.86rem;color:var(--ink)}
.decision{background:var(--card);border:1px solid var(--line);border-radius:8px;
  padding:20px 24px;margin:22px 0}
.decision h3{margin-top:0}
.decision .why{font-size:.93rem;color:var(--body);border-left:3px solid var(--cyan);
  padding-left:14px;margin-top:12px}
.note{background:var(--cyan-soft);border-left:3px solid var(--cyan);border-radius:0 8px 8px 0;
  padding:15px 19px;margin:22px 0;font-size:.93rem;color:var(--ink);max-width:40em}
.stack{font-family:var(--mono);font-size:.84rem;color:var(--ink);background:var(--card);
  border:1px solid var(--line);border-radius:8px;padding:15px 18px;margin:20px 0}
.toc{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:14px;margin-top:30px}
.toc a{display:block;background:var(--card);border:1px solid var(--line);border-radius:8px;
  padding:20px;text-decoration:none;color:var(--body)}
.toc a:hover{border-color:var(--cyan)}
.toc b{display:block;font-size:1.03rem;margin-bottom:7px;color:var(--ink)}
.toc span{font-size:.86rem}
a{color:#0e7490;text-decoration-color:var(--cyan)}
footer{margin-top:64px;padding-top:22px;border-top:1px solid var(--line);
  font-size:.85rem;color:var(--soft)}
@media print{.wrap{max-width:100%;padding:0}a{color:inherit}}
"""


def page(title, body):
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{E(title)}</title><style>{CSS}</style></head>'
            f'<body><div class="wrap">{body}</div></body></html>')


def decision(title, body, why):
    return (f'<div class="decision"><h3>{title}</h3><p>{body}</p>'
            f'<div class="why"><strong>Why it mattered.</strong> {why}</div></div>')


def stats(pairs):
    return '<div class="stats">' + ''.join(
        f'<div class="stat"><b>{v}</b><span>{k}</span></div>' for k, v in pairs) + '</div>'


def flow(steps):
    return '<div class="flow">' + ''.join(
        f'<div class="step"><b>{n}</b><span>{d}</span></div>' for n, d in steps) + '</div>'


CONTEXT = ('a 12-location restaurant group')
FOOTER = ('<footer>Fabian Guiliani · Backend &amp; Data Engineer · Atlanta, GA<br>'
          'Systems I designed and operate. Described at the level of engineering decisions — '
          'no employer data, figures rounded or relative.</footer>')

CASES = []

# ─────────────────────────────────────────────────────────────────────────────
CASES.append(dict(
    id='warehouse',
    title='Building an analytics warehouse that survives being reloaded',
    tagline=f'A layered PostgreSQL warehouse for {CONTEXT}: ~850 relations, ~20 million rows, four databases.',
    role='Design and implementation · Postgres, Node.js · ongoing',
    body=(
        '<h2>The problem</h2>'
        '<p class="lede">Operational data arrived from eight vendor systems — point of sale, invoicing, '
        'labor, scheduling, IoT sensors, guest feedback, catering, reservations — each with its own '
        'shape, its own idea of what a "location" is, and its own habit of changing without notice. '
        'Reports were built directly against whatever each vendor returned. Two dashboards could '
        'disagree about revenue and nobody could say which was right.</p>'

        '<h2>What I built</h2>'
        + flow([('1 · Raw', 'Vendor payloads stored exactly as received, append-only'),
                ('2 · Core', 'Conformed dimensions and facts, one definition each'),
                ('3 · Marts', 'The only surface reports are allowed to read')]) +

        '<p>The raw layer is not optional and it is not a backup. When a transform has a bug — and it '
        'will — you re-derive from raw instead of re-pulling from a vendor whose data has since '
        'changed. It is also the only honest answer to "why was this number different last month?"</p>'

        '<h2>The decisions that mattered</h2>'

        + decision(
            'The grain is stated once and enforced by a constraint',
            'Every fact table declares its grain in a comment and enforces it with a unique key on the '
            'source system\'s natural identifiers. Loads are upserts against that key.',
            'That single constraint is the entire difference between a pipeline you can safely re-run '
            'and one you cannot. Reloading a day becomes idempotent instead of doubling it — which '
            'means backfills, corrections and retries stop being dangerous operations.')

        + decision(
            'Bulk loads use array unnesting, not multi-row VALUES',
            'Each column is passed as one array parameter and unnested server-side, so a batch of any '
            'size is one round trip with a constant parameter count.',
            'The obvious approach — one INSERT with many VALUES tuples — hits Postgres\' 65,535 '
            'parameter ceiling at around 6,500 rows of ten columns, and produces a query plan the size '
            'of a novel. Unnesting removes the ceiling entirely and keeps ingestion lag under a minute.')

        + decision(
            'Upserts suppress no-op writes',
            'The conflict clause only updates when the incoming row actually differs from the stored one.',
            'Without it, a nightly reload that changes nothing still rewrites every row: new tuple '
            'versions, write-ahead log, index churn and a vacuum bill. Worse, the "last updated" '
            'timestamp stops meaning anything, which quietly breaks every downstream freshness check.')

        + decision(
            'A missing cost is null, never zero',
            'Cost columns are nullable, and every margin figure ships next to the percentage of revenue '
            'that actually had a cost attached.',
            'Zero is a lie that reports 100% margin. A margin computed over 60% cost coverage is not a '
            'margin, and the consumer deserves to be able to tell. Coverage travels with the number '
            'rather than living in a footnote nobody reads.')

        + decision(
            'Products are a slowly changing dimension, not an overwrite',
            'Item price and category changes create a new version with a validity window; fact loads '
            'resolve the version that was in effect at the time of sale.',
            'Overwriting silently rewrites history. Last year\'s report re-runs with this year\'s price, '
            'every historical margin shifts, and nobody notices until an auditor does.')

        + '<h2>Result</h2>'
        + stats([('Relations', '~850'), ('Rows', '~20M'), ('Databases', '4'),
                 ('Ingestion lag', '&lt;1 min'), ('Cost coverage', '97.4%')])
        + '<p>Reports read one definition of location, item and date. Reloads are safe. The cost '
          'crosswalk between point-of-sale lines and supplier invoices reaches 97.4% of revenue, which '
          'made true per-item margin possible for the first time.</p>'

        + '<div class="stack"><strong>Stack</strong> — PostgreSQL (serverless), Node.js, SQL, '
          'materialized views, advisory-locked migrations with checksum verification, least-privilege roles.</div>'

        + '<h2>What I would do differently</h2>'
        + '<p>I claimed a whole schema for one domain early on, and it ended up holding six domains\' '
          'tables. Nothing broke, but every later attempt to group things by schema produced wrong '
          'answers. A schema is a namespace, not a bounded context — I now name the context explicitly '
          'rather than inferring it from where a table happens to live.</p>'
    )))

# ─────────────────────────────────────────────────────────────────────────────
CASES.append(dict(
    id='llm-guardrails',
    title='An LLM reporting layer people still trusted in month three',
    tagline='Automated analysis that managers act on, built so the model cannot invent a number.',
    role='Design and implementation · LLM pipeline, SQL, Node.js',
    body=(
        '<h2>The problem</h2>'
        '<p class="lede">Putting a language model in a reporting pipeline is easy. Putting one there '
        'that people still trust three months later is not. Two failure modes kill it, and neither is '
        'the one people expect.</p>'
        '<p>The first is a <strong>confident wrong number</strong>. A report saying revenue fell 14% '
        'when it fell 11% is indistinguishable from a correct one until somebody checks — and once '
        'people have been burned, they stop reading entirely.</p>'
        '<p>The second is subtler: a model asked "what\'s interesting?" always finds something. A report '
        'that goes out every single day is noise. Readers learn within two weeks to ignore it, and then '
        'a real problem arrives and nobody opens the email.</p>'

        '<h2>The rules</h2>'
        + flow([('1', 'Significance decided in code, before the prompt'),
                ('2', 'The model never computes'),
                ('3', 'Output validated against a schema'),
                ('4', 'Every number must trace to a supplied fact'),
                ('5', 'A supervisor pass scores the result'),
                ('6', 'A human gate before anything reaches a recipient')]) +

        '<h2>The decisions that mattered</h2>'

        + decision(
            'The model never calculates',
            'Every figure is computed in SQL upstream and handed to the model as a fact. Its job is to '
            'select, explain and prioritise — never to derive.',
            'This is the single constraint that makes the rest possible. Once the model is not producing '
            'numbers, verifying them becomes mechanical rather than a matter of trust.')

        + decision(
            'Every number in the prose is traced back to a fact',
            'The generated text is scanned for figures, and each one is matched against the values the '
            'model was given, with tolerance for honest rounding. An unmatched figure fails the run.',
            'This turns "the model might hallucinate" from a risk you manage with prompt wording into a '
            'check that either passes or does not. A hallucinated figure is held for a human instead of '
            'shipping.')

        + decision(
            'Significance is decided in code, and silence is a feature',
            'A movement must clear both an absolute and a relative floor, and — where there is enough '
            'history — be unusual for that metric specifically. If nothing clears, the model is never '
            'called and no report is sent.',
            'Relative-only flags a swing from 5 to 7 as "up 40%". Absolute-only flags $400 on $100,000. '
            'Both floors together produce the handful of things that are real and worth acting on. And '
            'the days with no report are what make the other days worth reading.')

        + decision(
            'Prompts are versioned, checksummed and evaluated',
            'Prompts live in version control with an explicit version; editing one without bumping the '
            'version fails at startup. Every output records which version produced it, and an eval set '
            'of adversarial cases gates changes.',
            'A prompt is deployed logic, and it is the piece every team edits in production without '
            'noticing. Without versioning, "the reports got worse last month" is an unanswerable question.')

        + decision(
            'Failure is loud',
            'An unparseable or unavailable model fails the run and pages someone. It never sends an '
            'empty section.',
            'Silence from a broken pipeline looks exactly like a genuinely quiet day. That ambiguity is '
            'how outages last a week.')

        + '<div class="note"><strong>The principle underneath all of it:</strong> flagging for the sake '
          'of flagging destroys credibility, and credibility is the asset. A system that cries wolf gets '
          'switched off — not formally, just by people no longer opening it.</div>'

        + '<div class="stack"><strong>Stack</strong> — Node.js, SQL, JSON Schema validation, '
          'LLM via gateway, deterministic pre-filtering, eval harness.</div>'

        + '<p><a href="https://github.com/fabianguiliani/llm-guardrails">A standalone implementation '
          'of this pipeline is on GitHub</a> — 37 tests and 10 adversarial eval cases, runnable offline.</p>'
    )))

# ─────────────────────────────────────────────────────────────────────────────
CASES.append(dict(
    id='report-blocks',
    title='Report architecture where a failed job degrades the email instead of blocking it',
    tagline='Nine analytics jobs feeding sections into existing emails, with no scheduling logic in the sender.',
    role='Design and implementation · Node.js, SQL, workflow orchestration',
    body=(
        '<h2>The problem</h2>'
        '<p class="lede">A weekly brief needed new analytical sections — menu engineering, channel mix, '
        'server performance, cash reconciliation. The obvious approach is to add each computation to the '
        'email that sends it. That approach fails in a specific and expensive way: the email now has a '
        'calendar in it. It knows that section A is weekly, B is monthly, C runs only when there is data. '
        'Every new section makes the sender more fragile, and any one of them failing takes down the '
        'whole email.</p>'

        '<h2>What I built</h2>'
        + flow([('Analytics job', 'Computes and renders one HTML block on its own schedule'),
                ('Block store', 'Keyed by block, location and run date'),
                ('Host email', 'Asks "is there a fresh block?" and injects it, or ships without')]) +

        '<p>The host email <strong>has no calendar logic at all</strong>. "Once a week" lives only in the '
        'analytics job\'s own schedule. The sender asks a single question and acts on the answer.</p>'

        '<h2>The decisions that mattered</h2>'

        + decision(
            'The sender degrades, it does not block',
            'A missing block means the email ships without that section. No retry, no delay, no error to '
            'the recipient.',
            'The alternative is an email that does not arrive because one of nine optional sections '
            'failed. Managers need the daily numbers more than they need the monthly menu analysis, and '
            'the architecture should reflect that priority rather than treating every section as critical.')

        + decision(
            'Blocks are written with an approval flag, off by default',
            'Every block is stored unapproved until a human promotes it. Jobs run in test mode with '
            'recipients redirected to the builder.',
            'This lets the full pipeline run against real data for weeks — producing real output on real '
            'schedules — while it is still impossible for anything to reach an operator by accident. '
            'The alternative, testing with fake data, does not find the problems that matter.')

        + decision(
            'One report was deliberately killed after it was built',
            'A customer-recurrence report was cancelled because customer identity was only partially '
            'resolved, which made the denominator wrong. Its defensible ratios were folded into another '
            'report as a small section.',
            'Publishing a rate whose denominator you cannot defend is worse than publishing nothing. '
            'The number would have been quoted in meetings, and the first person to check it would have '
            'discredited every other number in the report.')

        + '<h2>Result</h2>'
        + stats([('Analytics jobs', '9'), ('Sections shipped as blocks', '7'),
                 ('Calendar logic in senders', 'none')])
        + '<p>Sections can be added, paused or rebuilt without touching the email that carries them. A '
          'job that breaks costs one section for one cycle.</p>'

        + '<div class="stack"><strong>Stack</strong> — Node.js, PostgreSQL, workflow orchestration, '
          'HTML email rendering with an email-safe design system.</div>'
    )))

# ─────────────────────────────────────────────────────────────────────────────
CASES.append(dict(
    id='cold-chain',
    title='Cold-chain monitoring that learned to doubt its own sensors',
    tagline='Temperature monitoring across 12 sites, where the hardest problem was not the temperature.',
    role='Design and implementation · Node.js, SQL, LLM extraction',
    body=(
        '<h2>The problem</h2>'
        '<p class="lede">Refrigeration sensors across a dozen sites generate a constant stream of '
        'alerts. Food safety depends on someone acting on them. The failure mode is not a missed alert — '
        'it is <strong>alert fatigue</strong>: a flaky sensor generates dozens of false alarms, managers '
        'learn that these alerts are usually nothing, and the real one arrives into an audience that has '
        'stopped looking.</p>'

        '<h2>What I built</h2>'
        + flow([('Ingest', 'Alerts and telemetry, with LLM extraction from unstructured vendor mail'),
                ('Sensor health', 'Per-sensor reliability scored from its own history'),
                ('Route', 'Throttle, suppress, group — or escalate'),
                ('Close the loop', 'One-click manager feedback resolves the incident')]) +

        '<h2>The decisions that mattered</h2>'

        + decision(
            'The system evaluates the sensor before it bothers a human',
            'Each sensor carries a reliability status derived from its own event history. A sensor that '
            'has been crying wolf routes to a daily digest instead of a real-time alert; a reliable '
            'sensor firing is treated as real.',
            'This is the difference between a monitoring system and an alarm. Without it, the noisiest '
            'hardware gets the most attention, which is exactly backwards — and it trains people to '
            'ignore the channel.')

        + decision(
            'Managers resolve incidents from the email, in one click',
            'Feedback buttons in the alert write back through a signed webhook, closing the incident and '
            'recording whether it was real.',
            'Database access is restricted to the dev team, so anything requiring a login would never '
            'get done. It also produces the labelled data the reliability scoring needs — the loop '
            'feeds itself.')

        + decision(
            'A heartbeat auditor watches for silence',
            'An hourly job compares each site\'s alert volume against its own baseline and raises when a '
            'site goes quiet.',
            'A monitoring system that only reacts to alerts cannot detect the worst failure: alerts '
            'stopping. Silence is indistinguishable from everything being fine, and it looks better on '
            'a dashboard.')

        + '<h2>The bug worth describing</h2>'
        + '<p>Roughly 40% of one site\'s alerts were being dropped. The pipeline reported success '
          'throughout — no errors, no retries, no gap visible in any metric. The cause was a '
          'deduplication check using a substring search where it should have used an exact match: a new '
          'alert whose identifier happened to contain an older one was silently classified as a '
          'duplicate.</p>'
        '<p>I found it by reconciling the raw inbox against what had been stored, rather than trusting '
        'the pipeline\'s own success reporting. After fixing the match, I backfilled the incidents it had '
        'swallowed.</p>'

        + '<div class="note"><strong>What I took from it:</strong> a health check that measures whether '
          'the job ran is not a health check. It has to measure whether the data arrived. Those are '
          'different claims and only the second one matters.</div>'

        + '<div class="stack"><strong>Stack</strong> — Node.js, PostgreSQL, LLM extraction, '
          'HMAC-signed webhooks, scheduled auditors.</div>'
    )))

# ─────────────────────────────────────────────────────────────────────────────
CASES.append(dict(
    id='vendor-apis',
    title='Integrating vendor APIs that were never meant to be integrated',
    tagline='Reverse-engineering an undocumented API, and the resilience layer every integration needs by week three.',
    role='Design and implementation · Node.js',
    body=(
        '<h2>The problem</h2>'
        '<p class="lede">Restaurant operations run on a stack of vendor SaaS: point of sale, invoicing, '
        'scheduling, guest feedback, catering marketplaces, video. Getting data out of them is the whole '
        'job. Some have good APIs. One had no public documentation at all — and it held the cost data '
        'that made margin analysis possible.</p>'

        '<h2>What I built</h2>'
        '<p>I mapped that vendor\'s API by observing its own web client, then wrote and tested a client '
        'against all ten endpoints. That unlocked the ingestion pipeline for suppliers, products, orders '
        'and invoices — and the crosswalk that matches point-of-sale lines to invoice costs, which is '
        'what turns "we sold 400 tacos" into "we made this much on them".</p>'

        '<h2>The decisions that mattered</h2>'

        + decision(
            'Retries use jitter, and obey the server over their own curve',
            'Exponential backoff with equal jitter; a server-supplied retry delay wins, but is capped.',
            'Un-jittered backoff synchronises every client that failed at the same instant, so they all '
            'return at the same instant and knock the service over again. And a retry header is '
            'occasionally wrong — an uncapped one parks a scheduled job for a day.')

        + decision(
            'A 404 must never trip the circuit breaker',
            'The breaker counts service failures only. Client-side errors are excluded.',
            'Conflating them means one malformed record takes the entire integration offline. The '
            'distinction sounds pedantic until it happens.')

        + decision(
            'Pagination has termination rails',
            'A page cap, plus detection of an endpoint that returns the same cursor repeatedly.',
            'The nastier failure is not an infinite loop — it is an API that echoes its cursor back, so '
            'you re-read page one forever while every metric looks healthy. I have seen a default page '
            'size of 100 silently truncate a sync that everyone believed was complete.')

        + decision(
            'The sync cursor commits last, and overlaps deliberately',
            'The cursor advances only after a batch is durably downstream, and each run re-reads a short '
            'window before it.',
            'Advancing first and crashing loses the gap with no error anywhere. Re-reading five minutes '
            'of data you already have is free when the sink is idempotent; missing a record written '
            'during the previous run\'s execution window is silent data loss.')

        + '<h2>Result</h2>'
        + stats([('Vendor systems integrated', '8+'), ('Endpoints reverse-engineered', '10'),
                 ('Cost coverage of revenue', '97.4%')])

        + '<div class="stack"><strong>Stack</strong> — Node.js, REST, OAuth and token auth, '
          'webhooks, PostgreSQL.</div>'

        + '<p><a href="https://github.com/fabianguiliani/resilient-http-client">The resilience layer '
          'is on GitHub as a standalone library</a> — zero dependencies, 56 tests.</p>'
    )))

# ─────────────────────────────────────────────────────────────────────────────
CASES.append(dict(
    id='magic-links',
    title='One-click approvals for people who will never log in',
    tagline='Managers approving from email at 11pm, without an account and without touching a database.',
    role='Design and implementation · Node.js, HMAC, webhooks',
    body=(
        '<h2>The problem</h2>'
        '<p class="lede">Database access was restricted to the dev team — correctly. But general '
        'managers still had to approve group reservations, confirm maintenance work and resolve alerts. '
        'Anything requiring a login would simply not get done: the person deciding is on their phone, at '
        'the end of a shift, and will not create an account.</p>'

        '<h2>What I built</h2>'
        '<p>Signed, single-use action links embedded in the email itself. The link carries the authority; '
        'clicking it shows what is about to happen; confirming it performs the action and writes to the '
        'database on the recipient\'s behalf.</p>'

        '<h2>The decisions that mattered</h2>'

        + decision(
            'GET renders. POST acts.',
            'Opening the link shows a confirmation page and performs nothing. The action happens only on '
            'submitting the form.',
            'Corporate mail scanners, link-safety services and phone previews fetch every URL in a '
            'message before a human sees it. If the approval happens on GET, every request is approved '
            'by a spam filter seconds after the email is sent — and in the audit log it looks exactly '
            'like the manager did it.')

        + decision(
            'Tokens are narrow, short-lived and single-use',
            'One subject, one action, a signed expiry, and a unique id claimed atomically before the '
            'handler runs.',
            'A signature proves a token is authentic, not that it is for this button and not that it has '
            'not been used. Without action binding, a token minted for "decline" is a valid token for '
            '"approve".')

        + decision(
            'A failed action releases the link',
            'If the downstream write fails, the single-use claim is released so the recipient can try '
            'again.',
            'Otherwise one transient error burns the link permanently, and recovery means a human '
            'noticing and re-sending the email — which means it does not happen.')

        + decision(
            'A replay is a success, not an error',
            'Clicking twice, or re-opening the email later, shows the outcome and when it happened.',
            '"Invalid link" reads as a bug and generates a support conversation. The user did nothing '
            'wrong and deserves to be told what the state is.')

        + '<div class="stack"><strong>Stack</strong> — Node.js, HMAC-signed tokens with key rotation, '
          'atomic single-use claims in PostgreSQL, signature-verified inbound webhooks.</div>'

        + '<p><a href="https://github.com/fabianguiliani/magic-link-service">A standalone '
          'implementation is on GitHub</a> — zero dependencies, 31 tests including a concurrent-click race.</p>'
    )))

# ─────────────────────────────────────────────────────────────────────────────
CASES.append(dict(
    id='rollout',
    title='How anything gets turned on',
    tagline='A release discipline for automation that reaches real people, and why it is worth the extra weeks.',
    role='Practice applied across every system on this site',
    body=(
        '<h2>The problem</h2>'
        '<p class="lede">Every system here sends something to a human being — an operator, a manager, a '
        'guest. A bug in a dashboard is embarrassing. A bug in an automated message is a wrong '
        'instruction delivered with the authority of the company, at scale, to people who will act on '
        'it. The blast radius is different, so the release process has to be different.</p>'

        '<h2>The gate</h2>'
        + flow([('1 · Mocked', 'Tests over positive, negative and boundary cases'),
                ('2 · Source data', 'Validate the upstream is trustworthy before trusting the output'),
                ('3 · Shadow', 'Real conditions, every recipient redirected to the builder'),
                ('4 · Pilot', 'One real site, measured'),
                ('5 · Expand', 'Two or three per week, least critical first'),
                ('6 · Re-decide', 'Deferred features revisited with real numbers')]) +

        '<h2>Why each step earns its place</h2>'

        + decision(
            'Validating the source data is its own step',
            'Before trusting a pipeline\'s output, confirm the upstream produces reliable input: '
            'cross-checks against a source of truth, latency, and recall against known historical events.',
            'A perfect pipeline over bad input produces confident wrong answers. This step is the one '
            'most often skipped, because the pipeline "works" — and it is where the 40% alert-loss bug '
            'in the cold-chain system was eventually caught.')

        + decision(
            'Shadow runs use real data and fake recipients',
            'The system runs on real conditions and real schedules for weeks, with all output redirected '
            'to the builder.',
            'Testing with synthetic data does not find the problems that matter: the location whose name '
            'is spelled differently in two systems, the manager who never submits on Sundays, the week '
            'with a holiday in it. Real data finds those. Redirected recipients make finding them safe.')

        + decision(
            'The pilot is one site, not one region',
            'A single real site receives real output, and its response is measured: time to act, false '
            'positives, whether anything actually changed.',
            'One site is small enough that a mistake is recoverable by a conversation. It also produces '
            'the only evidence that matters — whether a human did something differently because of it.')

        + '<div class="note"><strong>The reference case:</strong> an automated end-of-day report was '
          'tested roughly 200 times, compared platform by platform against the manual process, piloted '
          'at a single site, and only then rolled out to twelve. It has been the backbone of daily '
          'operations since. I have never regretted the extra weeks.</div>'

        + '<h2>The corollary nobody likes</h2>'
        + '<p>This discipline means saying "not yet" to something that visibly works. That is the '
          'expensive part, and it is the part that makes the difference — the systems that survive are '
          'the ones nobody had to apologise for in their first week.</p>'
    )))

# ─────────────────────────────────────────────────────────────────────────────
os.makedirs(HERE, exist_ok=True)

for case in CASES:
    body = (f'<div class="eyebrow">Case study</div>'
            f'<h1>{E(case["title"])}</h1>'
            f'<p class="tagline">{E(case["tagline"])}</p>'
            f'<p class="role">{E(case["role"])}</p>'
            + case['body'] + FOOTER)
    with open(os.path.join(HERE, f'{case["id"]}.html'), 'w', encoding='utf-8') as fh:
        fh.write(page(case['title'], body))
    print(f'  {case["id"]:<16} {case["title"][:64]}')

index = ['<div class="eyebrow">Fabian Guiliani · Backend &amp; Data Engineer</div>',
         '<h1>Case studies</h1>',
         '<p class="tagline">Systems I designed and operate for a 12-location restaurant group — '
         'described at the level of engineering decisions.</p>',
         '<p class="role">Atlanta, GA · fabianguiliani1997@gmail.com</p>',
         '<p class="lede">Each of these solves a problem any multi-site food-service operation has: '
         'getting data out of vendor systems that were not built to share it, turning it into something '
         'a manager will act on, and delivering it without becoming noise. The designs are mine and they '
         'generalise; the details here are deliberately free of any employer data.</p>',
         '<div class="toc">']
for case in CASES:
    index.append(f'<a href="{case["id"]}.html"><b>{E(case["title"])}</b>'
                 f'<span>{E(case["tagline"])}</span></a>')
index.append('</div>')
index.append('<h2>Code</h2>'
             '<p>Five standalone libraries implementing the patterns above, written clean-room and '
             'independently runnable — retries and rate limiting, a layered Postgres warehouse kit, '
             'signed magic links, the LLM guardrail pipeline, and a read-only database server for LLMs. '
             '210 tests, all offline. <a href="https://github.com/fabianguiliani">github.com/fabianguiliani</a></p>')
index.append(FOOTER)

with open(os.path.join(HERE, 'index.html'), 'w', encoding='utf-8') as fh:
    fh.write(page('Case studies — Fabian Guiliani', ''.join(index)))

print(f'\n{len(CASES)} case studies + index → {HERE}')
