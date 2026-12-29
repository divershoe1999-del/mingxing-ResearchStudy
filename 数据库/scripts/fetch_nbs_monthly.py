# -*- coding: utf-8 -*-
"""
国家统计局「国家数据」新版官方接口拉取原铝（电解铝）月度产量序列
背景：旧入口 data.stats.gov.cn/easyquery.htm 已被官方下线（WAF 返回 403 reason:UrlACL），
新版入口为 https://data.stats.gov.cn/dg/website/page.html#/pc/national/monthData
本脚本直接调用新版官方 JSON 接口（无需登录、无需代理、Python 直连 200）。
"""
import json
import os
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(ROOT, 'data', 'raw')
os.makedirs(RAW_DIR, exist_ok=True)

URL = 'https://data.stats.gov.cn/dg/website/publicrelease/web/external/stream/esData'
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'Content-Type': 'application/json;charset=UTF-8',
    'Referer': 'https://data.stats.gov.cn/dg/website/page.html',
    'Origin': 'https://data.stats.gov.cn',
}

# 月度原铝目录下 4 个官方指标 ID（来自 queryIndicatorsByCid?cid=15465b9b...）
INDICATORS = {
    '285020b0f5f04357842f9f0d14d52eb1': 'value',    # 当期值 (万吨)
    '05b0391fae5b4078ab917ad39ad0b5f2': 'cum',      # 累计值 (万吨)
    '59ac237622fb42f9a1317045812ff801': 'yoy',      # 同比增长 (%)
    '7d8bc1ec1fc7431a8cac9f7d6f5752cd': 'cumYoy',   # 累计增长 (%)
}

def fetch_range(years):
    dts = [f'{y}{m:02d}MM' for y in years for m in range(1, 13)]
    payload = {
        'cid': '15465b9b175846818afa78afc202970a',
        'indicatorIds': list(INDICATORS.keys()),
        'daCatalogId': '',
        'das': [{'text': '全国', 'value': '000000000000'}],
        'showType': '1',
        'dts': dts,
        'rootId': 'fc982599aa684be7969d7b90b1bd0e84',
    }
    req = urllib.request.Request(URL, data=json.dumps(payload).encode('utf-8'),
                                headers=HEADERS, method='POST')
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode('utf-8'))

obj = fetch_range([2023, 2024, 2025, 2026])
raw_path = os.path.join(RAW_DIR, 'nbs_al_monthly_official.json')
with open(raw_path, 'w', encoding='utf-8') as f:
    json.dump(obj, f, ensure_ascii=False, indent=2)

rows = []
for item in obj.get('data', []):
    code = item['code']  # '202611MM'
    period = code[:4] + '-' + code[4:6]
    rec = {'period': period}
    for v in item['values']:
        key = INDICATORS[v['_id']]
        val = v['value']
        rec[key] = float(val) if val not in (None, '', '--') else None
    rows.append(rec)

rows.sort(key=lambda r: r['period'])
csv_path = os.path.join(RAW_DIR, 'nbs_al_monthly_official.csv')
with open(csv_path, 'w', encoding='utf-8-sig') as f:
    f.write('period,value,cum,yoy,cumYoy\n')
    for r in rows:
        def fmt(x):
            return '' if x is None else str(x)
        f.write(','.join(fmt(r.get(k)) for k in ['period', 'value', 'cum', 'yoy', 'cumYoy']) + '\n')

print(f'共拉取 {len(rows)} 个月度记录 -> {csv_path}')
for r in rows:
    print(r)
