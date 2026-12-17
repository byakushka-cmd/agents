"""Styling constants for the digital twin Gradio app."""

import base64
from pathlib import Path

OWNER_NAME = "Chana Blinder"
OWNER_FIRST = "Chana"
LINKEDIN_URL = "https://www.linkedin.com/in/hana-blinder/"
SITE_URL = "https://agenticqa.tech/"
SITE_NAME = "AgenticQA"

EXAMPLES = [
    "Tell me about your background",
    "What are you working on now?",
    "What are your strongest skills?",
    "How can I get in touch?",
]

_HERE = Path(__file__).parent
_MIME = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp"}


def _portrait_data_uri():
    """Embed portrait.(jpg|jpeg|png|webp) from this folder, if present."""
    for ext, mime in _MIME.items():
        f = _HERE / f"portrait{ext}"
        if f.exists():
            return f"data:{mime};base64," + base64.b64encode(f.read_bytes()).decode()
    return None


_PORTRAIT = _portrait_data_uri()
_INITIALS = "".join(part[0] for part in OWNER_NAME.split()[:2]).upper()
_FACE = (
    f'<img src="{_PORTRAIT}" alt="{OWNER_NAME}">'
    if _PORTRAIT
    else f'<span class="twin-initials">{_INITIALS}</span>'
)
_LINKEDIN_ICON = '<span class="twin-in">in</span>'
# AgenticQA logo mark (same as on agenticqa.tech)
_SITE_MARK = '<span class="twin-mark" aria-hidden="true"><i></i></span>'

# Fixed top bar (passed to ChatInterface as `description`).
HEADER_HTML = (
    '<div class="twin-topbar">'
    '<div class="twin-brand">'
    f'<div class="twin-brand-icon">{_FACE}</div>'
    '<div><div class="twin-brand-title">Digital Twin</div>'
    f'<div class="twin-brand-sub">{OWNER_NAME} · AI digital twin</div></div>'
    '</div>'
    '<div class="twin-links">'
    f'<a class="twin-link" href="{SITE_URL}" target="_blank" rel="noopener" aria-label="{SITE_NAME} website">'
    f'{_SITE_MARK}<span class="twin-link-text">{SITE_NAME}</span></a>'
    f'<a class="twin-link" href="{LINKEDIN_URL}" target="_blank" rel="noopener" aria-label="LinkedIn">'
    f'{_LINKEDIN_ICON}<span class="twin-link-text">LinkedIn</span></a>'
    '</div>'
    '</div>'
)

# Hero shown in the empty chat (passed to gr.Chatbot as `placeholder`).
HERO_HTML = (
    '<div class="twin-hero">'
    f'<div class="twin-portrait">{_FACE}</div>'
    '<div class="twin-kicker"><b>AI</b>Digital twin<span class="twin-kicker-extra"> · Quality engineering</span></div>'
    f'<h2 class="twin-hero-title">I\'m {OWNER_NAME}\'s <em>digital twin</em>.<br>'
    'Ask me anything about her work in quality engineering.</h2>'
    f'<p class="twin-hero-sub">I know {OWNER_FIRST}\'s background, experience and skills. '
    'I can also put you in touch with her directly.</p>'
    '</div>'
)

CSS = """
:root {
  /* Palette from agenticqa.tech: three roles, one colour each */
  --twin-ai: #A6AEFF;  --twin-ai-dim: rgba(166,174,255,.12);  --twin-ai-line: rgba(166,174,255,.42);
  --twin-pr: #5FD8A9;  --twin-pr-dim: rgba(95,216,169,.12);   --twin-pr-line: rgba(95,216,169,.42);
  --twin-hu: #F4B860;
  --twin-bg: #07080A;
  --twin-topbar: rgba(7, 8, 10, .82);
  --twin-surface: #111419;
  --twin-surface-2: #171B21;
  --twin-border: rgba(255,255,255,.08);
  --twin-border-strong: rgba(255,255,255,.14);
  --twin-border-hover: rgba(255,255,255,.3);
  --twin-text: #F3F4F6;
  --twin-text-2: #BCC1C9;
  --twin-muted: #7D838C;
  --twin-accent: #5FD8A9;
  --twin-grid: rgba(255,255,255,.035);
  --twin-radius: 14px;
  --twin-radius-sm: 11px;
  --twin-shadow: 0 1px 2px rgba(0,0,0,.3), 0 10px 30px -12px rgba(0,0,0,.6);
  --twin-glow: radial-gradient(900px 460px at 50% 12%, rgba(95,216,169,.07), transparent 65%);
  --twin-headline: linear-gradient(90deg, #FFFFFF 0%, #BDF2DC 30%, #6FDDB3 58%, #F4B860 92%);
  --twin-btn: linear-gradient(180deg, #FFFFFF, #DCDFE4);
  --twin-btn-ink: #0A0B0D;
  --twin-sans: 'Mona Sans', ui-sans-serif, system-ui, -apple-system, 'Segoe UI', sans-serif;
  --twin-mono: 'Geist Mono', ui-monospace, 'SF Mono', Menlo, monospace;
}

/* Light mode: Gradio adds `.dark` to <body> when dark; absence = light.
   Only the neutral palette flips — gold/blue/purple accents stay identical. */
body:not(.dark) {
  --twin-ai: #5B63D6;  --twin-ai-dim: rgba(91,99,214,.10);  --twin-ai-line: rgba(91,99,214,.4);
  --twin-pr: #1F9E6E;  --twin-pr-dim: rgba(31,158,110,.10); --twin-pr-line: rgba(31,158,110,.4);
  --twin-hu: #C9851F;
  --twin-bg: #F7F8FA;
  --twin-topbar: rgba(247, 248, 250, .85);
  --twin-surface: #FFFFFF;
  --twin-surface-2: #F1F3F5;
  --twin-border: rgba(10,11,13,.08);
  --twin-border-strong: rgba(10,11,13,.14);
  --twin-border-hover: rgba(10,11,13,.3);
  --twin-text: #0A0B0D;
  --twin-text-2: #3B4048;
  --twin-muted: #5D636C;
  --twin-accent: #1F9E6E;
  --twin-grid: rgba(10,11,13,.045);
  --twin-shadow: 0 1px 2px rgba(10,11,13,.05), 0 10px 30px -14px rgba(10,11,13,.18);
  --twin-glow: radial-gradient(900px 460px at 50% 12%, rgba(31,158,110,.07), transparent 65%);
  --twin-headline: linear-gradient(90deg, #0A0B0D 0%, #1F6E52 35%, #1F9E6E 62%, #C9851F 95%);
  --twin-btn: linear-gradient(180deg, #23272E, #0A0B0D);
  --twin-btn-ink: #FFFFFF;
}

footer, .built-with, .show-api, .api-docs { display: none !important; }

html, body, gradio-app { background: var(--twin-bg) !important; }
body {
  background-image: var(--twin-glow),
    linear-gradient(var(--twin-grid) 1px, transparent 1px),
    linear-gradient(90deg, var(--twin-grid) 1px, transparent 1px) !important;
  background-size: auto, 64px 64px, 64px 64px !important;
  -webkit-font-smoothing: antialiased;
  background-attachment: fixed !important;
}
gradio-app { background: transparent !important; }

/* ---------- Stable layout ---------- */
.gradio-container {
  background: transparent !important;
  color: var(--twin-text) !important;
  font-family: var(--twin-sans) !important;
  width: 100% !important;
  max-width: 860px !important;
  min-width: 0 !important;
  margin: 0 auto !important;
  padding: 88px clamp(14px, 4vw, 24px) clamp(20px, 4vw, 32px) !important;
}
.gradio-container .main, .gradio-container .contain, .gradio-container .wrap {
  width: 100% !important;
  max-width: 100% !important;
  min-width: 0 !important;
}
.gradio-container * { min-width: 0; }

/* ---------- Top bar (HEADER_HTML, rendered as the ChatInterface description) ---------- */
.twin-topbar {
  position: fixed; top: 0; left: 0; right: 0; z-index: 900;
  height: 64px;
  display: flex; align-items: center;
  padding: 0 clamp(14px, 3vw, 28px);
  background: var(--twin-topbar);
  border-bottom: 1px solid var(--twin-border);
  backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px);
}
.twin-brand { display: flex; align-items: center; gap: 12px; }
.gradio-container .twin-brand-icon {
  width: 36px; height: 36px; border-radius: 10px; overflow: hidden; flex: 0 0 auto;
  border: 1px solid var(--twin-border-strong);
  background: var(--twin-surface-2);
  display: flex; align-items: center; justify-content: center;
  color: var(--twin-accent); font: 600 13px var(--twin-sans); letter-spacing: .02em;
}
.gradio-container .twin-brand-icon img { width: 100%; height: 100%; object-fit: cover; margin: 0 !important; }
.gradio-container .twin-brand-title {
  font-family: var(--twin-sans) !important; font-stretch: 108%;
  font-size: 17px !important; line-height: 1.15 !important; font-weight: 600 !important; letter-spacing: -.015em !important;
  color: var(--twin-text) !important; margin: 0 !important;
}
.gradio-container .twin-brand-sub {
  font-family: var(--twin-mono) !important;
  font-size: 11px !important; letter-spacing: .04em !important;
  color: var(--twin-muted) !important; margin: 3px 0 0 !important; line-height: 1.2 !important;
}

.twin-links { margin-left: auto; margin-right: 56px; display: flex; align-items: center; gap: 8px; }
.gradio-container .twin-topbar .twin-link {
  display: inline-flex; align-items: center; gap: 7px;
  font: 500 13.5px var(--twin-sans) !important;
  color: var(--twin-muted) !important; text-decoration: none !important;
  border: 1px solid var(--twin-border-strong); border-radius: 10px; padding: 7px 13px;
  background: rgba(255,255,255,.03);
  transition: border-color .15s, color .15s;
}
.gradio-container .twin-topbar .twin-link:hover { color: var(--twin-text) !important; border-color: var(--twin-border-hover); }
.gradio-container .twin-topbar .twin-in {
  display: inline-flex; align-items: center; justify-content: center;
  width: 16px; height: 16px; border-radius: 3px;
  background: #0a66c2; color: #fff !important;
  font: 700 10.5px/1 var(--twin-sans); letter-spacing: -.02em;
}
.gradio-container .twin-mark {
  width: 16px; height: 16px; border-radius: 5px; position: relative; flex: 0 0 auto;
  background: conic-gradient(from 210deg, var(--twin-ai), var(--twin-pr), var(--twin-hu), var(--twin-ai));
}
.gradio-container .twin-mark::before { content: ""; position: absolute; inset: 1px; border-radius: 4px; background: var(--twin-bg); }
.gradio-container .twin-mark i {
  position: absolute; inset: 5px; border-radius: 1.5px;
  background: var(--twin-pr); box-shadow: 0 0 8px rgba(95,216,169,.55);
}

/* ---------- Hero (HERO_HTML, shown inside the empty chat as its placeholder) ---------- */
.gradio-container .twin-hero {
  display: flex; flex-direction: column; align-items: center; text-align: center;
  padding: clamp(8px, 3vh, 28px) 8px 6px;
  max-width: 640px; margin: 0 auto;
}
.gradio-container .twin-portrait {
  width: 76px; height: 76px; border-radius: 50%; overflow: hidden;
  display: flex; align-items: center; justify-content: center;
  padding: 2px; box-sizing: border-box;
  background: conic-gradient(from 210deg, var(--twin-ai), var(--twin-pr), var(--twin-hu), var(--twin-ai));
  box-shadow: 0 0 36px rgba(95,216,169,.22);
  margin: 0 0 22px !important;
}
.gradio-container .twin-portrait img { width: 100%; height: 100%; object-fit: cover; margin: 0 !important; display: block; border-radius: 50%; border: 2px solid var(--twin-bg); box-sizing: border-box; }
.gradio-container .twin-kicker {
  display: inline-flex; align-items: center; gap: 10px;
  padding: 5px 12px 5px 6px; margin: 0 0 22px !important;
  border: 1px solid var(--twin-border-strong); border-radius: 999px;
  background: rgba(255,255,255,.03);
  font: 400 12px/1.4 var(--twin-mono); color: var(--twin-text-2) !important; letter-spacing: .02em;
}
.gradio-container .twin-kicker .twin-kicker-extra { color: var(--twin-text-2) !important; }
.gradio-container .twin-kicker b {
  font-weight: 500; color: var(--twin-pr) !important; background: var(--twin-pr-dim);
  padding: 2px 8px; border-radius: 999px;
}
.gradio-container .twin-portrait .twin-initials {
  font: 600 24px var(--twin-sans); color: #e9eef7 !important; letter-spacing: .02em;
}
.gradio-container .twin-hero .twin-hero-title {
  font-family: var(--twin-sans) !important;
  font-weight: 640 !important; font-stretch: 112%;
  font-size: clamp(30px, 5.4vw, 48px) !important;
  line-height: 1.02 !important;
  letter-spacing: -0.045em !important;
  color: var(--twin-text) !important;
  margin: 0 0 16px !important; padding: 0 !important; border: 0 !important;
}
.gradio-container .twin-hero .twin-hero-title em {
  font-style: normal; white-space: nowrap;
  background-image: var(--twin-headline) !important; background-color: transparent !important;
  -webkit-background-clip: text !important; background-clip: text !important;
  color: transparent !important; -webkit-text-fill-color: transparent;
}
.gradio-container .twin-hero .twin-hero-sub {
  font-size: 16px !important; line-height: 1.6 !important;
  color: var(--twin-text-2) !important; margin: 0 !important; max-width: 470px;
}

/* ---------- Rounded corners on structural pieces ---------- */
.chatbot:not(.md), .block, .form { border-radius: var(--twin-radius) !important; }
button, input, textarea { border-radius: var(--twin-radius-sm) !important; }

/* ---------- Block surfaces ---------- */
.block, .form { background: transparent !important; box-shadow: none !important; border-color: transparent !important; }

/* ---------- Hide the Chatbot label / header strip ---------- */
.chatbot > .block-label,
.chatbot > label,
.chatbot .label-wrap,
.chatbot .block-label,
.chatbot > .label-container {
  display: none !important;
}

/* ---------- Chatbot frame ---------- */
.chatbot:not(.md), .chatbot.block {
  background: transparent !important;
  border: 0 !important;
  min-height: min(460px, 60vh) !important;
  height: min(64vh, 680px) !important;
  box-shadow: var(--twin-shadow) !important;
  overflow: hidden !important;
}
/* Gradio 6 renders the chat area as a plain `.block` (no `.chatbot` class),
   so target it structurally: the block that directly holds the bubble wrapper. */
.gradio-container .block:has(> .wrapper > .bubble-wrap) {
  background: transparent !important;
  border: 0 !important;
  border-radius: 0 !important;
  min-height: min(460px, 60vh) !important;
  height: calc(100vh - 230px) !important;
  max-height: 760px !important;
  box-shadow: none !important;
  overflow: hidden !important;
}
.gradio-container .block:has(> .wrapper > .bubble-wrap) > .wrapper { height: 100% !important; }
.chatbot .bubble-wrap,
.gradio-container .block > .wrapper > .bubble-wrap { padding: 18px 18px 8px !important; }
.chatbot .placeholder, .chatbot .placeholder * { color: var(--twin-muted) !important; }

/* Grey group wrapper Gradio puts around the input row */
.gradio-container .gr-group:has(textarea),
.gradio-container .gr-group:has(textarea) .block {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
}
.gradio-container .gr-group:has(textarea) .block.padded { padding: 0 !important; }
.gradio-container .gr-group:has(textarea) { margin-top: 4px !important; }

/* ---------- Message rows: strip parent backgrounds ---------- */
.message-row,
.message-row > div,
.message-row .role,
.message-wrap, .bubble-wrap {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
}

/* ---------- Reset borders on every bubble variant first ---------- */
.message-row .message,
.message-row .message-bubble,
.message-row .bubble {
  border: 0 !important;
  box-shadow: none !important;
  padding: 10px 14px !important;
  border-radius: 14px !important;
}
/* Gradio 6 nests .message inside .message: only the outer one gets padding */
.message-row .message .message { padding: 0 !important; border-radius: 0 !important; }

/* ---------- Bubble backgrounds (broad to cover Gradio variants) ---------- */
.message-row.user-row .message,
.message-row.user-row .message-bubble,
.message-row.user-row .bubble,
.message-row[data-role="user"] .message,
.message-row[data-role="user"] .message-bubble {
  background: var(--twin-pr-dim) !important;
  color: var(--twin-text) !important;
}
.message-row.user-row > .role > .message,
.message-row.user-row .role > .message.user {
  border: 1px solid var(--twin-pr-line) !important;
  border-bottom-right-radius: 4px !important;
}

.message-row.bot-row .message,
.message-row.bot-row .message-bubble,
.message-row.bot-row .bubble,
.message-row[data-role="assistant"] .message,
.message-row[data-role="assistant"] .message-bubble {
  background: var(--twin-surface) !important;
  color: var(--twin-text) !important;
}
.message-row.bot-row .role > .message.bot {
  border: 1px solid var(--twin-border-strong) !important;
  border-left: 3px solid var(--twin-ai) !important;
  border-bottom-left-radius: 4px !important;
}
/* Inner nested bubbles stay transparent so the outer bubble shows once */
.message-row .message .message,
.message-row .message .message-bubble,
.message-row .message .bubble { background: transparent !important; }

/* ---------- Purple stripe ----------
   Apply to every common bubble class for assistant rows (we don't know which
   one the running Gradio uses), then suppress on any *nested* instance so the
   stripe lands on the outermost matching element only — exactly one stripe. */
.message-row.bot-row .message,
.message-row.bot-row .bubble,
.message-row.bot-row .message-bubble,
.message-row[data-role="assistant"] .message,
.message-row[data-role="assistant"] .bubble,
.message-row[data-role="assistant"] .message-bubble {
  border-left: 3px solid var(--twin-ai) !important;
}

.message-row.bot-row .message .message,
.message-row.bot-row .message .bubble,
.message-row.bot-row .message .message-bubble,
.message-row.bot-row .bubble .message,
.message-row.bot-row .bubble .bubble,
.message-row.bot-row .bubble .message-bubble,
.message-row.bot-row .message-bubble .message,
.message-row.bot-row .message-bubble .bubble,
.message-row.bot-row .message-bubble .message-bubble,
.message-row[data-role="assistant"] .message .message,
.message-row[data-role="assistant"] .message .bubble,
.message-row[data-role="assistant"] .message .message-bubble,
.message-row[data-role="assistant"] .bubble .message,
.message-row[data-role="assistant"] .bubble .bubble,
.message-row[data-role="assistant"] .bubble .message-bubble,
.message-row[data-role="assistant"] .message-bubble .message,
.message-row[data-role="assistant"] .message-bubble .bubble,
.message-row[data-role="assistant"] .message-bubble .message-bubble {
  border-left: 0 !important;
  border: 0 !important;
}

/* ---------- Uniform typography in bubbles ---------- */
.message-row .message,
.message-row .message-bubble,
.message-row .bubble {
  font-size: 14.5px !important;
  line-height: 1.6 !important;
}
.message-row .message p,
.message-row .message-bubble p,
.message-row .bubble p,
.message-row .prose p,
.message-row .message li,
.message-row .prose li {
  font-size: 14.5px !important;
  line-height: 1.6 !important;
  color: inherit !important;
}
.message-row .message p,
.message-row .message-bubble p,
.message-row .bubble p,
.message-row .prose p { margin: 0 0 10px !important; }
.message-row .message li, .message-row .prose li { margin: 2px 0 !important; }
.message-row .message ul, .message-row .message ol { margin: 4px 0 10px !important; padding-left: 20px !important; }
.message-row .message li::marker { color: var(--twin-pr) !important; }
.message-row .message h1, .message-row .message h2,
.message-row .message h3, .message-row .message h4 {
  font-size: 15.5px !important;
  font-weight: 700 !important;
  line-height: 1.4 !important;
  margin: 14px 0 6px !important;
  padding: 0 !important;
  border: 0 !important;
  color: inherit !important;
  display: block !important;
}
.message-row .message h1::before, .message-row .message h1::after { content: none !important; }
.message-row .message h1:first-child, .message-row .message h2:first-child,
.message-row .message h3:first-child, .message-row .message h4:first-child { margin-top: 2px !important; }
.message-row .message strong { font-weight: 640 !important; }
.message-row .message p:last-child,
.message-row .message-bubble p:last-child,
.message-row .bubble p:last-child,
.message-row .prose p:last-child,
.message-row .message ul:last-child,
.message-row .message ol:last-child { margin-bottom: 0 !important; }

/* Strip stray internal borders/backgrounds from anything inside a bubble */
.message-row .message *,
.message-row .message-bubble *,
.message-row .bubble * {
  background: transparent !important;
  border-color: transparent !important;
  box-shadow: none !important;
  color: inherit;
}
.message-row .message a,
.message-row .message-bubble a {
  color: var(--twin-pr) !important;
  text-decoration: underline;
  text-underline-offset: 2px;
}
.message-row.user-row .message a { color: var(--twin-text) !important; }

/* ---------- Composer (input row) ---------- */
.gradio-container .styler {
  background: transparent !important;
  border: 0 !important;
  padding: 0 !important;
  gap: 0 !important;
}
.input-row,
.gr-input-row,
.chat-input-row,
form[class*="input"] { align-items: stretch !important; }

.input-container {
  background: var(--twin-surface) !important;
  border: 1px solid var(--twin-border-strong) !important;
  border-radius: 16px !important;
  padding: 8px !important;
  box-shadow: var(--twin-shadow) !important;
  align-items: center !important;
  gap: 6px !important;
  transition: border-color .15s ease, box-shadow .15s ease;
}
.input-container:focus-within {
  border-color: var(--twin-pr-line) !important;
  box-shadow: 0 0 0 4px var(--twin-pr-dim), var(--twin-shadow) !important;
}
textarea, input[type="text"] {
  background: var(--twin-surface) !important;
  border: 1px solid var(--twin-border) !important;
  color: var(--twin-text) !important;
  font-family: var(--twin-sans) !important;
  font-size: 14.5px !important;
  padding: 12px 14px !important;
  line-height: 1.4 !important;
  min-height: 48px !important;
}
.input-container textarea { font-size: 16px !important; }
.input-container textarea {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
  padding: 10px 10px !important;
  min-height: 42px !important;
}
textarea:focus, input[type="text"]:focus {
  border-color: var(--twin-pr-line) !important;
  outline: none !important;
  box-shadow: 0 0 0 1px var(--twin-pr-line) !important;
}
.input-container textarea:focus { box-shadow: none !important; }
textarea::placeholder, input::placeholder { color: var(--twin-muted) !important; }

/* ---------- Buttons ---------- */
button {
  font-family: var(--twin-mono) !important;
  letter-spacing: 0.12em !important;
  text-transform: uppercase !important;
  font-size: 11px !important;
  font-weight: 600 !important;
  border: 1px solid var(--twin-border) !important;
  background: transparent !important;
  color: var(--twin-text) !important;
  padding: 0 16px !important;
  min-height: 48px !important;
  align-self: stretch !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  cursor: pointer;
  transition: background 0.15s ease, color 0.15s ease, border-color 0.15s ease, transform 0.15s ease;
}
button:hover { border-color: var(--twin-border-hover) !important; color: var(--twin-text) !important; }

button.primary,
button[variant="primary"],
button.submit,
button.submit-button,
.submit-button,
button.lg.primary {
  background: var(--twin-btn) !important;
  border: 0 !important;
  color: var(--twin-btn-ink) !important;
  box-shadow: 0 1px 0 rgba(255,255,255,.5) inset, 0 8px 24px -10px rgba(255,255,255,.3) !important;
  min-height: 42px !important;
  min-width: 42px !important;
  align-self: center !important;
  padding: 0 12px !important;
  border-radius: 10px !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
}
button.primary:hover,
button.submit:hover,
.submit-button:hover,
button.lg.primary:hover {
  background: var(--twin-btn) !important;
  color: var(--twin-btn-ink) !important;
  transform: translateY(-1px);
}
button.submit-button:disabled, .submit-button:disabled {
  opacity: .45 !important;
  transform: none !important;
}

/* ---------- Submit-button icon: center vertically and size correctly ---------- */
button.submit svg,
button.submit-button svg,
.submit-button svg,
button.primary svg,
button[variant="primary"] svg {
  width: 18px !important;
  height: 18px !important;
  margin: 0 auto !important;
  display: block !important;
  align-self: center !important;
  color: var(--twin-btn-ink) !important;
  fill: currentColor !important;
  stroke: currentColor !important;
}

/* ---------- Examples (starter prompts) ---------- */
.placeholder-content { padding: 8px 4px !important; }
.examples, .examples-holder, [data-testid="examples"] {
  background: transparent !important;
  padding: 0 !important;
  margin-top: 22px !important;
  gap: 10px !important;
  display: flex !important;
  flex-wrap: wrap !important;
  justify-content: center !important;
}
.examples table, .examples-table { background: transparent !important; border: 0 !important; }
.examples button, .example, .examples td button, [data-testid="examples"] button {
  background: rgba(255,255,255,.03) !important;
  border: 1px solid var(--twin-border-strong) !important;
  border-radius: 999px !important;
  color: var(--twin-text) !important;
  text-transform: none !important;
  letter-spacing: 0 !important;
  font-family: var(--twin-sans) !important;
  font-size: 14px !important;
  font-weight: 450 !important;
  color: var(--twin-text-2) !important;
  line-height: 1.3 !important;
  padding: 8px 14px !important;
  width: auto !important;
  flex: 0 1 auto !important;
  text-align: left !important;
  min-height: 0 !important;
  align-self: auto !important;
  display: inline-block !important;
}
.examples button:hover, .example:hover, [data-testid="examples"] button:hover {
  border-color: var(--twin-pr-line) !important;
  color: var(--twin-text) !important;
  background: var(--twin-pr-dim) !important;
  transform: translateY(-1px);
}

/* ---------- Icon buttons (clear, retry, copy) ---------- */
.icon-button, .chatbot .icon-button {
  color: var(--twin-muted) !important;
  background: transparent !important;
  border: 0 !important;
  min-height: 0 !important;
  align-self: auto !important;
  padding: 4px !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
}
.icon-button:hover, .chatbot .icon-button:hover { color: var(--twin-pr) !important; }
.icon-button-wrapper, .message-buttons, .icon-buttons {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
}

/* ---------- Scrollbar ---------- */
::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb {
  background: var(--twin-border-strong);
  border-radius: 999px;
  border: 3px solid transparent;
  background-clip: padding-box;
}
::-webkit-scrollbar-thumb:hover { background: var(--twin-border-hover); background-clip: padding-box; }

/* ---------- Selection ---------- */
::selection { background: var(--twin-pr); color: #07080A; }

/* ---------- Light / dark switch (button added by JS, fixed top-right) ---------- */
button.twin-theme-toggle {
  position: fixed !important;
  top: 12px !important;
  right: clamp(14px, 3vw, 28px) !important;
  z-index: 1000 !important;
  width: 40px !important;
  height: 40px !important;
  min-height: 0 !important;
  padding: 0 !important;
  border-radius: 999px !important;
  border: 1px solid var(--twin-border) !important;
  background: var(--twin-surface) !important;
  color: var(--twin-muted) !important;
  box-shadow: var(--twin-shadow) !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  align-self: auto !important;
  letter-spacing: 0 !important;
}
button.twin-theme-toggle:hover {
  color: var(--twin-text) !important;
  border-color: var(--twin-border-hover) !important;
}
button.twin-theme-toggle svg { width: 18px; height: 18px; display: block; }

/* Empty-chat hero: centre it, but never clip its top when it is taller than the area */
.placeholder-content { justify-content: safe center !important; overflow-y: auto !important; }

/* Phone tweaks. Media queries only work for elements inside `.contain`
   (Gradio prefixes selectors in @media with `.gradio-container… .contain`),
   which is true for the top bar and hero. */
@media (max-width: 640px) {
  .twin-link .twin-link-text { display: none; }
  .twin-topbar .twin-link { padding: 8px !important; }
  .twin-brand-sub { letter-spacing: .08em !important; font-size: 9.5px !important; }
  .twin-portrait { width: 60px !important; height: 60px !important; margin-bottom: 14px !important; }
  .twin-hero .twin-hero-title { font-size: 28px !important; margin-bottom: 10px !important; }
  .twin-kicker { margin-bottom: 14px !important; font-size: 11px !important; }
  .twin-kicker-extra { display: none; }
  .twin-brand-sub { white-space: nowrap; overflow: hidden; text-overflow: ellipsis; max-width: 150px; }
  .twin-hero .twin-hero-sub { font-size: 14px !important; }
  .twin-hero { padding-top: 4px !important; }
}

/* Shorter laptop screens: tighten the hero so all suggestions stay visible */
@media (max-height: 900px) and (min-width: 641px) {
  .twin-hero { padding-top: 0 !important; }
  .twin-portrait { width: 64px !important; height: 64px !important; margin-bottom: 14px !important; }
  .twin-kicker { margin-bottom: 14px !important; }
  .twin-hero .twin-hero-title { font-size: 40px !important; margin-bottom: 12px !important; }
  .twin-hero .twin-hero-sub { font-size: 15px !important; }
}

/* ---------- Small screens ----------
   No @media here: Gradio rewrites selectors inside @media blocks (prefixes them
   with `.gradio-container … .contain`), which breaks them. Sizes above use
   clamp() so they shrink fluidly on phones instead. */
"""

JS = """
() => {
  // Guard: this runs from <head> (see HEAD below); Gradio's own js= hook may
  // also call it, so make sure it only initialises once.
  if (window.__twinInit) return;
  window.__twinInit = true;

  // Gradio resets the tab title after load; keep ours.
  const TITLE = 'Chana Blinder · Digital Twin';
  const keepTitle = () => { if (document.title !== TITLE) document.title = TITLE; };
  keepTitle();
  new MutationObserver(keepTitle).observe(document.head, { childList: true, subtree: true, characterData: true });

  // ---- Theme: dark by default, with a light/dark switch ----
  // Order of precedence: ?__theme=light|dark in the URL, then the visitor's
  // last choice (saved in localStorage), then dark.
  const THEME_KEY = 'twin-theme';
  const SUN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M4.93 19.07l1.41-1.41M17.66 6.34l1.41-1.41"/></svg>';
  const MOON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>';
  const readSaved = () => { try { return localStorage.getItem(THEME_KEY); } catch (e) { return null; } };
  const save = (m) => { try { localStorage.setItem(THEME_KEY, m); } catch (e) {} };
  const urlTheme = new URLSearchParams(location.search).get('__theme');
  let theme = (urlTheme === 'light' || urlTheme === 'dark') ? urlTheme
            : (readSaved() === 'light' ? 'light' : 'dark');

  const toggle = document.createElement('button');
  toggle.type = 'button';
  toggle.className = 'twin-theme-toggle';
  document.body.appendChild(toggle);

  const applyTheme = () => {
    document.body.classList.toggle('dark', theme === 'dark');
    // Show the icon of the mode you'd switch TO.
    toggle.innerHTML = theme === 'dark' ? SUN : MOON;
    const label = theme === 'dark' ? 'Switch to light mode' : 'Switch to dark mode';
    toggle.title = label;
    toggle.setAttribute('aria-label', label);
  };
  toggle.addEventListener('click', () => {
    theme = theme === 'dark' ? 'light' : 'dark';
    save(theme);
    applyTheme();
  });
  applyTheme();
  // If Gradio flips the class itself (e.g. on an OS theme change), keep our choice.
  new MutationObserver(() => {
    if (document.body.classList.contains('dark') !== (theme === 'dark')) applyTheme();
  }).observe(document.body, { attributes: true, attributeFilter: ['class'] });

  const focusInput = () => {
    const areas = document.querySelectorAll('textarea');
    if (areas.length) areas[areas.length - 1].focus();
  };
  setTimeout(focusInput, 300);

  // Re-focus the message field whenever Gradio re-enables it
  // (i.e. after the assistant finishes responding).
  const watchTextarea = (area) => {
    if (area.dataset.twinWatched) return;
    area.dataset.twinWatched = '1';
    let wasDisabled = area.disabled || area.readOnly;
    new MutationObserver(() => {
      const isDisabled = area.disabled || area.readOnly;
      if (wasDisabled && !isDisabled) area.focus();
      wasDisabled = isDisabled;
    }).observe(area, { attributes: true, attributeFilter: ['disabled', 'readonly'] });
  };

  const scan = () => document.querySelectorAll('textarea').forEach(watchTextarea);
  setTimeout(scan, 500);
  new MutationObserver(scan).observe(document.body, { childList: true, subtree: true });
}
"""

# Gradio 6 does not reliably run the `js=` launch hook, so the same script is
# also injected via `head=`. It waits for <body> before touching the page.
_FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
    '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
    'family=Mona+Sans:wdth,wght@100..125,400..700&family=Geist+Mono:wght@400;500&display=swap">'
)

HEAD = (
    _FONTS
    + "<script>"
    "(function(){var run=" + JS.strip() + ";"
    "if(document.body){run();}else{document.addEventListener('DOMContentLoaded',run);}"
    "})();"
    "</script>"
)
