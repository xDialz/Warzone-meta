import json, pathlib, urllib.request, time
p=pathlib.Path('data');p.mkdir(exist_ok=True)
for game in ('warzone','modernwarfare4'):
    target=p/(game+'.json')
    req=urllib.request.Request('https://metaradar.gg/api/v1/meta/'+game,headers={'User-Agent':'WZ-Intel-personal-dashboard/1.0'})
    with urllib.request.urlopen(req,timeout=30) as r: d=json.load(r)
    if not isinstance(d.get('weapons'),list) or not d['weapons']: raise ValueError('Invalid feed: '+game)
    target.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
