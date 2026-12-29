# -*- coding: utf-8 -*-
"""由本地缓存的自然海陆轮廓 TopoJSON 生成中国居中视图的 SVG 路径常量。

只取 land（自然海岸线）对象，不使用任何国界 / 行政区划图层；
投影采用 Robinson 伪圆柱，中央经线 135°E（中国位于画面中部，欧非在左、美洲在右，
不切割任何大陆）。生成物为纯静态 JS 常量，供 os.html 离线内联渲染。

数据来源：world-atlas land-110m.json（Natural Earth 公共领域数据，1:110m）
本地存档：data/raw/world/land-110m.json
复现：python 数据库/scripts/build_world_outline.py
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, 'data', 'raw', 'world', 'land-110m.json')
OUT = os.path.join(ROOT, 'web', 'data', 'world_outline.js')

W, H = 1200, 620             # 2026-12-28 放大世界地图画布（配合通栏大图展示）
CENTRAL_LON = 155.0          # 155°E 中央经线：切割线落在大西洋开阔洋面 25°W，南美与欧非完整不切，中国居左中部
SCALE_X = 3.24               # 经度 360° → 约 1166px
SCALE_Y = 285.0              # 纬度 ±90° → ±285px

# Robinson 投影查表（纬度每 5°：X 为经线长度比，Y 为纬线位置比）
ROBINSON = [
    (0,  1.0000, 0.0000), (5,  0.9986, 0.0620), (10, 0.9954, 0.1240),
    (15, 0.9900, 0.1860), (20, 0.9822, 0.2480), (25, 0.9730, 0.3100),
    (30, 0.9600, 0.3720), (35, 0.9427, 0.4340), (40, 0.9216, 0.4958),
    (45, 0.8962, 0.5571), (50, 0.8679, 0.6176), (55, 0.8350, 0.6769),
    (60, 0.7986, 0.7346), (65, 0.7597, 0.7903), (70, 0.7186, 0.8435),
    (75, 0.6732, 0.8936), (80, 0.6213, 0.9394), (85, 0.5722, 0.9761),
    (90, 0.5322, 1.0000),
]


def robinson(lat):
    a = abs(lat)
    if a >= 90:
        return ROBINSON[-1][1], ROBINSON[-1][2]
    i = int(a // 5)
    l0, x0, y0 = ROBINSON[i]
    l1, x1, y1 = ROBINSON[i + 1]
    t = (a - l0) / (l1 - l0)
    return x0 + (x1 - x0) * t, (y0 + (y1 - y0) * t) * (1 if lat >= 0 else -1)


def project(lon, lat):
    xr, yr = robinson(lat)
    x = W / 2 + (lon - CENTRAL_LON) * SCALE_X * xr
    y = H / 2 - yr * SCALE_Y
    return x, y


def decode_arcs(topo):
    sx, sy = topo['transform']['scale']
    tx, ty = topo['transform']['translate']
    arcs = []
    for arc in topo['arcs']:
        x = y = 0
        pts = []
        shift = 0.0
        prev_lon = None
        for dx, dy in arc:
            x += dx
            y += dy
            lon = x * sx + tx
            # 原始弧在 ±180° 处会跳变，展开为连续经度，避免投影出横跨全图的错误直线
            if prev_lon is not None:
                while lon + shift - prev_lon > 180:
                    shift -= 360
                while lon + shift - prev_lon < -180:
                    shift += 360
            lon_adj = lon + shift
            pts.append((lon_adj, y * sy + ty))
            prev_lon = lon_adj
        arcs.append(pts)
    return arcs


def ring_coords(arc_idxs, arcs):
    pts = []
    for idx in arc_idxs:
        a = arcs[~idx] if idx < 0 else arcs[idx]
        seg = list(reversed(a)) if idx < 0 else a
        pts.extend(seg if not pts else seg[1:])
    return pts


def fmt(v):
    return ('%.1f' % v).rstrip('0').rstrip('.')


def main():
    topo = json.load(open(RAW, encoding='utf-8'))
    assert list(topo['objects'].keys()) == ['land'], '仅允许自然海陆轮廓，不得含国界图层'
    arcs = decode_arcs(topo)
    geoms = topo['objects']['land']['geometries']

    rings = []
    for g in geoms:
        polys = g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']]
        for poly in polys:
            for r in poly:
                rings.append(ring_coords(r, arcs))

    win_l, win_r = CENTRAL_LON - 180, CENTRAL_LON + 180  # [-45, 315]
    parts = []
    for ring in rings:
        lons = [p[0] for p in ring]
        lo, hi = min(lons), max(lons)
        for off in (-720, -360, 0, 360, 720):
            if hi + off < win_l - 10 or lo + off > win_r + 10:
                continue
            xy = [project(lon + off, lat) for lon, lat in ring]
            # 简化：相邻点投影距离 < 0.9px 则跳过
            pts = []
            for x, y in xy:
                if pts and abs(x - pts[-1][0]) < 0.9 and abs(y - pts[-1][1]) < 0.9:
                    continue
                pts.append((x, y))
            if len(pts) < 3:
                continue
            parts.append('M' + 'L'.join(fmt(x) + ',' + fmt(y) for x, y in pts) + 'Z')

    # 经纬网（每 30° 经线、每 30° 纬线；经度按当前窗口经度绘制，保证全图覆盖）
    import math
    grid = []
    for lat in (-60, -30, 0, 30, 60):
        seg = []
        lon = win_l
        while lon <= win_r + 1e-6:
            x, y = project(lon, lat)
            if -10 <= x <= W + 10:
                seg.append((x, y))
            else:
                if len(seg) >= 2:
                    grid.append('M' + 'L'.join(fmt(x) + ',' + fmt(y) for x, y in seg))
                seg = []
            lon += 5
        if len(seg) >= 2:
            grid.append('M' + 'L'.join(fmt(x) + ',' + fmt(y) for x, y in seg))
    gx = math.ceil(win_l / 30.0) * 30
    while gx <= win_r + 1e-6:
        seg = []
        for lat in range(-85, 86, 5):
            x, y = project(gx, lat)
            if -10 <= x <= W + 10:
                seg.append((x, y))
            else:
                if len(seg) >= 2:
                    grid.append('M' + 'L'.join(fmt(x) + ',' + fmt(y) for x, y in seg))
                seg = []
        if len(seg) >= 2:
            grid.append('M' + 'L'.join(fmt(x) + ',' + fmt(y) for x, y in seg))
        gx += 30

    # 区域代表锚点（经纬度 → 投影坐标），仅用于气泡定位，不代表国界
    anchors = {
        'northAmerica': (-100, 45),
        'southAmerica': (-58, -10),
        'europe':       (16, 50),
        'africa':       (24, 8),
        'gcc':          (50, 25),
        'china':        (108, 34),
        'asiaExCn':     (79, 22),
        'oceania':      (135, -25),
    }
    def lon_in_window(lon):
        return lon + 360 * round((CENTRAL_LON - lon) / 360.0)
    anchor_js = ',\n'.join('    %s: [%s, %s]' % (
        k, fmt(project(lon_in_window(v[0]), v[1])[0]), fmt(project(lon_in_window(v[0]), v[1])[1]))
        for k, v in anchors.items())

    out = (
        '/* 自动生成：scripts/build_world_outline.py，勿手改。'
        '仅自然海陆轮廓（Natural Earth 公共领域，1:110m），不含国界与行政区划。 */\n'
        'window.WORLD_OUTLINE = {\n'
        '  viewBox: "0 0 %d %d",\n'
        '  centralLon: %s,\n'
        '  landPath: "%s",\n'
        '  gridPath: "%s",\n'
        '  anchors: {\n%s\n  }\n'
        '};\n'
    ) % (W, H, fmt(CENTRAL_LON), ''.join(parts), ''.join(grid), anchor_js)
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write(out)
    print('rings', len(rings), 'parts', len(parts), 'bytes', len(out.encode('utf-8')))
    print('centralLon', CENTRAL_LON, 'anchors', len(anchors))


if __name__ == '__main__':
    main()
