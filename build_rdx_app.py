import json
import os
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WWW_DIR = ROOT / "www"
SKIP_DIRS = {".git", ".github", "node_modules", "android", "www", "_stitch_extracted", "__pycache__"}


def find_all_screens() -> dict[str, Path]:
    """Repo ke andar jahan bhi code.html mile, un sab folders ko map karta hai."""
    found: dict[str, Path] = {}
    for code_file in ROOT.rglob("code.html"):
        if any(part in SKIP_DIRS for part in code_file.parts):
            continue
        screen_name = code_file.parent.name
        if not screen_name:
            continue
        # Agar same naam pehle se hai to stitch_rdx_whatsapp_android_clone wale ko priority do
        if screen_name not in found or "stitch_rdx_whatsapp_android_clone" in code_file.parts:
            found[screen_name] = code_file
    return dict(sorted(found.items()))


def extract_body(html: str) -> str:
    match = re.search(r"<body[^>]*>([\s\S]*?)</body>", html, re.IGNORECASE)
    body = match.group(1) if match else html
    body = re.sub(r"<script[\s\S]*?</script>", "", body, flags=re.IGNORECASE)
    return body.strip()


def copy_screen_images(screen_name: str, code_file: Path, dst_www: Path):
    imgs_dir = code_file.parent / "images"
    if not imgs_dir.exists() or not imgs_dir.is_dir():
        return
    target = dst_www / "assets" / screen_name / "images"
    target.mkdir(parents=True, exist_ok=True)
    for item in imgs_dir.rglob("*"):
        if item.is_file():
            rel = item.relative_to(imgs_dir)
            out_file = target / rel
            out_file.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(item, out_file)


def rewrite_asset_paths(body: str, screen_name: str) -> str:
    body = re.sub(
        r'(src|href)=(["\'])(?:\./)?images/',
        rf'\1=\2assets/{screen_name}/images/',
        body,
        flags=re.IGNORECASE,
    )
    return body


def build():
    screen_files = find_all_screens()
    if not screen_files:
        raise FileNotFoundError(
            "Repo me koi code.html nahi mila. Check karo ki zip ke andar ke folders upload hue hain ya nahi."
        )

    if WWW_DIR.exists():
        shutil.rmtree(WWW_DIR)
    WWW_DIR.mkdir(parents=True, exist_ok=True)

    screens: dict[str, str] = {}
    for screen_name, code_file in screen_files.items():
        copy_screen_images(screen_name, code_file, WWW_DIR)
        raw_html = code_file.read_text(encoding="utf-8", errors="ignore")
        body = extract_body(raw_html)
        body = rewrite_asset_paths(body, screen_name)
        screens[screen_name] = body

    order = list(screens.keys())
    if "chats" in order:
        order.remove("chats")
        order.insert(0, "chats")

    index_html = f"""<!doctype html>
<html lang="hi">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1" />
  <title>RDX Chat</title>
  <style>
    :root {{
      --bg: #0b1115;
      --card: #131c22;
      --accent: #00a884;
      --text: #e9edef;
      --muted: #8696a0;
      --border: #222e35;
    }}
    * {{ box-sizing: border-box; font-family: system-ui, -apple-system, sans-serif; }}
    body {{ margin: 0; background: var(--bg); color: var(--text); }}
    .topbar {{
      position: sticky;
      top: 0;
      z-index: 50;
      display: flex;
      gap: 6px;
      overflow-x: auto;
      padding: 8px;
      background: #111b21;
      border-bottom: 1px solid var(--border);
    }}
    .topbar button {{
      flex: 0 0 auto;
      padding: 6px 10px;
      border-radius: 8px;
      border: 1px solid #2a3942;
      background: #1a262e;
      color: var(--text);
      font-size: 12px;
      cursor: pointer;
    }}
    .topbar button.active {{
      background: var(--accent);
      color: #061310;
      font-weight: 700;
      border-color: var(--accent);
    }}
    .auth-box {{
      max-width: 420px;
      margin: 24px auto;
      padding: 18px;
      background: var(--card);
      border-radius: 14px;
      border: 1px solid #24323b;
    }}
    .auth-box input {{
      width: 100%;
      padding: 10px 12px;
      margin: 6px 0 12px;
      border-radius: 8px;
      border: 1px solid #2d3d48;
      background: #0d1418;
      color: #fff;
    }}
    .btn {{
      width: 100%;
      padding: 11px;
      border: none;
      border-radius: 8px;
      background: var(--accent);
      color: #061310;
      font-weight: 700;
      cursor: pointer;
    }}
    .screen-wrap {{ padding: 12px; }}
    .hidden {{ display: none; }}
    .pill {{
      font-size: 11px;
      color: var(--muted);
      margin: 6px 12px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }}
    .pill button {{
      padding: 4px 9px;
      border-radius: 6px;
      border: none;
      cursor: pointer;
      font-size: 11px;
    }}
  </style>
</head>
<body>
  <div id="authScreen" class="auth-box">
    <h2 style="margin:0 0 8px;">RDX Chat Login / Register</h2>
    <p style="margin:0 0 14px; color:#8696a0; font-size:13px;">
      Owner Help: 0008 • Server URL Settings me bhi badal sakte ho.
    </p>
    <input id="serverUrl" placeholder="https://xxxx.ngrok-free.app" />
    <input id="userName" placeholder="Naam (Name)" />
    <input id="userPhone" placeholder="Phone Number" />
    <input id="userPass" type="password" placeholder="Password (min 6)" />
    <button class="btn" onclick="authSubmit('register')">Register & Enter</button>
    <button class="btn" style="margin-top:8px;background:#22313a;color:#fff;" onclick="authSubmit('login')">Login</button>
    <div id="authMsg" style="margin-top:10px;font-size:13px;color:#ffb454;"></div>
  </div>

  <div id="appShell" class="hidden">
    <div class="topbar" id="navBar"></div>
    <div class="pill">
      <span id="sessionInfo">Connected</span>
      <span>
        <button onclick="downloadBackup()" style="background:#00a884;color:#061310;font-weight:700;">Backup ZIP</button>
        <button onclick="openScreen('server_url')" style="background:#1d2b34;color:#fff;">Server URL</button>
        <button onclick="logout()" style="background:#2b3942;color:#fff;">Logout</button>
      </span>
    </div>
    <div class="screen-wrap" id="screenHost"></div>
  </div>

  <script>
    const SCREENS = {json.dumps(screens, ensure_ascii=False)};
    const ORDER = {json.dumps(order)};
    const state = {{
      serverUrl: localStorage.getItem('rdx_server') || '',
      token: localStorage.getItem('rdx_token') || '',
      user: JSON.parse(localStorage.getItem('rdx_user') || 'null'),
      active: ORDER[0] || ''
    }};
    document.getElementById('serverUrl').value = state.serverUrl;

    function apiBase() {{
      return (state.serverUrl || document.getElementById('serverUrl').value || '').trim().replace(/\\/+$/, '');
    }}

    async function authSubmit(mode) {{
      const base = apiBase();
      const name = document.getElementById('userName').value.trim();
      const phone = document.getElementById('userPhone').value.trim();
      const password = document.getElementById('userPass').value;
      const msg = document.getElementById('authMsg');
      if (!base) {{ msg.textContent = 'Pehle ngrok / Server URL daalo.'; return; }}
      const path = mode === 'register' ? '/api/register' : '/api/login';
      const body = mode === 'register' ? {{ name, phone, password }} : {{ phone, password }};
      try {{
        const res = await fetch(base + path, {{
          method: 'POST',
          headers: {{ 'Content-Type': 'application/json', 'ngrok-skip-browser-warning': 'true' }},
          body: JSON.stringify(body)
        }});
        const data = await res.json();
        if (!res.ok) {{ msg.textContent = data.detail || 'Auth failed'; return; }}
        state.serverUrl = base;
        state.token = data.token;
        state.user = data.user;
        localStorage.setItem('rdx_server', base);
        localStorage.setItem('rdx_token', data.token);
        localStorage.setItem('rdx_user', JSON.stringify(data.user));
        showApp();
      }} catch (e) {{
        msg.textContent = 'Server error: ' + e.message;
      }}
    }}

    function showApp() {{
      document.getElementById('authScreen').classList.add('hidden');
      document.getElementById('appShell').classList.remove('hidden');
      document.getElementById('sessionInfo').textContent =
        `${{state.user?.name || 'User'}} (${{state.user?.phone || ''}}) • Owner 0008`;
      renderNav();
      openScreen(state.active);
    }}

    function renderNav() {{
      const nav = document.getElementById('navBar');
      nav.innerHTML = ORDER.map(name =>
        `<button class="${{name === state.active ? 'active' : ''}}" onclick="openScreen('${{name}}')">${{name}}</button>`
      ).join('');
    }}

    function openScreen(name) {{
      if (!SCREENS[name]) return;
      state.active = name;
      renderNav();
      document.getElementById('screenHost').innerHTML = SCREENS[name];
    }}

    async function downloadBackup() {{
      const res = await fetch(apiBase() + '/api/backup/download', {{
        headers: {{ Authorization: 'Bearer ' + state.token, 'ngrok-skip-browser-warning': 'true' }}
      }});
      if (!res.ok) return alert('Backup download failed');
      const blob = await res.blob();
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `rdx_backup_${{state.user?.phone || 'user'}}.zip`;
      a.click();
      URL.revokeObjectURL(url);
    }}

    function logout() {{
      localStorage.removeItem('rdx_token');
      location.reload();
    }}

    if (state.token && state.serverUrl) showApp();
  </script>
</body>
</html>
"""
    (WWW_DIR / "index.html").write_text(index_html, encoding="utf-8")
    print(f"Built www/index.html with {len(screens)} screens: {', '.join(order)}")


if __name__ == "__main__":
    build()
