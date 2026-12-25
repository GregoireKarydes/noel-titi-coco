import base64,re
b=lambda f:base64.b64encode(open('src/'+f,'rb').read()).decode()
s=open('src/index.src.html',encoding='utf8').read()
for k,v in {'CAVEAT':b('caveat-latin-600-normal.woff2'),'BERK':b('berkshire-swash-latin-400-normal.woff2'),'HERO':b('hero.jpg'),'SPA':b('spa.jpg'),'TABLE':b('table.jpg'),'CIEL':b('ciel.jpg'),'PATIO':b('patio.jpg'),'PISCINE':b('piscine.jpg')}.items(): s=s.replace('%%'+k+'%%',v)
s=s.replace('en Haute-Provence</p>','en Haute-Provence (04)</p>')
assert '%%' not in s
open('index.html','w',encoding='utf8').write(s)
open('/tmp/a.js','w').write(re.search(r'<script>(.*)</script>',s,re.S).group(1))
