import json, subprocess, threading, time, urllib.request
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / 'video' / '_build'
RAW = WORK / 'raw'; CAP_DIR = WORK / 'captions'
W, H = 720, 1280
BASE = 'http://localhost:8000'

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode != 0:
        print(r.stderr[-2000:]); raise SystemExit(1)
    return r

def dur_of(p):
    r = subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','json',str(p)], capture_output=True, text=True)
    return float(json.loads(r.stdout)['format']['duration'])

try:
    urllib.request.urlopen(BASE + '/index.html', timeout=2)
except Exception:
    srv = ThreadingHTTPServer(('127.0.0.1', 8000), partial(SimpleHTTPRequestHandler, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    time.sleep(1)

from playwright.sync_api import sync_playwright
RAW.mkdir(parents=True, exist_ok=True)
with sync_playwright() as pw:
    browser = pw.chromium.launch(headless=True)
    c = browser.new_context(viewport={'width': W, 'height': H}, record_video_dir=str(RAW),
                            record_video_size={'width': W, 'height': H}, is_mobile=True, has_touch=True,
                            device_scale_factor=1,
                            user_agent='Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 Chrome/120 Mobile Safari/537.36')
    p = c.new_page()
    p.goto(BASE + '/products.html'); p.wait_for_timeout(1800)
    info = p.evaluate("""() => {
      const tog = document.querySelector('.hz-search-toggle');
      const form = document.querySelector('.hz-search');
      const inp = document.querySelector('.hz-search input');
      const before = {togDisplay: tog ? getComputedStyle(tog).display : null, formDisplay: form ? getComputedStyle(form).className : null};
      if (tog) tog.click();
      if (form) form.classList.add('is-open');
      if (inp) { inp.focus(); inp.value = 'sofa'; inp.dispatchEvent(new Event('input', {bubbles:true})); inp.dispatchEvent(new Event('keyup', {bubbles:true})); }
      return {...before, afterClass: form ? form.className : null};
    }""")
    print('search open info:', info)
    p.wait_for_timeout(2500)
    p.evaluate("window.scrollTo({top:420, behavior:'smooth'})")
    p.wait_for_timeout(2200)
    vpath = p.video.path()
    p.wait_for_timeout(400); c.close(); browser.close()
print('recorded search raw:', vpath)

voice = WORK / 'voice' / 'search.mp3'
dur = dur_of(voice) + 0.6
cap = CAP_DIR / 'search.png'
seg = WORK / 'seg02-search.mp4'
fc = ('[0:v]scale=720:1280:flags=lanczos,fps=30,tpad=stop_mode=clone:stop_duration=90,'
      f'fade=t=in:st=0:d=0.35,fade=t=out:st={max(dur-0.35,0.1):.2f}:d=0.35,setsar=1[v0];'
      '[v0][1:v]overlay=0:0:format=auto[v1];'
      f'[2:a]apad,atrim=0:{dur:.2f},asetpts=N/SR/T[a]')
run(['ffmpeg','-y','-i',str(vpath),'-loop','1','-framerate','30','-i',str(cap),'-i',str(voice),
     '-filter_complex',fc,'-map','[v1]','-map','[a]','-c:v','libx264','-pix_fmt','yuv420p',
     '-c:a','aac','-b:a','128k','-t',f'{dur:.2f}','-r','30',str(seg)])
print('rebuilt', seg, dur)

segs = sorted(WORK.glob('seg*.mp4'))
lst = WORK / 'concat.txt'
lst.write_text(''.join(f"file '{s.as_posix()}'\n" for s in segs), encoding='utf-8')
out = ROOT / 'video' / 'hz-gioi-thieu-doc.mp4'
run(['ffmpeg','-y','-f','concat','-safe','0','-i',str(lst),'-c:v','libx264','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',str(out)])
print('DONE', out, out.stat().st_size/1e6, 'MB')
