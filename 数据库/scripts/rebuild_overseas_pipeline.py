# -*- coding: utf-8 -*-
"""海外页面一键同源构建流水线（标准复现命令）。

顺序不可颠倒：
  1. build_db.py            用 schema.sql + 规则视图重建 al.db（含门禁/触发器自检与 Phase 1 确定性回填/模板种子）
  2. build_os_view.py       纯只读 al.db 导出 web/data/os_view.js（不读任何 JS 模板）
  3. verify_web.js          校验 13 个静态 HTML 页渲染、SVG 边界、时间轴与单源纪律
  4. verify_phase2_rules.py 校验 Phase 2 白名单、防 planCap 双算、写死年份清零与缺月/无吨数政策变异测试
  5. verify_phase3_contract.py 校验 Phase 3 六类小计/国家矩阵契约与逐页切回 region.js 回滚演练
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, 'scripts')

for py_file in ('build_db.py', 'build_os_view.py'):
    print(f'=== running {py_file} ===')
    subprocess.run([sys.executable, os.path.join(SCRIPTS, py_file)], check=True, cwd=ROOT)

node_bin = 'node'
import shutil
node_cmd = shutil.which('node.cmd') or shutil.which('node') or 'node'
print('=== running verify_web.js ===')
r = subprocess.run(['cmd.exe', '/c', node_cmd, os.path.join(SCRIPTS, 'verify_web.js')], cwd=ROOT)
if r.returncode != 0:
    raise SystemExit(f'verify_web.js 失败，退出码 {r.returncode}')
print('=== running verify_phase2_rules.py ===')
subprocess.run([sys.executable, os.path.join(SCRIPTS, 'verify_phase2_rules.py')], check=True, cwd=ROOT)
print('=== running verify_phase3_contract.py ===')
subprocess.run([sys.executable, os.path.join(SCRIPTS, 'verify_phase3_contract.py')], check=True, cwd=ROOT)
print('OVERSEAS PIPELINE REBUILD & VERIFY OK')
