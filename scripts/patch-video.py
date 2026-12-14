import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / 'scripts/make-video.py'
t = p.read_text(encoding='utf-8')

old = """        def f_search(p):
            p.goto(BASE+'/products.html'); p.wait_for_timeout(1500)
            inp = p.locator('.hz-search input').first; inp.click()
            inp.fill('sofa'); p.wait_for_timeout(1600)"""
new = """        def f_search(p):
            p.goto(BASE+'/products.html'); p.wait_for_timeout(1500)
            try:
                tog=p.locator('.hz-search-toggle').first
                if tog.is_visible(timeout=2000): tog.click(); p.wait_for_timeout(900)
            except Exception: pass
            inp = p.locator('.hz-search input').first; inp.click(timeout=8000)
            inp.fill('sofa'); p.wait_for_timeout(1600)"""
assert old in t, 'search block miss'
t = t.replace(old, new)

old3 = """    asyncio.run(tts_all())
    videos = record_scenes()"""
new3 = """    asyncio.run(tts_all())
    for s in SCENES:
        v = s.get('voice')
        if v and Path(v).exists():
            tmpfix = VOICE_DIR / (Path(v).stem + '-fixed.mp3')
            r = subprocess.run(['ffmpeg','-y','-v','error','-i',str(v),'-c:a','libmp3lame','-b:a','128k',str(tmpfix)], capture_output=True, text=True)
            if r.returncode == 0 and tmpfix.exists() and tmpfix.stat().st_size > 1000:
                tmpfix.replace(v); log('voice re-encoded', s['id'])
    videos = record_scenes()"""
assert old3 in t, 'main anchor miss'
t = t.replace(old3, new3)

old4 = """        fc = ('[0:v]scale=720:1280:flags=lanczos,fps=30,tpad=stop_mode=clone:stop_duration=90,'
              f'fade=t=in:st=0:d=0.35,fade=t=out:st={max(dur-0.35,0.1):.2f}:d=0.35,setsar=1[v0];'
              '[v0][1:v]overlay=0:0:format=auto[v1];'
              '[2:a]apad,atrim=0:' + f'{dur:.2f}' + ',asetpts=N/SR/T[a]')"""
new4 = """        is_card = s['id'] in ('intro','outro','tech')
        if is_card:
            chain = "[0:v]scale=1440:2560:flags=lanczos,zoompan=z='min(1+0.0009*on,1.18)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=720x1280:fps=30,tpad=stop_mode=clone:stop_duration=90,"
        else:
            chain = "[0:v]scale=720:1280:flags=lanczos,fps=30,tpad=stop_mode=clone:stop_duration=90,"
        fc = (chain +
              f'fade=t=in:st=0:d=0.35,fade=t=out:st={max(dur-0.35,0.1):.2f}:d=0.35,setsar=1[v0];'
              '[v0][1:v]overlay=0:0:format=auto[v1];'
              '[2:a]apad,atrim=0:' + f'{dur:.2f}' + ',asetpts=N/SR/T[a]')"""
assert old4 in t, 'filter chain miss'
t = t.replace(old4, new4)

old5 = """    run(['ffmpeg','-y','-f','concat','-safe','0','-i',str(concat_list),'-c','copy',str(OUT)])"""
new5 = """    run(['ffmpeg','-y','-f','concat','-safe','0','-i',str(concat_list),'-c:v','libx264','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',str(OUT)])"""
assert old5 in t, 'concat miss'
t = t.replace(old5, new5)

p.write_text(t, encoding='utf-8')
print('patched OK')
