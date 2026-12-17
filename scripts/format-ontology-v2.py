"""Render WIDOCO sections directly, including when opened from a local copy."""
from pathlib import Path
import re,sys
base=Path(sys.argv[1])
for lang in ['ja','en']:
    p=base/f'index-{lang}.html'
    s=p.read_text()
    s=s.replace('<html>',f'<html lang="{lang}">').replace('<head>','<head>\n<meta name="viewport" content="width=device-width, initial-scale=1">')
    s=re.sub(r'<script [^>]*cdn\.jsdelivr\.net/.*?</script>', '', s)
    s=re.sub(r'  jQuery\("\.markdown"\).*\n','',s)
    s=re.sub(r'var loads = \[\];.*?\.then\(loadHash\);','loadHash();',s,flags=re.S)
    for section in ['overview','crossref']:
        part=(base/f'sections/{section}-{lang}.html').read_text()
        s=s.replace(f'<div id="{section}"></div>',f'<div id="{section}">{part}</div>')
    label='関連論文' if lang=='ja' else 'Papers'
    s=s.replace('<div class="head">',f'''<div class="head">
<nav style="display:flex;flex-wrap:wrap;gap:1em;padding:1em 0">
<a href="/ontology/?lang={lang}">Earthquake LOD</a>
<a href="https://doi.org/10.5281/zenodo.25324364">Zenodo v2.0</a>
<a href="https://github.com/hirokiu/earthquake-ontology/tree/ESWC2027">GitHub</a>
<a href="/ontology/?lang={lang}#papers">{label}</a>
<a href="../jp-earthquake.ttl">Turtle</a></nav>''')
    s=s.replace('https://seismic.balog.jp/ontology/v2/jp-earthquake.ttl','../jp-earthquake.ttl')
    assert 'id="hasHypocenter"' in s and 'id="determinationMethod"' in s
    p.write_text(s)
    # Five bare property declarations are omitted by LODE in this frozen release.
    terms=['catalogVersion','ruleVersion','timeWindow','spatialWindow','threshold']
    title='ラベルのないデータ型プロパティ' if lang=='ja' else 'Datatype properties without labels'
    extra=''.join(f'<li id="{k}"><code>jpe:{k}</code> · owl:DatatypeProperty</li>' for k in terms if f'id="{k}"' not in s)
    if extra:
        s=s.replace('<div id="acknowledgments">',f'<h2 class="list" id="bare-properties">{title}</h2><ul>{extra}</ul><div id="acknowledgments">')
    p.write_text(s)
