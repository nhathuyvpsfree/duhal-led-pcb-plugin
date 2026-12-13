"""Validate public plugin source and build distributable archives (stdlib only)."""
from pathlib import Path
import argparse,hashlib,json,re,zipfile
from build_web import build_web

ROOT=Path(__file__).resolve().parents[1]
PLUGIN=ROOT/'plugins/duhal-led-pcb'
def load(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def save(p,j):p.write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
def sources():
    for p in sorted(ROOT.rglob('*')):
        if p.is_file() and not any(s in {'.git','dist','__pycache__','.test-work'} for s in p.relative_to(ROOT).parts):yield p
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--version');args=parser.parse_args()
    paths=[PLUGIN/'plugin.json',PLUGIN/'.codex-plugin/plugin.json']
    if args.version:
        if not re.fullmatch(r'\d+\.\d+\.\d+',args.version):raise SystemExit('Use a numeric SemVer version, e.g.1.0.1')
        for p in paths:
            j=load(p);j['version']=args.version;save(p,j)
    manifests=[load(p) for p in paths];version=manifests[0]['version']
    assert all(j['name']=='duhal-led-pcb' and j['version']==version for j in manifests),'Manifest identity/version mismatch'
    assert re.fullmatch(r'\d+\.\d+\.\d+',version)
    market=load(ROOT/'.agents/plugins/marketplace.json');assert market['name']=='duhal-pcb'
    assert market['plugins'][0]['source']['path']=='./plugins/duhal-led-pcb'
    assert len(manifests[0]['extensions']['com.openai']['interface']['shortDescription'])<=30
    web=build_web()
    assert web['version']==version
    guide=(ROOT/'web/GUIDE.md').read_bytes()
    assert f'Version: {version}\n'.encode('utf8') in guide
    assert hashlib.sha256(guide).hexdigest()==web['guide_sha256']
    for path,digest in web['source_files'].items():
        assert hashlib.sha256((ROOT/path).read_text(encoding='utf8').encode('utf8')).hexdigest()==digest,path
    files=list(sources());links=0
    for p in files:
        assert p.suffix.lower() not in {'.dwg','.dxf','.pdf','.docx','.xlsx','.png','.jpg'},f'Private/binary project file not allowed: {p.name}'
        text=p.read_text(encoding='utf-8-sig')
        for pattern in [r'[A-Za-z]:[\\/]+Users[\\/]+',r'[A-Za-z]:[\\/]+CTY DUHAL[\\/]+',r'gh[pousr]_[A-Za-z0-9]{25,}',r'-----BEGIN [A-Z ]*PRIVATE KEY-----']:
            assert not re.search(pattern,text,re.I),f'Local path or secret-like data in {p.relative_to(ROOT)}'
        if p.suffix=='.json':load(p)
        if p.suffix=='.md':
            for target in re.findall(r'(?<!!)\[[^\]]+\]\(([^)]+)\)',text):
                dest=target.strip('<>').split('#')[0]
                if not dest or '://' in dest:continue
                links+=1;assert (p.parent/dest).is_file(),f'Broken link in {p.name}: {dest}'
    skill=PLUGIN/'skills/duhal-led-pcb/SKILL.md';body=skill.read_text(encoding='utf8')
    assert body.startswith('---\n') and re.search(r'^name: duhal-led-pcb$',body,re.M)
    assert 'klb750-r13.md' not in body and 'ddb150-r03-20261213.md' not in body
    dist=ROOT/'dist';dist.mkdir(exist_ok=True)
    built=[]
    for filename,items,base in [
        (f'duhal-led-pcb-plugin-{version}.zip',[p for p in files if p.is_relative_to(PLUGIN)],PLUGIN),
        (f'duhal-led-pcb-share-{version}.zip',files,ROOT),
    ]:
        p=dist/filename
        with zipfile.ZipFile(p,'w',compression=zipfile.ZIP_DEFLATED) as z:
            for f in items:z.write(f,f.relative_to(base).as_posix())
        built.append({'name':filename,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size})
    (dist/'SHA256SUMS.txt').write_text(''.join(f"{b['sha256']}  {b['name']}\n" for b in built),encoding='ascii')
    report={'version':version,'source_files':len(files),'local_links_checked':links,'web_guide_sha256':web['guide_sha256'],'web_source_files_checked':len(web['source_files']),'archives':built,'private_project_files_included':False}
    save(dist/'validation.json',report);print(json.dumps(report,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
