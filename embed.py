import re,glob,os,json
HEIGHTS=json.load(open('heights.json')) if os.path.exists('heights.json') else {}
HEAD='<script>if(/[?&]embed\\b/.test(location.search)){document.documentElement.className+=" embed";document.write(\'<meta name="robots" content="noindex">\')}</script>'
CSS='''
/* embed */
.embed-credit{display:none}
html.embed header.site,html.embed footer.site,html.embed main .wrap>*:not(.calc):not(.embed-credit){display:none}
html.embed main{padding:8px 0}html.embed .embed-credit{display:block;font-size:.8rem;color:var(--muted);margin:8px 0 0;text-align:right}
.embed-box{margin:14px 0 24px;border:1px solid #dfe5e2;border-radius:10px;padding:10px 14px;background:#fff}
.embed-box summary{cursor:pointer;font-weight:600}.embed-box textarea{width:100%;height:110px;font:12px/1.4 ui-monospace,monospace;margin:8px 0;padding:8px;border:1px solid #dfe5e2;border-radius:6px;box-sizing:border-box}
.embed-box button{padding:7px 14px;border-radius:6px;border:0;background:#1d9e75;color:#fff;font-weight:600;cursor:pointer}
'''
css=open('style.css').read()
if '/* embed */' not in css: open('style.css','w').write(css+CSS)
def esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('"','&quot;')
for f in sorted(glob.glob('*/index.html')):
    s=open(f).read()
    if 'class="card calc"' not in s: continue
    slug=f.split('/')[0]; url=f'https://flottrechner.de/{slug}/'
    name=re.search(r'<h1>([^<]+)</h1>',s).group(1).strip()
    h=HEIGHTS.get(slug,620)
    code=(f'<iframe src="{url}?embed=1" title="{name}" width="100%" height="{h}" '
          f'style="border:0;max-width:640px" loading="lazy"></iframe>\n'
          f'<p style="font-size:13px">{name} von <a href="{url}">flottrechner.de</a></p>')
    box=(f'<details class="embed-box" id="einbinden"><summary>Auf deiner Website einbinden</summary>'
         f'<p>Du darfst den {name} kostenlos auf deiner Website, in deinem Blog oder im Vereinsforum einbinden. Kopiere einfach diesen Code in deine Seite:</p>'
         f'<textarea readonly aria-label="Einbettungscode">{esc(code)}</textarea>'
         f'<button type="button" onclick="var t=this.previousElementSibling;t.select();navigator.clipboard.writeText(t.value);this.textContent=\'Kopiert ✓\'">Code kopieren</button></details>')
    credit=f'<p class="embed-credit"><a href="{url}" target="_blank" rel="noopener">{name} von flottrechner.de</a></p>'
    s=re.sub(r'<details class="embed-box".*?</details>','',s,flags=re.S)
    s=re.sub(r'<p class="embed-credit">.*?</p>','',s,flags=re.S)
    s=re.sub(r'<script>if\(/\[\?&\]embed.*?</script>','',s,flags=re.S)
    s=s.replace('</head>',HEAD+'\n</head>',1)
    # insert after the calc section
    i=s.index('class="card calc"'); j=s.index('</section>',i)+len('</section>')
    s=s[:j]+'\n  '+credit+'\n  '+box+s[j:]
    open(f,'w').write(s)
    print(slug,name,h)
