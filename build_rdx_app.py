import json
import os
import re
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXTRACT_DIR = ROOT / "_stitch_extracted"
WWW_DIR = ROOT / "www"


def maybe_extract_zip():
    for zp in ROOT.rglob("*.zip"):
        if "node_modules" in zp.parts or "android" in zp.parts or ".git" in zp.parts:
            continue
        try:
            with zipfile.ZipFile(zp, "r") as zf:
                names = zf.namelist()
                if any(n.endswith("code.html") for n in names):
                    if EXTRACT_DIR.exists():
                        shutil.rmtree(EXTRACT_DIR)
                    EXTRACT_DIR.mkdir(parents=True, exist_ok=True)
                    zf.extractall(EXTRACT_DIR)
                    print(f"Extracted Stitch zip: {zp}")
                    return
        except zipfile.BadZipFile:
            continue


def find_source_root() -> Path:
    candidates = [
        ROOT / "stitch_rdx_whatsapp_android_clone",
        EXTRACT_DIR / "stitch_rdx_whatsapp_android_clone",
        EXTRACT_DIR,
        ROOT,
    ]
    for c in candidates:
        if c.exists() and (c / "chats" / "code.html").exists():
            return c

    # Fallback: search anywhere in repo for a folder containing code.html files
    for p in ROOT.rglob("code.html"):
        if any(skip in p.parts for skip in ("node_modules", "android", ".git", "www")):
            continue
        parent = p.parent.parent
        if any((d / "code.html").exists() for d in parent.iterdir() if d.is_dir()):
            return parent

    raise FileNotFoundError(
        "Koi code.html screens nahi mile. Repo me stitch_rdx_whatsapp_android_clone folder ya .zip upload karo."
    )


def extract_body(html: str) -> str:
    m = re.search(r"<body[^>]*>([\s\S]*?)</body>", html, re.IGNORECASE)
    body = m.group(1) if m else html
    body = re.sub(r"<script[\s\S]*?</script>", "", body, flags=re.IGNORECASE)
    return body.strip()


def copy_assets(src: Path, dst: Path):
    for sub in src.iterdir():
        if not sub.is_dir():
            continue
        imgs = sub / "images"
        if imgs.exists():
            target = dst / "assets" / sub.name / "images"
            target.mkdir(parents=True, exist_ok=True)
            for f in imgs.iterdir():
                if f.is_file():
                    shutil.copy2(f, target / f.name)


def build():
    maybe_extract_zip()
    src = find_source_root()
    print(f"Using source root: {src}")

    if WWW_DIR.exists():
        shutil.rmtree(WWW_DIR)
    WWW_DIR.mkdir(parents=True, exist_ok=True)
    copy_assets(src, WWW_DIR)

    screens = {}
    for folder in sorted(src.iterdir()):
        code_file = folder / "code.html"
        if folder.is_dir() and code_file.exists():
            raw = code_file.read_text(encoding="utf-8", errors="ignore")
            body = extract_body(raw)
            body = body.replace('src="images/', f'src="assets/{folder.name}/images/')
            body = body.replace("src='images/", f"src='assets/{folder.name}/images/")
            screens[folder.name] = body

    manifest = sorted(screens.keys())
    index_html = f"""<!doctype html>
<html lang="hi">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1" />
  <title>RDX Chat</title>
  <style>
    :root {{ --bg:#0b1115; --card:#131c22; --accent:#00a884; --text:#e9edef; --muted:#8696a0; }}
    * {{ box-sizing:border-box; font-family:system-ui,-apple-system,sans-serif; }}
    body {{ margin:0; background:var(--bg); color:var(--text); }}
    .topbar {{ position:sticky; top:0; z-index:50; display:flex; gap:6px; overflow-x:auto; padding:8px; background:#111b21; border-bottom:1px solid #222e35; }}
    .topbar button {{ flex:0 0 auto; padding:6px 10px; border-radius:8px; border:1px solid #2a3942; background:#1a262e; color:#e9edef; font-size:12px; cursor:pointer; }}
    .topbar button.active {{ background:var(--accent); color:#061310; font-weight:700; border-color:var(--accent); }}
    .auth-box {{ max-width:420px; margin:24px auto; padding:18px; background:var(--card); border-radius:14px; border:1px solid #24323b; }}
    .auth-box input {{ width:100%; padding:10px 12px; margin:6px 0 12px; border-radius:8px; border:1px solid #2d3d48; background:#0d1418; color:#fff; }}
    .btn {{ width:100%; padding:11px; border:none; border-radius:8px; background:var(--accent); color:#061310; font-weight:700; cursor:pointer; }}
    .screen-wrap {{ padding:12px; }}
    .hidden {{ display:none; }}
    .pill {{ font-size:11px; color:var(--muted); margin:6px 12px; display:flex; justify-content:space-between; gap:8px; flex-wrap:wrap; }}
  </style>
</head>
<body>
  <div id="authScreen" class="auth-box">
    <h2 style="margin:0 0 8px;">RDX Chat Login / Register</h2>
    <p style="margin:0 0 14px; color:#8696a0; font-size:13px;">Owner Help: 0008 • Server URL Settings me bhi badal sakte ho.</p>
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
        <button onclick="downloadBackup()" style="padding:3px 8px;border-radius:6px;border:none;background:#00a884;color:#061310;font-weight:700;cursor:pointer;">Backup ZIP</button>
        <button onclick="logout()" style="padding:3px 8px;border-radius:6px;border:none;background:#2b3942;color:#fff;cursor:pointer;">Logout</button>
      </span>
    </div>
    <div class="screen-wrap" id="screenHost"></div>
  </div>

  <script>
    const SCREENS = {json.dumps(screens, ensure_ascii=False)};
    const ORDER = {json.dumps(manifest)};
    const state = {{
      serverUrl: localStorage.getItem('rdx_server') || '',
      token: localStorage.getItem('rdx_token') || '',
      user: JSON.parse(localStorage.getItem('rdx_user') || 'null'),
      active: ORDER.includes('chats') ? 'chats' : (ORDER[0] || '')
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
      document.getElementById('sessionInfo').textContent = `${{state.user?.name || 'User'}} (${{state.user?.phone || ''}}) • Owner 0008`;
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
      state.active = name;
      renderNav();
      document.getElementById('screenHost').innerHTML = SCREENS[name] || '<p>Screen empty</p>';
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
    print(f"Built www/index.html with {len(screens)} screens from {src}")


if __name__ == "__main__":
    build()
