# -*- coding: utf-8 -*-
"""一次性迁移工具：把 regions.js / os.js 中的非数值展示模板抽取为 version-controlled 种子 JSON。

只在 Phase 2 初始化（或人工重置模板种子）时运行；build_db.py 与 build_os_view.py 运行期均不读 JS 模板文件。
"""
import json
import os
import shutil
import subprocess
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'data', 'phase2_template_seed.json')

GEO7 = ['europe', 'gcc', 'asiaExCn', 'northAmerica', 'southAmerica', 'africa', 'oceania']
node_script = """
const fs = require('fs');
const window = {};
eval(fs.readFileSync(process.argv[2], 'utf8'));
eval(fs.readFileSync(process.argv[3], 'utf8'));
console.log(JSON.stringify({ REGIONS: window.OS_REGIONS, OS: window.OS_DATA }));
"""
node_bin = shutil.which('node.cmd') or shutil.which('node') or 'node'
with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf-8') as tf:
    tf.write(node_script)
    tmp_js = tf.name
try:
    out = subprocess.run(
        ['cmd.exe', '/c', node_bin, tmp_js, os.path.join(ROOT, 'web', 'os', 'data', 'regions.js'), os.path.join(ROOT, 'web', 'data', 'os.js')],
        capture_output=True, text=True, encoding='utf-8', check=True,
    )
finally:
    os.unlink(tmp_js)

tpl = json.loads(out.stdout)
TR, TO = tpl['REGIONS'], tpl['OS']

row0_regions = TO['regionalAnnual']['rows'][0]['regions']
assert all([{k: x.get(k) for k in ('key', 'name', 'short', 'metricId', 'geo')} for x in r['regions']] ==
           [{k: x.get(k) for k in ('key', 'name', 'short', 'metricId', 'geo')} for x in row0_regions]
           for r in TO['regionalAnnual']['rows']), '各年区域列标签描述不一致'

overview_seed = {
    'tier': TO['tier'],
    'unit': TO['unit'],
    'caliber': TO['caliber'],
    'source': TO['source'],
    'meta': TO['meta'],
    'monthlyMeta': {k: TO['monthly'][k] for k in ('metric', 'tier', 'unit') if k in TO['monthly']},
    'annualMeta': {k: TO['annual'][k] for k in ('metric', 'unit', 'note') if k in TO['annual']},
    'regionalAnnualMeta': {k: TO['regionalAnnual'][k] for k in ('metric', 'tier', 'note') if k in TO['regionalAnnual']},
    'regionCols': [{k: x.get(k) for k in ('key', 'name', 'short', 'metricId', 'geo')} for x in row0_regions],
    'worldYoyByYear': {str(r['year']): r.get('worldYoy') for r in TO['regionalAnnual']['rows']},
    'nbsByYear': {str(r['year']): r['china'].get('nbs') for r in TO['regionalAnnual']['rows']},
    'events': TO['events'],
    'pendingTopics': TO['pendingTopics'],
}

# 完整保留每个子页原始非数值模板对象（导出器在内存中深拷贝后逐字段用 SQL 数值回写覆盖）
regions_seed = {slug: {'tpl': TR[slug]} for slug in GEO7}
seed = {'overview': overview_seed, 'regions': regions_seed}
with open(OUT, 'w', encoding='utf-8') as f:
    json.dump(seed, f, ensure_ascii=False, indent=1)
print('wrote', OUT, os.path.getsize(OUT), 'bytes')
