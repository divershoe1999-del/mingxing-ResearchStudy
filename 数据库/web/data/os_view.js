// 由 scripts/build_os_view.py 从 al.db 规则视图只读导出，勿手改（页面唯一数据源）
window.OS_VIEW_DATA = {
 "meta": {
  "ruleVersion": "phase2-v1",
  "phase": "Phase 2 (pure DB template, dynamic year/window)",
  "generatedBy": "scripts/build_os_view.py（只读 al.db 正式列 + v_os_* SQL 规则视图 + region_module 模板配置）",
  "note": "页面唯一数据源：os.html 与 7 个子页只加载本文件；导出器不读取任何 JS 模板文件，不执行 Node eval。",
  "iaiSourceUrl": "https://international-aluminium.org/statistics/primary-aluminium-production/",
  "kpiBoundCount": 27,
  "kpiTotalCount": 28,
  "kpiUnboundList": [
   {
    "slug": "europe",
    "index": 1,
    "label": "Alcoa 欧洲四厂在产产能（2026-09-30）",
    "value": "87.4",
    "reason": "当前无单条 SQL 正式列一对一绑定，暂用模板静态值并在 meta.kpiUnboundList 公开标注"
   }
  ],
  "planBarLinkedCount": 15,
  "nbsDbYears": [
   2023,
   2024,
   2025,
   2026
  ]
 },
 "overview": {
  "tier": "primary",
  "unit": "万吨",
  "caliber": "原铝（primary aluminium）：电解槽液态铝产出称重，不含合金添加剂与再生铝。海外 = IAI 非中国各区域列之和 + Estimated Unreported to IAI 列（IAI 内部自洽口径，等价于 IAI 全球合计 − IAI 中国估计）",
  "source": {
   "org": "国际铝业协会（IAI）",
   "title": "Primary Aluminium Production · 官方月度全量导出",
   "url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
   "apiUrl": "https://alvis.international-aluminium.org/api/publication/primary-aluminium-production/export/",
   "pub": "2026-11 数据（官网导出文件）",
   "access": "IAI 官方图表 Export All Data 接口导出 CSV/XLSX（公开接口，无需登录）",
   "localRaw": "数据库/data/raw/iai/IAI_primary_aluminium_all_data.csv 与 .xlsx",
   "script": "数据库/scripts/fetch_iai.py"
  },
  "meta": {
   "lastMonth": "2026-11",
   "unitRaw": "kt（千吨）→ 万吨（除以 10）",
   "monthlyYoyNote": "月度同比与累计同比为本库按 IAI 官方月度区域加总值计算的绝对值同比（非 IAI 单列公布同比）；区域列为整数 kt，舍入误差 ≤0.1 万吨",
   "europeRule": "2025-01 起 IAI 仅发布合并列 Europe (inc Russia)，原 Western & Central Europe 与 Russia & Eastern Europe 两列归零；跨年比较采用「合并列 / 此前两列之和」的可比拼接",
   "gccRule": "IAI 自 2010 年起将巴林、阿曼、卡塔尔、沙特、阿联酋单列在 Gulf Cooperation Council（GCC），不再计入 Asia (ex China)，故 Asia (ex China) 不含海湾国家，两列相加不会重复",
   "chinaDiffNote": "IAI 中国列是 IAI 估计值（参考 ALD、安泰科、CNIA、CRU 等）。2025 年 IAI 中国估计月加总为 4,421.9 万吨，比统计局月度库 4,501.6 万吨低 79.7 万吨。因此「海外」必须用 IAI 非中国列加总（等价于 IAI 全球 − IAI 中国），不能直接拿 IAI 全球减统计局产量",
   "phase2": {
    "year": 2026,
    "upto": 11,
    "prevYear": 2025,
    "fullYear": 2025,
    "lastPeriod": "2026-11"
   }
  },
  "monthly": {
   "metric": "海外原铝月度产量（含 IAI 未报告估计）",
   "tier": "primary",
   "unit": "万吨",
   "years": {
    "2024": {
     "total": 2961.3,
     "totalYoy": 1.9,
     "upto": 12,
     "complete": true,
     "rows": [
      {
       "m": 1,
       "v": 249.3,
       "yoy": 1.9,
       "cum": 249.3,
       "cumYoy": 1.9
      },
      {
       "m": 2,
       "v": 233.7,
       "yoy": 5.1,
       "cum": 483.0,
       "cumYoy": 3.4
      },
      {
       "m": 3,
       "v": 249.5,
       "yoy": 1.8,
       "cum": 732.5,
       "cumYoy": 2.8
      },
      {
       "m": 4,
       "v": 241.4,
       "yoy": 1.5,
       "cum": 973.9,
       "cumYoy": 2.5
      },
      {
       "m": 5,
       "v": 249.9,
       "yoy": 1.5,
       "cum": 1223.8,
       "cumYoy": 2.3
      },
      {
       "m": 6,
       "v": 242.4,
       "yoy": 1.8,
       "cum": 1466.2,
       "cumYoy": 2.2
      },
      {
       "m": 7,
       "v": 250.7,
       "yoy": 2.0,
       "cum": 1716.9,
       "cumYoy": 2.2
      },
      {
       "m": 8,
       "v": 250.7,
       "yoy": 1.7,
       "cum": 1967.6,
       "cumYoy": 2.1
      },
      {
       "m": 9,
       "v": 242.8,
       "yoy": 1.4,
       "cum": 2210.4,
       "cumYoy": 2.0
      },
      {
       "m": 10,
       "v": 252.5,
       "yoy": 1.5,
       "cum": 2462.9,
       "cumYoy": 2.0
      },
      {
       "m": 11,
       "v": 245.2,
       "yoy": 1.6,
       "cum": 2708.1,
       "cumYoy": 2.0
      },
      {
       "m": 12,
       "v": 253.2,
       "yoy": 1.8,
       "cum": 2961.3,
       "cumYoy": 1.9
      }
     ]
    },
    "2025": {
     "total": 2981.3,
     "totalYoy": 0.7,
     "upto": 12,
     "complete": true,
     "rows": [
      {
       "m": 1,
       "v": 252.9,
       "yoy": 1.4,
       "cum": 252.9,
       "cumYoy": 1.4
      },
      {
       "m": 2,
       "v": 228.5,
       "yoy": -2.2,
       "cum": 481.4,
       "cumYoy": -0.3
      },
      {
       "m": 3,
       "v": 252.8,
       "yoy": 1.3,
       "cum": 734.2,
       "cumYoy": 0.2
      },
      {
       "m": 4,
       "v": 244.6,
       "yoy": 1.3,
       "cum": 978.8,
       "cumYoy": 0.5
      },
      {
       "m": 5,
       "v": 252.7,
       "yoy": 1.1,
       "cum": 1231.5,
       "cumYoy": 0.6
      },
      {
       "m": 6,
       "v": 244.4,
       "yoy": 0.8,
       "cum": 1475.9,
       "cumYoy": 0.7
      },
      {
       "m": 7,
       "v": 252.3,
       "yoy": 0.6,
       "cum": 1728.2,
       "cumYoy": 0.7
      },
      {
       "m": 8,
       "v": 253.2,
       "yoy": 1.0,
       "cum": 1981.4,
       "cumYoy": 0.7
      },
      {
       "m": 9,
       "v": 245.4,
       "yoy": 1.1,
       "cum": 2226.8,
       "cumYoy": 0.7
      },
      {
       "m": 10,
       "v": 254.4,
       "yoy": 0.8,
       "cum": 2481.2,
       "cumYoy": 0.7
      },
      {
       "m": 11,
       "v": 245.6,
       "yoy": 0.2,
       "cum": 2726.8,
       "cumYoy": 0.7
      },
      {
       "m": 12,
       "v": 254.5,
       "yoy": 0.5,
       "cum": 2981.3,
       "cumYoy": 0.7
      }
     ]
    },
    "2026": {
     "total": 2567.8,
     "totalYoy": -5.8,
     "upto": 11,
     "complete": false,
     "rows": [
      {
       "m": 1,
       "v": 252.4,
       "yoy": -0.2,
       "cum": 252.4,
       "cumYoy": -0.2
      },
      {
       "m": 2,
       "v": 229.9,
       "yoy": 0.6,
       "cum": 482.3,
       "cumYoy": 0.2
      },
      {
       "m": 3,
       "v": 247.8,
       "yoy": -2.0,
       "cum": 730.1,
       "cumYoy": -0.6
      },
      {
       "m": 4,
       "v": 220.6,
       "yoy": -9.8,
       "cum": 950.7,
       "cumYoy": -2.9
      },
      {
       "m": 5,
       "v": 228.7,
       "yoy": -9.5,
       "cum": 1179.4,
       "cumYoy": -4.2
      },
      {
       "m": 6,
       "v": 223.3,
       "yoy": -8.6,
       "cum": 1402.7,
       "cumYoy": -5.0
      },
      {
       "m": 7,
       "v": 232.6,
       "yoy": -7.8,
       "cum": 1635.3,
       "cumYoy": -5.4
      },
      {
       "m": 8,
       "v": 233.4,
       "yoy": -7.8,
       "cum": 1868.7,
       "cumYoy": -5.7
      },
      {
       "m": 9,
       "v": 227.9,
       "yoy": -7.1,
       "cum": 2096.6,
       "cumYoy": -5.8
      },
      {
       "m": 10,
       "v": 237.7,
       "yoy": -6.6,
       "cum": 2334.3,
       "cumYoy": -5.9
      },
      {
       "m": 11,
       "v": 233.5,
       "yoy": -4.9,
       "cum": 2567.8,
       "cumYoy": -5.8
      }
     ]
    }
   }
  },
  "annual": {
   "metric": "海外原铝年度产量（IAI 月度加总）",
   "unit": "万吨",
   "points": [
    {
     "year": "2019",
     "v": 2786.2,
     "vExcl": 2610.2,
     "unrep": 176.0,
     "chinaIai": 3579.5,
     "yoy": 0.7,
     "upto": 12,
     "complete": true,
     "label": ""
    },
    {
     "year": "2020",
     "v": 2798.8,
     "vExcl": 2595.9,
     "unrep": 202.9,
     "chinaIai": 3733.7,
     "yoy": 0.5,
     "upto": 12,
     "complete": true,
     "label": ""
    },
    {
     "year": "2021",
     "v": 2825.5,
     "vExcl": 2637.7,
     "unrep": 187.8,
     "chinaIai": 3883.7,
     "yoy": 1.0,
     "upto": 12,
     "complete": true,
     "label": ""
    },
    {
     "year": "2022",
     "v": 2860.8,
     "vExcl": 2615.3,
     "unrep": 245.5,
     "chinaIai": 4043.0,
     "yoy": 1.2,
     "upto": 12,
     "complete": true,
     "label": ""
    },
    {
     "year": "2023",
     "v": 2905.0,
     "vExcl": 2646.0,
     "unrep": 259.0,
     "chinaIai": 4166.6,
     "yoy": 1.5,
     "upto": 12,
     "complete": true,
     "label": ""
    },
    {
     "year": "2024",
     "v": 2961.3,
     "vExcl": 2709.7,
     "unrep": 251.6,
     "chinaIai": 4339.6,
     "yoy": 1.9,
     "upto": 12,
     "complete": true,
     "label": ""
    },
    {
     "year": "2025",
     "v": 2981.3,
     "vExcl": 2705.9,
     "unrep": 275.4,
     "chinaIai": 4421.9,
     "yoy": 0.7,
     "upto": 12,
     "complete": true,
     "label": ""
    },
    {
     "year": "2026",
     "v": 2567.8,
     "vExcl": 2315.8,
     "unrep": 252.0,
     "chinaIai": 4148.3,
     "yoy": -5.8,
     "upto": 11,
     "complete": false,
     "label": "1—11 月"
    }
   ],
   "note": "年度值为 IAI 月度区域列加总（截至本次导出日的修订状态），非 IAI 另发年度修订表；完整年与未完整年（斜纹）不可直接比较，同比列按同长度区间（上年同期）计算。"
  },
  "shock": {
   "title": "2026 年 GCC 与非洲月度产量走势（实线 2026，虚线 2025 同期）",
   "months": [
    "1月",
    "2月",
    "3月",
    "4月",
    "5月",
    "6月",
    "7月",
    "8月",
    "9月",
    "10月",
    "11月"
   ],
   "gcc": [
    {
     "y25": 52.7,
     "y26": 49.9
    },
    {
     "y25": 47.3,
     "y26": 46.9
    },
    {
     "y25": 52.3,
     "y26": 46.5
    },
    {
     "y25": 50.5,
     "y26": 27.4
    },
    {
     "y25": 52.2,
     "y26": 28.1
    },
    {
     "y25": 50.7,
     "y26": 27.6
    },
    {
     "y25": 52.3,
     "y26": 30.5
    },
    {
     "y25": 52.1,
     "y26": 31.8
    },
    {
     "y25": 50.6,
     "y26": 32.5
    },
    {
     "y25": 52.3,
     "y26": 35.2
    },
    {
     "y25": 50.8,
     "y26": 36.8
    }
   ],
   "africa": [
    {
     "y25": 13.5,
     "y26": 13.2
    },
    {
     "y25": 12.3,
     "y26": 11.6
    },
    {
     "y25": 13.6,
     "y26": 11.2
    },
    {
     "y25": 13.4,
     "y26": 9.0
    },
    {
     "y25": 13.9,
     "y26": 9.3
    },
    {
     "y25": 13.4,
     "y26": 9.2
    },
    {
     "y25": 13.5,
     "y26": 9.3
    },
    {
     "y25": 13.9,
     "y26": 9.1
    },
    {
     "y25": 13.4,
     "y26": 8.6
    },
    {
     "y25": 13.6,
     "y26": 8.7
    },
    {
     "y25": 13.3,
     "y26": 8.6
    }
   ],
   "reading": [
    "海外整体（含未报告估计）：2026 年 1—11 月合计 2567.8 万吨，按同口径较上年同期 -5.8%（本库按 IAI 月值计算，与库内视图同源）。",
    "GCC（海湾六国）月度产量：2026 年 1—11 月最低 27.4 万吨（4月）、最高 49.9 万吨（1月），最新 2026-11 为 36.8 万吨（当月同比 -27.6%，为当年首月的 73.7%）。",
    "非洲月度产量：2026 年 1—11 月最低 8.6 万吨（9月等2个月）、最高 13.2 万吨（1月），最新 2026-11 为 8.6 万吨（当月同比 -35.3%，为当年首月的 65.2%）。"
   ],
   "curYear": 2026,
   "prevYear": 2025,
   "upto": 11,
   "markers": [
    {
     "m": 3,
     "date": "2026-03-15",
     "short": "South32 Mozal Aluminium 因电力协议到期未续约整厂转入维护保养"
    },
    {
     "m": 3,
     "date": "2026-03-28",
     "short": "EGA Al Taweelah 遇袭受损，全厂设施进入紧急停产"
    }
   ]
  },
  "regionsYtd": {
   "title": "2026 年 1—11 月海外产量同比增减分解（按 IAI 区域列，万吨）",
   "rows": [
    {
     "key": "gcc",
     "name": "GCC 海湾六国",
     "metricId": "os.supply.output.gcc",
     "ytd26": 393.2,
     "ytd25": 563.8,
     "delta": -170.6,
     "pct": -30.3
    },
    {
     "key": "africa",
     "name": "非洲",
     "metricId": "os.supply.output.africa",
     "ytd26": 107.8,
     "ytd25": 147.8,
     "delta": -40.0,
     "pct": -27.1
    },
    {
     "key": "asiaExCn",
     "name": "亚洲（除中国，不含 GCC）",
     "metricId": "os.supply.output.asiaExCn",
     "ytd26": 455.5,
     "ytd25": 444.4,
     "delta": 11.1,
     "pct": 2.5
    },
    {
     "key": "europe",
     "name": "欧洲（含俄罗斯，可比拼接）",
     "metricId": "os.supply.output.europe",
     "ytd26": 683.1,
     "ytd25": 644.9,
     "delta": 38.2,
     "pct": 5.9
    },
    {
     "key": "northAmerica",
     "name": "北美洲",
     "metricId": "os.supply.output.northAmerica",
     "ytd26": 358.2,
     "ytd25": 360.5,
     "delta": -2.3,
     "pct": -0.6
    },
    {
     "key": "southAmerica",
     "name": "南美洲",
     "metricId": "os.supply.output.southAmerica",
     "ytd26": 142.2,
     "ytd25": 141.8,
     "delta": 0.4,
     "pct": 0.3
    },
    {
     "key": "oceania",
     "name": "大洋洲",
     "metricId": "os.supply.output.oceania",
     "ytd26": 175.8,
     "ytd25": 171.6,
     "delta": 4.2,
     "pct": 2.4
    },
    {
     "key": "unrep",
     "name": "IAI 未报告产量估计（非地理区域）",
     "metricId": "os.supply.output.unrep",
     "ytd26": 252.0,
     "ytd25": 252.0,
     "delta": 0.0,
     "pct": 0.0
    }
   ],
   "sumDelta": -159.0,
   "checkDelta": -159.0,
   "ytd25Overseas": 2726.8,
   "ytd26Overseas": 2567.8,
   "curPeriodLabel": "2026 年 1—11 月",
   "prevPeriodLabel": "2025 年 1—11 月",
   "isCompleteWindow": 1,
   "note": "各列增减量之和 = -159.0 万吨，与海外合计增减 -159.0 万吨闭合（月度值按舍入精度汇总，分项四舍五入后差值由 SQL 精确求和给出）。本表数值直接由 SQL 视图 v_os_iai_period 的同长度区间列计算。"
  },
  "regionalAnnual": {
   "metric": "分地区原铝年度产量（IAI 区域列，本库按月度官方值加总）",
   "unit": "万吨",
   "tier": "primary",
   "note": "各区域年度值 = 本库按当年各月 IAI 官方区域列算术加总（kt÷10），regions 含七个海外地理区域 + IAI 未报告估计单列（八列之和与海外合计 v 完全闭合）；另附 china 字段（IAI 中国估计列月加总，与地图琥珀色气泡一致，china.v + v = worldV 全球口径闭合，其中 nbs 为统计局月度库官方参照值，仅 2021 起列示）。中国气泡采用 IAI 估计口径以保证同图同口径可比，与统计局口径的差异见下方说明。欧洲 2025-01 起为合并列，此前为西中欧+俄东欧两列可比拼接；GCC 自 2010 年起单列。未完整年（2026 仅 1—11 月）同比按同长度区间计算，不可与全年直接比较。",
   "rows": [
    {
     "year": "2019",
     "v": 2786.2,
     "complete": true,
     "upto": 12,
     "label": "",
     "china": {
      "v": 3579.5,
      "yoy": -1.9,
      "shareWorld": 56.2,
      "nbs": null
     },
     "worldV": 6365.7,
     "worldYoy": -0.8,
     "regions": [
      {
       "key": "europe",
       "name": "欧洲（含俄罗斯，可比拼接）",
       "short": "欧洲",
       "metricId": "os.supply.output.europe",
       "v": 760.6,
       "share": 27.3,
       "yoy": -2.3,
       "geo": true
      },
      {
       "key": "gcc",
       "name": "GCC 海湾六国",
       "short": "GCC 海湾",
       "metricId": "os.supply.output.gcc",
       "v": 565.4,
       "share": 20.3,
       "yoy": 6.1,
       "geo": true
      },
      {
       "key": "asiaExCn",
       "name": "亚洲（除中国，不含 GCC）",
       "short": "亚洲(除中)",
       "metricId": "os.supply.output.asiaExCn",
       "v": 439.5,
       "share": 15.8,
       "yoy": -0.5,
       "geo": true
      },
      {
       "key": "northAmerica",
       "name": "北美洲",
       "short": "北美洲",
       "metricId": "os.supply.output.northAmerica",
       "v": 380.9,
       "share": 13.7,
       "yoy": 0.9,
       "geo": true
      },
      {
       "key": "southAmerica",
       "name": "南美洲",
       "short": "南美洲",
       "metricId": "os.supply.output.southAmerica",
       "v": 107.9,
       "share": 3.9,
       "yoy": -7.3,
       "geo": true
      },
      {
       "key": "africa",
       "name": "非洲",
       "short": "非洲",
       "metricId": "os.supply.output.africa",
       "v": 164.3,
       "share": 5.9,
       "yoy": -1.5,
       "geo": true
      },
      {
       "key": "oceania",
       "name": "大洋洲",
       "short": "大洋洲",
       "metricId": "os.supply.output.oceania",
       "v": 191.6,
       "share": 6.9,
       "yoy": -0.1,
       "geo": true
      },
      {
       "key": "unrep",
       "name": "IAI 未报告产量估计（非地理区域）",
       "short": "未报告估计",
       "metricId": "os.supply.output.unrep",
       "v": 176.0,
       "share": 6.3,
       "yoy": 8.0,
       "geo": false
      }
     ]
    },
    {
     "year": "2020",
     "v": 2798.8,
     "complete": true,
     "upto": 12,
     "label": "",
     "china": {
      "v": 3733.7,
      "yoy": 4.3,
      "shareWorld": 57.2,
      "nbs": null
     },
     "worldV": 6532.5,
     "worldYoy": 2.6,
     "regions": [
      {
       "key": "europe",
       "name": "欧洲（含俄罗斯，可比拼接）",
       "short": "欧洲",
       "metricId": "os.supply.output.europe",
       "v": 748.7,
       "share": 26.8,
       "yoy": -1.6,
       "geo": true
      },
      {
       "key": "gcc",
       "name": "GCC 海湾六国",
       "short": "GCC 海湾",
       "metricId": "os.supply.output.gcc",
       "v": 583.3,
       "share": 20.8,
       "yoy": 3.2,
       "geo": true
      },
      {
       "key": "asiaExCn",
       "name": "亚洲（除中国，不含 GCC）",
       "short": "亚洲(除中)",
       "metricId": "os.supply.output.asiaExCn",
       "v": 414.0,
       "share": 14.8,
       "yoy": -5.8,
       "geo": true
      },
      {
       "key": "northAmerica",
       "name": "北美洲",
       "short": "北美洲",
       "metricId": "os.supply.output.northAmerica",
       "v": 397.6,
       "share": 14.2,
       "yoy": 4.4,
       "geo": true
      },
      {
       "key": "southAmerica",
       "name": "南美洲",
       "short": "南美洲",
       "metricId": "os.supply.output.southAmerica",
       "v": 100.6,
       "share": 3.6,
       "yoy": -6.8,
       "geo": true
      },
      {
       "key": "africa",
       "name": "非洲",
       "short": "非洲",
       "metricId": "os.supply.output.africa",
       "v": 160.5,
       "share": 5.7,
       "yoy": -2.3,
       "geo": true
      },
      {
       "key": "oceania",
       "name": "大洋洲",
       "short": "大洋洲",
       "metricId": "os.supply.output.oceania",
       "v": 191.2,
       "share": 6.8,
       "yoy": -0.2,
       "geo": true
      },
      {
       "key": "unrep",
       "name": "IAI 未报告产量估计（非地理区域）",
       "short": "未报告估计",
       "metricId": "os.supply.output.unrep",
       "v": 202.9,
       "share": 7.2,
       "yoy": 15.3,
       "geo": false
      }
     ]
    },
    {
     "year": "2021",
     "v": 2825.5,
     "complete": true,
     "upto": 12,
     "label": "",
     "china": {
      "v": 3883.7,
      "yoy": 4.0,
      "shareWorld": 57.9,
      "nbs": 3850.3
     },
     "worldV": 6709.2,
     "worldYoy": 2.7,
     "regions": [
      {
       "key": "europe",
       "name": "欧洲（含俄罗斯，可比拼接）",
       "short": "欧洲",
       "metricId": "os.supply.output.europe",
       "v": 746.8,
       "share": 26.4,
       "yoy": -0.3,
       "geo": true
      },
      {
       "key": "gcc",
       "name": "GCC 海湾六国",
       "short": "GCC 海湾",
       "metricId": "os.supply.output.gcc",
       "v": 588.9,
       "share": 20.8,
       "yoy": 1.0,
       "geo": true
      },
      {
       "key": "asiaExCn",
       "name": "亚洲（除中国，不含 GCC）",
       "short": "亚洲(除中)",
       "metricId": "os.supply.output.asiaExCn",
       "v": 449.9,
       "share": 15.9,
       "yoy": 8.7,
       "geo": true
      },
      {
       "key": "northAmerica",
       "name": "北美洲",
       "short": "北美洲",
       "metricId": "os.supply.output.northAmerica",
       "v": 388.0,
       "share": 13.7,
       "yoy": -2.4,
       "geo": true
      },
      {
       "key": "southAmerica",
       "name": "南美洲",
       "short": "南美洲",
       "metricId": "os.supply.output.southAmerica",
       "v": 116.3,
       "share": 4.1,
       "yoy": 15.6,
       "geo": true
      },
      {
       "key": "africa",
       "name": "非洲",
       "short": "非洲",
       "metricId": "os.supply.output.africa",
       "v": 159.0,
       "share": 5.6,
       "yoy": -0.9,
       "geo": true
      },
      {
       "key": "oceania",
       "name": "大洋洲",
       "short": "大洋洲",
       "metricId": "os.supply.output.oceania",
       "v": 188.8,
       "share": 6.7,
       "yoy": -1.3,
       "geo": true
      },
      {
       "key": "unrep",
       "name": "IAI 未报告产量估计（非地理区域）",
       "short": "未报告估计",
       "metricId": "os.supply.output.unrep",
       "v": 187.8,
       "share": 6.6,
       "yoy": -7.4,
       "geo": false
      }
     ]
    },
    {
     "year": "2022",
     "v": 2860.8,
     "complete": true,
     "upto": 12,
     "label": "",
     "china": {
      "v": 4043.0,
      "yoy": 4.1,
      "shareWorld": 58.6,
      "nbs": 4021.4
     },
     "worldV": 6903.8,
     "worldYoy": 2.9,
     "regions": [
      {
       "key": "europe",
       "name": "欧洲（含俄罗斯，可比拼接）",
       "short": "欧洲",
       "metricId": "os.supply.output.europe",
       "v": 699.4,
       "share": 24.4,
       "yoy": -6.3,
       "geo": true
      },
      {
       "key": "gcc",
       "name": "GCC 海湾六国",
       "short": "GCC 海湾",
       "metricId": "os.supply.output.gcc",
       "v": 607.4,
       "share": 21.2,
       "yoy": 3.1,
       "geo": true
      },
      {
       "key": "asiaExCn",
       "name": "亚洲（除中国，不含 GCC）",
       "short": "亚洲(除中)",
       "metricId": "os.supply.output.asiaExCn",
       "v": 459.1,
       "share": 16.0,
       "yoy": 2.0,
       "geo": true
      },
      {
       "key": "northAmerica",
       "name": "北美洲",
       "short": "北美洲",
       "metricId": "os.supply.output.northAmerica",
       "v": 374.3,
       "share": 13.1,
       "yoy": -3.5,
       "geo": true
      },
      {
       "key": "southAmerica",
       "name": "南美洲",
       "short": "南美洲",
       "metricId": "os.supply.output.southAmerica",
       "v": 128.8,
       "share": 4.5,
       "yoy": 10.7,
       "geo": true
      },
      {
       "key": "africa",
       "name": "非洲",
       "short": "非洲",
       "metricId": "os.supply.output.africa",
       "v": 162.0,
       "share": 5.7,
       "yoy": 1.9,
       "geo": true
      },
      {
       "key": "oceania",
       "name": "大洋洲",
       "short": "大洋洲",
       "metricId": "os.supply.output.oceania",
       "v": 184.3,
       "share": 6.4,
       "yoy": -2.4,
       "geo": true
      },
      {
       "key": "unrep",
       "name": "IAI 未报告产量估计（非地理区域）",
       "short": "未报告估计",
       "metricId": "os.supply.output.unrep",
       "v": 245.5,
       "share": 8.6,
       "yoy": 30.7,
       "geo": false
      }
     ]
    },
    {
     "year": "2023",
     "v": 2905.0,
     "complete": true,
     "upto": 12,
     "label": "",
     "china": {
      "v": 4166.6,
      "yoy": 3.1,
      "shareWorld": 58.9,
      "nbs": 4159.4
     },
     "worldV": 7071.6,
     "worldYoy": 2.4,
     "regions": [
      {
       "key": "europe",
       "name": "欧洲（含俄罗斯，可比拼接）",
       "short": "欧洲",
       "metricId": "os.supply.output.europe",
       "v": 672.9,
       "share": 23.2,
       "yoy": -3.8,
       "geo": true
      },
      {
       "key": "gcc",
       "name": "GCC 海湾六国",
       "short": "GCC 海湾",
       "metricId": "os.supply.output.gcc",
       "v": 621.7,
       "share": 21.4,
       "yoy": 2.4,
       "geo": true
      },
      {
       "key": "asiaExCn",
       "name": "亚洲（除中国，不含 GCC）",
       "short": "亚洲(除中)",
       "metricId": "os.supply.output.asiaExCn",
       "v": 467.3,
       "share": 16.1,
       "yoy": 1.8,
       "geo": true
      },
      {
       "key": "northAmerica",
       "name": "北美洲",
       "short": "北美洲",
       "metricId": "os.supply.output.northAmerica",
       "v": 389.7,
       "share": 13.4,
       "yoy": 4.1,
       "geo": true
      },
      {
       "key": "southAmerica",
       "name": "南美洲",
       "short": "南美洲",
       "metricId": "os.supply.output.southAmerica",
       "v": 146.6,
       "share": 5.0,
       "yoy": 13.8,
       "geo": true
      },
      {
       "key": "africa",
       "name": "非洲",
       "short": "非洲",
       "metricId": "os.supply.output.africa",
       "v": 159.4,
       "share": 5.5,
       "yoy": -1.6,
       "geo": true
      },
      {
       "key": "oceania",
       "name": "大洋洲",
       "short": "大洋洲",
       "metricId": "os.supply.output.oceania",
       "v": 188.4,
       "share": 6.5,
       "yoy": 2.2,
       "geo": true
      },
      {
       "key": "unrep",
       "name": "IAI 未报告产量估计（非地理区域）",
       "short": "未报告估计",
       "metricId": "os.supply.output.unrep",
       "v": 259.0,
       "share": 8.9,
       "yoy": 5.5,
       "geo": false
      }
     ]
    },
    {
     "year": "2024",
     "v": 2961.3,
     "complete": true,
     "upto": 12,
     "label": "",
     "china": {
      "v": 4339.6,
      "yoy": 4.2,
      "shareWorld": 59.4,
      "nbs": 4400.5
     },
     "worldV": 7300.9,
     "worldYoy": 3.2,
     "regions": [
      {
       "key": "europe",
       "name": "欧洲（含俄罗斯，可比拼接）",
       "short": "欧洲",
       "metricId": "os.supply.output.europe",
       "v": 699.6,
       "share": 23.6,
       "yoy": 4.0,
       "geo": true
      },
      {
       "key": "gcc",
       "name": "GCC 海湾六国",
       "short": "GCC 海湾",
       "metricId": "os.supply.output.gcc",
       "v": 634.6,
       "share": 21.4,
       "yoy": 2.1,
       "geo": true
      },
      {
       "key": "asiaExCn",
       "name": "亚洲（除中国，不含 GCC）",
       "short": "亚洲(除中)",
       "metricId": "os.supply.output.asiaExCn",
       "v": 481.2,
       "share": 16.2,
       "yoy": 3.0,
       "geo": true
      },
      {
       "key": "northAmerica",
       "name": "北美洲",
       "short": "北美洲",
       "metricId": "os.supply.output.northAmerica",
       "v": 398.3,
       "share": 13.5,
       "yoy": 2.2,
       "geo": true
      },
      {
       "key": "southAmerica",
       "name": "南美洲",
       "short": "南美洲",
       "metricId": "os.supply.output.southAmerica",
       "v": 152.1,
       "share": 5.1,
       "yoy": 3.8,
       "geo": true
      },
      {
       "key": "africa",
       "name": "非洲",
       "short": "非洲",
       "metricId": "os.supply.output.africa",
       "v": 157.6,
       "share": 5.3,
       "yoy": -1.1,
       "geo": true
      },
      {
       "key": "oceania",
       "name": "大洋洲",
       "short": "大洋洲",
       "metricId": "os.supply.output.oceania",
       "v": 186.3,
       "share": 6.3,
       "yoy": -1.1,
       "geo": true
      },
      {
       "key": "unrep",
       "name": "IAI 未报告产量估计（非地理区域）",
       "short": "未报告估计",
       "metricId": "os.supply.output.unrep",
       "v": 251.6,
       "share": 8.5,
       "yoy": -2.9,
       "geo": false
      }
     ]
    },
    {
     "year": "2025",
     "v": 2981.3,
     "complete": true,
     "upto": 12,
     "label": "",
     "china": {
      "v": 4421.9,
      "yoy": 1.9,
      "shareWorld": 59.7,
      "nbs": 4501.6
     },
     "worldV": 7403.2,
     "worldYoy": 1.4,
     "regions": [
      {
       "key": "europe",
       "name": "欧洲（含俄罗斯，可比拼接）",
       "short": "欧洲",
       "metricId": "os.supply.output.europe",
       "v": 705.9,
       "share": 23.7,
       "yoy": 0.9,
       "geo": true
      },
      {
       "key": "gcc",
       "name": "GCC 海湾六国",
       "short": "GCC 海湾",
       "metricId": "os.supply.output.gcc",
       "v": 615.9,
       "share": 20.7,
       "yoy": -2.9,
       "geo": true
      },
      {
       "key": "asiaExCn",
       "name": "亚洲（除中国，不含 GCC）",
       "short": "亚洲(除中)",
       "metricId": "os.supply.output.asiaExCn",
       "v": 485.9,
       "share": 16.3,
       "yoy": 1.0,
       "geo": true
      },
      {
       "key": "northAmerica",
       "name": "北美洲",
       "short": "北美洲",
       "metricId": "os.supply.output.northAmerica",
       "v": 393.8,
       "share": 13.2,
       "yoy": -1.1,
       "geo": true
      },
      {
       "key": "southAmerica",
       "name": "南美洲",
       "short": "南美洲",
       "metricId": "os.supply.output.southAmerica",
       "v": 155.1,
       "share": 5.2,
       "yoy": 2.0,
       "geo": true
      },
      {
       "key": "africa",
       "name": "非洲",
       "short": "非洲",
       "metricId": "os.supply.output.africa",
       "v": 161.5,
       "share": 5.4,
       "yoy": 2.5,
       "geo": true
      },
      {
       "key": "oceania",
       "name": "大洋洲",
       "short": "大洋洲",
       "metricId": "os.supply.output.oceania",
       "v": 187.8,
       "share": 6.3,
       "yoy": 0.8,
       "geo": true
      },
      {
       "key": "unrep",
       "name": "IAI 未报告产量估计（非地理区域）",
       "short": "未报告估计",
       "metricId": "os.supply.output.unrep",
       "v": 275.4,
       "share": 9.2,
       "yoy": 9.5,
       "geo": false
      }
     ]
    },
    {
     "year": "2026",
     "v": 2567.8,
     "complete": false,
     "upto": 11,
     "label": "1—11 月",
     "china": {
      "v": 4148.3,
      "yoy": 2.6,
      "shareWorld": 61.8,
      "nbs": 4253.4
     },
     "worldV": 6716.1,
     "worldYoy": -0.8,
     "regions": [
      {
       "key": "europe",
       "name": "欧洲（含俄罗斯，可比拼接）",
       "short": "欧洲",
       "metricId": "os.supply.output.europe",
       "v": 683.1,
       "share": 26.6,
       "yoy": 5.9,
       "geo": true
      },
      {
       "key": "gcc",
       "name": "GCC 海湾六国",
       "short": "GCC 海湾",
       "metricId": "os.supply.output.gcc",
       "v": 393.2,
       "share": 15.3,
       "yoy": -30.3,
       "geo": true
      },
      {
       "key": "asiaExCn",
       "name": "亚洲（除中国，不含 GCC）",
       "short": "亚洲(除中)",
       "metricId": "os.supply.output.asiaExCn",
       "v": 455.5,
       "share": 17.7,
       "yoy": 2.5,
       "geo": true
      },
      {
       "key": "northAmerica",
       "name": "北美洲",
       "short": "北美洲",
       "metricId": "os.supply.output.northAmerica",
       "v": 358.2,
       "share": 13.9,
       "yoy": -0.6,
       "geo": true
      },
      {
       "key": "southAmerica",
       "name": "南美洲",
       "short": "南美洲",
       "metricId": "os.supply.output.southAmerica",
       "v": 142.2,
       "share": 5.5,
       "yoy": 0.3,
       "geo": true
      },
      {
       "key": "africa",
       "name": "非洲",
       "short": "非洲",
       "metricId": "os.supply.output.africa",
       "v": 107.8,
       "share": 4.2,
       "yoy": -27.1,
       "geo": true
      },
      {
       "key": "oceania",
       "name": "大洋洲",
       "short": "大洋洲",
       "metricId": "os.supply.output.oceania",
       "v": 175.8,
       "share": 6.8,
       "yoy": 2.4,
       "geo": true
      },
      {
       "key": "unrep",
       "name": "IAI 未报告产量估计（非地理区域）",
       "short": "未报告估计",
       "metricId": "os.supply.output.unrep",
       "v": 252.0,
       "share": 9.8,
       "yoy": 0.0,
       "geo": false
      }
     ]
    }
   ]
  },
  "resumeSeries": [
   {
    "period": "2026-08-12",
    "value": 18.0,
    "label": "227 / 1,262 台",
    "url": "https://media.ega.ae/ega-delivers-resilient-h1-2026-performance-maintaining-operational-and-supply-chain-continuity-amid-regional-disruption/"
   },
   {
    "period": "2026-10-21",
    "value": 50.0,
    "label": "631 / 1,262 台",
    "url": "https://media.ega.ae/ega-reaches-50-completion-of-al-taweelah-smelter-restart/"
   },
   {
    "period": "2026-11-12",
    "value": 61.0,
    "label": "766 / 1,262 台",
    "url": "https://media.ega.ae/ega-lifts-margin-to-30-per-cent-with-al-taweelah-restoration-on-track-and-global-growth-gathering-pace/"
   },
   {
    "period": "2026-12-01",
    "value": 75.0,
    "label": "987 / 1,262 台",
    "url": "https://media.ega.ae/egas-al-taweelah-smelter-restoration-reaches-75-per-cent-with--potline-1-first-to-be-fully-restarted/"
   }
  ],
  "events": [
   {
    "date": "2026-03-15 / 2026-03-16",
    "org": "South32",
    "type": "交易所公告 PDF（一手）",
    "title": "Mozal Aluminium placed on care and maintenance",
    "quote": "confirms Mozal Aluminium (Mozal) was placed on care and maintenance on 15 March 2026. South32 holds 63.7% of Mozal.",
    "linkNote": "原因：与莫桑比克政府、HCB、Eskom 未能达成 2026 年 3 月后足够且可负担的电力供应协议。",
    "url": "https://www.south32.net/docs/default-source/exchange-releases/mozal-aluminium-placed-on-care-and-maintenance-0x8ed442965ecaad1c.pdf?sfvrsn=2528f830_0",
    "metricNote": "对应 IAI Africa 月度产量从 2026-01 的 13.2 万吨降至 4 月 9.0 万吨（Mozal 产能约 58 万吨/年量级）。"
   },
   {
    "date": "2026-08-12",
    "org": "EGA（阿联酋环球铝业）",
    "type": "公司官方新闻稿（一手）",
    "title": "EGA H1 2026 performance（Al Taweelah 受损与重启起点）",
    "quote": "As of Monday, 227 reduction cells, 18 per cent of the total, had been successfully restarted... reach pre-incident levels in Q1 2027.",
    "linkNote": "Al Taweelah 共 1,262 台电解槽；3 月 28 日紧急停产，首台重启槽于 5 月 26 日启动；H1 铸金属产量 1,006 kt（同比 −29%）。",
    "url": "https://media.ega.ae/ega-delivers-resilient-h1-2026-performance-maintaining-operational-and-supply-chain-continuity-amid-regional-disruption/",
    "metricNote": "槽数重启比例 18%（2026-08-12 公告）"
   },
   {
    "date": "2026-10-21",
    "org": "EGA（阿联酋环球铝业）",
    "type": "公司官方新闻稿（一手）",
    "title": "EGA reaches 50% completion of Al Taweelah smelter restart",
    "quote": "So far, 631 of the 1,262 reduction cells at Al Taweelah have been restarted. ... full production at Al Taweelah smelter during Q1 2027.",
    "linkNote": "公告同时说明：重启后单槽通常需约一周稳定达产；部分热金属用于后续槽启动。",
    "url": "https://media.ega.ae/ega-reaches-50-completion-of-al-taweelah-smelter-restart/",
    "metricNote": "槽数重启比例 50%（2026-10-21 公告）"
   },
   {
    "date": "2026-12-01",
    "org": "EGA（阿联酋环球铝业）",
    "type": "公司官方新闻稿（一手）",
    "title": "EGA’s Al Taweelah smelter restoration reaches 75 per cent",
    "quote": "Some 987 reduction cells have now been restarted, including all 404 reduction cells in potline 1. EGA expects to complete the restart of all the Al Taweelah reduction cells during Q1 2027.",
    "linkNote": "截至 12 月 1 日公告：75%（987/1,262 台）电解槽已重启，Potline 1 全部 404 台完成重启；2027Q1 全部完成是公司指引，非本库估算。",
    "url": "https://media.ega.ae/egas-al-taweelah-smelter-restoration-reaches-75-per-cent-with--potline-1-first-to-be-fully-restarted/",
    "metricNote": "槽数重启比例 75%（2026-12-01 公告）"
   }
  ],
  "pendingTopics": [
   {
    "topic": "海外运行产能 / 建成产能（月度）",
    "status": "未落库",
    "why": "IAI 月度统计发布的是产量，不发布月度运行产能；月度产能仍依赖 SMM/ALD/CRU 等付费调研序列",
    "route": "USGS Mineral Commodity Summaries（年度铝冶炼产能，一手）+ 公司年报设计产能表"
   },
   {
    "topic": "海外新增产能项目清单与投产曲线",
    "status": "未落库",
    "why": "IAI 不提供项目级产能清单",
    "route": "印尼能矿部 / 公司项目公告（如印尼项目投产公告、EGA Oklahoma 可研进展）"
   },
   {
    "topic": "海外原铝消费量与需求增速",
    "status": "未落库",
    "why": "IAI 核心月度公开统计为产量与能耗排放，不含海外月度原铝消费量序列",
    "route": "USGS 表观消费、各国统计局/海关原铝消费与进出口（注意表观≠实际消费）"
   }
  ],
  "warnValues": {
   "gccLast": 36.8,
   "gccJan": 49.9,
   "gccRatioJan": 73.7,
   "egaPotsPct": 75.0,
   "nbsFullYear": 2025,
   "yoyRangeMin": 0.5,
   "yoyRangeMax": 1.9,
   "uptoYtd": 11,
   "curYear": 2026,
   "lastPeriod": "2026-11",
   "fullYear": 2025
  },
  "windows": [
   {
    "window_key": "cur_ytd",
    "region_code": "africa",
    "cur_start": "2026-01",
    "cur_end": "2026-11",
    "prev_start": "2025-01",
    "prev_end": "2025-11",
    "expected_months": 11,
    "cur_months": 11,
    "prev_months": 11,
    "cur_value": 107.8,
    "prev_value": 147.8,
    "delta_value": -40.0,
    "yoy_pct": -27.06,
    "is_complete": 1
   },
   {
    "window_key": "cur_ytd",
    "region_code": "asiaExCn",
    "cur_start": "2026-01",
    "cur_end": "2026-11",
    "prev_start": "2025-01",
    "prev_end": "2025-11",
    "expected_months": 11,
    "cur_months": 11,
    "prev_months": 11,
    "cur_value": 455.5,
    "prev_value": 444.4,
    "delta_value": 11.1,
    "yoy_pct": 2.5,
    "is_complete": 1
   },
   {
    "window_key": "cur_ytd",
    "region_code": "cn_iai",
    "cur_start": "2026-01",
    "cur_end": "2026-11",
    "prev_start": "2025-01",
    "prev_end": "2025-11",
    "expected_months": 11,
    "cur_months": 11,
    "prev_months": 11,
    "cur_value": 4148.3,
    "prev_value": 4044.4,
    "delta_value": 103.9,
    "yoy_pct": 2.57,
    "is_complete": 1
   },
   {
    "window_key": "cur_ytd",
    "region_code": "europe",
    "cur_start": "2026-01",
    "cur_end": "2026-11",
    "prev_start": "2025-01",
    "prev_end": "2025-11",
    "expected_months": 11,
    "cur_months": 11,
    "prev_months": 11,
    "cur_value": 683.1,
    "prev_value": 644.9,
    "delta_value": 38.2,
    "yoy_pct": 5.92,
    "is_complete": 1
   },
   {
    "window_key": "cur_ytd",
    "region_code": "gcc",
    "cur_start": "2026-01",
    "cur_end": "2026-11",
    "prev_start": "2025-01",
    "prev_end": "2025-11",
    "expected_months": 11,
    "cur_months": 11,
    "prev_months": 11,
    "cur_value": 393.2,
    "prev_value": 563.8,
    "delta_value": -170.6,
    "yoy_pct": -30.26,
    "is_complete": 1
   },
   {
    "window_key": "cur_ytd",
    "region_code": "northAmerica",
    "cur_start": "2026-01",
    "cur_end": "2026-11",
    "prev_start": "2025-01",
    "prev_end": "2025-11",
    "expected_months": 11,
    "cur_months": 11,
    "prev_months": 11,
    "cur_value": 358.2,
    "prev_value": 360.5,
    "delta_value": -2.3,
    "yoy_pct": -0.64,
    "is_complete": 1
   },
   {
    "window_key": "cur_ytd",
    "region_code": "oceania",
    "cur_start": "2026-01",
    "cur_end": "2026-11",
    "prev_start": "2025-01",
    "prev_end": "2025-11",
    "expected_months": 11,
    "cur_months": 11,
    "prev_months": 11,
    "cur_value": 175.8,
    "prev_value": 171.6,
    "delta_value": 4.2,
    "yoy_pct": 2.45,
    "is_complete": 1
   },
   {
    "window_key": "cur_ytd",
    "region_code": "overseas_ex_unrep",
    "cur_start": "2026-01",
    "cur_end": "2026-11",
    "prev_start": "2025-01",
    "prev_end": "2025-11",
    "expected_months": 11,
    "cur_months": 11,
    "prev_months": 11,
    "cur_value": 2315.8,
    "prev_value": 2474.8,
    "delta_value": -159.0,
    "yoy_pct": -6.42,
    "is_complete": 1
   },
   {
    "window_key": "cur_ytd",
    "region_code": "overseas_total",
    "cur_start": "2026-01",
    "cur_end": "2026-11",
    "prev_start": "2025-01",
    "prev_end": "2025-11",
    "expected_months": 11,
    "cur_months": 11,
    "prev_months": 11,
    "cur_value": 2567.8,
    "prev_value": 2726.8,
    "delta_value": -159.0,
    "yoy_pct": -5.83,
    "is_complete": 1
   },
   {
    "window_key": "cur_ytd",
    "region_code": "southAmerica",
    "cur_start": "2026-01",
    "cur_end": "2026-11",
    "prev_start": "2025-01",
    "prev_end": "2025-11",
    "expected_months": 11,
    "cur_months": 11,
    "prev_months": 11,
    "cur_value": 142.2,
    "prev_value": 141.8,
    "delta_value": 0.4,
    "yoy_pct": 0.28,
    "is_complete": 1
   },
   {
    "window_key": "cur_ytd",
    "region_code": "unrep",
    "cur_start": "2026-01",
    "cur_end": "2026-11",
    "prev_start": "2025-01",
    "prev_end": "2025-11",
    "expected_months": 11,
    "cur_months": 11,
    "prev_months": 11,
    "cur_value": 252.0,
    "prev_value": 252.0,
    "delta_value": 0.0,
    "yoy_pct": 0.0,
    "is_complete": 1
   },
   {
    "window_key": "last_12m",
    "region_code": "africa",
    "cur_start": "2025-12",
    "cur_end": "2026-11",
    "prev_start": "2024-12",
    "prev_end": "2025-11",
    "expected_months": 12,
    "cur_months": 12,
    "prev_months": 12,
    "cur_value": 121.5,
    "prev_value": 161.6,
    "delta_value": -40.1,
    "yoy_pct": -24.81,
    "is_complete": 1
   },
   {
    "window_key": "last_12m",
    "region_code": "asiaExCn",
    "cur_start": "2025-12",
    "cur_end": "2026-11",
    "prev_start": "2024-12",
    "prev_end": "2025-11",
    "expected_months": 12,
    "cur_months": 12,
    "prev_months": 12,
    "cur_value": 497.0,
    "prev_value": 485.3,
    "delta_value": 11.7,
    "yoy_pct": 2.41,
    "is_complete": 1
   },
   {
    "window_key": "last_12m",
    "region_code": "cn_iai",
    "cur_start": "2025-12",
    "cur_end": "2026-11",
    "prev_start": "2024-12",
    "prev_end": "2025-11",
    "expected_months": 12,
    "cur_months": 12,
    "prev_months": 12,
    "cur_value": 4525.8,
    "prev_value": 4417.8,
    "delta_value": 108.0,
    "yoy_pct": 2.44,
    "is_complete": 1
   },
   {
    "window_key": "last_12m",
    "region_code": "europe",
    "cur_start": "2025-12",
    "cur_end": "2026-11",
    "prev_start": "2024-12",
    "prev_end": "2025-11",
    "expected_months": 12,
    "cur_months": 12,
    "prev_months": 12,
    "cur_value": 744.1,
    "prev_value": 705.6,
    "delta_value": 38.5,
    "yoy_pct": 5.46,
    "is_complete": 1
   },
   {
    "window_key": "last_12m",
    "region_code": "gcc",
    "cur_start": "2025-12",
    "cur_end": "2026-11",
    "prev_start": "2024-12",
    "prev_end": "2025-11",
    "expected_months": 12,
    "cur_months": 12,
    "prev_months": 12,
    "cur_value": 445.3,
    "prev_value": 617.8,
    "delta_value": -172.5,
    "yoy_pct": -27.92,
    "is_complete": 1
   },
   {
    "window_key": "last_12m",
    "region_code": "northAmerica",
    "cur_start": "2025-12",
    "cur_end": "2026-11",
    "prev_start": "2024-12",
    "prev_end": "2025-11",
    "expected_months": 12,
    "cur_months": 12,
    "prev_months": 12,
    "cur_value": 391.5,
    "prev_value": 394.3,
    "delta_value": -2.8,
    "yoy_pct": -0.71,
    "is_complete": 1
   },
   {
    "window_key": "last_12m",
    "region_code": "oceania",
    "cur_start": "2025-12",
    "cur_end": "2026-11",
    "prev_start": "2024-12",
    "prev_end": "2025-11",
    "expected_months": 12,
    "cur_months": 12,
    "prev_months": 12,
    "cur_value": 192.0,
    "prev_value": 187.3,
    "delta_value": 4.7,
    "yoy_pct": 2.51,
    "is_complete": 1
   },
   {
    "window_key": "last_12m",
    "region_code": "overseas_ex_unrep",
    "cur_start": "2025-12",
    "cur_end": "2026-11",
    "prev_start": "2024-12",
    "prev_end": "2025-11",
    "expected_months": 12,
    "cur_months": 12,
    "prev_months": 12,
    "cur_value": 2546.9,
    "prev_value": 2706.7,
    "delta_value": -159.8,
    "yoy_pct": -5.9,
    "is_complete": 1
   },
   {
    "window_key": "last_12m",
    "region_code": "overseas_total",
    "cur_start": "2025-12",
    "cur_end": "2026-11",
    "prev_start": "2024-12",
    "prev_end": "2025-11",
    "expected_months": 12,
    "cur_months": 12,
    "prev_months": 12,
    "cur_value": 2822.3,
    "prev_value": 2980.0,
    "delta_value": -157.7,
    "yoy_pct": -5.29,
    "is_complete": 1
   },
   {
    "window_key": "last_12m",
    "region_code": "southAmerica",
    "cur_start": "2025-12",
    "cur_end": "2026-11",
    "prev_start": "2024-12",
    "prev_end": "2025-11",
    "expected_months": 12,
    "cur_months": 12,
    "prev_months": 12,
    "cur_value": 155.5,
    "prev_value": 154.8,
    "delta_value": 0.7,
    "yoy_pct": 0.45,
    "is_complete": 1
   },
   {
    "window_key": "last_12m",
    "region_code": "unrep",
    "cur_start": "2025-12",
    "cur_end": "2026-11",
    "prev_start": "2024-12",
    "prev_end": "2025-11",
    "expected_months": 12,
    "cur_months": 12,
    "prev_months": 12,
    "cur_value": 275.4,
    "prev_value": 273.3,
    "delta_value": 2.1,
    "yoy_pct": 0.77,
    "is_complete": 1
   },
   {
    "window_key": "last_full_year",
    "region_code": "africa",
    "cur_start": "2025-01",
    "cur_end": "2025-12",
    "prev_start": "2024-01",
    "prev_end": "2024-12",
    "expected_months": 12,
    "cur_months": 12,
    "prev_months": 12,
    "cur_value": 161.5,
    "prev_value": 157.6,
    "delta_value": 3.9,
    "yoy_pct": 2.47,
    "is_complete": 1
   },
   {
    "window_key": "last_full_year",
    "region_code": "asiaExCn",
    "cur_start": "2025-01",
    "cur_end": "2025-12",
    "prev_start": "2024-01",
    "prev_end": "2024-12",
    "expected_months": 12,
    "cur_months": 12,
    "prev_months": 12,
    "cur_value": 485.9,
    "prev_value": 481.2,
    "delta_value": 4.7,
    "yoy_pct": 0.98,
    "is_complete": 1
   },
   {
    "window_key": "last_full_year",
    "region_code": "cn_iai",
    "cur_start": "2025-01",
    "cur_end": "2025-12",
    "prev_start": "2024-01",
    "prev_end": "2024-12",
    "expected_months": 12,
    "cur_months": 12,
    "prev_months": 12,
    "cur_value": 4421.9,
    "prev_value": 4339.6,
    "delta_value": 82.3,
    "yoy_pct": 1.9,
    "is_complete": 1
   },
   {
    "window_key": "last_full_year",
    "region_code": "europe",
    "cur_start": "2025-01",
    "cur_end": "2025-12",
    "prev_start": "2024-01",
    "prev_end": "2024-12",
    "expected_months": 12,
    "cur_months": 12,
    "prev_months": 12,
    "cur_value": 705.9,
    "prev_value": 699.6,
    "delta_value": 6.3,
    "yoy_pct": 0.9,
    "is_complete": 1
   },
   {
    "window_key": "last_full_year",
    "region_code": "gcc",
    "cur_start": "2025-01",
    "cur_end": "2025-12",
    "prev_start": "2024-01",
    "prev_end": "2024-12",
    "expected_months": 12,
    "cur_months": 12,
    "prev_months": 12,
    "cur_value": 615.9,
    "prev_value": 634.6,
    "delta_value": -18.7,
    "yoy_pct": -2.95,
    "is_complete": 1
   },
   {
    "window_key": "last_full_year",
    "region_code": "northAmerica",
    "cur_start": "2025-01",
    "cur_end": "2025-12",
    "prev_start": "2024-01",
    "prev_end": "2024-12",
    "expected_months": 12,
    "cur_months": 12,
    "prev_months": 12,
    "cur_value": 393.8,
    "prev_value": 398.3,
    "delta_value": -4.5,
    "yoy_pct": -1.13,
    "is_complete": 1
   },
   {
    "window_key": "last_full_year",
    "region_code": "oceania",
    "cur_start": "2025-01",
    "cur_end": "2025-12",
    "prev_start": "2024-01",
    "prev_end": "2024-12",
    "expected_months": 12,
    "cur_months": 12,
    "prev_months": 12,
    "cur_value": 187.8,
    "prev_value": 186.3,
    "delta_value": 1.5,
    "yoy_pct": 0.81,
    "is_complete": 1
   },
   {
    "window_key": "last_full_year",
    "region_code": "overseas_ex_unrep",
    "cur_start": "2025-01",
    "cur_end": "2025-12",
    "prev_start": "2024-01",
    "prev_end": "2024-12",
    "expected_months": 12,
    "cur_months": 12,
    "prev_months": 12,
    "cur_value": 2705.9,
    "prev_value": 2709.7,
    "delta_value": -3.8,
    "yoy_pct": -0.14,
    "is_complete": 1
   },
   {
    "window_key": "last_full_year",
    "region_code": "overseas_total",
    "cur_start": "2025-01",
    "cur_end": "2025-12",
    "prev_start": "2024-01",
    "prev_end": "2024-12",
    "expected_months": 12,
    "cur_months": 12,
    "prev_months": 12,
    "cur_value": 2981.3,
    "prev_value": 2961.3,
    "delta_value": 20.0,
    "yoy_pct": 0.68,
    "is_complete": 1
   },
   {
    "window_key": "last_full_year",
    "region_code": "southAmerica",
    "cur_start": "2025-01",
    "cur_end": "2025-12",
    "prev_start": "2024-01",
    "prev_end": "2024-12",
    "expected_months": 12,
    "cur_months": 12,
    "prev_months": 12,
    "cur_value": 155.1,
    "prev_value": 152.1,
    "delta_value": 3.0,
    "yoy_pct": 1.97,
    "is_complete": 1
   },
   {
    "window_key": "last_full_year",
    "region_code": "unrep",
    "cur_start": "2025-01",
    "cur_end": "2025-12",
    "prev_start": "2024-01",
    "prev_end": "2024-12",
    "expected_months": 12,
    "cur_months": 12,
    "prev_months": 12,
    "cur_value": 275.4,
    "prev_value": 251.6,
    "delta_value": 23.8,
    "yoy_pct": 9.46,
    "is_complete": 1
   }
  ],
  "usgsComparisonYear": "2025",
  "usgsComparison": [
   {
    "comparison_year": "2025",
    "country_code": "AE",
    "out_value": 270.0,
    "cap_value": 279.0,
    "out_is_estimate": 1,
    "out_scope_basis": "usgs_est",
    "out_period": "2025",
    "cap_period": "2025-12-31",
    "out_dp_id": 1608,
    "cap_dp_id": 1609
   },
   {
    "comparison_year": "2025",
    "country_code": "AU",
    "out_value": 150.0,
    "cap_value": 173.0,
    "out_is_estimate": 1,
    "out_scope_basis": "usgs_est",
    "out_period": "2025",
    "cap_period": "2025-12-31",
    "out_dp_id": 1610,
    "cap_dp_id": 1611
   },
   {
    "comparison_year": "2025",
    "country_code": "BH",
    "out_value": 160.0,
    "cap_value": 162.0,
    "out_is_estimate": 1,
    "out_scope_basis": "usgs_est",
    "out_period": "2025",
    "cap_period": "2025-12-31",
    "out_dp_id": 1612,
    "cap_dp_id": 1613
   },
   {
    "comparison_year": "2025",
    "country_code": "BR",
    "out_value": 120.0,
    "cap_value": 128.0,
    "out_is_estimate": 1,
    "out_scope_basis": "usgs_est",
    "out_period": "2025",
    "cap_period": "2025-12-31",
    "out_dp_id": 1614,
    "cap_dp_id": 1615
   },
   {
    "comparison_year": "2025",
    "country_code": "CA",
    "out_value": 330.0,
    "cap_value": 331.0,
    "out_is_estimate": 1,
    "out_scope_basis": "usgs_est",
    "out_period": "2025",
    "cap_period": "2025-12-31",
    "out_dp_id": 1616,
    "cap_dp_id": 1617
   },
   {
    "comparison_year": "2025",
    "country_code": "IN",
    "out_value": 420.0,
    "cap_value": 420.0,
    "out_is_estimate": 1,
    "out_scope_basis": "usgs_est",
    "out_period": "2025",
    "cap_period": "2025-12-31",
    "out_dp_id": 1618,
    "cap_dp_id": 1619
   },
   {
    "comparison_year": "2025",
    "country_code": "IS",
    "out_value": 75.0,
    "cap_value": 88.0,
    "out_is_estimate": 1,
    "out_scope_basis": "usgs_est",
    "out_period": "2025",
    "cap_period": "2025-12-31",
    "out_dp_id": 1620,
    "cap_dp_id": 1621
   },
   {
    "comparison_year": "2025",
    "country_code": "MY",
    "out_value": 110.0,
    "cap_value": 108.0,
    "out_is_estimate": 1,
    "out_scope_basis": "usgs_est",
    "out_period": "2025",
    "cap_period": "2025-12-31",
    "out_dp_id": 1622,
    "cap_dp_id": 1623
   },
   {
    "comparison_year": "2025",
    "country_code": "NO",
    "out_value": 130.0,
    "cap_value": 146.0,
    "out_is_estimate": 1,
    "out_scope_basis": "usgs_est",
    "out_period": "2025",
    "cap_period": "2025-12-31",
    "out_dp_id": 1624,
    "cap_dp_id": 1625
   },
   {
    "comparison_year": "2025",
    "country_code": "RU",
    "out_value": 390.0,
    "cap_value": 408.0,
    "out_is_estimate": 1,
    "out_scope_basis": "usgs_est",
    "out_period": "2025",
    "cap_period": "2025-12-31",
    "out_dp_id": 1626,
    "cap_dp_id": 1627
   },
   {
    "comparison_year": "2025",
    "country_code": "US",
    "out_value": 66.0,
    "cap_value": 131.0,
    "out_is_estimate": 1,
    "out_scope_basis": "usgs_est",
    "out_period": "2025",
    "cap_period": "2025-12-31",
    "out_dp_id": 1628,
    "cap_dp_id": 1629
   }
  ],
  "impactByKind": [
   {
    "region_code": "africa",
    "tonnage_kind": "realized_delta",
    "row_count": 1,
    "sum_value": -58.0,
    "neg_sum": -58.0,
    "pos_sum": null
   },
   {
    "region_code": "asiaExCn",
    "tonnage_kind": "conditional_future",
    "row_count": 2,
    "sum_value": 400.0,
    "neg_sum": null,
    "pos_sum": 400.0
   },
   {
    "region_code": "asiaExCn",
    "tonnage_kind": "in_shell",
    "row_count": 3,
    "sum_value": 141.5,
    "neg_sum": null,
    "pos_sum": 141.5
   },
   {
    "region_code": "asiaExCn",
    "tonnage_kind": "ongoing_nominal",
    "row_count": 2,
    "sum_value": 97.4,
    "neg_sum": null,
    "pos_sum": 97.4
   },
   {
    "region_code": "europe",
    "tonnage_kind": "conditional_future",
    "row_count": 2,
    "sum_value": 63.6,
    "neg_sum": null,
    "pos_sum": 63.6
   },
   {
    "region_code": "europe",
    "tonnage_kind": "ongoing_nominal",
    "row_count": 1,
    "sum_value": 7.5,
    "neg_sum": null,
    "pos_sum": 7.5
   },
   {
    "region_code": "europe",
    "tonnage_kind": "realized_delta",
    "row_count": 1,
    "sum_value": 8.9,
    "neg_sum": null,
    "pos_sum": 8.9
   },
   {
    "region_code": "europe",
    "tonnage_kind": "stock_base",
    "row_count": 1,
    "sum_value": -18.5,
    "neg_sum": -18.5,
    "pos_sum": null
   },
   {
    "region_code": "gcc",
    "tonnage_kind": "conditional_future",
    "row_count": 1,
    "sum_value": 6.7,
    "neg_sum": null,
    "pos_sum": 6.7
   },
   {
    "region_code": "gcc",
    "tonnage_kind": "snapshot_shock",
    "row_count": 3,
    "sum_value": -206.76,
    "neg_sum": -206.76,
    "pos_sum": null
   },
   {
    "region_code": "northAmerica",
    "tonnage_kind": "conditional_future",
    "row_count": 1,
    "sum_value": 75.0,
    "neg_sum": null,
    "pos_sum": 75.0
   },
   {
    "region_code": "northAmerica",
    "tonnage_kind": "in_shell",
    "row_count": 2,
    "sum_value": -1.0,
    "neg_sum": -17.0,
    "pos_sum": 16.0
   },
   {
    "region_code": "northAmerica",
    "tonnage_kind": "stock_base",
    "row_count": 1,
    "sum_value": -25.2,
    "neg_sum": -25.2,
    "pos_sum": null
   },
   {
    "region_code": "oceania",
    "tonnage_kind": "ongoing_nominal",
    "row_count": 1,
    "sum_value": 3.0,
    "neg_sum": null,
    "pos_sum": 3.0
   },
   {
    "region_code": "southAmerica",
    "tonnage_kind": "conditional_future",
    "row_count": 1,
    "sum_value": 5.4,
    "neg_sum": null,
    "pos_sum": 5.4
   }
  ],
  "reviewDueCount": 93,
  "contribEvents": [
   {
    "id": 1469,
    "region_code": "asiaExCn",
    "place": "印度",
    "tonnage_kind": "conditional_future",
    "value": 300.0,
    "unit": "万吨/年",
    "display_period": "2026-03-31",
    "item": "Vedanta 奥里萨邦 Dhenkanal/Rayagada 绿地 3 MTPA 电解铝项目",
    "org": "Vedanta Aluminium Metal Limited",
    "url": "https://vedantaaluminium.com/media/press-releases/list/vedanta-aluminium-reaffirms-its-commitment-to-odisha-on-utkal-divas/",
    "tonnage_label": "远期 / 条件性规划",
    "tonnage_note": "远期条件性规划，未满足前提不计供给增量"
   },
   {
    "id": 1425,
    "region_code": "gcc",
    "place": "阿联酋",
    "tonnage_kind": "snapshot_shock",
    "value": -150.0,
    "unit": "万吨/年",
    "display_period": "2026-03-28",
    "item": "EGA Al Taweelah 遇袭受损，全厂设施进入紧急停产",
    "org": "Emirates Global Aluminium（EGA）",
    "url": "https://media.ega.ae/egas-al-taweelah-smelter-restoration-reaches-75-per-cent-with--potline-1-first-to-be-fully-restarted/",
    "tonnage_label": "时点冲击规模（单列跟踪）",
    "tonnage_note": "时点冲击名义规模，跟踪恢复、不叠加进子集"
   },
   {
    "id": 1470,
    "region_code": "asiaExCn",
    "place": "印度尼西亚",
    "tonnage_kind": "conditional_future",
    "value": 100.0,
    "unit": "万吨/年",
    "display_period": "官网里程碑（2026-12 核）",
    "item": "KAI 远期由 50 万吨扩至 150 万吨/年（本行只计增量 100）",
    "org": "PT Alamtri Minerals Indonesia Tbk（ADMR）",
    "url": "https://adarominerals.id/pages/view/sejarah.html",
    "tonnage_label": "远期 / 条件性规划",
    "tonnage_note": "远期条件性规划，未满足前提不计供给增量"
   },
   {
    "id": 1496,
    "region_code": "northAmerica",
    "place": "美国",
    "tonnage_kind": "conditional_future",
    "value": 75.0,
    "unit": "万吨/年",
    "display_period": "2026-01-26 / 2026-11-05",
    "item": "EGA 与 Century 合建 Inola（俄克拉荷马）新原铝冶炼厂",
    "org": "Century Aluminum Company（SEC EDGAR）",
    "url": "https://www.sec.gov/Archives/edgar/data/949157/000162828026071033/cenx-20260930.htm",
    "tonnage_label": "远期 / 条件性规划",
    "tonnage_note": "远期条件性规划，未满足前提不计供给增量"
   },
   {
    "id": 1467,
    "region_code": "asiaExCn",
    "place": "印度尼西亚",
    "tonnage_kind": "ongoing_nominal",
    "value": 60.0,
    "unit": "万吨/年",
    "display_period": "2026-02-06",
    "item": "INALUM Mempawah 铝冶炼厂 60 万吨/年动工",
    "org": "PT INALUM (Persero)",
    "url": "https://www.inalum.id/en/read/inalum-perkuat-hilirisasi-aluminium-nasional-melalui-pengembangan-terintegrasi-bauksit-alumina-aluminium-di-mempawah",
    "tonnage_label": "进行中 / 在建名义规模",
    "tonnage_note": "进行中名义规模，未全部兑现；不与已兑现混加"
   },
   {
    "id": 1570,
    "region_code": "africa",
    "place": "莫桑比克",
    "tonnage_kind": "realized_delta",
    "value": -58.0,
    "unit": "万吨/年",
    "display_period": "2026-03-15（公告 2026-03-16）",
    "item": "South32 Mozal Aluminium 因电力协议到期未续约整厂转入维护保养",
    "org": "South32 Limited（ASX / LSE / JSE 市场公告）",
    "url": "https://www.south32.net/docs/default-source/exchange-releases/mozal-aluminium-placed-on-care-and-maintenance-0x8ed442965ecaad1c.pdf?sfvrsn=2528f830_0",
    "tonnage_label": "当期已兑现增减（子集）",
    "tonnage_note": "已核子集小计（万吨/年），非全量净平衡"
   },
   {
    "id": 1378,
    "region_code": "europe",
    "place": "俄罗斯",
    "tonnage_kind": "conditional_future",
    "value": 53.6,
    "unit": "万吨/年",
    "display_period": "2025-12-31（年报时点）",
    "item": "Taishet 冶炼厂二期（第二阶段）新建项目",
    "org": "United Company RUSAL, IPJSC（香港交易所披露易）",
    "url": "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0429/2026042904292.pdf",
    "tonnage_label": "远期 / 条件性规划",
    "tonnage_note": "远期条件性规划，未满足前提不计供给增量"
   },
   {
    "id": 1473,
    "region_code": "asiaExCn",
    "place": "印度尼西亚",
    "tonnage_kind": "in_shell",
    "value": 50.0,
    "unit": "万吨/年",
    "display_period": "2025 年末起调试",
    "item": "KAI 北加里曼丹一期 50 万吨/年调试爬坡（装机内规模）",
    "org": "PT Alamtri Minerals Indonesia Tbk（ADMR）",
    "url": "https://adarominerals.id/pages/view/sejarah.html",
    "tonnage_label": "装机内爬坡与项目内置换",
    "tonnage_note": "已含现有装机或项目内净置换，不外推为新增长"
   },
   {
    "id": 1474,
    "region_code": "asiaExCn",
    "place": "印度尼西亚",
    "tonnage_kind": "in_shell",
    "value": 48.0,
    "unit": "万吨/年",
    "display_period": "2026-11-25（LME 公告）",
    "item": "HCAI Morowali 厂 48 万吨/年装机（LME 公告口径，补原稿漏计）",
    "org": "伦敦金属交易所（LME）",
    "url": "https://www.lme.com/-/media/files/news/notices/2026/11/brands-26-285-listing-of-high-grade-primary-aluminium-brand-hcai.pdf",
    "tonnage_label": "装机内爬坡与项目内置换",
    "tonnage_note": "已含现有装机或项目内净置换，不外推为新增长"
   },
   {
    "id": 1472,
    "region_code": "asiaExCn",
    "place": "印度",
    "tonnage_kind": "in_shell",
    "value": 43.5,
    "unit": "万吨/年",
    "display_period": "FY2026 起（年报核）",
    "item": "BALCO 43.5 万吨新线调试爬坡（装机内规模）",
    "org": "Bharat Aluminium Co.（BALCO）",
    "url": "https://d2cwogunyrfjf.cloudfront.net/wp-content/uploads/2026/08/Balco-AR-2025-26-Final-Double.pdf",
    "tonnage_label": "装机内爬坡与项目内置换",
    "tonnage_note": "已含现有装机或项目内净置换，不外推为新增长"
   },
   {
    "id": 1468,
    "region_code": "asiaExCn",
    "place": "印度",
    "tonnage_kind": "ongoing_nominal",
    "value": 37.4,
    "unit": "万吨/年",
    "display_period": "2026-01-27（分期见 Q2 演示）",
    "item": "Hindalco Aditya 冶炼厂扩建（取分期 37.4，BSE 约数 36）",
    "org": "Hindalco Industries（BSE/NSE 法定披露）",
    "url": "https://www.hindalco.com/Upload/PDF/se-intimation-hindalco-announces-rs21000cr-frp-facilities-odisha.pdf",
    "tonnage_label": "进行中 / 在建名义规模",
    "tonnage_note": "进行中名义规模，未全部兑现；不与已兑现混加"
   },
   {
    "id": 1424,
    "region_code": "gcc",
    "place": "巴林",
    "tonnage_kind": "snapshot_shock",
    "value": -30.84,
    "unit": "万吨/年",
    "display_period": "2026-03-15",
    "item": "Alba 启动 Reduction Lines 1, 2 and 3 受控安全停产",
    "org": "Alba",
    "url": "https://www.albasmelter.com/en/article/alba-initiates-a-controlled-and-safe-shutdown-of-reduction-lines-1-2-and-3",
    "tonnage_label": "时点冲击规模（单列跟踪）",
    "tonnage_note": "时点冲击名义规模，跟踪恢复、不叠加进子集"
   },
   {
    "id": 1426,
    "region_code": "gcc",
    "place": "卡塔尔",
    "tonnage_kind": "snapshot_shock",
    "value": -25.92,
    "unit": "万吨/年",
    "display_period": "2026-03-12",
    "item": "Qatalum 受控减产，确认维持约 60% 产能运行",
    "org": "Norsk Hydro",
    "url": "https://www.hydro.com/en/global/media/news/2026/qatalum-maintaining-scaled-down-aluminium-production/",
    "tonnage_label": "时点冲击规模（单列跟踪）",
    "tonnage_note": "时点冲击名义规模，跟踪恢复、不叠加进子集"
   },
   {
    "id": 1500,
    "region_code": "northAmerica",
    "place": "美国",
    "tonnage_kind": "stock_base",
    "value": -25.2,
    "unit": "万吨/年",
    "display_period": "2026-02-02",
    "item": "Century Hawesville 冶炼厂出售给 TeraWulf 关联方改建数据中心",
    "org": "Century Aluminum Company（SEC EDGAR）",
    "url": "https://www.sec.gov/Archives/edgar/data/949157/000162828026013788/cenx-20251231.htm",
    "tonnage_label": "存量闲置基数及闲置退出",
    "tonnage_note": "存量基数或永久退出闲置，不是当期流量"
   }
  ]
 },
 "regions": {
  "europe": {
   "name": "欧洲（含俄罗斯，可比拼接）",
   "iaiCol": "Europe (inc Russia)；2025-01 前为 Western & Central Europe + Russia & Eastern Europe",
   "metricId": "os.supply.output.europe",
   "lead": "按国家整合欧洲原铝产能、产量与复产规划，配套月度走势、国家对照、规划分级与工业电价图表。全部数据来自官方统计、交易所披露或公司一手文件，来源链接在页面下方可直接点开核对（核对日 2026-12-25）。",
   "capChartNote": "覆盖范围：已核到 2025/2026 一手产能披露的 10 个主要产国（波黑、黑山等因缺可核实的一手吨数未画柱）；分段数值与状态可在悬停提示和下方口径要点中核对。",
   "kpis": [
    {
     "label": "IAI Europe (inc Russia) 产量（2026 年 1—11 月）",
     "value": "683.1",
     "unit": "万吨",
     "sub": "同比 +5.9%（上年同期 644.9 万吨）；2025 全年 705.9 万吨；2026-11 单月 62.6 万吨，约为 1 月的 102%",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/"
    },
    {
     "label": "Alcoa 欧洲四厂在产产能（2026-09-30）",
     "value": "87.4",
     "unit": "万吨/年",
     "sub": "受限为 0：2025 年末闲置的 8.9 万吨/年已全部复产",
     "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm"
    },
    {
     "label": "Slovalco 首批重启（进行中）",
     "value": "7.5",
     "unit": "万吨/年",
     "sub": "1 亿欧元投资，2026-11 已贡献增量；剩余约 10 万吨条件性",
     "url": "https://www.hydro.com/en/global/media/news/2026/hydro-investor-day-2026/"
    },
    {
     "label": "俄铝 5 万吨尾单豁免到期",
     "value": "2026-12-31",
     "unit": "",
     "sub": "核至 2026-11-27 合并版与 12-17 新修条例，未见延期",
     "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02014R0833-20261127"
    }
   ],
   "monthly": [
    {
     "period": "2025-01",
     "v": 59.7,
     "yoy": 3.3
    },
    {
     "period": "2025-02",
     "v": 53.7,
     "yoy": -0.6
    },
    {
     "period": "2025-03",
     "v": 59.4,
     "yoy": 2.8
    },
    {
     "period": "2025-04",
     "v": 57.8,
     "yoy": 3.0
    },
    {
     "period": "2025-05",
     "v": 59.6,
     "yoy": 2.1
    },
    {
     "period": "2025-06",
     "v": 57.5,
     "yoy": 0.2
    },
    {
     "period": "2025-07",
     "v": 59.8,
     "yoy": 0.5
    },
    {
     "period": "2025-08",
     "v": 60.0,
     "yoy": 0.5
    },
    {
     "period": "2025-09",
     "v": 58.4,
     "yoy": 0.2
    },
    {
     "period": "2025-10",
     "v": 60.6,
     "yoy": -0.5
    },
    {
     "period": "2025-11",
     "v": 58.4,
     "yoy": -1.0
    },
    {
     "period": "2025-12",
     "v": 61.0,
     "yoy": 0.5
    },
    {
     "period": "2026-01",
     "v": 61.4,
     "yoy": 2.8
    },
    {
     "period": "2026-02",
     "v": 55.9,
     "yoy": 4.1
    },
    {
     "period": "2026-03",
     "v": 62.2,
     "yoy": 4.7
    },
    {
     "period": "2026-04",
     "v": 60.4,
     "yoy": 4.5
    },
    {
     "period": "2026-05",
     "v": 63.0,
     "yoy": 5.7
    },
    {
     "period": "2026-06",
     "v": 61.9,
     "yoy": 7.7
    },
    {
     "period": "2026-07",
     "v": 64.3,
     "yoy": 7.5
    },
    {
     "period": "2026-08",
     "v": 64.3,
     "yoy": 7.2
    },
    {
     "period": "2026-09",
     "v": 62.4,
     "yoy": 6.8
    },
    {
     "period": "2026-10",
     "v": 64.7,
     "yoy": 6.8
    },
    {
     "period": "2026-11",
     "v": 62.6,
     "yoy": 7.2
    }
   ],
   "usgsCompare": [
    {
     "country": "俄罗斯",
     "out": 390.0,
     "cap": 408.0,
     "note": "2025e 估计产量 3,900 kt、年末产能 4,080 kt（USGS 原表）"
    },
    {
     "country": "挪威",
     "out": 130.0,
     "cap": 146.0,
     "note": "2025e 估计产量 1,300 kt、年末产能 1,460 kt（USGS 原表）"
    },
    {
     "country": "冰岛",
     "out": 75.0,
     "cap": 88.0,
     "note": "2025e 估计产量 750 kt、年末产能 880 kt（USGS 原表）"
    }
   ],
   "planBars": [
    {
     "label": "Alcoa 欧洲已落地复产（对照）",
     "v": 8.9,
     "kind": "done",
     "tag": "已实现",
     "note": "2025 年末闲置 8.9 万吨/年（San Ciprián 8.1 + Lista 0.8）到 2026Q3 已全部恢复在产（西班牙 22.8 于 2026-04-07 完成重启、挪威 3.1 万吨线 2026Q2 完成重启），为已实现增量。",
     "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm"
    },
    {
     "label": "Slovalco 首批重启（进行中）",
     "v": 7.5,
     "kind": "ongoing",
     "tag": "进行中",
     "note": "7.5 万吨/年存量闲置产能重启，投资 1 亿欧元、长期 PPA 已签；初始条件含欧委会批准斯洛伐克 ICC 补偿方案；2026-11-25 公司确认已支撑产量增长（未披露累计吨数）。",
     "url": "https://www.hydro.com/en/global/media/news/2026/hydro-investor-day-2026/"
    },
    {
     "label": "Slovalco 剩余产能（条件性）",
     "v": 10,
     "kind": "cond",
     "tag": "条件性",
     "note": "约 10.0 万吨/年（17.5−7.5）：重启取决于 2030 年后的框架条件和额外电力合同，非已核准在建。",
     "url": "https://www.hydro.com/en/global/media/news/2026/slovalco-to-restart-75000-tonnes-of-curtailed-aluminium-capacity-supplying-a-critical-raw-material-for-europe/"
    },
    {
     "label": "Taishet 二期（未批动工）",
     "v": 53.6,
     "kind": "cond",
     "tag": "条件性",
     "note": "规划 53.6 万吨/年（536 kt、352 台 RA-550）：年报明确须待正面建设投资决策后才实施，属远期条件性规划，规模虽大但不能提前算进供给。",
     "url": "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0429/2026042904292.pdf"
    }
   ],
   "powerPrices": [
    {
     "name": "德国",
     "geo": "DE",
     "eurKwh": 0.163,
     "xTaxKwh": 0.1113
    },
    {
     "name": "罗马尼亚",
     "geo": "RO",
     "eurKwh": 0.1572,
     "xTaxKwh": 0.1197
    },
    {
     "name": "意大利",
     "geo": "IT",
     "eurKwh": 0.1412,
     "xTaxKwh": 0.1306
    },
    {
     "name": "欧盟 EU-27（均值）",
     "geo": "EU27_2020",
     "eurKwh": 0.1351,
     "xTaxKwh": 0.1022
    },
    {
     "name": "荷兰",
     "geo": "NL",
     "eurKwh": 0.128,
     "xTaxKwh": 0.1012
    },
    {
     "name": "西班牙",
     "geo": "ES",
     "eurKwh": 0.094,
     "xTaxKwh": 0.0752
    },
    {
     "name": "法国",
     "geo": "FR",
     "eurKwh": 0.0847,
     "xTaxKwh": 0.0705
    },
    {
     "name": "挪威",
     "geo": "NO",
     "eurKwh": 0.0627,
     "xTaxKwh": 0.0502
    }
   ],
   "sourceGroups": [
    {
     "group": "官方统计（区域产量、国家产能产量、电价）",
     "items": [
      {
       "label": "IAI 原铝产量官方统计页与导出",
       "url": "https://international-aluminium.org/statistics/primary-aluminium-production/"
      },
      {
       "label": "USGS MCS 2026 铝章节（俄/挪/冰国家口径）",
       "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
      },
      {
       "label": "Eurostat 非居民电价 nrg_pc_205（IG 档位 API）",
       "url": "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_pc_205?format=JSON&lang=en&currency=EUR&nrg_cons=MWH_GE150000&lastTimePeriod=4"
      },
      {
       "label": "USGS MCS 2026 官方出版页（发布日期与 v1.3 版本记录）",
       "url": "https://pubs.usgs.gov/publication/mcs2026"
      }
     ]
    },
    {
     "group": "交易所法定披露（SEC / 港交所 / 布交所 / 巴交所）",
     "items": [
      {
       "label": "Alcoa 2026 Q3 10-Q（欧洲四厂 Capacity/Curtailed）",
       "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm"
      },
      {
       "label": "Century 2025 10-K（Grundartangi 产能产量）",
       "url": "https://www.sec.gov/Archives/edgar/data/949157/000162828026013788/cenx-20251231.htm"
      },
      {
       "label": "Century 2026 Q3 10-Q（恢复近满产）",
       "url": "https://www.sec.gov/Archives/edgar/data/949157/000162828026071033/cenx-20260930.htm"
      },
      {
       "label": "RUSAL 2025 年报完整版（分厂产量/项目表）",
       "url": "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0429/2026042904292.pdf"
      },
      {
       "label": "RUSAL 2025 全年业绩公告",
       "url": "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0318/2026031800129.pdf"
      },
      {
       "label": "RUSAL 2026 中期业绩公告",
       "url": "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0819/2026081900105.pdf"
      },
      {
       "label": "ALRO 2026 半年报（BVB 披露 PDF）",
       "url": "https://m.bvb.ro/infocont/infocont26/ALR_20260828152045_Alro-Group-Half-Year-Report-30-June-2026.pdf"
      },
      {
       "label": "Alba 2026-12-22 巴交所披露（FSR 获批）",
       "url": "https://www.albasmelter.com/uploads/Disclosure_of_MI_Alba_announces_EU_Regulatory_Clearance_for_Aluminium_Dunkerque_Acquisition__22.12.2026.pdf"
      }
     ]
    },
    {
     "group": "公司官网年报、产能页、公告与审核报告",
     "items": [
      {
       "label": "Hydro 2025 年报 PDF（p.302 产能产量表）",
       "url": "https://www.hydro.com/globalassets/06-investors/reports-and-presentations/annual-report/ar-2025/integrated-annual-report-2025.pdf"
      },
      {
       "label": "Hydro Slovalco 7.5 万吨复产公告（7-01）",
       "url": "https://www.hydro.com/en/global/media/news/2026/slovalco-to-restart-75000-tonnes-of-curtailed-aluminium-capacity-supplying-a-critical-raw-material-for-europe/"
      },
      {
       "label": "Hydro Investor Day 2026（11-25 最新进展）",
       "url": "https://www.hydro.com/en/global/media/news/2026/hydro-investor-day-2026/"
      },
      {
       "label": "Alcoa Q2 2026 业绩新闻稿（复产完成日）",
       "url": "https://news.alcoa.com/press-releases/press-release-details/2026/Alcoa-Corporation-Reports-Second-Quarter-2026-Results/default.aspx"
      },
      {
       "label": "TRIMET ASI 审核报告（TÜV NORD，批复产能）",
       "url": "https://www.trimet.eu/fileadmin/downloads/de/zertifikate/TRIMET_ASI_CERTIFICATION_PERFORMANCE_STANDARD.pdf"
      },
      {
       "label": "TRIMET 2025-01 满产新闻稿（法国厂口径）",
       "url": "https://www.trimet.eu/en/press/whats-new/news-detail/trimet-plans-full-capacity-operations-in-2025"
      },
      {
       "label": "Rio Tinto ISAL 官方工厂页（冰岛）",
       "url": "https://www.riotinto.com/en/operations/europe-me/isal"
      },
      {
       "label": "KUBAL 官网 About（瑞典产能 Quick facts）",
       "url": "https://kubikenborgaluminium.se/en/about-us"
      },
      {
       "label": "METLEN Aluminium of Greece 产能页",
       "url": "https://www.metlengroup.com/what-we-do/metallurgy-sector/aluminium-of-greece/"
      },
      {
       "label": "METLEN 9M 2026 Trading Update PDF",
       "url": "https://www.metlengroup.com/media/ghfdmqcf/metlen-trading-update-9m-2026_eng.pdf"
      },
      {
       "label": "Alba 2026-06-02 Dunkerque 收购公告（AIP 股东与约 30 万吨）",
       "url": "https://www.albasmelter.com/en/article/alba-acquires-aluminium-dunkerque"
      },
      {
       "label": "RUSAL 官网 Nadvoitsy 厂页（装置冻结原文）",
       "url": "https://rusal.ru/en/about/geography/nadvoitskiy-alyuminievyy-zavod/"
      }
     ]
    },
    {
     "group": "欧盟法规、官方程序记录与政策文件",
     "items": [
      {
       "label": "833/2014 合并文本（2026-11-27 最新合并版）",
       "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02014R0833-20261127"
      },
      {
       "label": "Regulation (EU) 2026/2846（12-17 修文公报原文）",
       "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:L_202602846"
      },
      {
       "label": "欧委会 CBAM 官方专题页（2026-01-01 正式期）",
       "url": "https://taxation-customs.ec.europa.eu/carbon-border-adjustment-mechanism_en"
      },
      {
       "label": "CBAM 下游扩围立法程序页（状态 Ongoing）",
       "url": "https://eur-lex.europa.eu/legal-content/EN/HIS/?uri=CELEX:52025PC0989"
      },
      {
       "label": "COM(2025) 125 欧洲钢铁与金属行动计划",
       "url": "https://single-market-economy.ec.europa.eu/publications/european-steel-and-metals-action-plan_en"
      }
     ]
    }
   ],
   "capByCountry": true,
   "routeTitle": "可追溯方式说明",
   "route": [
    "按你的要求，本地不再保留大体积原始 PDF / HTML / Excel 副本；每条数据均附官方或公司原始网页/PDF 链接（上方图表口径说明、下方来源链接墙、以及数据库 source.url 三处一致），点击链接即可在线打开原文核对。",
    "本地仅保留轻量级核对台账：数据库/data/raw/europe/source_register.json（机构、标题、发布日期、获取方式、URL、关键数值与原文短句、口径风险）与 verified_web_excerpts.md（关键段落逐字摘录），配合本文件 regions.js 中的 caliber 字段交叉核对。",
    "需要复查产能时优先打开：Alcoa 10-Q（Capacity−Curtailed 原表）、RUSAL 年报（p.45 分厂产量表）与 RUSAL 官网各厂页（链接在台账中逐一列出）、Hydro 年报 p.302、BVB 半年报正文。",
    "持续跟踪三个日期节点：①2026-12-31 俄铝尾单豁免是否延期（看 EUR-Lex 新 OJ L）；②Alba—Dunkerque 交割完成公告（交割后才改股东归属）；③Slovalco 剩余 10 万吨与 Taishet 二期是否获得正式投资批准（批准前一律按条件性规划处理）。"
   ],
   "planOutNote": "暂无免费公开的官方机构对欧洲区域未来原铝产量的吨数预测序列（商业机构付费预测无法公开核验原始序列，券商转引不符合信源纪律；公司全球展望不能硬作欧洲区域预测）。项目级复产与扩建安排请看左侧「复产与规划项目分级图」。",
   "curCap": [
    {
     "country": "俄罗斯",
     "company": "国家汇总（RUSAL 俄境内 9 家并表厂官网产能加总）",
     "built": "407.25",
     "builtNum": 407.25,
     "operating": "整体正常运营（全国精确在产产能未单列）",
     "opNum": null,
     "capRun": 407.25,
     "capRestart": 0.0,
     "capIdle": 0.0,
     "status": "9 个在产厂加总；另有 Nadvoitsy 电解冻结（吨数未列）与 BoAZ 50% 合营一期 29.8 未并入本基数",
     "caliber": "本库按 RUSAL 官网 9 个运行冶炼厂产能页加总（100.6+102.4+54.2+21.5+41.9+29.7+42.85+7.2+6.9=407.25 万吨/年；Taishet 取年报 42.85）；USGS 2025e 全国年末产能对照为 408.0 万吨/年（含口径/时点微差）。2025 这 9 厂实际原铝产量加总 380.9 万吨（产量≠产能，不画在产能柱上）。",
     "asof": "官网产能页 + 2025 年报",
     "url": "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0429/2026042904292.pdf"
    },
    {
     "country": "挪威",
     "company": "国家汇总（Hydro 118.9 + Alcoa 两厂 29.5）",
     "built": "148.4",
     "builtNum": 148.4,
     "operating": "正常在产（两家电解业务均正常运营）",
     "opNum": null,
     "capRun": 148.4,
     "capRestart": 0.0,
     "capIdle": 0.0,
     "status": "全部在产；Alcoa Lista 3.1 万吨线已于 2026Q2 完成重启",
     "caliber": "本库按公司一手产能加总：Hydro 年报 p.302 电解产能 5 厂+Technology 中试线合计 118.9 万吨/年（不含铸造/再生）+ Alcoa Q3 10-Q 的 Mosjøen 20.0 + Lista 9.5 = 29.5 万吨/年；USGS 全国年末产能对照 146.0 万吨/年（USGS 估计与舍入口径）。",
     "asof": "Hydro 2025 年报 / Alcoa 2026Q3",
     "url": "https://www.hydro.com/globalassets/06-investors/reports-and-presentations/annual-report/ar-2025/integrated-annual-report-2025.pdf"
    },
    {
     "country": "冰岛",
     "company": "国家汇总（USGS 年末产能口径）",
     "built": "88.0",
     "builtNum": 88.0,
     "operating": "基本满产（Grundartangi 已恢复接近满产）",
     "opNum": null,
     "capRun": 88.0,
     "capRestart": 0.0,
     "capIdle": 0.0,
     "status": "Alcoa 35.1 无受限；Century 32.0 于 2026Q3 恢复至接近满产；ISAL（力拓）年产约 21 万吨产出量级",
     "caliber": "建成柱取 USGS MCS 2026 年末产能 880 kt（88.0 万吨/年）；三家公司对照：Alcoa Fjarðaál 35.1（10-Q Nameplate）+ Century Grundartangi 32.0（10-K 运营产能）+ Rio Tinto ISAL（官网写 produces approximately 210,000 t，欧洲总览页写 202,000 t 产出表述），35.1+32.0+约21≈88.1 量级吻合。注意 ISAL 是力拓资产而非 RUSAL。",
     "asof": "USGS 2026（产能）/ 2026Q3（状态）",
     "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
    },
    {
     "country": "法国",
     "company": "国家汇总（Dunkerque 约 30 + TRIMET Saint-Jean 14.5）",
     "built": "约44.5",
     "builtNum": 44.5,
     "operating": "在产（公司公告年产量规模口径加总）",
     "opNum": null,
     "capRun": 44.5,
     "capRestart": 0.0,
     "capIdle": 0.0,
     "status": "两厂均在产；Dunkerque 现股东为私募 AIP，Alba 收购已获 FSR 批准但尚未交割",
     "caliber": "按两家公司在产公告规模加总：Aluminium Dunkerque 公告原文 produces approximately 300,000 tonnes annually（约 30.0 万吨，欧盟最大原铝厂，非 Alcoa 资产）+ TRIMET Saint-Jean-de-Maurienne 14.5 万吨（2025-01 公司称电解炉已全部恢复）。builtNum=44.5 为约数加总，页面展示保留「约」。",
     "asof": "2026-06 产能口径 / 2026-12-22 股权状态",
     "url": "https://www.albasmelter.com/en/article/alba-acquires-aluminium-dunkerque"
    },
    {
     "country": "德国",
     "company": "国家汇总（TRIMET Essen / Hamburg / Voerde）",
     "built": "41.0",
     "builtNum": 41.0,
     "operating": "在产（2026 ASI 审核覆盖在运电解生产）",
     "opNum": null,
     "capRun": 41.0,
     "capRestart": 0.0,
     "capIdle": 0.0,
     "status": "批复产能口径在产；注意 41.0 批复产能 ≠ 新闻稿计划年产量约 39.5 万吨",
     "caliber": "TÜV NORD ASI 2026 审核报告分厂批复年产能加总：Essen 18.0 + Voerde 9.5 + Hamburg 13.5（原文 produces 135,000 t annually）= 41.0 万吨/年。排除 Hamm 新基地（2026 年 10 月启用的 4 万吨/年废铝分选中心，非原铝厂）。",
     "asof": "2026（ASI 审核）",
     "url": "https://www.trimet.eu/fileadmin/downloads/de/zertifikate/TRIMET_ASI_CERTIFICATION_PERFORMANCE_STANDARD.pdf"
    },
    {
     "country": "罗马尼亚",
     "company": "国家汇总（ALRO Slatina，唯一大型原铝厂）",
     "built": "26.5",
     "builtNum": 26.5,
     "operating": "约8.0（26.5−18.5）",
     "opNum": 8.0,
     "capRun": 8.0,
     "capRestart": 0.0,
     "capIdle": 18.5,
     "status": "6 个电解车间停 4 个：18.5 万吨自 2022 年起战略停产闲置",
     "caliber": "BVB 2026 半年报原文：electrolytic aluminium 265,000 tpa（26.5 万吨/年），其中 185,000 tpa（18.5 万吨/年）idle since 2022 by strategic decision；在产约 8.0 为本库 26.5−18.5 推算。不含 12.4 万吨再生铝与 31.3 万吨铸造产能。罗马尼亚属 IAI ** 未报告国，产量不计入 IAI 欧洲列。",
     "asof": "2026-06-30",
     "url": "https://m.bvb.ro/infocont/infocont26/ALR_20260828152045_Alro-Group-Half-Year-Report-30-June-2026.pdf"
    },
    {
     "country": "西班牙",
     "company": "国家汇总（Alcoa San Ciprián）",
     "built": "22.8",
     "builtNum": 22.8,
     "operating": "22.8（10-Q Curtailed = 0）",
     "opNum": 22.8,
     "capRun": 22.8,
     "capRestart": 0.0,
     "capIdle": 0.0,
     "status": "2026-04-07 已完成全部重启（2025 年末尚闲置 8.1 万吨）",
     "caliber": "Alcoa Q3 2026 10-Q Capacity−Curtailed = 228−0 kmt = 22.8 万吨/年，为西班牙原铝主体（Alcoa 在西班牙仅此一家原铝电解厂）；2026-08-01 起 Alcoa 100% 持股。",
     "asof": "2026-09-30",
     "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm"
    },
    {
     "country": "希腊",
     "company": "国家汇总（METLEN Aluminium of Greece）",
     "built": ">19.0",
     "builtNum": 19.0,
     "operating": "在产（精确在产产能未单列）",
     "opNum": null,
     "capRun": 19.0,
     "capRestart": 0.0,
     "capIdle": 0.0,
     "status": "正常在产（9M 2026 原铝产量 13.5 万吨）",
     "caliber": "官网工厂页原文 annual production capacity that exceeds 190,000 tons of aluminium（超过 19 万吨/年）：图中 19.0 为下限基准绘图值、柱上标注「>19.0」，非精确上限；氧化铝 86.5 万吨另列，不计入。",
     "asof": "官网现行产能页",
     "url": "https://www.metlengroup.com/what-we-do/metallurgy-sector/aluminium-of-greece/"
    },
    {
     "country": "斯洛伐克",
     "company": "国家汇总（Slovalco，Hydro 55.3% 并表）",
     "built": "17.5",
     "builtNum": 17.5,
     "operating": "首批 7.5 重启推进中（未给精确在产吨数）",
     "opNum": null,
     "capRun": 0.0,
     "capRestart": 7.5,
     "capIdle": 10.0,
     "status": "2023-02 电解曾全停；首批 7.5 万吨重启进行中，剩余约 10 万吨条件性待定",
     "caliber": "总产能取公司 2026 复产公告一致的 17.5 万吨/年口径（Hydro 2025 年报 p.302 附表列 18.2 万吨，差 0.7 万吨无脚注解释，已在文字并列）；拆为公告明确披露的首批重启 7.5 万吨与剩余约 10.0 万吨（17.5−7.5），两段性质不同：前者重启推进中，后者须 2030 年后框架条件与额外电力合同。",
     "asof": "2026-11-25（进展）",
     "url": "https://www.hydro.com/en/global/media/news/2026/hydro-investor-day-2026/"
    },
    {
     "country": "瑞典",
     "company": "国家汇总（KUBAL，RUSAL 旗下）",
     "built": "13.0（约）",
     "builtNum": 13.0,
     "operating": "在产（2025 原铝产量 10.8 万吨）",
     "opNum": null,
     "capRun": 13.0,
     "capRestart": 0.0,
     "capIdle": 0.0,
     "status": "正常在产（瑞典唯一原铝厂；3 万吨在建再生铝重熔设施不计入）",
     "caliber": "KUBAL 官网 Quick facts 原文 yearly production capacity is approximately 130,000 tonnes（约 13.0 万吨/年；历史段 14.5 万、RUSAL 页 13.5 万为不同表述已存信源备注）。2025 原铝产量 10.8 万吨（RUSAL 年报 p.45）。虽在欧盟境内生产（计入 IAI Sweden 列），但归属 RUSAL 集团。",
     "asof": "官网现行产能 / 2025 产量",
     "url": "https://kubikenborgaluminium.se/en/about-us"
    }
   ],
   "curOut": [
    {
     "metric": "欧洲区域合计（IAI Europe (inc Russia)）",
     "country": "欧洲（含俄罗斯）",
     "period": "2025",
     "pkey": "2025",
     "ptype": "年度(月加总)",
     "value": "705.9",
     "num": 705.9,
     "unit": "万吨",
     "caliber": "IAI Europe (inc Russia) 列 2025 年 12 个月官方月度值加总（7,059 kt ÷10）＝705.9 万吨，同比 +0.9%；由 SQL 视图 v_os_iai_period 实时给出，与海外总览页同源。",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "_src": "v_os_iai_period"
    },
    {
     "metric": "欧洲区域合计（IAI Europe (inc Russia)）",
     "country": "欧洲（含俄罗斯）",
     "period": "2026 年 1—11 月",
     "pkey": "2026-01/2026-11",
     "ptype": "累计(月加总)",
     "value": "683.1",
     "num": 683.1,
     "unit": "万吨",
     "caliber": "IAI Europe (inc Russia) 列 2026 年 1—11 月官方月度值累计（6,831 kt ÷10）＝683.1 万吨；上年同期 644.9 万吨，同比 +5.92%。与海外总览页 1—11 月区域列同一 SQL 序列。",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "_src": "v_os_iai_period"
    },
    {
     "metric": "欧洲区域合计（IAI Europe (inc Russia)）",
     "country": "欧洲（含俄罗斯）",
     "period": "2026-11",
     "pkey": "2026-11",
     "ptype": "月度",
     "value": "62.6",
     "num": 62.6,
     "unit": "万吨",
     "caliber": "IAI Europe (inc Russia) 列 2026-11 单月官方值（626 kt ÷10）＝62.6 万吨，当月同比 +7.2%；与月度柱线图最后一根柱同源。",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "_src": "v_os_iai_monthly"
    },
    {
     "metric": "俄罗斯（USGS 国家口径，2025e 估计）",
     "country": "俄罗斯",
     "period": "2025e",
     "pkey": "2025e",
     "ptype": "年度(估计)",
     "value": "390.0",
     "num": 390.0,
     "unit": "万吨",
     "caliber": "USGS MCS 2026 原表 3,900 kt（e=估计、三位有效数字舍入；2024 为 388.0 万吨）。对照企业口径：RUSAL 俄境内并表 9 厂 2025 加总 380.9 万吨；RUSAL 集团全球产量 391.8 万吨（含瑞典 KUBAL，非俄全国）。",
     "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
    },
    {
     "metric": "挪威（USGS 国家口径，2025e 估计）",
     "country": "挪威",
     "period": "2025e",
     "pkey": "2025e",
     "ptype": "年度(估计)",
     "value": "130.0",
     "num": 130.0,
     "unit": "万吨",
     "caliber": "USGS MCS 2026 原表 1,300 kt（估计舍入；2024 亦标 e1,300 kt）。注：Hydro 自有厂年报加总 109.9 万吨不含 Alcoa 挪威两厂，二者口径不同不可直接相减当 Alcoa 产量。",
     "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
    },
    {
     "metric": "冰岛（USGS 国家口径，2025e 估计）",
     "country": "冰岛",
     "period": "2025e",
     "pkey": "2025e",
     "ptype": "年度(估计)",
     "value": "75.0",
     "num": 75.0,
     "unit": "万吨",
     "caliber": "USGS MCS 2026 原表 750 kt（2024 为 74.2 万吨）；2025 年 10 月起 Grundartangi 故障减产，2026Q3 已恢复近满产，故 2025e 全国数不可直接外推 2026。",
     "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
    },
    {
     "metric": "罗马尼亚（ALRO 电解铝产量，占全国原铝主体）",
     "country": "罗马尼亚",
     "period": "2026上半年",
     "pkey": "2026H1",
     "ptype": "半年度",
     "value": "3.8814",
     "num": 3.8814,
     "unit": "万吨",
     "caliber": "BVB 2026 半年报正文 electrolytic aluminium production = 38,814 吨（上年同期 35,033 吨 = 3.5033 万吨），对应在产约 8.0 万吨/年产能。切勿使用首页 Highlights 的 Primary aluminium production 139,658 吨（含重熔/回收料产品口径）。属 IAI ** 未报告国，此吨数不在 IAI 欧洲列中。",
     "url": "https://m.bvb.ro/infocont/infocont26/ALR_20260828152045_Alro-Group-Half-Year-Report-30-June-2026.pdf"
    },
    {
     "metric": "希腊（METLEN Primary Aluminium，占全国原铝主体）",
     "country": "希腊",
     "period": "2026年1—9月",
     "pkey": "2026M1-9",
     "ptype": "累计",
     "value": "13.5",
     "num": 13.5,
     "unit": "万吨",
     "caliber": "METLEN Nine Months 2026 Trading Update 产量表 Primary Aluminium = 135 kt（9M 2025 为 134 kt，同比 0%）；再生铝 44 kt 另列。希腊向 IAI 报告产量（计入 IAI 欧洲列）。",
     "url": "https://www.metlengroup.com/media/ghfdmqcf/metlen-trading-update-9m-2026_eng.pdf"
    }
   ],
   "planCap": [
    {
     "project": "Slovalco 首批闲置电解产能重启",
     "country": "斯洛伐克",
     "pkey": "2026Q4起/进行中",
     "kind": "重启进行中",
     "addition": "7.5 万吨/年（存量复产）",
     "addNum": 7.5,
     "start": "原预计 2026Q4 开始产铝；2026-11-25 已确认贡献产量增量",
     "status": "重启进行中（投资 1 亿欧元、长期 PPA 已签；初始重启条件含欧委会批准更新后的斯洛伐克间接碳成本补偿 ICC 方案）",
     "url": "https://www.hydro.com/en/global/media/news/2026/slovalco-to-restart-75000-tonnes-of-curtailed-aluminium-capacity-supplying-a-critical-raw-material-for-europe/"
    },
    {
     "project": "Slovalco 剩余闲置产能条件性重启",
     "country": "斯洛伐克",
     "pkey": "2030年后（条件性）",
     "kind": "条件性规划",
     "addition": "约10.0 万吨/年（17.5 − 7.5）",
     "addNum": 10.0,
     "start": "无确定投产日：取决于 2030 年后的框架条件和额外电力合同",
     "status": "条件性规划（conditional restart），非已批准在建工程，不可计入当前供给",
     "url": "https://www.hydro.com/en/global/media/news/2026/slovalco-to-restart-75000-tonnes-of-curtailed-aluminium-capacity-supplying-a-critical-raw-material-for-europe/"
    },
    {
     "project": "Taishet 冶炼厂二期（TAZ 第二阶段）",
     "country": "俄罗斯",
     "pkey": "待定（未批动工）",
     "kind": "条件性规划",
     "addition": "53.6 万吨/年（新建二期，RA-550 电解槽）",
     "addNum": 53.6,
     "start": "无确定投产日：须待公司作出开始动工建设的正面投资决策",
     "status": "条件性远期项目（2025 年报明确须先作建设投资决议；与已投产一期 42.85 万吨严格分开）",
     "url": "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0429/2026042904292.pdf"
    }
   ],
   "planOut": [],
   "events": [
    {
     "date": "2026-12-22",
     "org": "Alba（巴林交易所披露）",
     "type": "并购审批（已批未交割）",
     "tone": "policy",
     "title": "Alba 拟收购法国 Aluminium Dunkerque 获欧委会 FSR 审查批准，交易仍未交割",
     "impact": "Dunkerque（约 30 万吨/年）股东暂仍为 AIP；交割后才转入 Alba 旗下",
     "url": "https://www.albasmelter.com/uploads/Disclosure_of_MI_Alba_announces_EU_Regulatory_Clearance_for_Aluminium_Dunkerque_Acquisition__22.12.2026.pdf"
    },
    {
     "date": "2026-12-18（生效）",
     "org": "欧盟理事会（Regulation 2026/2846）",
     "type": "法规修订 / 氧化铝报告",
     "tone": "policy",
     "title": "12 月新修 833/2014 条例未改动原铝 3cg/3ch 配额条款；新增对俄出口氧化铝（CN 2818 20 00）季度报告义务（首报 2027-03-19）",
     "impact": "俄原铝 5 万吨尾单豁免仍按原期 2026-12-31 届满；氧化铝新规属报告非禁令",
     "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:L_202602846"
    },
    {
     "date": "2026-11-25",
     "org": "Norsk Hydro（投资者日）",
     "type": "复产进展",
     "tone": "good",
     "title": "确认 Slovalco 重启正在支撑铝产量增长；挪威冶炼厂产量年初至今 +6% 达纪录水平",
     "impact": "欧洲在产供给回升的定量佐证（Slovalco 具体累计吨数未披露）",
     "url": "https://www.hydro.com/en/global/media/news/2026/hydro-investor-day-2026/"
    },
    {
     "date": "2026-09-15（提案日 2025-12-17）",
     "org": "EUR-Lex 立法程序页",
     "type": "未生效提案",
     "tone": "warn",
     "title": "CBAM 下游商品扩围提案 COM(2025) 989 程序状态仍为 Ongoing（欧洲议会已通过一读修正案立场）",
     "impact": "拟自 2028-01-01 扩围只是提案预期，当前并非生效税负",
     "url": "https://eur-lex.europa.eu/legal-content/EN/HIS/?uri=CELEX:52025PC0989"
    },
    {
     "date": "2026-08-28",
     "org": "ALRO（布加勒斯特交易所）",
     "type": "闲置产能确认",
     "tone": "warn",
     "title": "半年报确认 Slatina 26.5 万吨/年产能中 18.5 万吨持续战略闲置（4/6 电解车间停用）；H1 电解铝产量 3.8814 万吨",
     "impact": "罗马尼亚在产约 8 万吨/年稳定，闲置部分无重启公告",
     "url": "https://m.bvb.ro/infocont/infocont26/ALR_20260828152045_Alro-Group-Half-Year-Report-30-June-2026.pdf"
    },
    {
     "date": "2026-08-19",
     "org": "UC RUSAL（港交所中报）",
     "type": "经营与流向",
     "tone": "neutral",
     "title": "2026H1 集团铝产量 201.0 万吨（+4.5%）；欧洲客户收入占比降至 12%（上年同期 16%）",
     "impact": "集团产量恢复增长，但面向欧洲客户收入占比继续收缩",
     "url": "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0819/2026081900105.pdf"
    },
    {
     "date": "2026-07-01",
     "org": "Norsk Hydro / Slovalco",
     "type": "复产公告",
     "tone": "good",
     "title": "宣布投资 1 亿欧元重启首批 7.5 万吨/年电解铝产能，签长期 PPA",
     "impact": "初始重启取决于欧委会批准更新后的斯洛伐克间接碳成本补偿方案",
     "url": "https://www.hydro.com/en/global/media/news/2026/slovalco-to-restart-75000-tonnes-of-curtailed-aluminium-capacity-supplying-a-critical-raw-material-for-europe/"
    },
    {
     "date": "2026-06-02",
     "org": "Alba / AIP 联合公告",
     "type": "并购签约",
     "tone": "neutral",
     "title": "Alba 签约拟以约 22 亿美元企业价值收购 AIP 旗下 Aluminium Dunkerque（年产约 30 万吨），Bpifrance 拟投 1 亿欧元占 6%",
     "impact": "确认该厂现股东为私募 AIP（非 Alcoa）；收购后属股权归属变化而非物理新增产能",
     "url": "https://www.albasmelter.com/en/article/alba-acquires-aluminium-dunkerque"
    },
    {
     "date": "2026-04-07",
     "org": "Alcoa（Q2 新闻稿与 Q3 10-Q）",
     "type": "复产完成",
     "tone": "good",
     "title": "西班牙 San Ciprián 22.8 万吨/年完成全部重启；叠加挪威 Lista 3.1 万吨线 2026Q2 完成重启",
     "impact": "Alcoa 欧洲四厂 87.4 万吨/年产能于 Q3 全部无受限/闲置（2025 年末闲置 8.9 万吨）",
     "url": "https://news.alcoa.com/press-releases/press-release-details/2026/Alcoa-Corporation-Reports-Second-Quarter-2026-Results/default.aspx"
    },
    {
     "date": "2026Q3（4-23 起重启）",
     "org": "Century Aluminum（10-Q）",
     "type": "故障恢复",
     "tone": "good",
     "title": "冰岛 Grundartangi（32 万吨/年）恢复至接近满产：2025-10 变压器故障曾减产约三分之二",
     "impact": "回补 2025Q4—2026Q1 冰岛供给缺口，助推 2026 年欧洲月度产量同比转正走高",
     "url": "https://www.sec.gov/Archives/edgar/data/949157/000162828026071033/cenx-20260930.htm"
    },
    {
     "date": "2026-02-26（至 12-31）",
     "org": "欧盟理事会（EUR-Lex）",
     "type": "制裁配额",
     "tone": "policy",
     "title": "俄原铝 27.5 万吨过渡配额期届满，进入 5 万吨旧合同尾单豁免期（仅限 2025-02-25 前合同，至 2026-12-31）",
     "impact": "俄原铝进欧盟渠道收窄至尾单；3ch 在 2026-11-27 合并版中仍未变",
     "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02014R0833-20261127"
    },
    {
     "date": "2026-01-01",
     "org": "欧盟委员会 DG TAXUD",
     "type": "CBAM 已生效",
     "tone": "policy",
     "title": "CBAM 正式机制生效：铝等六大行业进口纳入证书购买/缴销与报告义务（衔接 EU ETS 免费配额至 2034 逐步退出）",
     "impact": "提高高碳进口铝碳成本门槛，支撑欧洲低碳原铝相对价值",
     "url": "https://taxation-customs.ec.europa.eu/carbon-border-adjustment-mechanism_en"
    },
    {
     "date": "2025-12-31（年报披露）",
     "org": "RUSAL（2025 年报）",
     "type": "新厂投产",
     "tone": "good",
     "title": "Taishet 一期 42.85 万吨/年全部电解槽投产并产出商业产品；2025 年产量 39.3 万吨（同比 +36.8%）",
     "impact": "俄境内产量增量主要来自 Taishet 爬产（部分老厂改造/优化部分抵消）",
     "url": "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0429/2026042904292.pdf"
    },
    {
     "date": "2025-03-19",
     "org": "欧委会（COM(2025) 125）",
     "type": "产业政策框架",
     "tone": "policy",
     "title": "《欧洲钢铁与金属行动计划》发布（当时仅 14 个成员国使用间接碳成本补偿；文中援引协会数据称约 50% 原铝产能自 2021 年仍停产）",
     "impact": "50% 比例底层为协会 European Aluminium 统计，本库按二手待核留痕不作一手序列",
     "url": "https://single-market-economy.ec.europa.eu/publications/european-steel-and-metals-action-plan_en"
    }
   ],
   "capCaliber": [
    "产能 vs 产量不混用：本图全部是「建成/名义/批复电解原铝产能」（单位万吨/年），不把年度实际产量画进产能柱。法国、希腊公告原文为年产量规模/下限表述（produces approximately 300,000 t、exceeds 190,000 t），图上分别按约 44.5 与下限 19.0 画柱并在标签保留「约」「>」。",
    "各国加总构成：俄罗斯 407.25 为本库按 RUSAL 官网 9 个运行冶炼厂产能页加总（不含 Nadvoitsy 冻结未列吨数、不含 50% 合营 BoAZ 一期 29.8 万吨；USGS 全国年末产能对照 408.0）。挪威 148.4 = Hydro 年报 p.302 电解产能 6 行合计 118.9 + Alcoa 两厂 29.5（USGS 对照 146.0）。德国 41.0 为 TRIMET 三厂批复产能加总（与公司计划年产量约 39.5 万吨口径不同）。",
    "闲置与重启分段依据官方明确披露拆算：罗马尼亚 26.5 中 18.5 为 BVB 半年报披露的战略停产闲置（在产约 8.0 为 26.5−18.5 推算）；斯洛伐克 17.5 按公司复产公告拆为首批重启 7.5 与剩余条件性待定约 10.0（年报附表另列 18.2，差 0.7 万吨未获脚注解释，以公告口径为主）。",
    "未画进本图的产能：铸造、重熔/再生铝、碳阳极与废铝分选产能一律不计（如 Høyanger 15.6 万吨铸造、ALRO 12.4 万吨再生与 31.3 万吨铸造、TRIMET Hamm 4 万吨废铝分选中心、Century Vlissingen 碳阳极厂）。波黑、黑山无可靠 2026 一手吨数未画柱；意大利原铝序列自 2014-09 起终止。"
   ],
   "outCaliber": [
    "IAI 官方月度序列（Europe (inc Russia) 列）由 SQL 规则视图直接供给：Europe (inc Russia) 液态原铝，单位 kt ÷10 换算万吨。2025 全年 705.9 万吨（2024 全年 699.6 万吨，同比 +0.9%）；2026 年 1—11 月累计 683.1 万吨，上年同期 644.9 万吨，同比 +5.92%；2026-11 单月 62.6 万吨，当月同比 +7.20%。与海外总览页及库内 v_os_iai_* 视图同一序列。",
    "** 未报告国口径（最关键）：IAI 注释 ** 表示该国生产企业未向 IAI 报告（构成 Estimated Unreported），其估算放进全球单列 Estimated Unreported to IAI（2025 全球 275.4 万吨），不加回欧洲报告列。罗马尼亚（ALRO）、荷兰、英国、匈牙利、波兰、波黑、克罗地亚等均为 ** 国，因此 IAI 705.9 万吨（2025）和月度折线不代表地理欧洲全部产量。土耳其被 IAI 归入 Asia (ex China) 列而非欧洲列。",
    "企业 KPI 与全国口径分开：下方核对表中的罗马尼亚（ALRO 2026H1 电解铝 3.8814 万吨）与希腊（METLEN 2026 年 1—9 月原铝 13.5 万吨）是该国主体生产商的公司披露数（罗马尼亚属 ** 未报告国、其吨数不在左图折线中），且统计期间与年度值不同，不能直接相加。ALRO 首页 139,658 吨是含重熔/回收料的产品口径，已剔除。",
    "USGS 三国 2025e 与左图 2025 全年 IAI 值的区别：俄罗斯全国口径（USGS）含全国所有厂家，而 IAI 欧洲列里俄罗斯是报告国（计入）；两者差异来自 USGS 估计舍入与统计时点，见右图说明。"
   ],
   "usgsCaliber": [
    "为什么用「美国地质调查局」的数据：USGS 虽是美国内政部下属地质调查局，但具体编制机构是其 National Minerals Information Center（国家矿产信息中心，NMIC），专门做全球各国非燃料矿产统计（MCS 前言称其为全球矿产生产与贸易权威统计出版物，DOI 10.3133/mcs2026，CC0 公共领域免费开放）。我们用它是因为 IAI 免费公开数据只有产量、没有分国「年末产能」，而公司加总又需要一个独立的国家官方口径交叉验证；月度主序列和最新产量我们仍用 IAI，单厂产能用公司法定披露。",
    "2025 已经结束，为什么还标 2025e：e 是 USGS 标准脚注 Estimated（估计值）。该刊初版于 2026-02-06 发布（撰稿数据截止在 2025 年底至 2026 年 1 月初），当时多数国家 2025 全年官方统计年报尚未收齐定稿，USGS 国别专家只能根据已报告的月份/季度数据、企业季报与贸易数据估算全年，并按三位有效数字舍入（如 3,900 kt 而非 3,918 kt）。官方后续会修订：同一页表脚注就写明「马来西亚 2024 年产量因公司与政府报告做了大幅修订」。",
    "版本与更新节奏：MCS 全册后续出过 v1.1（2026-03）、v1.2（2026-04）、v1.3（2026-05），但 USGS 官方目录显示铝分册 mcs2026-aluminum.pdf 文件日期仍为 2026-02-05，即铝分册未在后续版本中改动。2025 年最终核实数通常要等 2027 年初的 MCS 2027 或更晚的 Minerals Yearbook，当前 MCS 2026 仍是最新年度版。USGS 表末 Other countries（产量 700 万吨）是全球其余所有国家合计，不是欧洲剩余国家合计，故本图只画 USGS 单独列出的俄、挪、冰三国。"
   ],
   "planCaliber": [
    "已实现与规划严格分开：Alcoa 的 8.9 万吨/年（2025 年末闲置 8.9 → 2026Q3 受限 0）是已经发生并确认的复产增量，仅画在第一根条作对照基准，不计入「规划新增」指标；数据库中规划产能指标只存其余 3 条未实现项目。",
    "条件性规划不等于在建产能：Slovalco 剩余约 10.0 万吨须满足 2030 年后框架条件与额外电力合同；Taishet 二期 53.6 万吨年报明确须先作出正面建设投资决策（目前未批准动工）。两者规模虽大，但在投资决策与电力合同落地前一律不计入有效供给。",
    "并购股权变动 ≠ 新增物理产能：Alba 收购法国 Dunkerque（约 30 万吨/年）已获欧委会 FSR 审查批准（2026-12-22 公告），但交易尚未交割；即便未来交割完成，也只是股东从 AIP 变为 Alba，不是欧洲新增加的电解铝产能。",
    "下方新增了「规划建设或减少产能：新闻与政策影响表」，把规划/复产与减产/闲置事件合并登记并把精确吨数单列（正增负减）；表内按确定性分组小计，与本节分级图的数据同源。"
   ],
   "powerCaliber": [
    "数据与口径：Eurostat 官方数据集 nrg_pc_205，非居民用户 band IG 档位（年用电量 ≥150,000 MWh，最接近大型冶炼厂用电量级），2026-S1 半年数据、含税口径 I_TAX，由 EUR/kWh ×1000 换算为 EUR/MWh；灰柱与虚线为 EU-27 均值 135.1。",
    "适用边界：这是标准消费档位的统计电价，不是电解铝厂专属长期购电协议（PPA）或自备水电的实际结算价（挪威铝厂历史上锁定的水电长协价通常低于该档位电价，因此该图只适合比较区域电价环境高低，不宜直接乘电耗算吨铝成本）。冰岛该档位官方值缺失故未画；罗马尼亚、荷兰等国同时存在铝厂停产或搬迁风险，高电价是重要背景之一。"
   ],
   "capPolicy": [
    {
     "date": "2026-07-01 公告（11-25 进展）",
     "pkey": "2026-07-01",
     "group": "进行中复产",
     "item": "Slovalco 首批 7.5 万吨闲置产能重启（1 亿欧元投资）",
     "capNum": 7.5,
     "condition": "正数=拟增在产供给：长期 PPA 已签，初始重启条件为欧委会批准更新后的斯洛伐克间接碳成本补偿（ICC）方案；11-25 公司确认已在支撑产量增长，但未给累计产吨数，不能当作已全额达产。",
     "org": "Norsk Hydro / Slovalco",
     "url": "https://www.hydro.com/en/global/media/news/2026/slovalco-to-restart-75000-tonnes-of-curtailed-aluminium-capacity-supplying-a-critical-raw-material-for-europe/"
    },
    {
     "date": "2026-07-01",
     "pkey": "2026-07-01",
     "group": "条件性规划",
     "item": "Slovalco 剩余闲置产能远期重启",
     "capNum": 10.0,
     "condition": "正数=远期拟增供给：取决于 2030 年后的框架条件和额外电力合同，无确定投产日。与首批 7.5 万吨属同一厂不同产能块（合计 17.5 万吨公告口径），不重复计算。",
     "org": "Norsk Hydro / Slovalco",
     "url": "https://www.hydro.com/en/global/media/news/2026/slovalco-to-restart-75000-tonnes-of-curtailed-aluminium-capacity-supplying-a-critical-raw-material-for-europe/"
    },
    {
     "date": "2025-12-31（年报时点）",
     "pkey": "2025-12-31",
     "group": "条件性规划",
     "item": "Taishet 冶炼厂二期（第二阶段）新建项目",
     "capNum": 53.6,
     "condition": "正数=远期新建产能规划：规划 352 台 RA-550 电解槽（550 kA）；年报明确须待公司作出开始动工建设的正面投资决策后才实施，当前未批准动工。",
     "org": "UC RUSAL（2025 年报）",
     "url": "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0429/2026042904292.pdf"
    },
    {
     "date": "2026-04-07 / 2026Q2",
     "pkey": "2026Q2",
     "group": "已兑现净增在产",
     "item": "Alcoa 欧洲停产产能恢复（San Ciprián 与 Lista 闲置清零）",
     "capNum": 8.9,
     "condition": "正数=已实现在产净增：2025 年末欧洲闲置 8.9 万吨（San Ciprián 8.1 + Lista 0.8）至 2026Q3 末 Curtailed 全为 0。按闲置消除量计净增，不把 San Ciprián 全厂 22.8 万吨重复当新增。",
     "org": "Alcoa（SEC 10-K / 10-Q）",
     "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm"
    },
    {
     "date": "2026-06-30（期末）",
     "pkey": "2026-06-30",
     "group": "存量停产闲置基数",
     "item": "ALRO Slatina 4/6 电解车间战略停产闲置",
     "capNum": -18.5,
     "condition": "负数=处于停产闲置的产能基数（非 2026 年当期新发生的减产）：26.5 万吨/年电解产能中 18.5 万吨自 2022 年起战略停产，半年报确认仍闲置且无重启公告。",
     "org": "ALRO（布交所 BVB 半年报）",
     "url": "https://m.bvb.ro/infocont/infocont26/ALR_20260828152045_Alro-Group-Half-Year-Report-30-June-2026.pdf"
    },
    {
     "date": "2025-10 故障 → 2026Q3",
     "pkey": "2026Q3",
     "group": "未给精确吨数（不参与加总）",
     "item": "Century Grundartangi 故障减产及恢复近满产",
     "capNum": null,
     "valueText": "—",
     "condition": "2025-10 变压器故障曾致产量减少约三分之二（官方只给比例未给 kt 吨数）；2026-04 第二产线提前重启、Q3 恢复 near full production。减产与回补均无精确吨数，不按 32×2/3 推算填数。",
     "org": "Century Aluminum（SEC 10-Q）",
     "url": "https://www.sec.gov/Archives/edgar/data/949157/000162828026071033/cenx-20260930.htm"
    },
    {
     "date": "官网现行状态（2026-12 核）",
     "pkey": "2026-12-25",
     "group": "未给精确吨数（不参与加总）",
     "item": "Nadvoitsy（NAZ）电解装置冻结停产",
     "capNum": null,
     "valueText": "—",
     "condition": "官网 Capacity 栏原文 The plant is currently frozen，年报产量栏空白；因冻结产能吨数未在当前官方页给出，数字列留空。",
     "org": "RUSAL 官网（Nadvoitsy 厂页）",
     "url": "https://rusal.ru/en/about/geography/nadvoitskiy-alyuminievyy-zavod/"
    },
    {
     "date": "2025 年度（年报披露）",
     "pkey": "2025",
     "group": "未给精确吨数（不参与加总）",
     "item": "RUSAL Modernisation Project 电解槽环保技改",
     "capNum": null,
     "valueText": "—",
     "condition": "涉及五家俄厂部分 Soderberg 槽改预焙/EcoSøderberg：年报给的是台数（2025 年改造 177 台、累计 1,600/2,070 台），台数≠产能吨数且属存量技改非净扩产，故不填产能数字。",
     "org": "UC RUSAL（2025 年报）",
     "url": "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0429/2026042904292.pdf"
    },
    {
     "date": "2025-03-19",
     "pkey": "2025-03-19",
     "group": "未给精确吨数（不参与加总）",
     "item": "欧委会《欧洲钢铁与金属行动计划》ICC 与能源政策框架",
     "capNum": null,
     "valueText": "—",
     "condition": "政策框架（无直接产能吨数）：提出扩大 ETS 间接碳成本补偿（ICC）、支持长期 PPA 等工具；当时仅 14 个成员国使用 ICC（14 是国家个数不是产能吨数）。Slovalco 首批重启直接受 ICC 审批前提约束。",
     "org": "欧盟委员会（COM(2025) 125）",
     "url": "https://single-market-economy.ec.europa.eu/publications/european-steel-and-metals-action-plan_en"
    },
    {
     "date": "2026-01-01",
     "pkey": "2026-01-01",
     "group": "未给精确吨数（不参与加总）",
     "item": "欧盟 CBAM 正式机制生效（间接影响产能经济性）",
     "capNum": null,
     "valueText": "—",
     "condition": "已生效碳边境政策：提高高碳进口铝碳成本门槛、间接影响本土产能竞争力与重启经济性，但法规本身未规定具体新建或关停吨数，故数字列留空。",
     "org": "欧盟委员会 DG TAXUD",
     "url": "https://taxation-customs.ec.europa.eu/carbon-border-adjustment-mechanism_en"
    }
   ],
   "usgsOutYearLabel": "2025e",
   "usgsAxisNote": "USGS MCS 2026 同一表国家口径（e 为估计值、三位有效数字舍入）",
   "progressBars": [],
   "capPolicyGroups": [
    {
     "group": "进行中复产",
     "subtotal": "7.5",
     "sumValue": 7.5,
     "numericCount": 1,
     "rowCount": 1,
     "caption": "本组数值行加总（共 1 行带数字）"
    },
    {
     "group": "条件性规划",
     "subtotal": "63.6",
     "sumValue": 63.6,
     "numericCount": 2,
     "rowCount": 2,
     "caption": "本组数值行加总（共 2 行带数字）"
    },
    {
     "group": "已兑现净增在产",
     "subtotal": "8.9",
     "sumValue": 8.9,
     "numericCount": 1,
     "rowCount": 1,
     "caption": "本组数值行加总（共 1 行带数字）"
    },
    {
     "group": "存量停产闲置基数",
     "subtotal": "-18.5",
     "sumValue": -18.5,
     "numericCount": 1,
     "rowCount": 1,
     "caption": "本组数值行加总（共 1 行带数字）"
    },
    {
     "group": "未给精确吨数（不参与加总）",
     "subtotal": "—",
     "sumValue": null,
     "numericCount": 0,
     "rowCount": 5,
     "caption": "本组数值行加总（共 0 行带数字）"
    }
   ],
   "impactByKind": [
    {
     "tonnage_kind": "conditional_future",
     "row_count": 2,
     "sum_value": 63.6,
     "neg_sum": null,
     "pos_sum": 63.6
    },
    {
     "tonnage_kind": "ongoing_nominal",
     "row_count": 1,
     "sum_value": 7.5,
     "neg_sum": null,
     "pos_sum": 7.5
    },
    {
     "tonnage_kind": "realized_delta",
     "row_count": 1,
     "sum_value": 8.9,
     "neg_sum": null,
     "pos_sum": 8.9
    },
    {
     "tonnage_kind": "stock_base",
     "row_count": 1,
     "sum_value": -18.5,
     "neg_sum": -18.5,
     "pos_sum": null
    }
   ],
   "texts": {
    "monthlyTitle": "IAI Europe (inc Russia) 原铝月度产量与同比（2025-01—2026-11）",
    "sec2Lead": "左图为 IAI 官方 Europe (inc Russia) 列 2025-01 至 2026-11 月度产量与同比（与库内 v_os_iai_monthly 同源）；右图为 USGS MCS 2026 同表国家年末产能与 2025e 产量对照（单列情况与口径见下方说明）。",
    "monthlySub": "柱：月产量（万吨，左轴）；折线：当月同比（%，右轴）；最新 2026-11 为 62.6 万吨（同比 +7.2%）",
    "planSub": "本图列示 4 个规模项（8.9、7.5、10、53.6 万吨/年，单位口径见图内标签），颜色对应推进确定性见色块图例；未投产规划不计入在产供给"
   },
   "v2": {
    "dataAsOf": "2026-11",
    "curYear": 2026,
    "upto": 11,
    "comparisonYear": "2025",
    "reviewDue": [
     {
      "due_type": "project_target_window",
      "item_key": "SE_cappol:europe:0",
      "title": "Slovalco 首批 7.5 万吨闲置产能重启（1 亿欧元投资）",
      "due_date": "2026-12-31",
      "date_precision": "day",
      "days_delta": 2,
      "status": "active"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_cappol:europe:2",
      "title": "Taishet 冶炼厂二期（第二阶段）新建项目",
      "due_date": "2026-12-25",
      "date_precision": "day",
      "days_delta": -4,
      "status": "review"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_cappol:europe:6",
      "title": "Nadvoitsy（NAZ）电解装置冻结停产",
      "due_date": "2026-12-25",
      "date_precision": "day",
      "days_delta": -4,
      "status": "active"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_event:europe:1",
      "title": "12 月新修 833/2014 条例未改动原铝 3cg/3ch 配额条款；新增对俄出口氧化铝（CN 2818 20 00）季度报告义务（首报 2027-03-19）",
      "due_date": "2026-12-18",
      "date_precision": "day",
      "days_delta": -11,
      "status": "active"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_event:europe:2",
      "title": "确认 Slovalco 重启正在支撑铝产量增长；挪威冶炼厂产量年初至今 +6% 达纪录水平",
      "due_date": "2026-11-25",
      "date_precision": "day",
      "days_delta": -34,
      "status": "active"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_cappol:europe:5",
      "title": "Century Grundartangi 故障减产及恢复近满产",
      "due_date": "2026-09-30",
      "date_precision": "quarter",
      "days_delta": -90,
      "status": "active"
     }
    ],
    "reviewDueTotal": 20,
    "kpi": {
     "iai_url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "m_period": "2026-11",
     "m_val": 62.6,
     "m_yoy": 7.2,
     "ytd_label": "2026 年 1—11 月",
     "ytd_val": 683.1,
     "ytd_yoy": 5.9,
     "cap_n": 10,
     "cap_sum": 827.95,
     "cap_pmin": "2025-01",
     "cap_pmax": "2026-12-25",
     "usgs_cap_n": 3,
     "usgs_cap_sum": 642.0,
     "same_cov_n": 3,
     "same_cov_cur": 643.65,
     "same_cov_usgs": 642.0,
     "same_cov_ratio": 100.3,
     "reboot_idle": 18.5,
     "perm_idle_exit": 0.0,
     "ongoing_sum": 7.5,
     "realized_sum": 8.9,
     "shock_sum": null
    },
    "countryCap": [
     {
      "country_code": "RU",
      "name": "俄罗斯",
      "value": 407.25,
      "unit": "万吨/年",
      "period": "2025-01",
      "display_period": "官网产能页 + 2025 年报",
      "caliber": "[reg:europe] 建成/批复产能展示原文：407.25｜地区子页：欧洲（含俄罗斯，可比拼接）｜国家汇总（RUSAL 俄境内 9 家并表厂官网产能加总）（俄罗斯）｜在产说明：整体正常运营（全国精确在产产能未单列）｜状态：9 个在产厂加总；另有 Nadvoitsy 电解冻结（吨数未列）与 BoAZ 50% 合营一期 29.8 未并入本基数｜本库按 RUSAL 官网 9 个运行冶炼厂产能页加总（100.6+102.4+54.2+21.5+41.9+29.7+42.85+7.2+6.9=407.25 万吨/年；Taishet 取年报 42.85）；USGS 2025e 全国年末产能对照为 408.0 万吨/年（含口径/时点微差）。2025 这 9 厂实际原铝产量加总 380.9 万吨（产量≠产能，不画在产能柱上）。｜时点说明：官网产能页 + 2025 年报",
      "source_label": "国家汇总（RUSAL 俄境内 9 家并表厂官网产能加总）",
      "seg_run": 407.25,
      "seg_restart": null,
      "seg_idle": null,
      "seg_sum": 407.25,
      "unsplit_residual": 0.0,
      "usgs_cap": 408.0,
      "usgs_cap_period": "2025-12-31",
      "usgs_out": 390.0,
      "url": "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0429/2026042904292.pdf",
      "assets": [
       {
        "code": "RU_TAISHEK",
        "name_zh": "Taishet 冶炼厂二期",
        "name_en": "Taishet Aluminium Smelter Phase 2",
        "operator_label": "Taishet Aluminium Smelter Phase 2",
        "power_type": "hydro",
        "status": "planned",
        "brief_zh": "俄罗斯新西伯利亚州水电铝二期扩建项目",
        "ref_cap": 53.6,
        "ref_period": "待定（未批动工）",
        "url": "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0429/2026042904292.pdf"
       }
      ]
     },
     {
      "country_code": "NO",
      "name": "挪威",
      "value": 148.4,
      "unit": "万吨/年",
      "period": "2026-07",
      "display_period": "Hydro 2025 年报 / Alcoa 2026Q3",
      "caliber": "[reg:europe] 建成/批复产能展示原文：148.4｜地区子页：欧洲（含俄罗斯，可比拼接）｜国家汇总（Hydro 118.9 + Alcoa 两厂 29.5）（挪威）｜在产说明：正常在产（两家电解业务均正常运营）｜状态：全部在产；Alcoa Lista 3.1 万吨线已于 2026Q2 完成重启｜本库按公司一手产能加总：Hydro 年报 p.302 电解产能 5 厂+Technology 中试线合计 118.9 万吨/年（不含铸造/再生）+ Alcoa Q3 10-Q 的 Mosjøen 20.0 + Lista 9.5 = 29.5 万吨/年；USGS 全国年末产能对照 146.0 万吨/年（USGS 估计与舍入口径）。｜时点说明：Hydro 2025 年报 / Alcoa 2026Q3",
      "source_label": "国家汇总（Hydro 118.9 + Alcoa 两厂 29.5）",
      "seg_run": 148.4,
      "seg_restart": null,
      "seg_idle": null,
      "seg_sum": 148.4,
      "unsplit_residual": 0.0,
      "usgs_cap": 146.0,
      "usgs_cap_period": "2025-12-31",
      "usgs_out": 130.0,
      "url": "https://www.hydro.com/globalassets/06-investors/reports-and-presentations/annual-report/ar-2025/integrated-annual-report-2025.pdf",
      "assets": []
     },
     {
      "country_code": "IS",
      "name": "冰岛",
      "value": 88.0,
      "unit": "万吨/年",
      "period": "2026-07",
      "display_period": "USGS 2026（产能）/ 2026Q3（状态）",
      "caliber": "[reg:europe] 建成/批复产能展示原文：88.0｜地区子页：欧洲（含俄罗斯，可比拼接）｜国家汇总（USGS 年末产能口径）（冰岛）｜在产说明：基本满产（Grundartangi 已恢复接近满产）｜状态：Alcoa 35.1 无受限；Century 32.0 于 2026Q3 恢复至接近满产；ISAL（力拓）年产约 21 万吨产出量级｜建成柱取 USGS MCS 2026 年末产能 880 kt（88.0 万吨/年）；三家公司对照：Alcoa Fjarðaál 35.1（10-Q Nameplate）+ Century Grundartangi 32.0（10-K 运营产能）+ Rio Tinto ISAL（官网写 produces approximately 210,000 t，欧洲总览页写 202,000 t 产出表述），35.1+32.0+约21≈88.1 量级吻合。注意 ISAL 是力拓资产而非 RUSAL。｜时点说明：USGS 2026（产能）/ 2026Q3（状态）",
      "source_label": "国家汇总（USGS 年末产能口径）",
      "seg_run": 88.0,
      "seg_restart": null,
      "seg_idle": null,
      "seg_sum": 88.0,
      "unsplit_residual": 0.0,
      "usgs_cap": 88.0,
      "usgs_cap_period": "2025-12-31",
      "usgs_out": 75.0,
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf",
      "assets": []
     },
     {
      "country_code": "FR",
      "name": "法国",
      "value": 44.5,
      "unit": "万吨/年",
      "period": "2026-12-22",
      "display_period": "2026-06 产能口径 / 2026-12-22 股权状态",
      "caliber": "[reg:europe] 建成/批复产能展示原文：约44.5｜地区子页：欧洲（含俄罗斯，可比拼接）｜国家汇总（Dunkerque 约 30 + TRIMET Saint-Jean 14.5）（法国）｜在产说明：在产（公司公告年产量规模口径加总）｜状态：两厂均在产；Dunkerque 现股东为私募 AIP，Alba 收购已获 FSR 批准但尚未交割｜按两家公司在产公告规模加总：Aluminium Dunkerque 公告原文 produces approximately 300,000 tonnes annually（约 30.0 万吨，欧盟最大原铝厂，非 Alcoa 资产）+ TRIMET Saint-Jean-de-Maurienne 14.5 万吨（2025-01 公司称电解炉已全部恢复）。builtNum=44.5 为约数加总，页面展示保留「约」。｜时点说明：2026-06 产能口径 / 2026-12-22 股权状态",
      "source_label": "国家汇总（Dunkerque 约 30 + TRIMET Saint-Jean 14.5）",
      "seg_run": 44.5,
      "seg_restart": null,
      "seg_idle": null,
      "seg_sum": 44.5,
      "unsplit_residual": 0.0,
      "usgs_cap": null,
      "usgs_cap_period": null,
      "usgs_out": null,
      "url": "https://www.albasmelter.com/en/article/alba-acquires-aluminium-dunkerque",
      "assets": [
       {
        "code": "FR_DUNKERQUE",
        "name_zh": "Dunkerque 铝厂",
        "name_en": "Aluminium Dunkerque",
        "operator_label": "Aluminium Dunkerque",
        "power_type": "grid",
        "status": "operating",
        "brief_zh": "法国北部铝厂，涉及 Alba/AIP 股权收购审批事项",
        "ref_cap": null,
        "ref_period": null,
        "url": "https://www.albasmelter.com/en/article/alba-acquires-aluminium-dunkerque"
       }
      ]
     },
     {
      "country_code": "DE",
      "name": "德国",
      "value": 41.0,
      "unit": "万吨/年",
      "period": "2026-01",
      "display_period": "2026（ASI 审核）",
      "caliber": "[reg:europe] 建成/批复产能展示原文：41.0｜地区子页：欧洲（含俄罗斯，可比拼接）｜国家汇总（TRIMET Essen / Hamburg / Voerde）（德国）｜在产说明：在产（2026 ASI 审核覆盖在运电解生产）｜状态：批复产能口径在产；注意 41.0 批复产能 ≠ 新闻稿计划年产量约 39.5 万吨｜TÜV NORD ASI 2026 审核报告分厂批复年产能加总：Essen 18.0 + Voerde 9.5 + Hamburg 13.5（原文 produces 135,000 t annually）= 41.0 万吨/年。排除 Hamm 新基地（2026 年 10 月启用的 4 万吨/年废铝分选中心，非原铝厂）。｜时点说明：2026（ASI 审核）",
      "source_label": "国家汇总（TRIMET Essen / Hamburg / Voerde）",
      "seg_run": 41.0,
      "seg_restart": null,
      "seg_idle": null,
      "seg_sum": 41.0,
      "unsplit_residual": 0.0,
      "usgs_cap": null,
      "usgs_cap_period": null,
      "usgs_out": null,
      "url": "https://www.trimet.eu/fileadmin/downloads/de/zertifikate/TRIMET_ASI_CERTIFICATION_PERFORMANCE_STANDARD.pdf",
      "assets": []
     },
     {
      "country_code": "RO",
      "name": "罗马尼亚",
      "value": 26.5,
      "unit": "万吨/年",
      "period": "2026-06-30",
      "display_period": "2026-06-30",
      "caliber": "[reg:europe] 建成/批复产能展示原文：26.5｜地区子页：欧洲（含俄罗斯，可比拼接）｜国家汇总（ALRO Slatina，唯一大型原铝厂）（罗马尼亚）｜在产说明：约8.0（26.5−18.5）｜状态：6 个电解车间停 4 个：18.5 万吨自 2022 年起战略停产闲置｜BVB 2026 半年报原文：electrolytic aluminium 265,000 tpa（26.5 万吨/年），其中 185,000 tpa（18.5 万吨/年）idle since 2022 by strategic decision；在产约 8.0 为本库 26.5−18.5 推算。不含 12.4 万吨再生铝与 31.3 万吨铸造产能。罗马尼亚属 IAI ** 未报告国，产量不计入 IAI 欧洲列。｜时点说明：2026-06-30",
      "source_label": "国家汇总（ALRO Slatina，唯一大型原铝厂）",
      "seg_run": 8.0,
      "seg_restart": null,
      "seg_idle": 18.5,
      "seg_sum": 26.5,
      "unsplit_residual": 0.0,
      "usgs_cap": null,
      "usgs_cap_period": null,
      "usgs_out": null,
      "url": "https://m.bvb.ro/infocont/infocont26/ALR_20260828152045_Alro-Group-Half-Year-Report-30-June-2026.pdf",
      "assets": [
       {
        "code": "RO_ALRO",
        "name_zh": "ALRO Slatina 铝厂",
        "name_en": "ALRO Slatina",
        "operator_label": "ALRO Slatina",
        "power_type": "grid",
        "status": "curtailed",
        "brief_zh": "罗马尼亚铝厂，部分电解车间处于战略停产闲置状态",
        "ref_cap": -18.5,
        "ref_period": "2026-06-30",
        "url": "https://m.bvb.ro/infocont/infocont26/ALR_20260828152045_Alro-Group-Half-Year-Report-30-June-2026.pdf"
       }
      ]
     },
     {
      "country_code": "ES",
      "name": "西班牙",
      "value": 22.8,
      "unit": "万吨/年",
      "period": "2026-09-30",
      "display_period": "2026-09-30",
      "caliber": "[reg:europe] 建成/批复产能展示原文：22.8｜地区子页：欧洲（含俄罗斯，可比拼接）｜国家汇总（Alcoa San Ciprián）（西班牙）｜在产说明：22.8（10-Q Curtailed = 0）｜状态：2026-04-07 已完成全部重启（2025 年末尚闲置 8.1 万吨）｜Alcoa Q3 2026 10-Q Capacity−Curtailed = 228−0 kmt = 22.8 万吨/年，为西班牙原铝主体（Alcoa 在西班牙仅此一家原铝电解厂）；2026-08-01 起 Alcoa 100% 持股。｜时点说明：2026-09-30",
      "source_label": "国家汇总（Alcoa San Ciprián）",
      "seg_run": 22.8,
      "seg_restart": null,
      "seg_idle": null,
      "seg_sum": 22.8,
      "unsplit_residual": 0.0,
      "usgs_cap": null,
      "usgs_cap_period": null,
      "usgs_out": null,
      "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm",
      "assets": []
     },
     {
      "country_code": "GR",
      "name": "希腊",
      "value": 19.0,
      "unit": "万吨/年",
      "period": "2026-12-25",
      "display_period": "官网现行产能页",
      "caliber": "[reg:europe] 建成/批复产能展示原文：>19.0｜地区子页：欧洲（含俄罗斯，可比拼接）｜国家汇总（METLEN Aluminium of Greece）（希腊）｜在产说明：在产（精确在产产能未单列）｜状态：正常在产（9M 2026 原铝产量 13.5 万吨）｜官网工厂页原文 annual production capacity that exceeds 190,000 tons of aluminium（超过 19 万吨/年）：图中 19.0 为下限基准绘图值、柱上标注「>19.0」，非精确上限；氧化铝 86.5 万吨另列，不计入。｜时点说明：官网现行产能页",
      "source_label": "国家汇总（METLEN Aluminium of Greece）",
      "seg_run": 19.0,
      "seg_restart": null,
      "seg_idle": null,
      "seg_sum": 19.0,
      "unsplit_residual": 0.0,
      "usgs_cap": null,
      "usgs_cap_period": null,
      "usgs_out": null,
      "url": "https://www.metlengroup.com/what-we-do/metallurgy-sector/aluminium-of-greece/",
      "assets": []
     },
     {
      "country_code": "SK",
      "name": "斯洛伐克",
      "value": 17.5,
      "unit": "万吨/年",
      "period": "2026-11-25",
      "display_period": "2026-11-25（进展）",
      "caliber": "[reg:europe] 建成/批复产能展示原文：17.5｜地区子页：欧洲（含俄罗斯，可比拼接）｜国家汇总（Slovalco，Hydro 55.3% 并表）（斯洛伐克）｜在产说明：首批 7.5 重启推进中（未给精确在产吨数）｜状态：2023-02 电解曾全停；首批 7.5 万吨重启进行中，剩余约 10 万吨条件性待定｜总产能取公司 2026 复产公告一致的 17.5 万吨/年口径（Hydro 2025 年报 p.302 附表列 18.2 万吨，差 0.7 万吨无脚注解释，已在文字并列）；拆为公告明确披露的首批重启 7.5 万吨与剩余约 10.0 万吨（17.5−7.5），两段性质不同：前者重启推进中，后者须 2030 年后框架条件与额外电力合同。｜时点说明：2026-11-25（进展）",
      "source_label": "国家汇总（Slovalco，Hydro 55.3% 并表）",
      "seg_run": null,
      "seg_restart": 7.5,
      "seg_idle": 10.0,
      "seg_sum": 17.5,
      "unsplit_residual": 0.0,
      "usgs_cap": null,
      "usgs_cap_period": null,
      "usgs_out": null,
      "url": "https://www.hydro.com/en/global/media/news/2026/hydro-investor-day-2026/",
      "assets": [
       {
        "code": "SK_SLOVALCO",
        "name_zh": "Slovalco 铝厂",
        "name_en": "Slovalco",
        "operator_label": "Slovalco",
        "power_type": "grid",
        "status": "partial_restart",
        "brief_zh": "斯洛伐克铝厂，首批闲置产能重启投资已启动",
        "ref_cap": 7.5,
        "ref_period": "2026-Q4",
        "url": "https://www.hydro.com/en/global/media/news/2026/slovalco-to-restart-75000-tonnes-of-curtailed-aluminium-capacity-supplying-a-critical-raw-material-for-europe/"
       }
      ]
     },
     {
      "country_code": "SE",
      "name": "瑞典",
      "value": 13.0,
      "unit": "万吨/年",
      "period": "2025-01",
      "display_period": "官网现行产能 / 2025 产量",
      "caliber": "[reg:europe] 建成/批复产能展示原文：13.0（约）｜地区子页：欧洲（含俄罗斯，可比拼接）｜国家汇总（KUBAL，RUSAL 旗下）（瑞典）｜在产说明：在产（2025 原铝产量 10.8 万吨）｜状态：正常在产（瑞典唯一原铝厂；3 万吨在建再生铝重熔设施不计入）｜KUBAL 官网 Quick facts 原文 yearly production capacity is approximately 130,000 tonnes（约 13.0 万吨/年；历史段 14.5 万、RUSAL 页 13.5 万为不同表述已存信源备注）。2025 原铝产量 10.8 万吨（RUSAL 年报 p.45）。虽在欧盟境内生产（计入 IAI Sweden 列），但归属 RUSAL 集团。｜时点说明：官网现行产能 / 2025 产量",
      "source_label": "国家汇总（KUBAL，RUSAL 旗下）",
      "seg_run": 13.0,
      "seg_restart": null,
      "seg_idle": null,
      "seg_sum": 13.0,
      "unsplit_residual": 0.0,
      "usgs_cap": null,
      "usgs_cap_period": null,
      "usgs_out": null,
      "url": "https://kubikenborgaluminium.se/en/about-us",
      "assets": []
     }
    ],
    "coveredCountryCount": 10,
    "usgsAnnual": [
     {
      "comparison_year": "2025",
      "country_code": "RU",
      "name": "俄罗斯",
      "out_value": 390.0,
      "out_is_estimate": 1,
      "out_period": "2025",
      "cap_value": 408.0,
      "cap_period": "2025-12-31",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
     },
     {
      "comparison_year": "2025",
      "country_code": "NO",
      "name": "挪威",
      "out_value": 130.0,
      "out_is_estimate": 1,
      "out_period": "2025",
      "cap_value": 146.0,
      "cap_period": "2025-12-31",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
     },
     {
      "comparison_year": "2025",
      "country_code": "IS",
      "name": "冰岛",
      "out_value": 75.0,
      "out_is_estimate": 1,
      "out_period": "2025",
      "cap_value": 88.0,
      "cap_period": "2025-12-31",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
     }
    ],
    "usgsMybExtra": [],
    "usgsChartMode": "comparison",
    "usgsChartRows": [
     {
      "comparison_year": "2025",
      "country_code": "RU",
      "name": "俄罗斯",
      "out_value": 390.0,
      "out_is_estimate": 1,
      "out_period": "2025",
      "cap_value": 408.0,
      "cap_period": "2025-12-31",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
     },
     {
      "comparison_year": "2025",
      "country_code": "NO",
      "name": "挪威",
      "out_value": 130.0,
      "out_is_estimate": 1,
      "out_period": "2025",
      "cap_value": 146.0,
      "cap_period": "2025-12-31",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
     },
     {
      "comparison_year": "2025",
      "country_code": "IS",
      "name": "冰岛",
      "out_value": 75.0,
      "out_is_estimate": 1,
      "out_period": "2025",
      "cap_value": 88.0,
      "cap_period": "2025-12-31",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
     }
    ],
    "planCountry": [
     {
      "country_code": "RU",
      "name": "俄罗斯",
      "tonnage_kind": "conditional_future",
      "n": 1,
      "sum_value": 53.6
     },
     {
      "country_code": "SK",
      "name": "斯洛伐克",
      "tonnage_kind": "conditional_future",
      "n": 1,
      "sum_value": 10.0
     },
     {
      "country_code": "SK",
      "name": "斯洛伐克",
      "tonnage_kind": "ongoing_nominal",
      "n": 1,
      "sum_value": 7.5
     }
    ],
    "planItems": [
     {
      "id": 1378,
      "tonnage_kind": "conditional_future",
      "value": 53.6,
      "unit": "万吨/年",
      "display_period": "2025-12-31（年报时点）",
      "period": "2025-12-31",
      "item": "Taishet 冶炼厂二期（第二阶段）新建项目",
      "country_name": "俄罗斯",
      "url": "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0429/2026042904292.pdf"
     },
     {
      "id": 1377,
      "tonnage_kind": "conditional_future",
      "value": 10.0,
      "unit": "万吨/年",
      "display_period": "2026-07-01",
      "period": "2026-07-01",
      "item": "Slovalco 剩余闲置产能远期重启",
      "country_name": "斯洛伐克",
      "url": "https://www.hydro.com/en/global/media/news/2026/slovalco-to-restart-75000-tonnes-of-curtailed-aluminium-capacity-supplying-a-critical-raw-material-for-europe/"
     },
     {
      "id": 1376,
      "tonnage_kind": "ongoing_nominal",
      "value": 7.5,
      "unit": "万吨/年",
      "display_period": "2026-07-01 公告（11-25 进展）",
      "period": "2026-07-01",
      "item": "Slovalco 首批 7.5 万吨闲置产能重启（1 亿欧元投资）",
      "country_name": "斯洛伐克",
      "url": "https://www.hydro.com/en/global/media/news/2026/slovalco-to-restart-75000-tonnes-of-curtailed-aluminium-capacity-supplying-a-critical-raw-material-for-europe/"
     }
    ],
    "inShellRefSum": null,
    "impactByKind": [
     {
      "tonnage_kind": "realized_delta",
      "label": "当期已兑现增减（子集）",
      "note": "已核子集小计（万吨/年），非全量净平衡",
      "row_count": 1,
      "sum_value": 8.9,
      "items": [
       {
        "id": 1379,
        "country_name": "—",
        "value": 8.9,
        "unit": "万吨/年",
        "display_period": "2026-04-07 / 2026Q2",
        "period": "2026-Q2",
        "item": "Alcoa 欧洲停产产能恢复（San Ciprián 与 Lista 闲置清零）",
        "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm"
       }
      ]
     },
     {
      "tonnage_kind": "ongoing_nominal",
      "label": "进行中 / 在建名义规模",
      "note": "进行中名义规模，未全部兑现；不与已兑现混加",
      "row_count": 1,
      "sum_value": 7.5,
      "items": [
       {
        "id": 1376,
        "country_name": "斯洛伐克",
        "value": 7.5,
        "unit": "万吨/年",
        "display_period": "2026-07-01 公告（11-25 进展）",
        "period": "2026-07-01",
        "item": "Slovalco 首批 7.5 万吨闲置产能重启（1 亿欧元投资）",
        "url": "https://www.hydro.com/en/global/media/news/2026/slovalco-to-restart-75000-tonnes-of-curtailed-aluminium-capacity-supplying-a-critical-raw-material-for-europe/"
       }
      ]
     },
     {
      "tonnage_kind": "stock_base",
      "label": "存量闲置基数及闲置退出",
      "note": "存量基数或永久退出闲置，不是当期流量",
      "row_count": 1,
      "sum_value": -18.5,
      "items": [
       {
        "id": 1380,
        "country_name": "罗马尼亚",
        "value": -18.5,
        "unit": "万吨/年",
        "display_period": "2026-06-30（期末）",
        "period": "2026-06-30",
        "item": "ALRO Slatina 4/6 电解车间战略停产闲置",
        "url": "https://m.bvb.ro/infocont/infocont26/ALR_20260828152045_Alro-Group-Half-Year-Report-30-June-2026.pdf"
       }
      ]
     },
     {
      "tonnage_kind": "snapshot_shock",
      "label": "时点冲击规模（单列跟踪）",
      "note": "时点冲击名义规模，跟踪恢复、不叠加进子集",
      "row_count": 0,
      "sum_value": null,
      "items": []
     },
     {
      "tonnage_kind": "in_shell",
      "label": "装机内爬坡与项目内置换",
      "note": "已含现有装机或项目内净置换，不外推为新增长",
      "row_count": 0,
      "sum_value": null,
      "items": []
     },
     {
      "tonnage_kind": "conditional_future",
      "label": "远期 / 条件性规划",
      "note": "远期条件性规划，未满足前提不计供给增量",
      "row_count": 2,
      "sum_value": 63.6,
      "items": [
       {
        "id": 1378,
        "country_name": "俄罗斯",
        "value": 53.6,
        "unit": "万吨/年",
        "display_period": "2025-12-31（年报时点）",
        "period": "2025-12-31",
        "item": "Taishet 冶炼厂二期（第二阶段）新建项目",
        "url": "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0429/2026042904292.pdf"
       },
       {
        "id": 1377,
        "country_name": "斯洛伐克",
        "value": 10.0,
        "unit": "万吨/年",
        "display_period": "2026-07-01",
        "period": "2026-07-01",
        "item": "Slovalco 剩余闲置产能远期重启",
        "url": "https://www.hydro.com/en/global/media/news/2026/slovalco-to-restart-75000-tonnes-of-curtailed-aluminium-capacity-supplying-a-critical-raw-material-for-europe/"
       }
      ]
     }
    ],
    "lanes": [
     {
      "key": "policy_regulation",
      "label": "泳道 1 · 政策法规与关税",
      "items": [
       {
        "id": 8,
        "event_key": "SE_cappol:europe:7",
        "category": "policy_regulation",
        "direction": "neutral",
        "start_date": "2025-01-01",
        "end_date": "2025-12-31",
        "date_precision": "year",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "RUSAL Modernisation Project 电解槽环保技改",
        "url": "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0429/2026042904292.pdf",
        "org": "United Company RUSAL, IPJSC（香港交易所披露易）",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 9,
        "event_key": "SE_cappol:europe:8",
        "category": "policy_regulation",
        "direction": "neutral",
        "start_date": "2025-03-19",
        "end_date": "2025-03-19",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "欧委会《欧洲钢铁与金属行动计划》ICC 与能源政策框架",
        "url": "https://single-market-economy.ec.europa.eu/publications/european-steel-and-metals-action-plan_en",
        "org": "欧盟委员会（Directorate-General for Internal Market / Commission Communication）",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 10,
        "event_key": "SE_cappol:europe:9",
        "category": "policy_regulation",
        "direction": "neutral",
        "start_date": "2026-01-01",
        "end_date": "2026-01-01",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "eu",
        "title": "欧盟 CBAM 正式机制生效（间接影响产能经济性）",
        "url": "https://taxation-customs.ec.europa.eu/carbon-border-adjustment-mechanism_en",
        "org": "欧盟委员会 Taxation and Customs Union（DG TAXUD）",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 22,
        "event_key": "SE_event:europe:11",
        "category": "policy_regulation",
        "direction": "neutral",
        "start_date": "2026-01-01",
        "end_date": "2026-01-01",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "eu",
        "title": "CBAM 正式机制生效：铝等六大行业进口纳入证书购买/缴销与报告义务（衔接 EU ETS 免费配额至 2034 逐步退出）",
        "url": "https://taxation-customs.ec.europa.eu/carbon-border-adjustment-mechanism_en",
        "org": "欧盟委员会 Taxation and Customs Union（DG TAXUD）",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 21,
        "event_key": "SE_event:europe:10",
        "category": "policy_regulation",
        "direction": "neutral",
        "start_date": "2026-02-26",
        "end_date": "2026-02-26",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "俄原铝 27.5 万吨过渡配额期届满，进入 5 万吨旧合同尾单豁免期（仅限 2025-02-25 前合同，至 2026-12-31）",
        "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02014R0833-20261127",
        "org": "欧盟理事会 / EUR-Lex（合并文本）",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 6,
        "event_key": "SE_cappol:europe:5",
        "category": "policy_regulation",
        "direction": "neutral",
        "start_date": "2026-07-01",
        "end_date": "2026-09-30",
        "date_precision": "quarter",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "Century Grundartangi 故障减产及恢复近满产",
        "url": "https://www.sec.gov/Archives/edgar/data/949157/000162828026071033/cenx-20260930.htm",
        "org": "Century Aluminum Company（SEC EDGAR）",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 14,
        "event_key": "SE_event:europe:3",
        "category": "policy_regulation",
        "direction": "neutral",
        "start_date": "2026-09-15",
        "end_date": "2026-09-15",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "eu",
        "title": "CBAM 下游商品扩围提案 COM(2025) 989 程序状态仍为 Ongoing（欧洲议会已通过一读修正案立场）",
        "url": "https://eur-lex.europa.eu/legal-content/EN/HIS/?uri=CELEX:52025PC0989",
        "org": "欧洲议会与欧盟理事会（EUR-Lex 立法程序官方记录）",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 12,
        "event_key": "SE_event:europe:1",
        "category": "policy_regulation",
        "direction": "neutral",
        "start_date": "2026-12-18",
        "end_date": "2026-12-18",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "12 月新修 833/2014 条例未改动原铝 3cg/3ch 配额条款；新增对俄出口氧化铝（CN 2818 20 00）季度报告义务（首报 2027-03-19）",
        "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:L_202602846",
        "org": "欧盟理事会（EUR-Lex 官方公报 OJ L）",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 7,
        "event_key": "SE_cappol:europe:6",
        "category": "policy_regulation",
        "direction": "neutral",
        "start_date": "2026-12-25",
        "end_date": "2026-12-25",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "Nadvoitsy（NAZ）电解装置冻结停产",
        "url": "https://rusal.ru/en/about/geography/nadvoitskiy-alyuminievyy-zavod/",
        "org": "RUSAL（公司官网冶炼厂资产介绍页）",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       }
      ]
     },
     {
      "key": "physical_supply",
      "label": "泳道 2 · 物理产能增减与项目",
      "items": [
       {
        "id": 24,
        "event_key": "SE_event:europe:13",
        "category": "physical_supply",
        "direction": "cut",
        "start_date": "2025-03-19",
        "end_date": "2025-03-19",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "《欧洲钢铁与金属行动计划》发布（当时仅 14 个成员国使用间接碳成本补偿；文中援引协会数据称约 50% 原铝产能自 2021 年仍停产）",
        "url": "https://single-market-economy.ec.europa.eu/publications/european-steel-and-metals-action-plan_en",
        "org": "欧盟委员会（Directorate-General for Internal Market / Commission Communication）",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 23,
        "event_key": "SE_event:europe:12",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2025-12-31",
        "end_date": "2025-12-31",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "Taishet 一期 42.85 万吨/年全部电解槽投产并产出商业产品；2025 年产量 39.3 万吨（同比 +36.8%）",
        "url": "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0429/2026042904292.pdf",
        "org": "United Company RUSAL, IPJSC（香港交易所披露易）",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 3,
        "event_key": "SE_cappol:europe:2",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2025-12-31",
        "end_date": "2026-12-25",
        "date_precision": "day",
        "status": "review",
        "origin_country_code": null,
        "affected_country_code": "RU",
        "jurisdiction_scope": "country",
        "title": "Taishet 冶炼厂二期（第二阶段）新建项目",
        "url": "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0429/2026042904292.pdf",
        "org": "United Company RUSAL, IPJSC（香港交易所披露易）",
        "origin_name": null,
        "affected_name": "俄罗斯",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 4,
        "event_key": "SE_cappol:europe:3",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-04-01",
        "end_date": "2026-06-30",
        "date_precision": "quarter",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "Alcoa 欧洲停产产能恢复（San Ciprián 与 Lista 闲置清零）",
        "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm",
        "org": "Alcoa Corporation（SEC EDGAR）",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": 8.9,
        "shock_sum": null
       },
       {
        "id": 19,
        "event_key": "SE_event:europe:8",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-04-07",
        "end_date": "2026-04-07",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "ES",
        "jurisdiction_scope": "country",
        "title": "西班牙 San Ciprián 22.8 万吨/年完成全部重启；叠加挪威 Lista 3.1 万吨线 2026Q2 完成重启",
        "url": "https://news.alcoa.com/press-releases/press-release-details/2026/Alcoa-Corporation-Reports-Second-Quarter-2026-Results/default.aspx",
        "org": "Alcoa Corporation（公司官网新闻中心）",
        "origin_name": null,
        "affected_name": "西班牙",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 5,
        "event_key": "SE_cappol:europe:4",
        "category": "physical_supply",
        "direction": "cut",
        "start_date": "2026-06-30",
        "end_date": "2026-06-30",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "RO",
        "jurisdiction_scope": "country",
        "title": "ALRO Slatina 4/6 电解车间战略停产闲置",
        "url": "https://m.bvb.ro/infocont/infocont26/ALR_20260828152045_Alro-Group-Half-Year-Report-30-June-2026.pdf",
        "org": "ALRO S.A.（布加勒斯特证券交易所 BVB 法定披露）",
        "origin_name": null,
        "affected_name": "罗马尼亚",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 17,
        "event_key": "SE_event:europe:6",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-07-01",
        "end_date": "2026-07-01",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "宣布投资 1 亿欧元重启首批 7.5 万吨/年电解铝产能，签长期 PPA",
        "url": "https://www.hydro.com/en/global/media/news/2026/slovalco-to-restart-75000-tonnes-of-curtailed-aluminium-capacity-supplying-a-critical-raw-material-for-europe/",
        "org": "Norsk Hydro ASA（公司官网新闻稿）",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 20,
        "event_key": "SE_event:europe:9",
        "category": "physical_supply",
        "direction": "cut",
        "start_date": "2026-07-01",
        "end_date": "2026-09-30",
        "date_precision": "quarter",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "IS",
        "jurisdiction_scope": "country",
        "title": "冰岛 Grundartangi（32 万吨/年）恢复至接近满产：2025-10 变压器故障曾减产约三分之二",
        "url": "https://www.sec.gov/Archives/edgar/data/949157/000162828026071033/cenx-20260930.htm",
        "org": "Century Aluminum Company（SEC EDGAR）",
        "origin_name": null,
        "affected_name": "冰岛",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 1,
        "event_key": "SE_cappol:europe:0",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-07-01",
        "end_date": "2026-12-31",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "SK",
        "jurisdiction_scope": "country",
        "title": "Slovalco 首批 7.5 万吨闲置产能重启（1 亿欧元投资）",
        "url": "https://www.hydro.com/en/global/media/news/2026/slovalco-to-restart-75000-tonnes-of-curtailed-aluminium-capacity-supplying-a-critical-raw-material-for-europe/",
        "org": "Norsk Hydro ASA（公司官网新闻稿）",
        "origin_name": null,
        "affected_name": "斯洛伐克",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 2,
        "event_key": "SE_cappol:europe:1",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-07-01",
        "end_date": "2030-12-31",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "SK",
        "jurisdiction_scope": "country",
        "title": "Slovalco 剩余闲置产能远期重启",
        "url": "https://www.hydro.com/en/global/media/news/2026/slovalco-to-restart-75000-tonnes-of-curtailed-aluminium-capacity-supplying-a-critical-raw-material-for-europe/",
        "org": "Norsk Hydro ASA（公司官网新闻稿）",
        "origin_name": null,
        "affected_name": "斯洛伐克",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 15,
        "event_key": "SE_event:europe:4",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-08-28",
        "end_date": "2026-08-28",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "RO",
        "jurisdiction_scope": "country",
        "title": "半年报确认 Slatina 26.5 万吨/年产能中 18.5 万吨持续战略闲置（4/6 电解车间停用）；H1 电解铝产量 3.8814 万吨",
        "url": "https://m.bvb.ro/infocont/infocont26/ALR_20260828152045_Alro-Group-Half-Year-Report-30-June-2026.pdf",
        "org": "ALRO S.A.（布加勒斯特证券交易所 BVB 法定披露）",
        "origin_name": null,
        "affected_name": "罗马尼亚",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 13,
        "event_key": "SE_event:europe:2",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-11-25",
        "end_date": "2026-11-25",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "NO",
        "jurisdiction_scope": "country",
        "title": "确认 Slovalco 重启正在支撑铝产量增长；挪威冶炼厂产量年初至今 +6% 达纪录水平",
        "url": "https://www.hydro.com/en/global/media/news/2026/hydro-investor-day-2026/",
        "org": "Norsk Hydro ASA（公司官网新闻稿）",
        "origin_name": null,
        "affected_name": "挪威",
        "realized_sum": null,
        "shock_sum": null
       }
      ]
     },
     {
      "key": "power_cost",
      "label": "泳道 3 · 电力与成本事件",
      "items": []
     }
    ],
    "ownershipItems": [
     {
      "id": 11,
      "start_date": "2026-12-22",
      "end_date": "2026-12-22",
      "date_precision": "day",
      "title": "Alba 拟收购法国 Aluminium Dunkerque 获欧委会 FSR 审查批准，交易仍未交割",
      "origin_country_code": null,
      "url": "https://www.albasmelter.com/uploads/Disclosure_of_MI_Alba_announces_EU_Regulatory_Clearance_for_Aluminium_Dunkerque_Acquisition__22.12.2026.pdf"
     },
     {
      "id": 16,
      "start_date": "2026-08-19",
      "end_date": "2026-08-19",
      "date_precision": "day",
      "title": "2026H1 集团铝产量 201.0 万吨（+4.5%）；欧洲客户收入占比降至 12%（上年同期 16%）",
      "origin_country_code": null,
      "url": "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0819/2026081900105.pdf"
     },
     {
      "id": 18,
      "start_date": "2026-06-02",
      "end_date": "2026-06-02",
      "date_precision": "day",
      "title": "Alba 签约拟以约 22 亿美元企业价值收购 AIP 旗下 Aluminium Dunkerque（年产约 30 万吨），Bpifrance 拟投 1 亿欧元占 6%",
      "origin_country_code": null,
      "url": "https://www.albasmelter.com/en/article/alba-acquires-aluminium-dunkerque"
     }
    ],
    "timelineSpan": {
     "min": "2025-01-01",
     "max": "2026-12-31"
    },
    "fullSpanMax": "2030-12-31",
    "powerPrices": [
     {
      "id": 1368,
      "label": "德国",
      "country_code": "DE",
      "value": 163.0,
      "unit": "欧元/兆瓦时",
      "period": "2026H1",
      "display_period": "2026 H1",
      "url": "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_pc_205?format=JSON&lang=en&currency=EUR&nrg_cons=MWH_GE150000&lastTimePeriod=4"
     },
     {
      "id": 1369,
      "label": "罗马尼亚",
      "country_code": "RO",
      "value": 157.2,
      "unit": "欧元/兆瓦时",
      "period": "2026H1",
      "display_period": "2026 H1",
      "url": "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_pc_205?format=JSON&lang=en&currency=EUR&nrg_cons=MWH_GE150000&lastTimePeriod=4"
     },
     {
      "id": 1370,
      "label": "意大利",
      "country_code": "IT",
      "value": 141.2,
      "unit": "欧元/兆瓦时",
      "period": "2026H1",
      "display_period": "2026 H1",
      "url": "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_pc_205?format=JSON&lang=en&currency=EUR&nrg_cons=MWH_GE150000&lastTimePeriod=4"
     },
     {
      "id": 1371,
      "label": "欧盟 EU27 均值",
      "country_code": null,
      "value": 135.1,
      "unit": "欧元/兆瓦时",
      "period": "2026H1",
      "display_period": "2026 H1",
      "url": "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_pc_205?format=JSON&lang=en&currency=EUR&nrg_cons=MWH_GE150000&lastTimePeriod=4"
     },
     {
      "id": 1372,
      "label": "荷兰",
      "country_code": "NL",
      "value": 128.0,
      "unit": "欧元/兆瓦时",
      "period": "2026H1",
      "display_period": "2026 H1",
      "url": "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_pc_205?format=JSON&lang=en&currency=EUR&nrg_cons=MWH_GE150000&lastTimePeriod=4"
     },
     {
      "id": 1373,
      "label": "西班牙",
      "country_code": "ES",
      "value": 94.0,
      "unit": "欧元/兆瓦时",
      "period": "2026H1",
      "display_period": "2026 H1",
      "url": "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_pc_205?format=JSON&lang=en&currency=EUR&nrg_cons=MWH_GE150000&lastTimePeriod=4"
     },
     {
      "id": 1374,
      "label": "法国",
      "country_code": "FR",
      "value": 84.7,
      "unit": "欧元/兆瓦时",
      "period": "2026H1",
      "display_period": "2026 H1",
      "url": "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_pc_205?format=JSON&lang=en&currency=EUR&nrg_cons=MWH_GE150000&lastTimePeriod=4"
     },
     {
      "id": 1375,
      "label": "挪威",
      "country_code": "NO",
      "value": 62.7,
      "unit": "欧元/兆瓦时",
      "period": "2026H1",
      "display_period": "2026 H1",
      "url": "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_pc_205?format=JSON&lang=en&currency=EUR&nrg_cons=MWH_GE150000&lastTimePeriod=4"
     }
    ],
    "powerMix": [
     {
      "power_type": "grid",
      "n": 3
     },
     {
      "power_type": "hydro",
      "n": 1
     }
    ],
    "sourceCards": [
     {
      "id": 43,
      "org": "Eurostat（欧盟统计局）",
      "title": "Electricity prices for non-household consumers - half-yearly data（数据集 nrg_pc_205，非居民大工业 band IG：年用电 ≥150,000 MWh）",
      "pub_date": "数据更新至 2026-10-19（最新期 2026-S1）",
      "url": "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_pc_205?format=JSON&lang=en&currency=EUR&nrg_cons=MWH_GE150000&lastTimePeriod=4",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 8,
      "excerpts": [
       {
        "locator": "信源台账已核要点（europe）",
        "quote": "band IG（≥150,000 MWh/年）含税与征费电价 I_TAX（EUR/kWh）：EU-27 2024-S2=0.1449、2025-S1=0.1373、2025-S2=0.1336、2026-S1=0.1351；不含税费 X_TAX 2026-S1=0.1022。\n2026-S1 含税 I_TAX（X_TAX）：德国 0.1630（0.1113）、法国 0.0847（0.0705）、西班牙 0.0940（0.0752）、意大利 0.1412（0.1306）、罗马尼亚 0.1572（0.1197）、荷兰 0.1280（0.1012）。"
       }
      ]
     },
     {
      "id": 42,
      "org": "美国地质调查局（USGS）",
      "title": "Mineral Commodity Summaries 2026 — Aluminum（MCS 2026 铝分册）",
      "pub_date": "2026-02-06",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 7,
      "excerpts": [
       {
        "locator": "信源台账已核要点（europe）",
        "quote": "World Smelter Production and Capacity 表单位 thousand metric tons（千吨），含 2024/2025e 产量与 2024/2025e 年末产能（Yearend capacity），e=Estimated：\n俄罗斯：产量 2024=3,880 kt（388.0 万吨）、2025e=3,900 kt（390.0 万吨）；年末产能 2024=4,080 kt、2025e=4,080 kt（408.0 万吨/年）。\n挪威：产量 2024=e1,300 kt、2025e=1,300 kt（130.0 万吨）；年末产能 2024=1,460 kt、2025e=1,460 kt（146.0 万吨/年）。\n冰岛：产量 2024=742 kt（74.2 万吨）、2025e=750 kt（75.0 万吨）；年末产能 2024=880 kt、2025e=880 kt（88.0 万吨/年）。\n其他国家合并进 Other countries（2025e 产量 7,000 kt、年末产能 11,000 kt，为全球剩余所有国家合计，绝不能当作欧洲合计）。\n正文：西班牙 San Ciprian 228,000 t/yr 冶炼厂在 2022 年停产后重启，预计 2026 年中满产（此为 USGS 2026 年 2 月撰稿时点表述；最新完成日期以 Alcoa Q2/Q3 披露 2026-04-07 为准）。\n美国 232 关税（官方美国政府概述）：2025 年 3 月 25% 并取消国别豁免；2025 年 6 月多数国家升至 50%，英国维持 25%；8 月新增 400 余个衍生品税号（仅铝含量部分征税）。\n版本核对（官方出版页 https://pubs.usgs.gov/publication/mcs2026）：Edition 记录 v1.0 2026-02 / v1.1 2026-03 / v1.2 2026-04 / v1.3 2026-05；官方目录中 mcs2026-aluminum.pdf Last modified 为 2026-02-05 18:48。\n原表 World Smelter Production and Capacity 脚注说明修订机制：Production in 2024 for Malaysia was revised significantly based on company and Government reports（证明即便上一年 2024 数也仍在修订）。"
       }
      ]
     },
     {
      "id": 48,
      "org": "United Company RUSAL, IPJSC（香港交易所披露易）",
      "title": "Consolidated Report 2025（RUSAL 2025 全年年报完整版）",
      "pub_date": "2026-04-29（港交所披露易披露日期）",
      "url": "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0429/2026042904292.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 5,
      "excerpts": [
       {
        "locator": "信源台账已核要点（europe）",
        "quote": "p.24（印刷页 p.45）分厂产量表（千吨 kt，2025 对 2024）：Bratsk 939/1,002；Krasnoyarsk 959/1,015；Sayanogorsk 521/531；Novokuznetsk 184/196；Irkutsk 402/423；Khakas 288/307；Taishet 393/288；Kandalaksha 54/54；Volgograd 69/68；Nadvoitsy 两年栏位空白；KUBAL（瑞典）108/109；集团合计 3,918 / 3,992 kt（−1.9%）。\n俄境内并表 9 厂 2025 产量加总 = 3,809 kt = 380.9 万吨（本库加总），加 KUBAL 108 kt 后为 3,917 kt（与总计 3,918 kt 差 1 kt 为四舍五入残差），故总计 3,918 kt 不含 BEMO 合营 BoAZ。\np.23（印刷页 p.43）：Taishet 一期年产能 428.5 kt（42.85 万吨），352 台 RA-400 电解槽（440 kA）；截至 2025 年末一期全部电解槽已投产、产出商业产品；二期规划年产 536 kt（53.6 万吨，352 台 RA-550、550 kA），仅在作出正面建设决策后实施。\np.23（印刷页 p.42–43）：Boguchany（BoAZ）一期产能 298 kt（29.8 万吨），两期总设计接近 60 万吨/年；2025 年生产铝及合金 294.265 kt（29.4265 万吨，同比少 6.96 kt）。\n子公司与合营附表：BEMO project（BOGES/BALP）持股比例 50%（与 RusHydro 合营），按权益法/合营口径处理，故 BoAZ 不并入集团 391.8 万吨表。\nNadvoitsy（NAZ）段落：厂区进行算力设备项目（安装 9,551 台计算设备、10 MW 变电站投运、65 MW Mining Hotel 在建），与官网「plant is currently frozen」一致。"
       }
      ]
     },
     {
      "id": 51,
      "org": "ALRO S.A.（布加勒斯特证券交易所 BVB 法定披露）",
      "title": "ALRO Group Half-Year Report for 30 June 2026（2026 半年报，英文版自罗马尼亚约束性原文翻译）",
      "pub_date": "2026-08-28",
      "url": "https://m.bvb.ro/infocont/infocont26/ALR_20260828152045_Alro-Group-Half-Year-Report-30-June-2026.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 5,
      "excerpts": [
       {
        "locator": "信源台账已核要点（europe）",
        "quote": "产能表（Capacities @ 30 June 2026，报告印刷页 12）：Slatina Smelting and Casting 265,000 tpa of electrolytic aluminium (4 of 6 potrooms currently idle)（电解铝 26.5 万吨/年，6 个电解车间中 4 个目前停产）；另列再生铝 124,000 tpa、原生铸造铝 313,000 tpa（均非电解产能）。\n正文：电解铝产能 265,000 tpa，其中 185,000 tpa（18.5 万吨）自 2022 年起按战略决策停产闲置（idle）→ 在产电解产能约 8.0 万吨/年（本库按 26.5−18.5 计算）。\n正文生产段：electrolytic aluminium production（电解铝产量）H1 2026 = 38,814 吨（3.8814 万吨），上年同期 H1 2025 = 35,033 吨（3.5033 万吨）。\n同报告另有回收废料产铝 51,740 吨（H1 2026，上年 54,945 吨）。Tulcea 氧化铝精炼厂 600,000 tpa 暂时停产（上游，非电解产能）。"
       }
      ]
     },
     {
      "id": 54,
      "org": "Norsk Hydro ASA（公司官网新闻稿）",
      "title": "Slovalco to restart 75,000 tonnes of curtailed aluminium capacity, supplying a critical raw material for Europe",
      "pub_date": "2026-07-01",
      "url": "https://www.hydro.com/en/global/media/news/2026/slovalco-to-restart-75000-tonnes-of-curtailed-aluminium-capacity-supplying-a-critical-raw-material-for-europe/",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 5,
      "excerpts": [
       {
        "locator": "信源台账已核要点（europe）",
        "quote": "Hydro 持股 55.3%、Penta Investments Group 持股 44.7%；2022 年 8 月决定停产削减。\n协议重启首段 75,000 吨/年，新闻稿明确写总年产能 175,000 吨（17.5 万吨）；投资 1 亿欧元，预计 2026Q4 开始产铝。\n重启条件：与斯洛伐克政府达成长期框架条件（含 ETS 间接碳成本补偿 ICC）并与 Vodohospodárska výstavba, š.p. 签长期商业 PPA；重启取决于欧委会批准更新后的斯洛伐克 ICC 补偿方案。\n剩余 100,000 吨（10 万吨/年）重启取决于 2030 年后的框架条件和额外电力合同。"
       }
      ]
     },
     {
      "id": 45,
      "org": "Alcoa Corporation（SEC EDGAR）",
      "title": "Alcoa Corporation Form 10-Q for quarterly period ended September 30, 2026（Note C AliGroup Acquisition）",
      "pub_date": "2026-10-29",
      "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 3,
      "excerpts": [
       {
        "locator": "信源台账已核要点（europe）",
        "quote": "冶炼厂 Capacity / Curtailed 表（单位 kmt）：2026-09-30 与 2026-06-30 欧洲四厂 Curtailed 均为 0（—），即 Fjarðaál 351、Lista 95、Mosjøen 200、San Ciprián 228 全部在产（合计 874 kmt）。\n2025-09-30 对照：San Ciprián Curtailed 163 kmt（在产仅 65 kmt）、Lista Curtailed 10 kmt。\n脚注 4：Lista 3.1 万吨（31 kmt）产线重启于 2026Q2 完成；脚注 5：San Ciprián 因 2025 年 4 月西班牙大停电暂停后于 2025Q3 恢复重启，最终于 2026-04-07 完成重启。\nNote C：2026-07-01 可转债转换后持股升至 90.78%，2026-08-01 收购 Trento EQT 剩余股权，San Ciprián 成为 Alcoa 100% 持有。"
       }
      ]
     },
     {
      "id": 47,
      "org": "Century Aluminum Company（SEC EDGAR）",
      "title": "Form 10-Q for quarterly period ended September 30, 2026（Grundartangi Equipment Failure）",
      "pub_date": "2026Q3 季报（对应期末 2026-09-30）",
      "url": "https://www.sec.gov/Archives/edgar/data/949157/000162828026071033/cenx-20260930.htm",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（europe）",
        "quote": "2025 年 10 月 Grundartangi 变压器单元故障导致两条产线之一临时停产，冶炼厂产量暂时减少约三分之二。\n2026-09-30 止的三个月（2026Q3）内，Grundartangi 产量已恢复至接近满产（returned to near full production），另一条产线不受影响保持满产；保险回收截至 2026-09-30 已达 101.6 百万美元。"
       }
      ]
     },
     {
      "id": 55,
      "org": "Norsk Hydro ASA（公司官网新闻稿）",
      "title": "Hydro Investor Day 2026: Defining the future of aluminium, turning leadership into growth",
      "pub_date": "2026-11-25",
      "url": "https://www.hydro.com/en/global/media/news/2026/hydro-investor-day-2026/",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（europe）",
        "quote": "最新 2026-11-25 表述：挪威冶炼厂产量年初至今（YTD）增长 6% 并达纪录水平；The Slovalco restart and the Qatalum ramp up to around 70 percent of capacity, are supporting higher aluminium production throughout the global portfolio（Slovalco 重启已在支撑铝产量增长）。"
       }
      ]
     },
     {
      "id": 63,
      "org": "Aluminium Bahrain B.S.C.（Alba 官网）",
      "title": "Bahrain's Alba Acquires Aluminium Dunkerque, the EU's Largest Aluminium Smelter, for USD 2.2 Billion",
      "pub_date": "2026-06-02",
      "url": "https://www.albasmelter.com/en/article/alba-acquires-aluminium-dunkerque",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（europe）",
        "quote": "交易估值约 22 亿美元（企业价值口径，现金支付、银团全额包销融资），交割时 Alba 收购 100% 股权。\n现股东（current owners）：American Industrial Partners（AIP）——因此该厂不在 Alcoa 10-K/10-Q 冶炼厂产能表中（Alcoa 全球 11 家电解厂清单已无 Dunkerque）。\nBpifrance 拟资本投资 1 亿欧元，对应交割后 6% 股权（须满足常规审批）。\n产能/产出表述：Located in Loon-Plage in the Dunkerque region, the smelter produces approximately 300,000 tonnes of aluminium annually（欧盟最大原铝厂）。"
       }
      ]
     },
     {
      "id": 67,
      "org": "欧盟委员会 Taxation and Customs Union（DG TAXUD）",
      "title": "Carbon Border Adjustment Mechanism (CBAM) 官方专题页",
      "pub_date": "官网现行页（2026 年页面标注更新于 2026-07-27，本次 2026-12-25 核对）",
      "url": "https://taxation-customs.ec.europa.eu/carbon-border-adjustment-mechanism_en",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（europe）",
        "quote": "CBAM applies in its definitive regime from 1 January 2026：正式期自 2026-01-01 起适用，包含进口商授权、报告、购买与缴销对应进口货物隐含排放的 CBAM 证书义务。\n覆盖六大行业：水泥、钢铁、铝（aluminium）、化肥、电力、氢。"
       }
      ]
     },
     {
      "id": 69,
      "org": "欧盟委员会（Directorate-General for Internal Market / Commission Communication）",
      "title": "A European Steel and Metals Action Plan — COM(2025) 125 final",
      "pub_date": "2025-03-19",
      "url": "https://single-market-economy.ec.europa.eu/publications/european-steel-and-metals-action-plan_en",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（europe）",
        "quote": "政策框架（官方文件本身为 primary）：六大支柱包括可负担清洁能源、防止碳泄漏（2026 起 CBAM 财务义务与 EU ETS 免费配额至 2034 逐步退出挂钩）、保护欧洲工业产能（贸易救济、反规避、“melted and poured”原产地追溯评估）、循环利用、工业岗位与低碳脱碳项目投资去风险。\n间接碳成本补偿现状（p.5）：State Aid Guidelines for ETS indirect cost compensation 覆盖部分钢与金属行业，当时只有 14 个成员国使用该机制。\n铝行业政策表述（p.9–10）：铝生产商过去十年失去大量市场份额，“around 50% of primary production capacity remains curtailed since 2021”；欧委会称已开始收集证据准备在收到充分论证请求后立即发起铝保障措施调查；美国 25% 铝关税（2025-03-12 起）带来贸易转移风险。"
       }
      ]
     },
     {
      "id": 50,
      "org": "United Company RUSAL, IPJSC（香港交易所披露易法定公告）",
      "title": "INTERIM RESULTS ANNOUNCEMENT FOR THE SIX MONTHS ENDED 30 JUNE 2026",
      "pub_date": "2026-08-19",
      "url": "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0819/2026081900105.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（europe）",
        "quote": "2026 上半年 RUSAL 生产铝 2.010 百万吨（201.0 万吨），同比 1H 2025 的 1.924 百万吨（192.4 万吨）增长 4.5%。\n收入地区分布（Interim Report）：1H 2026 欧洲客户收入 983 百万美元、占总收入 8,338 百万美元的 12%（1H 2025 为 1,251 百万美元、7,520 百万美元的 16%）。\n生产设施进展：克拉斯诺亚尔斯克冶炼厂现代电解生产新设施及脱硫厂继续建设；Bratsk 第 14 套高效干法气体净化系统投运；Irkutsk 第 6 套气体净化装置投运。"
       }
      ]
     },
     {
      "id": 52,
      "org": "Aluminium Bahrain B.S.C.（致巴林交易所的重大事项披露）",
      "title": "Disclosure of Material Information — Alba announces EU Regulatory Clearance for Aluminium Dunkerque Acquisition",
      "pub_date": "2026-12-22",
      "url": "https://www.albasmelter.com/uploads/Disclosure_of_MI_Alba_announces_EU_Regulatory_Clearance_for_Aluminium_Dunkerque_Acquisition__22.12.2026.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（europe）",
        "quote": "原文：Aluminium Bahrain B.S.C. (\"Alba\") announces that its proposed acquisition of Aluminium Dunkerque has received clearance from the European Commission under the European Union's Foreign Subsidies Regulation.\n原文续：Alba will continue to progress the remaining steps towards completion of the transaction —— 说明 FSR 已获批但交易尚未完成交割。"
       }
      ]
     },
     {
      "id": 53,
      "org": "Norsk Hydro ASA（公司官网年报）",
      "title": "Integrated Annual Report 2025（p.302 Production capacity: Hydro Aluminium Metal 附表）",
      "pub_date": "2026（2025 财年年报）",
      "url": "https://www.hydro.com/globalassets/06-investors/reports-and-presentations/annual-report/ar-2025/integrated-annual-report-2025.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（europe）",
        "quote": "第 302 页表头：Electrolysis capacity (kmt) | Casthouse capacity (kmt) | Primary aluminium production (kmt) | Casthouse production (kmt)。脚注 1：部分持股公司产能与产量按 Hydro 比例份额列示，但 Slovalco 与 Albras 的产量和财务全额并表。\n挪威电解产能（万吨/年）/ 2025 原铝产量（万吨）：Karmøy 27.2 / 23.4；Årdal 20.5 / 20.5；Sunndal 42.9 / 42.1；Høyanger 7.0 / 6.7；Husnes 19.8 / 16.1；Technology 行 1.5 / 1.1。五厂加 Technology 行电解产能合计 118.9 万吨/年，2025 原铝产量合计 109.9 万吨（本库按表内列加总）。\nSlovalco（斯洛伐克）：表内电解产能 182 kt（18.2 万吨）并标上标 3，原铝产量列显示 -（0，2024 年亦已全停），铸造产量列 41 kt（4.1 万吨）；脚注 2：2022 年 8 月电解减产至 5%，2023 年 2 月完全关闭，铸造车间继续以较低产能运行。\nHøyanger 行特性注明 One recycler，属再生铝+原铝复合基地，表中 7.0 万吨为其中 Electrolysis capacity 列，勿把 15.6 万吨 Casthouse capacity 当原铝产能。"
       }
      ]
     },
     {
      "id": 56,
      "org": "Alcoa Corporation（公司官网新闻中心）",
      "title": "Alcoa Corporation Reports Second Quarter 2026 Results",
      "pub_date": "2026-07-16",
      "url": "https://news.alcoa.com/press-releases/press-release-details/2026/Alcoa-Corporation-Reports-Second-Quarter-2026-Results/default.aspx",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（europe）",
        "quote": "明确 San Ciprián 冶炼厂复产于 2026-04-07 完成；Lista（挪威）产能重启在 2026Q2 完成（原铝分部产量环比 +5% 至 636 kt 的主要驱动之一）。\n2026-05-11 宣布对挪威 Mosjøen 冶炼厂投资 6,500 万美元扩建铸造能力（加入再生铝成分铸造），预计 2028 年分阶段投产爬坡——属铸造/再生品质改造，非电解原铝新增产能。"
       }
      ]
     },
     {
      "id": 57,
      "org": "TRIMET Aluminium SE / TÜV NORD CERT（TRIMET 官网公开证书审核报告）",
      "title": "ASI Certification Performance Standard — TRIMET Aluminium SE (Primary)，Certificate No. 272",
      "pub_date": "2026-04-14（发证）；扩项审核 2026-05-18 至 2026-06-03",
      "url": "https://www.trimet.eu/fileadmin/downloads/de/zertifikate/TRIMET_ASI_CERTIFICATION_PERFORMANCE_STANDARD.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（europe）",
        "quote": "Essen：电解装置批复年产能 approved annual capacity 180,000 公吨原生金属（18.0 万吨），铸造总批复产能 31.5 万吨（勿混入）。\nHamburg：报告原文 Hamburg produces 135,000 tonnes annually（13.5 万吨/年）。\nVoerde：approved annual capacity 95,000 公吨原生金属（9.5 万吨/年）。\n2026 年扩项审核范围明确包含 Essen（另于 2025-11 再认证审核）、Hamburg 与 Voerde 的液态铝/sows 生产与 Aluminium Smelting 活动，表明 2026 年审核时三处电解厂处于在产运营状态。"
       }
      ]
     },
     {
      "id": 60,
      "org": "Kubikenborg Aluminium AB（KUBAL 官网）",
      "title": "About KUBAL — Quick facts 与历史沿革（瑞典唯一原铝生产商）",
      "pub_date": "持续更新（2026-12-25 核对）",
      "url": "https://kubikenborgaluminium.se/en/about-us",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（europe）",
        "quote": "Quick facts 原文：130 000 — Production capacity — KUBAL's yearly production capacity is approximately 130,000 tonnes。\n历史段（2008–2010 改造）写 capacity increases to around 145,000 tonnes；RUSAL 官网地理页写 135,000 t。主列取 Quick facts 现行约 13.0 万吨并并列差异。\nKUBAL 为 RUSAL 旗下（2007 年收购），瑞典唯一原铝生产商。\n2025–2027 在建重熔设施（new remelting facility）年产约 30,000 吨再生铝，属再生铝产能而非原铝新增。"
       }
      ]
     },
     {
      "id": 61,
      "org": "METLEN Energy & Metals（公司官网）",
      "title": "Aluminium of Greece（金属板块工厂页）",
      "pub_date": "官网现行页面（2026-12-25 检索核对）",
      "url": "https://www.metlengroup.com/what-we-do/metallurgy-sector/aluminium-of-greece/",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（europe）",
        "quote": "公司页面写 annual production capacity that exceeds 190,000 tons of aluminium and 865,000 tons of alumina（铝年产能超过 19 万吨、氧化铝 86.5 万吨）。"
       }
      ]
     },
     {
      "id": 62,
      "org": "METLEN Energy & Metals PLC（公司官网业绩公告 PDF）",
      "title": "Nine Months 2026 Trading Update（截至 2026-09-30 九个月交易更新）",
      "pub_date": "2026-11-05（按公司官方 Financial Calendar 9M 2026 发布日）",
      "url": "https://www.metlengroup.com/media/ghfdmqcf/metlen-trading-update-9m-2026_eng.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（europe）",
        "quote": "Total Production Volumes (ktons) 表：Primary Aluminium 9M 2026 = 135，9M 2025 = 134，同比 0%；Recycled Aluminium 9M 2026 = 44（9M 2025 = 41，+7%）；Total Aluminium Production = 178（175，+2%）；Alumina = 647（641，+1%）。\n即希腊原铝产量 2026 年 1—9 月为 13.5 万吨（替代早先只能引用的 2025Q1 4.5 万吨旧时点）。"
       }
      ]
     },
     {
      "id": 64,
      "org": "RUSAL（公司官网冶炼厂资产介绍页）",
      "title": "Nadvoitsy Aluminium Smelter（NAZ） 官网产能与状态页",
      "pub_date": "官网现行页（2026-12-25 核对）",
      "url": "https://rusal.ru/en/about/geography/nadvoitskiy-alyuminievyy-zavod/",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（europe）",
        "quote": "Capacity 栏原文：The plant is currently frozen and the facility hosts \"Russian Radiator\" Plant (a joint venture of RUSAL) —— 装置冻结，未给产能吨数\n2025 年对应实际产量取自 RUSAL 2025 年报 p.45（印刷页）分厂表，两者分列在网页不同栏位。"
       }
      ]
     },
     {
      "id": 65,
      "org": "欧盟理事会 / EUR-Lex（合并文本）",
      "title": "Consolidated TEXT: 32014R0833 — Regulation (EU) No 833/2014（2026-11-27 合并版，036.001）",
      "pub_date": "2026-11-27（合并文本日期）",
      "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02014R0833-20261127",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（europe）",
        "quote": "3ch 原文在 2026-11-27 合并版中保持：from 26 February 2026 until 31 December 2026 of contracts concluded before 25 February 2025... not exceeding 50 000 metric tonnes。"
       }
      ]
     },
     {
      "id": 66,
      "org": "欧盟理事会（EUR-Lex 官方公报 OJ L）",
      "title": "Council Regulation (EU) 2026/2846 of 17 December 2026 amending Regulation (EU) No 833/2014",
      "pub_date": "2026-12-17",
      "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:L_202602846",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（europe）",
        "quote": "全文 0 次出现 3ch、3cg、7601：该 12 月新条例未修改对俄原铝配额条款，5 万吨旧合同尾单豁免仍按原文于 2026-12-31 到期。\nArt 2 生效条款：公布后次日生效（官方公报日期 17.12.2026，生效及条目适用日 18.12.2026）。\nArt 1 第 (5) 项修订 Article 3k 下新增第 8 款：对向俄罗斯出售/供应/转让/出口氧化铝（CN 2818 20 00）且受俄方直接或间接拥有或控制的相关法人设定季度报告义务（重量/毛重、价值、原产地、提单等），首次报告不晚于 19 March 2027，此后每季度报告。\n注：该新条款属报告/信息报送机制而非新设进口禁令；序言 (10) 中把 Decision 编号误印为 2026/1849，正文及他处均为 Decision (CFSP) 2026/2847。"
       }
      ]
     },
     {
      "id": 68,
      "org": "欧洲议会与欧盟理事会（EUR-Lex 立法程序官方记录）",
      "title": "Procedure 2025/0419/COD — COM(2025) 989 CBAM 下游商品扩围与反规避措施立法提案程序状态",
      "pub_date": "提案 2025-12-17；程序页 2026-12-25 核对显示 Ongoing",
      "url": "https://eur-lex.europa.eu/legal-content/EN/HIS/?uri=CELEX:52025PC0989",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（europe）",
        "quote": "程序状态明确显示 Ongoing（进行中），普通立法程序 COD 一读阶段：欧洲议会于 2026-09-15 作出修正案决定（EP decision on amendments to the legislative proposal），尚未完成最终颁布。\nCOM(2025) 989 提案原文（CELEX:52025PC0989，https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:52025PC0989）Article 2 相关说明：向下游商品扩围等措施拟自 2028-01-01 起适用（拟自 2028 年 1 月 1 日起把 CBAM 范围扩展至选定的钢和铝密集型下游产品，如部分机械设备/金属制品 CN 税号）。"
       }
      ]
     },
     {
      "id": 170,
      "org": "European Aluminium（由欧委会 COM(2025) 125 文件转引）",
      "title": "自 2021 年起约 50% 原铝产能仍停产比例（欧委会《欧洲钢铁与金属行动计划》p.9/p.3 援引协会数据）",
      "pub_date": "2025-03-19",
      "url": "https://single-market-economy.ec.europa.eu/publications/european-steel-and-metals-action-plan_en",
      "tier": "secondary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（europe）",
        "quote": "政策框架（官方文件本身为 primary）：六大支柱包括可负担清洁能源、防止碳泄漏（2026 起 CBAM 财务义务与 EU ETS 免费配额至 2034 逐步退出挂钩）、保护欧洲工业产能（贸易救济、反规避、“melted and poured”原产地追溯评估）、循环利用、工业岗位与低碳脱碳项目投资去风险。\n间接碳成本补偿现状（p.5）：State Aid Guidelines for ETS indirect cost compensation 覆盖部分钢与金属行业，当时只有 14 个成员国使用该机制。\n铝行业政策表述（p.9–10）：铝生产商过去十年失去大量市场份额，“around 50% of primary production capacity remains curtailed since 2021”；欧委会称已开始收集证据准备在收到充分论证请求后立即发起铝保障措施调查；美国 25% 铝关税（2025-03-12 起）带来贸易转移风险。"
       }
      ]
     }
    ]
   },
   "monthlyNote": "月份（2025 年各月 → 2026 年各月；来源：IAI 官方月度导出）"
  },
  "gcc": {
   "name": "GCC 海湾六国",
   "iaiCol": "Gulf Cooperation Council",
   "metricId": "os.supply.output.gcc",
   "lead": "海湾政治六国中实际有原铝冶炼的是阿联酋、巴林、沙特、卡塔尔、阿曼五国（科威特无原铝厂，IAI 的 GCC 产量列也恰好只含这五国）。2026 年 3 月地区冲突与海峡航运受阻冲击阿联酋、巴林、卡塔尔冶炼厂，沙特与阿曼保持正常生产；二、三季度海湾产量深跌后自低点逐月恢复。以下全部按国家整合，只用官方统计与公司一手披露（核对日 2026-12-25）。",
   "texts": {
    "sec1Title": "现有产能 · 按国家整合",
    "sec1Lead": "按五个有原铝冶炼的海湾国家汇总建成/名义产能（科威特无原铝厂），色段区分「在产产线」与「减产/停产恢复中产线」的名义规模，不再逐厂铺表。",
    "capChartTitle": "海湾五国现有原铝产能结构（建成 / 名义口径汇总，万吨/年）",
    "capChartSub": "单位：万吨/年；色段按产线状态归属并加总等于该国建成口径（各段内含爬坡比例，详见下方图例与口径框）",
    "sec2Lead": "左图为 IAI 官方 GCC 列 2025-01 至 2026-11 月度产量与同比（与库内 v_os_iai_monthly 同源）；右图为 USGS MCS 2026 同表国家年末产能与 2025e 产量对照（单列情况与口径见下方说明）。",
    "monthlyTitle": "IAI 海湾 GCC 原铝月度产量（2025-01—2026-11）",
    "usgsTitle": "外部官方锚点（USGS）：海湾两国年末产能 vs 2025e 产量",
    "sec3Title": "复产规划、恢复进度与事件时间线",
    "sec3Lead": "左图比较复产/恢复事项的名义规模与条件性技改上限；右图并列三项公司官方披露的运行/恢复比例（统计定义不同，不可混读）。下方影响表把正、负产能影响单列以便按性质小计。",
    "planTitle": "复产恢复与潜在技改规模分级（万吨/年）",
    "planSub": "本图列示 4 个规模项（150、64.8、30.84、6.7 万吨/年，单位口径见图内标签），颜色对应推进确定性见色块图例；未投产规划不计入在产供给",
    "powerTitle": "海湾冶炼厂官方恢复 / 运行进度对照（%）",
    "powerSub": "EGA Al Taweelah 电解槽重启比例 75%｜Qatalum 装置产能运行比例 70%｜Alba 2026 年 1—9 月产量同比保留水平 59%（各条统计定义不同，不可平均）",
    "monthlySub": "柱：月产量（万吨，左轴）；折线：当月同比（%，右轴）；最新 2026-11 为 36.8 万吨（同比 -27.6%）"
   },
   "boxTitles": {
    "powerCaliber": "恢复进度图口径要点与海湾能源成本注脚"
   },
   "capSegments": [
    {
     "k": "capRun",
     "color": "#0d9488",
     "label": "在产产线（未停产，部分含爬坡负荷）"
    },
    {
     "k": "capRestart",
     "color": "#0284c7",
     "label": "减产/停产恢复中产线（按产线名义规模归段）"
    }
   ],
   "capAxisNote": "国家建成 / 名义原铝产能（万吨/年；蓝段内已恢复多少见各公司官方比例披露）",
   "planLegend": [
    {
     "color": "#0284c7",
     "label": "进行中复产（条长为整线/整厂名义规模）"
    },
    {
     "color": "#d97706",
     "label": "条件性恢复或技改（上限/折算，未兑现）"
    }
   ],
   "planAxisNote": "涉及名义规模或公告上限（万吨/年）：蓝段非剩余未恢复吨数，黄段不计入当前供给",
   "progressAxisNote": "官方披露比例（%）：槽台数比例、装置负荷比例、产量保留比例定义不同",
   "tableCols": {
    "tblPlanCap": [
     "项目 / 事项",
     "国家",
     "规模说明",
     "目标投产 / 恢复时点",
     "当前进展状态",
     "来源"
    ]
   },
   "capPolicyNoteText": "加总说明：数字列单元格只放纯数字（万吨/年），可直接复制进 Excel 求和；正数为新增/增产方向，负数为减产/停产方向，无数值行显示「—」且不参与加总。4 个分组性质与时间口径完全不同（3 月冲击时点规模 ≠ 年末存量；条件性规划 ≠ 进行中复产），底部只按组小计，不提供跨组净合计；SQL 同源核对可用 SELECT period_type, SUM(value) FROM datapoint WHERE metric_id='os.supply.region.capImpact' AND caliber LIKE '[reg:gcc]%' GROUP BY period_type。",
   "kpis": [
    {
     "label": "IAI GCC 产量（2026 年 1—11 月）",
     "value": "393.2",
     "unit": "万吨",
     "sub": "同比 -30.3%（上年同期 563.8 万吨）；2025 全年 615.9 万吨；2026-11 单月 36.8 万吨，约为 1 月的 73.7%",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/"
    },
    {
     "label": "EGA Al Taweelah 电解槽重启",
     "value": "75",
     "unit": "%（987 / 1,262 台）",
     "sub": "2026-12-01 公告，Potline 1 全部完成；公司指引 2027Q1 完成全部槽重启（槽数≠产量恢复率）",
     "url": "https://media.ega.ae/egas-al-taweelah-smelter-restoration-reaches-75-per-cent-with--potline-1-first-to-be-fully-restarted/"
    },
    {
     "label": "Qatalum 装置产能运行水平",
     "value": "约 70",
     "unit": "%",
     "sub": "Hydro 2026-11-25 投资者日披露；3 月曾维持约 60%；原铝铭牌 64.8 万吨/年",
     "url": "https://www.hydro.com/en/global/media/news/2026/hydro-investor-day-2026/"
    },
    {
     "label": "Ma’aden 原铝产量（2026 Q3）",
     "value": "25.0",
     "unit": "万吨",
     "sub": "250 kmt，同比 +2%、环比 +3%；全年 95—102 万吨产量指引维持不变、趋上半区",
     "url": "https://www.maaden.com/news-insights/latest-news/maaden-releases-third-quarter-2026-results"
    }
   ],
   "monthly": [
    {
     "period": "2025-01",
     "v": 52.7,
     "yoy": -2.6
    },
    {
     "period": "2025-02",
     "v": 47.3,
     "yoy": -6.7
    },
    {
     "period": "2025-03",
     "v": 52.3,
     "yoy": -2.6
    },
    {
     "period": "2025-04",
     "v": 50.5,
     "yoy": -2.7
    },
    {
     "period": "2025-05",
     "v": 52.2,
     "yoy": -2.4
    },
    {
     "period": "2025-06",
     "v": 50.7,
     "yoy": -1.9
    },
    {
     "period": "2025-07",
     "v": 52.3,
     "yoy": -1.9
    },
    {
     "period": "2025-08",
     "v": 52.1,
     "yoy": -2.6
    },
    {
     "period": "2025-09",
     "v": 50.6,
     "yoy": -2.5
    },
    {
     "period": "2025-10",
     "v": 52.3,
     "yoy": -3.3
    },
    {
     "period": "2025-11",
     "v": 50.8,
     "yoy": -2.7
    },
    {
     "period": "2025-12",
     "v": 52.1,
     "yoy": -3.5
    },
    {
     "period": "2026-01",
     "v": 49.9,
     "yoy": -5.3
    },
    {
     "period": "2026-02",
     "v": 46.9,
     "yoy": -0.8
    },
    {
     "period": "2026-03",
     "v": 46.5,
     "yoy": -11.1
    },
    {
     "period": "2026-04",
     "v": 27.4,
     "yoy": -45.7
    },
    {
     "period": "2026-05",
     "v": 28.1,
     "yoy": -46.2
    },
    {
     "period": "2026-06",
     "v": 27.6,
     "yoy": -45.6
    },
    {
     "period": "2026-07",
     "v": 30.5,
     "yoy": -41.7
    },
    {
     "period": "2026-08",
     "v": 31.8,
     "yoy": -39.0
    },
    {
     "period": "2026-09",
     "v": 32.5,
     "yoy": -35.8
    },
    {
     "period": "2026-10",
     "v": 35.2,
     "yoy": -32.7
    },
    {
     "period": "2026-11",
     "v": 36.8,
     "yoy": -27.6
    }
   ],
   "monthlyNote": "月份（2025 年各月 → 2026 年各月；来源：IAI 官方月度导出）",
   "usgsCompare": [
    {
     "country": "巴林",
     "out": 160.0,
     "cap": 162.0,
     "note": "USGS MCS 2026 p.2：2025 年末产能 1,620 kt、2025e 产量 1,600 kt"
    },
    {
     "country": "阿联酋",
     "out": 270.0,
     "cap": 279.0,
     "note": "USGS MCS 2026 p.2：2025 年末产能 2,790 kt、2025e 产量 2,700 kt"
    }
   ],
   "usgsAxisNote": "USGS MCS 2026 同一表国家口径（e 为估计值、三位有效数字舍入）",
   "capByCountry": true,
   "curCap": [
    {
     "country": "阿联酋",
     "company": "EGA：Jebel Ali（约 100 万吨/年）＋ Al Taweelah（约 150 万吨/年）",
     "operating": "Jebel Ali 全期未中断在产；Al Taweelah 复产爬坡中（电解槽已重启 987/1,262 台，约 75%）",
     "built": "约 250",
     "builtNum": 250.0,
     "capRun": 100.0,
     "capRestart": 150.0,
     "status": "一厂正常运营、一厂事故后恢复爬坡",
     "caliber": "EGA 官网两厂运营页铭牌 ~1m + ~1.5m tonnes/year（相加为约数 ~250，非精确测量值；USGS 阿联酋年末产能对照为 279）。色段按产线状态归属：绿段 100 为 Jebel Ali 铭牌，蓝段 150 为 Al Taweelah 整厂铭牌（其内部 75% 槽数已重启，不能将 150 全部当成未恢复产能，也不能当成已达产量）。",
     "asof": "2026-12-01 复产公告 / 2026-12-25 核读",
     "url": "https://www.ega.ae/en/about-us/operations/al-taweelah"
    },
    {
     "country": "巴林",
     "company": "Alba（巴林铝业，L1–L6 共 6 条电解线）",
     "operating": "L4–6 在产（L4 向满产爬坡中）；L1–3 自 3-15 受控停产后分阶段恢复，未公布恢复比例吨数",
     "built": "162.3",
     "builtNum": 162.3,
     "capRun": 131.46,
     "capRestart": 30.84,
     "status": "L1–3 受影响，L4–6 在产但含负荷调整与爬坡",
     "caliber": "官方 3-15 公告明确给出 Alba 总生产产能 1,623,000 MT/年（162.3 万吨/年）及 L1–3 合计占比 19%，折算 L1–3 = 162.3×19% = 30.837（取 30.84）万吨/年画蓝段；其余 L4–6 折算 131.46 万吨/年画绿段（在产产线口径，但官方 Q2/Q3 说明存在原料约束下的负荷调整且 L4 尚在爬坡，故绿段不代表全部满负荷）。USGS 年末产能对照 162.0 万吨/年。",
     "asof": "2026-03-15 停产公告 + 2026-11-10 Q3 进展",
     "url": "https://www.albasmelter.com/en/article/alba-initiates-a-controlled-and-safe-shutdown-of-reduction-lines-1-2-and-3"
    },
    {
     "country": "沙特",
     "company": "Ma’aden Aluminium Company（MAC，拉斯海尔，2 条电解系列）",
     "operating": "正常运营、接近满负荷（2026 年 Q1/Q2/Q3 原铝产量 24.8 / 24.2 / 25.0 万吨，全年指引趋上半区）",
     "built": "78.0",
     "builtNum": 78.0,
     "capRun": 78.0,
     "capRestart": 0.0,
     "status": "正常运营",
     "caliber": "Ma’aden 官网铝业务页明确写 MAC 冶炼厂 the smelter produces 780,000 tonnes of primary aluminium annually（78.0 万吨/年原铝）；页面顶部另提 over 1 million tons of premium-grade aluminum 为含下游加工/更高口径铝产品总量表述，本页产能统一取原铝冶炼 78.0 万吨/年。USGS 未在 MCS 2026 单列沙特（并入 Other countries）。",
     "asof": "2026-11-09 Q3 业绩公告 / 2026-12-25 核读",
     "url": "https://www.maaden.com/en/business/aluminium"
    },
    {
     "country": "卡塔尔",
     "company": "Qatalum（Hydro 与 QAMCO 各持股 50% 的合资产能 100% 口径）",
     "operating": "全厂减产运行中：官方披露产能运行约 70%（3 月曾维持约 60%），满产时点未公布",
     "built": "64.8",
     "builtNum": 64.8,
     "capRun": 0.0,
     "capRestart": 64.8,
     "status": "整厂处于减产爬坡状态（蓝段 64.8 为整厂铭牌，非零产量）",
     "caliber": "Hydro 3-12 公告：Qatalum 原铝 nameplate capacity 648,000 metric tonnes（64.8 万吨/年，铸造产能 68.7 万吨/年不计入电解产能）。因整厂统一在约 70% 负荷下运行，把整厂 64.8 归入蓝段，表示「处于减产状态的装置名义规模」，不是说 64.8 全部停产。蓝段内含约 70% 负荷。产能按 100% 厂口径，不乘 50% 股权比例。",
     "asof": "2026-11-25 Hydro 投资者日 / 铭牌见 3-12 公告",
     "url": "https://www.hydro.com/en/global/media/news/2026/qatalum-maintaining-scaled-down-aluminium-production/"
    },
    {
     "country": "阿曼",
     "company": "Sohar Aluminium（OQ 40% / TAQA 40% / Rio Tinto 20%）",
     "operating": "正常运营；官网当前 About Us 表述年产能超过 40 万吨（early design 口径 39.5 万吨/年）",
     "built": "39.5",
     "builtNum": 39.5,
     "capRun": 39.5,
     "capRestart": 0.0,
     "status": "正常运营（安培电流提升与回收料利用后高于初始设计）",
     "caliber": "设计产能 39.5 万吨/年（Sohar 官网业务介绍与历史披露设计值 395,000 吨/年），Facilities 页写运行电流高于 395 kA、年产超过 39.5 万吨高纯铝；当前 About Us 页写 annual production capacity of more than 400,000 tonnes（>40 万吨/年），大事记记载 2024 年成品突破 40 万吨。图中柱长按可精确加总的设计基数 39.5 画，右标签与口径框同时给出 >40 的当前官方表述；USGS 未单列阿曼。",
     "asof": "2026-12-25 官网核读",
     "url": "https://www.sohar-aluminium.com/About-us"
    }
   ],
   "capCaliber": [
    "为什么按「产线状态」而不是「实时在产吨数」分段：海湾企业 2026 年只披露槽数重启比例或装置负荷比例，很少直接给当前在产产能吨数。为保证各国色段加总严格等于国家建成/名义产能，本图统一规定：正常运营的产线按铭牌入绿段；减产、停产或恢复爬坡中的产线按「产线名义规模」入蓝段。所以蓝段长度不是「闲置吨数」，也不代表整段已恢复满产。",
    "各国蓝段内部的真实恢复水平：阿联酋蓝段 150 是 Al Taweelah 整厂铭牌，内部电解槽已重启约 75%（987/1,262 台，非产量比例）；巴林蓝段 30.84 是按官方 162.3×19% 折算的 L1–3 规模，官方 Q3 称正逐步恢复产能但未给恢复吨数，绿段 131.46 为 L4–6 在产线折算（L4 仍在爬坡）；卡塔尔蓝段 64.8 为整厂铭牌，当前装置负荷约 70%（折算负荷约 45.4 万吨/年）。",
    "国家加总与口径边界：五国柱长简单相加为约 594.6 万吨/年（250+162.3+78+64.8+39.5），仅作量级概念——其中阿联酋是官网约数相加（USGS 年末产能口径为 279），巴林 162.3 是官方总生产产能口径（超设计铭牌运行），阿曼取设计基数 39.5（当前官网写 >40）。以上全部是电解原铝产能，未计入氧化铝、铸造/轧制、再生铝厂或海外资产（如 EGA 在美国规划的项目）。",
    "科威特与 IAI 区域名：IAI 原铝产量统计页 Includes 表明确列出 Gulf Cooperation Council 包含 Bahrain、Oman、Qatar、Saudi Arabia、United Arab Emirates 五国；科威特虽是海合会成员，但无原铝电解冶炼厂，不在 IAI 产量列，也不计入上方国家产能加总。"
   ],
   "curOut": [
    {
     "metric": "IAI GCC 区域年度产量（五国口径）",
     "country": "GCC 海湾六国",
     "period": "2025",
     "pkey": "2025",
     "ptype": "年度(月加总)",
     "value": "615.9",
     "num": 615.9,
     "unit": "万吨",
     "caliber": "IAI GCC 列 2025 年 12 个月官方月度值加总（6,159 kt ÷10）＝615.9 万吨，同比 -2.9%；由 SQL 视图 v_os_iai_period 实时给出，与海外总览页同源。",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "_src": "v_os_iai_period"
    },
    {
     "metric": "IAI GCC 区域累计产量（五国口径）",
     "country": "GCC 海湾六国",
     "period": "2026 年 1—11 月",
     "pkey": "2026-01/2026-11",
     "ptype": "累计(月加总)",
     "value": "393.2",
     "num": 393.2,
     "unit": "万吨",
     "caliber": "IAI GCC 列 2026 年 1—11 月官方月度值累计（3,932 kt ÷10）＝393.2 万吨；上年同期 563.8 万吨，同比 -30.26%。与海外总览页 1—11 月区域列同一 SQL 序列。",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "_src": "v_os_iai_period"
    },
    {
     "metric": "IAI GCC 区域月度产量",
     "country": "GCC 海湾六国",
     "period": "2026-11",
     "pkey": "2026-11",
     "ptype": "月度",
     "value": "36.8",
     "num": 36.8,
     "unit": "万吨",
     "caliber": "IAI GCC 列 2026-11 单月官方值（368 kt ÷10）＝36.8 万吨，当月同比 -27.6%；与月度柱线图最后一根柱同源。",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "_src": "v_os_iai_monthly"
    },
    {
     "metric": "EGA Al Taweelah 厂铸金属产量",
     "period": "2025",
     "value": "160.0",
     "num": 160.0,
     "pkey": "2025",
     "ptype": "年度",
     "unit": "万吨",
     "caliber": "EGA 2026-03-28 官方公告：Al Taweelah smelter produced 1.6 million tonnes of cast metal in 2025。铸金属为成品口径（含合金添加等，非 IAI 严格原铝定义），仅作单厂量级参考，不与 IAI 列相加。",
     "url": "https://media.ega.ae/ega-al-taweelah-site-at-kezad-sustains-significant-damage"
    },
    {
     "metric": "EGA 集团铸金属总产量（含海外与再生厂）",
     "period": "2026 年 1—9 月",
     "value": "137.6",
     "num": 137.6,
     "pkey": "2026-01至09",
     "ptype": "累计(前三季度)",
     "unit": "万吨",
     "caliber": "EGA 2026-11-12 公告 9M 2026 cast metal production 1,376 kt（9M 2025 为 2,126 kt，同比 −35%）；官方脚注明确含全球原铝与再生铝厂全部成品，非纯海湾原铝；Jebel Ali 与国际再生厂全期生产未中断。",
     "url": "https://media.ega.ae/ega-lifts-margin-to-30-per-cent-with-al-taweelah-restoration-on-track-and-global-growth-gathering-pace/"
    },
    {
     "metric": "Alba 净成品产量（2025 全年）",
     "period": "2025",
     "value": "162.3139",
     "num": 162.3139,
     "pkey": "2025",
     "ptype": "年度",
     "unit": "万吨",
     "caliber": "Alba 官网及 FY2025 业绩公告：Net Finished Production 1,623,139 MT（2024 为 1,622,261 MT，+0.05%）；净成品产量含铸造成品损耗口径差异，与 IAI 原铝出铝量口径不同。",
     "url": "https://www.albasmelter.com/en/article/alba-discloses-its-financial-results-for-the-fourth-quarter-and-12-months-of-2025"
    },
    {
     "metric": "Alba 净成品产量（减产最深单季）",
     "period": "2026 Q2",
     "value": "15.5469",
     "num": 15.5469,
     "pkey": "2026-Q2",
     "ptype": "季度",
     "unit": "万吨",
     "caliber": "Alba Q2/H1 2026 官方公告：Q2 Net Finished Production 155,469 MT（同比 −61%）。说明冲击不止于占 19% 的 L1–3：公司官方确认 Q2 还因原料可获得性约束主动下调了整体生产水平。",
     "url": "https://www.albasmelter.com/en/article/alba-discloses-its-financial-results-for-the-second-quarter-and-h1-of-2026"
    },
    {
     "metric": "Alba 净成品产量（前三季度累计）",
     "period": "2026 年 1—9 月",
     "value": "70.9395",
     "num": 70.9395,
     "pkey": "2026-01至09",
     "ptype": "累计(前三季度)",
     "unit": "万吨",
     "caliber": "Alba Q3 2026 官方新闻稿：9M Net Finished Production 709,395 MT（同比 −41%），同期销量 800,792 MT（−33%）；官方注明 Q3 生产稳定性改善、正逐步恢复产能，L4 向满产推进。",
     "url": "https://www.albasmelter.com/uploads/Disclosure_of_MI_Alba_Reports_its_Financial_Results_for_the_Third_Quarter_of_2026_10.11.2026_1.pdf"
    },
    {
     "metric": "Ma’aden 原铝产量（Q3 单季）",
     "period": "2026 Q3",
     "value": "25.0",
     "num": 25.0,
     "pkey": "2026-Q3",
     "ptype": "季度",
     "unit": "万吨",
     "caliber": "Ma’aden Q3 2026 官方业绩报告 Aluminum production volume 250 kmt（Q3 2025 为 246 kmt，同比 +2%；Q2 2026 为 242 kmt，环比 +3%）。沙特冶炼厂未受本轮海湾减产冲击。",
     "url": "https://www.maaden.com/news-insights/latest-news/maaden-releases-third-quarter-2026-results"
    },
    {
     "metric": "Ma’aden 原铝产量（前三季度加总）",
     "period": "2026 年 1—9 月",
     "value": "74.0",
     "num": 74.0,
     "pkey": "2026-01至09",
     "ptype": "累计(前三季加总)",
     "unit": "万吨",
     "caliber": "本库按 Ma’aden 官方季报单季值加总：Q1 248 kmt（Q2 公告表）+ Q2 242 kmt + Q3 250 kmt（Q3 公告表）= 740 kmt ÷10 = 74.0 万吨；非公司直接列印的累计数，公式透明可复算。",
     "url": "https://www.maaden.com/news-insights/latest-news/maaden-releases-third-quarter-2026-results"
    },
    {
     "metric": "Qatalum 原铝产量（Hydro 50% 权益口径）",
     "period": "2025",
     "value": "32.4",
     "num": 32.4,
     "pkey": "2025-50pct",
     "ptype": "年度(50%权益)",
     "unit": "万吨（50%权益）",
     "caliber": "Hydro Q3 2026 季报 p.12 Qatalum (50 percent) 表 Year 2025：Primary aluminium production 324 kmt 为 Hydro 50% 权益份额原值；未做翻倍改写。若按合资厂 100% 物理量折算需 ×2（约 64.8 万吨），切勿与 IAI 其他 100% 口径直接混加。",
     "url": "https://www.hydro.com/globalassets/06-investors/reports-and-presentations/quarterly-reports/2026/q3u7ns/third-quarter-report-2026.pdf"
    },
    {
     "metric": "Qatalum 原铝产量（Hydro 50% 权益口径）",
     "period": "2026 年 1—9 月",
     "value": "16.3",
     "num": 16.3,
     "pkey": "2026-01至09-50pct",
     "ptype": "累计前三季(50%权益)",
     "unit": "万吨（50%权益）",
     "caliber": "Hydro Q3 2026 季报 p.12：First 9 months 2026 为 163 kmt（2025 同期 242 kmt，本库算同比 −32.6%）；其中 Q3 单季 44 kmt（2025 同期 82 kmt，官方同比 −46%），反映减产最深期落在二、三季度。",
     "url": "https://www.hydro.com/globalassets/06-investors/reports-and-presentations/quarterly-reports/2026/q3u7ns/third-quarter-report-2026.pdf"
    },
    {
     "metric": "Sohar Aluminium 成品铝产量（官方里程碑下限）",
     "period": "2024",
     "value": ">40.0",
     "num": 40.0,
     "pkey": "2024",
     "ptype": "年度(下限)",
     "unit": "万吨",
     "caliber": "Sohar 官网 About Us 大事记明确记载 2024 年 Crossing 400,000 Tonnes for the finished products（成品首次突破 40 万吨）；num=40 仅为突破门槛下限而非精确产量，因此不参与任何加总。2026 年阿曼工厂正常运营未披露减产。",
     "url": "https://www.sohar-aluminium.com/About-us"
    }
   ],
   "outCaliber": [
    "IAI 官方月度序列（GCC 列）由 SQL 规则视图直接供给：GCC 液态原铝，单位 kt ÷10 换算万吨。2025 全年 615.9 万吨（2024 全年 634.6 万吨，同比 -2.9%）；2026 年 1—11 月累计 393.2 万吨，上年同期 563.8 万吨，同比 -30.26%；2026-11 单月 36.8 万吨，当月同比 -27.60%。与海外总览页及库内 v_os_iai_* 视图同一序列。",
    "同比来源：IAI 网页/导出提供的是月度绝对值序列，本页 2025 和 2026 年全部 23 个月的同比均由本库按 IAI 官方 CSV 同月原始 kt 值逐一计算（一位小数）。2025 年各月同比已小幅为负（−6.7% 至 −1.9%），全年 615.9 万吨较 2024 年 634.6 万吨下降 2.9%。",
    "产量不能跨企业口径相加：EGA 公布的是铸金属总产量（全球原铝与再生铝厂全部成品，含海外和再生料），Alba 是净成品产量（Net Finished Production），Qatalum 表内是 Hydro 50% 权益份额（未翻倍），Ma’aden 是原铝产量 kmt。上表各行只用于分别对照趋势，严禁把企业行加总后与 IAI GCC 区域列对账。",
    "恢复节奏判断：IAI GCC 月产从 1 月 49.9 万吨降至 4 月低点 27.4 万吨（同比 −45.7%），随后 5—11 月连续回升至 36.8 万吨；但 11 月同比仍为 −27.6%、绝对量只有 1 月的 73.7%，说明海湾供给恢复明显滞后于槽数重启比例（75%）等宣传指标。"
   ],
   "usgsCaliber": [
    "为什么用 USGS（美国地质调查局）的数据：具体编制机构是 USGS 下属 National Minerals Information Center（NMIC），其 Mineral Commodity Summaries（MCS）是公开免费（CC0）、独立编制的全球国别矿产产能与产量统计（DOI 10.3133/mcs2026）。IAI 免费公开序列只有产量、没有分国年末产能，所以引入 USGS 作为国家层面的独立产能交叉锚点；月度最新产量与冶炼厂动态仍以 IAI 和公司公告为主。",
    "2025 已结束为什么还写 2025e：e = Estimated（估计值）。MCS 2026 初版于 2026-02-06 发布（撰稿数据截止在 2025 年底至 2026 年初），各国 2025 全年最终核实年报尚未收齐，USGS 专家据已报告月份/企业季报估算全年并按三位有效数字舍入（所以出现 1,600、2,700 这类整数，而 Alba 公司实际公布为 1,623,139 MT）。USGS 后续会修订，原表脚注就写明 2024 年马来西亚产量与多国产能已因新报告修订；当前铝分册文件日期仍为 2026-02-05，未在 v1.1—v1.3 全册修订中改动。",
    "为什么海湾只画了巴林和阿联酋两根国家组：核对 USGS MCS 2026 铝分册 p.2「World Smelter Production and Capacity」原表，海湾国家中只有 Bahrain（年末产能 1,620 kt、2025e 产量 1,600 kt）和 United Arab Emirates（年末产能 2,790 kt、2025e 产量 2,700 kt）被单独列行；阿曼、卡塔尔、沙特以及科威特均未单列，被并入 Other countries（产量 6,680/7,000 kt，年末产能 10,500/11,000 kt）。Other countries 还包含世界其他几十个国家，绝不能拆算给海湾三国。",
    "USGS 与公司口径的差异怎么看：巴林 USGS 年末产能 162 万吨/年与 Alba 官方 1,623,000 MT/年基本一致，USGS 2025e 产量 160 万吨与公司实际净成品 162.31 万吨的差异来自估计时点与三位有效数字舍入；阿联酋 USGS 年末产能 279 万吨/年高于 EGA 官网 ~1m + ~1.5m 约数相加的 ~250（官网对两厂各自取约数、且铭牌/技术能力口径不同），2025e 产量 270 万吨则低于 EGA 全球铸金属 284 万吨（因后者含海外与再生铝厂成品）。"
   ],
   "planBars": [
    {
     "label": "Al Taweelah 整厂复产",
     "v": 150,
     "kind": "ongoing",
     "tag": "槽数75%",
     "note": "整厂铭牌约 150 万吨/年；截至 2026-12-01 已重启 987/1,262 台电解槽（75%，含 Potline 1 全部 404 台），公司指引 2027Q1 完成全部槽重启。条长 150 为整厂名义规模，非剩余未恢复吨数。",
     "url": "https://media.ega.ae/egas-al-taweelah-smelter-restoration-reaches-75-per-cent-with--potline-1-first-to-be-fully-restarted/"
    },
    {
     "label": "Qatalum 恢复满产",
     "v": 64.8,
     "kind": "ongoing",
     "tag": "运行约70%",
     "note": "原铝铭牌 64.8 万吨/年；2026-11-25 Hydro 投资者日披露爬坡至约 70% 产能（3 月曾维持约 60%），满产恢复时点未公布。条长为整厂名义规模。",
     "url": "https://www.hydro.com/en/global/media/news/2026/hydro-investor-day-2026/"
    },
    {
     "label": "Alba L1–3 产能恢复",
     "v": 30.84,
     "kind": "cond",
     "tag": "19%折算",
     "note": "L1–3 占 Alba 官方总产能 162.3 万吨/年的 19%（折算 30.84 万吨/年）。Q3 官方称正逐步恢复此前受控调整的产能，但未公布 L1–3 已恢复比例与全面恢复日期，归条件性/未兑现。",
     "url": "https://www.albasmelter.com/uploads/Disclosure_of_MI_Alba_Reports_its_Financial_Results_for_the_Third_Quarter_of_2026_10.11.2026_1.pdf"
    },
    {
     "label": "EGA E40 技改潜力",
     "v": 6.7,
     "kind": "cond",
     "tag": "上限·试点",
     "note": "EGA 2026-11-12 公告：新 E40 技术正在 13 台槽试点；若成功推广至 808 台 DX 槽，可在现有电力供应下增加 52 台槽、最多提升 up to 67 ktpa（6.7 万吨/年）热金属产量（约为 EGA 原铝产能 2.5%）。属条件性技改上限。",
     "url": "https://media.ega.ae/ega-lifts-margin-to-30-per-cent-with-al-taweelah-restoration-on-track-and-global-growth-gathering-pace/"
    }
   ],
   "planCap": [
    {
     "project": "EGA Al Taweelah 电解槽全部重启恢复（存量复产）",
     "country": "阿联酋",
     "addition": "整厂名义约 150 万吨/年（已重启 987 台，尚余 275 台槽）",
     "start": "2027Q1 完成全部槽重启（公司指引）",
     "status": "进行中：已重启 75%（2026-12-01）",
     "addNum": 150.0,
     "pkey": "2027-Q1",
     "caliber": "此处 addNum=150 仅记录存量复产涉及的整厂名义规模，用于跟踪供给弹性规模，不是净新增产能、也不是剩余未恢复吨数（剩余槽对应吨数官方未披露）。",
     "url": "https://media.ega.ae/egas-al-taweelah-smelter-restoration-reaches-75-per-cent-with--potline-1-first-to-be-fully-restarted/"
    },
    {
     "project": "Qatalum 装置负荷恢复至满产（存量复产）",
     "country": "卡塔尔",
     "addition": "整厂名义 64.8 万吨/年（当前运行约 70%）",
     "start": "未公布满产恢复时点",
     "status": "进行中：约 70% 负荷运行（2026-11-25）",
     "addNum": 64.8,
     "pkey": "Qatalum-unspecified",
     "caliber": "addNum=64.8 为存量复产涉及的整厂铭牌规模，非净新增、非剩余未达产吨数；当前官方负荷约 70%（按铭牌折算对应约 45.4 万吨/年负荷）。",
     "url": "https://www.hydro.com/en/global/media/news/2026/hydro-investor-day-2026/"
    },
    {
     "project": "EGA E40 技术升级推广（条件性技改上限）",
     "country": "阿联酋",
     "addition": "最多 +6.7 万吨/年热金属（up to 67 ktpa，试点成功后推广）",
     "start": "未公布推广投产时点（现为 13 台槽试点）",
     "status": "条件性潜力，未规模推广",
     "addNum": 6.7,
     "pkey": "E40-cond",
     "caliber": "官方原文为 if successful 推广至 808 台 DX 槽可增加 52 台槽、up to 67 ktpa 热金属产量，属远期技术潜力上限而非已批准在建产能；计划产能指标据此保留一条真实新增吨数记录并标明条件性。",
     "url": "https://media.ega.ae/ega-lifts-margin-to-30-per-cent-with-al-taweelah-restoration-on-track-and-global-growth-gathering-pace/"
    },
    {
     "project": "Alba L1–3 分阶段恢复与 L4 满产爬坡（存量恢复）",
     "country": "巴林",
     "addition": "L1–3 受影响规模按 19% 折算约 30.84 万吨/年（剩余未恢复吨数未披露）",
     "start": "未公布全面恢复日期",
     "status": "进行中/条件未明：Q3 逐步恢复、L4 爬坡",
     "addNum": null,
     "pkey": "Alba-L1-3-recovery",
     "caliber": "官方未披露 L1–3 当前剩余未恢复精确吨数，为避免与第 1—3 行重复折算口径混淆，本行 addNum 设为空（在库中以定性记录保存完整信息）。",
     "url": "https://www.albasmelter.com/uploads/Disclosure_of_MI_Alba_Reports_its_Financial_Results_for_the_Third_Quarter_of_2026_10.11.2026_1.pdf"
    }
   ],
   "progressBars": [
    {
     "label": "Al Taweelah 槽数重启",
     "short": "EGA Al Taweelah 电解槽重启比例",
     "legend": "Al Taweelah 电解槽重启比例",
     "v": 75.0,
     "color": "#0284c7",
     "tag": "987/1,262 台",
     "period": "2026-12-01",
     "org": "EGA",
     "note": "官方披露已重启约 987 台、占 1,262 台约 75%，Potline 1 全部 404 台完成；热金属产量随槽重启增加，但公司并未说产量恢复率也是 75%。",
     "url": "https://media.ega.ae/egas-al-taweelah-smelter-restoration-reaches-75-per-cent-with--potline-1-first-to-be-fully-restarted/"
    },
    {
     "label": "Qatalum 产能运行",
     "short": "Qatalum 装置产能运行比例",
     "legend": "Qatalum 装置产能运行比例",
     "v": 70.0,
     "color": "#0d9488",
     "tag": "11-25 投资者日",
     "period": "2026-11-25",
     "org": "Norsk Hydro",
     "note": "Hydro 投资者日原文 The Qatalum ramp up to around 70 percent of capacity；按 64.8 万吨/年铭牌折算对应约 45.4 万吨/年装置负荷。",
     "url": "https://www.hydro.com/en/global/media/news/2026/hydro-investor-day-2026/"
    },
    {
     "label": "Alba 9M 产量保留",
     "short": "Alba 2026 年 1—9 月产量同比保留水平",
     "legend": "Alba 9M 产量保留比例（100−41）",
     "v": 59.0,
     "color": "#d97706",
     "tag": "9M同比−41%",
     "period": "2026-11-10",
     "org": "Alba",
     "note": "官方披露 9M 2026 净成品产量 709,395 MT、同比 −41%，即相当于上年同期的 59%（100%−41%=59%）；这是前三季度产量比值，不是年末装置产能运行率（Q3 官方称正在恢复）。",
     "url": "https://www.albasmelter.com/uploads/Disclosure_of_MI_Alba_Reports_its_Financial_Results_for_the_Third_Quarter_of_2026_10.11.2026_1.pdf"
    }
   ],
   "powerPrices": [],
   "powerCaliber": [
    "为什么海湾这格不画 Eurostat 电价而画官方恢复比例：Eurostat 非居民工业电价只覆盖欧洲，海湾没有同档位公开连续电价库（海湾铝厂普遍配套自备燃气电厂并签长期气价合同），硬凑电价反而误导。此处利用同一面板展示市场最关心的「减产后恢复了多少」。",
    "三根条各自怎么读（三者不可横向比大小或求均值）：① 75% 是 Al Taweelah 电解槽「台数」重启比例（987/1,262 台，2026-12-01），电解槽单槽产能相近但重启先后与爬坡状态不同，官方仅称 hot metal production is increasing in line with cell restart progress；② 约 70% 是 Qatalum 全厂「装置产能负荷」比例（2026-11-25 Hydro 投资者日）；③ 59% 是 Alba 前三季度「净成品产量保留比例」（官方同比 −41% 的补数，反映 Q2 深跌累积，而非 11 月当月在产负荷）。",
    "成本与气价注脚：Alba 官方季报披露 2026 年 1 月 1 日至 12 月 31 日适用天然气价为 US$4.5/MMBTU（Q1/Q3 运营指标固定值），这是理解海湾冶炼能源成本与本次减产的锚点——本次海湾减产主因是地缘冲突、供气与海峡航运中断及氧化铝/原料物流受限，而非欧洲式电价高企导致的经济性停产。"
   ],
   "planCaliber": [
    "复产规模与「净新增产能」严格区分：本图蓝段（Al Taweelah 150、Qatalum 64.8）是把现有装置恢复满产的「涉及名义规模」，只是把本来属于海湾的产量找回来，不是世界新增产能。图中条长取整线名义规模便于横向看量级，实际未恢复缺口要结合右图负荷/槽数比例看。若误把蓝段或黄段直接当成全球新增供给加总，会严重高估 2027 年供给增量。",
    "条件性项目不入当前供给：Alba L1–3 恢复（30.84 万吨折算规模）未公布完成时点；EGA E40 的 +6.7 万吨/年热金属潜力有前提条件（if successful，试点成功并推广到 808 台槽），且「up to 67 ktpa」是上限值，并非确定增量。两者均未兑现。",
    "并购 ≠ 新增海湾产能：Alba 收购法国 Aluminium Dunkerque（欧洲冶炼厂）虽于 2026-06-02 宣布签约、2026-12-22 公告获欧盟监管批准，但标的工厂在法国，且交易只是股东变更；不会给海湾地区增加一吨物理电解产能，故不画入 GCC 产能与规划图（欧洲子页亦已注明并购不等于欧洲新增产能）。",
    "下方新增「规划建设或减少产能影响表」：把 3 月减产冲击基数、条件性新增规划、进行中复产与替换项目分组登记，精确吨数（含由官方总量×官方比例明确折算的数）单列成纯数字列并标注公式，底部按组给算术小计；未给精确吨数的行留「—」绝不按 0 充数。"
   ],
   "planOut": [
    {
     "org": "Ma’aden（公司全年产量指引）",
     "horizon": "2026",
     "value": "95.0—102.0",
     "unit": "万吨（原铝年产量指引）",
     "assumption": "2026-11-09 Q3 业绩公告维持 950—1,020 kmt 全年产量指引不变，并预计全年产量趋该区间上半区；这是年度产量指引（吨），不是产能（吨/年），不能与产能影响列混加。",
     "url": "https://www.maaden.com/news-insights/latest-news/maaden-releases-third-quarter-2026-results"
    },
    {
     "org": "EGA（公司复产展望）",
     "horizon": "2027Q1",
     "value": "完成全部电解槽重启并恢复至事故前产量水平",
     "unit": "参照：Al Taweelah 2025 年铸金属 160 万吨",
     "assumption": "2026-12-01 公告 EGA expects to complete the restart of all the Al Taweelah reduction cells during Q1 2027；H1/9M 公告预计热金属产量在 2027Q1 达到事故前水平。属公司前瞻性展望，非本库估算，亦不保证兑现。",
     "url": "https://media.ega.ae/egas-al-taweelah-smelter-restoration-reaches-75-per-cent-with--potline-1-first-to-be-fully-restarted/"
    }
   ],
   "planOutNote": "仅收录公司官方产量指引与复产展望（计划口径，与已实现产量分开；不引入券商预测）。",
   "capPolicy": [
    {
     "date": "2026-03-15",
     "pkey": "2026-03-15",
     "group": "3月减产冲击时点规模",
     "item": "Alba 启动 Reduction Lines 1, 2 and 3 受控安全停产",
     "capNum": -30.84,
     "valueText": "-30.84",
     "condition": "负数=减产/停产方向：官方披露 L1–3 合计占总生产产能 1,623,000 MT/年（162.3 万吨/年）的 19%，按 162.3×19%=30.837 取两位小数 30.84 折算。注意这是 3 月冲击时点受影响产能规模，不是 12 月末仍未恢复量（Q3 官方称已逐步恢复）。",
     "org": "Alba（巴林铝业官网公告）",
     "url": "https://www.albasmelter.com/en/article/alba-initiates-a-controlled-and-safe-shutdown-of-reduction-lines-1-2-and-3"
    },
    {
     "date": "2026-03-28",
     "pkey": "2026-03-28",
     "group": "3月减产冲击时点规模",
     "item": "EGA Al Taweelah 遇袭受损，全厂设施进入紧急停产",
     "capNum": -150.0,
     "valueText": "-150",
     "condition": "负数=减产/停产方向：Al Taweelah 全部设施于 3-28 进入紧急停产（12-01 官方公告确认），按 EGA 官网整厂铭牌约 150 万吨/年计冲击规模。这是停产时点整厂名义基数，当前槽数已重启 75%，绝不可当作年末仍闲置 150。",
     "org": "EGA（公司官网公告）",
     "url": "https://media.ega.ae/egas-al-taweelah-smelter-restoration-reaches-75-per-cent-with--potline-1-first-to-be-fully-restarted/"
    },
    {
     "date": "2026-03-12",
     "pkey": "2026-03-12",
     "group": "3月减产冲击时点规模",
     "item": "Qatalum 受控减产，确认维持约 60% 产能运行",
     "capNum": -25.92,
     "valueText": "-25.92",
     "condition": "负数=减产方向：官方确认天然气供应可支撑约 60% 产能运行，按原铝铭牌 64.8×（1−60%）=25.92 万吨/年折算 3 月时点的减产幅度。官方原文为 around 60 percent（约数），本值是按该比例折算的名义量级。3-12 时点口径。",
     "org": "Norsk Hydro / Qatalum",
     "url": "https://www.hydro.com/en/global/media/news/2026/qatalum-maintaining-scaled-down-aluminium-production/"
    },
    {
     "date": "2026-11-12",
     "pkey": "2026-11-12",
     "group": "条件性新增产能规划",
     "item": "EGA E40 电解技术试点及潜在推广增产",
     "capNum": 6.7,
     "valueText": "6.7",
     "condition": "正数=潜在新增供给上限：官方披露若 E40 试点成功并推广至 808 台 DX 槽，可新增 52 台槽、增加最多 up to 67 ktpa（6.7 万吨/年）热金属产量（约为 EGA 原铝产能 2.5%）。当前仅在 13 台槽试点，未规模推广、未给出投产时点。",
     "org": "EGA（9M 2026 业绩公告）",
     "url": "https://media.ega.ae/ega-lifts-margin-to-30-per-cent-with-al-taweelah-restoration-on-track-and-global-growth-gathering-pace/"
    },
    {
     "date": "2026-12-01",
     "pkey": "2026-12-01",
     "group": "复产进行中（未给剩余吨数）",
     "item": "EGA Al Taweelah 剩余 275 台电解槽重启（指引 2027Q1 完成）",
     "capNum": null,
     "valueText": "—",
     "condition": "已重启 987/1,262 台（75%），尚余 275 台未重启，Potline 1 全部完成；公司指引 2027Q1 完成全部槽重启。官方只给槽台数比例，为避免把槽数比当产量比折算吨数，本行数字列记「—」不参与加总（也不与上方 −150 对冲）。",
     "org": "EGA",
     "url": "https://media.ega.ae/egas-al-taweelah-smelter-restoration-reaches-75-per-cent-with--potline-1-first-to-be-fully-restarted/"
    },
    {
     "date": "2026-11-25",
     "pkey": "2026-11-25",
     "group": "复产进行中（未给剩余吨数）",
     "item": "Qatalum 由约 60% 爬坡至约 70% 产能运行",
     "capNum": null,
     "valueText": "—",
     "condition": "Hydro 投资者日披露 Qatalum 已爬坡至约 70% 产能（较 3 月约 60% 有所提升），但两个比例均为官方约数（around）且满产时点未知，不把约 10 个百分点差值硬折成精确产能吨数，数字列记「—」。",
     "org": "Norsk Hydro",
     "url": "https://www.hydro.com/en/global/media/news/2026/hydro-investor-day-2026/"
    },
    {
     "date": "2026-11-10",
     "pkey": "2026-11-10",
     "group": "复产进行中（未给剩余吨数）",
     "item": "Alba 逐步恢复受控调整产能、L4 向满产爬坡",
     "capNum": null,
     "valueText": "—",
     "condition": "Q3 官方说明产能正在逐步恢复、L4 接近满产推进，但未披露 L1–3 具体恢复了多少吨或百分比，亦未给满产日期，故数字列记「—」，避免与第一组 L1–3 的 30.84 重复或虚对冲。",
     "org": "Alba",
     "url": "https://www.albasmelter.com/uploads/Disclosure_of_MI_Alba_Reports_its_Financial_Results_for_the_Third_Quarter_of_2026_10.11.2026_1.pdf"
    },
    {
     "date": "2026-02-17",
     "pkey": "2026-02-17",
     "group": "规划替换项目（非净新增）",
     "item": "Alba 推进 New Replacement Line（NRL）可研",
     "capNum": null,
     "valueText": "—",
     "condition": "官方 FY2025 业绩公告披露推进 NRL 的 Class 3 与 Bankable 可研。NRL 定位是替换既有老产线（替代 L1–3 方向的置换项目）而非纯扩张，且尚未披露设计产能吨数与最终投资决定，数字列记「—」、不作净新增加总。",
     "org": "Alba",
     "url": "https://www.albasmelter.com/en/article/alba-discloses-its-financial-results-for-the-fourth-quarter-and-12-months-of-2025"
    }
   ],
   "events": [
    {
     "date": "2026-03-03",
     "org": "Norsk Hydro / QatarEnergy",
     "type": "供气中断风险",
     "tone": "warn",
     "title": "QatarEnergy 3-02 停 LNG、3-03 宣布停部分下游产品生产，Hydro 提示 Qatalum 影响待评估",
     "impact": "减产前兆（Qatalum 原铝铭牌 64.8 万吨/年）",
     "url": "https://www.hydro.com/en/global/media/news/2026/potential-impact-on-qatalum-aluminium-production"
    },
    {
     "date": "2026-03-12",
     "org": "Hydro / Qatalum",
     "type": "低负荷运行",
     "tone": "warn",
     "title": "Qatalum 确认天然气供应可维持约 60% 产能，停止进一步减产但重启时点未知",
     "impact": "减产（较满产少约 40% 装置负荷）",
     "url": "https://www.hydro.com/en/global/media/news/2026/qatalum-maintaining-scaled-down-aluminium-production/"
    },
    {
     "date": "2026-03-15",
     "org": "Alba",
     "type": "受控安全停产",
     "tone": "warn",
     "title": "Alba 启动 L1–3 受控安全停产：合计占总生产产能 162.3 万吨/年的 19%（约 30.84 万吨/年）",
     "impact": "减产（优先保 L4–6 原料库存利用）",
     "url": "https://www.albasmelter.com/en/article/alba-initiates-a-controlled-and-safe-shutdown-of-reduction-lines-1-2-and-3"
    },
    {
     "date": "2026-03-28",
     "org": "EGA",
     "type": "遇袭·紧急停产",
     "tone": "warn",
     "title": "Al Taweelah 园区在 KEZAD 遭导弹与无人机袭击严重受损，全部设施进入紧急停产；2025 年该厂铸金属 160 万吨",
     "impact": "海湾当月最大单厂供给中断",
     "url": "https://media.ega.ae/ega-al-taweelah-site-at-kezad-sustains-significant-damage"
    },
    {
     "date": "2026-03-29",
     "org": "Alba",
     "type": "遇袭声明",
     "tone": "warn",
     "title": "Alba 确认厂区 3-28 遭伊朗袭击（2 名员工轻伤），正在评估设施受损程度",
     "impact": "叠加原料与航运受限，为 Q2 大幅减产背景",
     "url": "https://www.albasmelter.com/en/article/alba-facility-was-subject-to-an-iranian-attack-on-saturday-28-march-2026"
    },
    {
     "date": "2026-08-04",
     "org": "Alba",
     "type": "季报·产量谷底",
     "tone": "warn",
     "title": "Alba Q2 净成品产量 155,469 MT（−61%）：官方确认因原料可获得性约束主动下调生产水平",
     "impact": "减产幅度远超 L1–3 占比（19%），随后进入恢复期",
     "url": "https://www.albasmelter.com/en/article/alba-discloses-its-financial-results-for-the-second-quarter-and-h1-of-2026"
    },
    {
     "date": "2026-08-12",
     "org": "EGA",
     "type": "复产进度 18%",
     "tone": "good",
     "title": "Al Taweelah 已重启 227 台槽（约 18%，首台 5-26 启动）；H1 集团铸金属 100.6 万吨（−29%）",
     "impact": "复产启动；Jebel Ali 确认全期生产未中断",
     "url": "https://media.ega.ae/ega-delivers-resilient-h1-2026-performance-maintaining-operational-and-supply-chain-continuity-amid-regional-disruption/"
    },
    {
     "date": "2026-11-09",
     "org": "Ma’aden",
     "type": "季报·沙特稳产",
     "tone": "neutral",
     "title": "Ma’aden Q3 原铝产量 250 kmt（同比 +2%、环比 +3%），全年 95—102 万吨指引维持并趋上半区",
     "impact": "沙特供给稳定对冲部分海湾减产",
     "url": "https://www.maaden.com/news-insights/latest-news/maaden-releases-third-quarter-2026-results"
    },
    {
     "date": "2026-11-10",
     "org": "Alba",
     "type": "季报·逐步恢复",
     "tone": "good",
     "title": "Alba 9M 净成品产量 70.94 万吨（−41%）；Q3 生产稳定性改善，产能逐步恢复、L4 向满产推进",
     "impact": "恢复信号明确，但累计产量缺口仍大",
     "url": "https://www.albasmelter.com/uploads/Disclosure_of_MI_Alba_Reports_its_Financial_Results_for_the_Third_Quarter_of_2026_10.11.2026_1.pdf"
    },
    {
     "date": "2026-11-12",
     "org": "EGA",
     "type": "复产进度 61% / E40 披露",
     "tone": "good",
     "title": "Al Taweelah 槽数重启达 766 台（61%），9M 集团铸金属 137.6 万吨（−35%）；披露 E40 试点最多可增 6.7 万吨/年",
     "impact": "复产推进＋远期技改潜力（未兑现）",
     "url": "https://media.ega.ae/ega-lifts-margin-to-30-per-cent-with-al-taweelah-restoration-on-track-and-global-growth-gathering-pace/"
    },
    {
     "date": "2026-11-25",
     "org": "Norsk Hydro",
     "type": "产能爬坡",
     "tone": "good",
     "title": "Hydro 投资者日披露 Qatalum 已爬坡至约 70% 产能（3 月时约 60%）",
     "impact": "卡塔尔减产幅度收窄",
     "url": "https://www.hydro.com/en/global/media/news/2026/hydro-investor-day-2026/"
    },
    {
     "date": "2026-12-01",
     "org": "EGA",
     "type": "复产进度 75%",
     "tone": "good",
     "title": "Al Taweelah 槽数重启达约 75%（987/1,262 台，Potline 1 全部 404 台完成）；指引 2027Q1 完成全部槽重启",
     "impact": "复产超七成槽数，但 GCC 11 月总产量仍低于 1 月 26%",
     "url": "https://media.ega.ae/egas-al-taweelah-smelter-restoration-reaches-75-per-cent-with--potline-1-first-to-be-fully-restarted/"
    }
   ],
   "caliber": [],
   "routeTitle": "一手来源路线与在线自核方法（核对日 2026-12-25）",
   "route": [
    "官方统计主序列：IAI 原铝产量页（Includes 表确认 GCC 五国口径）+ 官方 CSV 全量导出（本地仅存轻量 CSV 序列计算值）；外部国家产能对照用 USGS MCS 2026 铝分册 PDF 第 2 页原表（只画单独列出的巴林、阿联酋）。",
    "公司一手披露：阿联酋看 EGA 官网运营页与 media.ega.ae 业绩/复产新闻稿（含 9M、H1、3-28、12-01 原文）；巴林看 albasmelter.com 官网新闻与官方 PDF（Q3 业绩 PDF 亦可在 LSE RNS 或巴林交易所交叉核）；卡塔尔看合资股东方 Hydro 季报与新闻稿；沙特看 maaden.com 官网业务页与业绩新闻稿；阿曼看 sohar-aluminium.com 官网 About Us / Facilities。",
    "直连自核提示：沙特交易所 saudiexchange.sa 的 PDF 本机直连返回 Access Denied，但 Ma’aden 官网 maaden.com 新闻页可直接打开，且页面内 Full Report 附件托管在 Ma’aden 官方 OCI 对象存储（PDF/DOCX 均可正常下载）；Alba 个别 PDF 偶发 CDN 慢连接，官网 HTML 文章页与同内容 PDF 可互换核对。所有来源均为 tier=primary，本地只保留链接与关键摘录（见 data/raw/gcc/source_register.json）。"
   ],
   "sourceGroups": [
    {
     "group": "官方统计：IAI 与 USGS",
     "items": [
      {
       "label": "IAI 原铝产量统计页（含 GCC 五国范围说明与导出）",
       "url": "https://international-aluminium.org/statistics/primary-aluminium-production/"
      },
      {
       "label": "USGS MCS 2026 铝分册 PDF（p.2 产能产量表）",
       "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
      }
     ]
    },
    {
     "group": "阿联酋 · EGA 官网运营页与新闻稿",
     "items": [
      {
       "label": "Jebel Ali 运营页（~100 万吨/年铭牌）",
       "url": "https://www.ega.ae/en/about-us/operations/jebel-ali"
      },
      {
       "label": "Al Taweelah 运营页（~150 万吨/年铭牌、1,262 台槽）",
       "url": "https://www.ega.ae/en/about-us/operations/al-taweelah"
      },
      {
       "label": "2026-03-28 Al Taweelah 遇袭公告（2025 铸金属 160 万吨）",
       "url": "https://media.ega.ae/ega-al-taweelah-site-at-kezad-sustains-significant-damage"
      },
      {
       "label": "2026-08-12 H1 业绩与 18% 槽数重启",
       "url": "https://media.ega.ae/ega-delivers-resilient-h1-2026-performance-maintaining-operational-and-supply-chain-continuity-amid-regional-disruption/"
      },
      {
       "label": "2026-11-12 9M 业绩、61% 重启与 E40 技改披露",
       "url": "https://media.ega.ae/ega-lifts-margin-to-30-per-cent-with-al-taweelah-restoration-on-track-and-global-growth-gathering-pace/"
      },
      {
       "label": "2026-12-01 槽数重启 75%、指引 2027Q1 全部完成",
       "url": "https://media.ega.ae/egas-al-taweelah-smelter-restoration-reaches-75-per-cent-with--potline-1-first-to-be-fully-restarted/"
      }
     ]
    },
    {
     "group": "巴林 · Alba 官网公告与季报",
     "items": [
      {
       "label": "Alba 官网首页（2025 产量 1,623,139 MT）",
       "url": "https://www.albasmelter.com/en/"
      },
      {
       "label": "2026-03-15 L1–3 受控停产（19%、总产能 162.3 万吨）",
       "url": "https://www.albasmelter.com/en/article/alba-initiates-a-controlled-and-safe-shutdown-of-reduction-lines-1-2-and-3"
      },
      {
       "label": "2026-03-29 确认 3-28 遇袭声明",
       "url": "https://www.albasmelter.com/en/article/alba-facility-was-subject-to-an-iranian-attack-on-saturday-28-march-2026"
      },
      {
       "label": "2026-08-04 Q2/H1 业绩（Q2 净成品 15.55 万吨，−61%）",
       "url": "https://www.albasmelter.com/en/article/alba-discloses-its-financial-results-for-the-second-quarter-and-h1-of-2026"
      },
      {
       "label": "2026-11-10 Q3 业绩新闻稿官方 PDF（9M 70.94 万吨）",
       "url": "https://www.albasmelter.com/uploads/Disclosure_of_MI_Alba_Reports_its_Financial_Results_for_the_Third_Quarter_of_2026_10.11.2026_1.pdf"
      },
      {
       "label": "Alba Q3/9M 2026 IR 演示 PDF",
       "url": "https://www.albasmelter.com/uploads/Q3___9_Months_2026_IR_Presentation.pdf"
      },
      {
       "label": "FY2025 业绩公告（NRL 替换线可研进展）",
       "url": "https://www.albasmelter.com/en/article/alba-discloses-its-financial-results-for-the-fourth-quarter-and-12-months-of-2025"
      },
      {
       "label": "Alba 监管披露目录（含 12-22 Dunkerque 欧盟批准公告）",
       "url": "https://www.albasmelter.com/en/category/regulatory-filings"
      }
     ]
    },
    {
     "group": "沙特 · 阿曼 · 卡塔尔（Ma’aden / Sohar / Hydro）",
     "items": [
      {
       "label": "Ma’aden 铝业务页（原铝 78 万吨/年）",
       "url": "https://www.maaden.com/en/business/aluminium"
      },
      {
       "label": "Ma’aden Q2 2026 业绩公告 PDF（Q1/Q2 原铝产量与指引）",
       "url": "https://axvpvthrjz64.compat.objectstorage.me-jeddah-1.oraclecloud.com/maaden-public-website/news/maaden-releases-second-quarter-2026-results/q2-2026_press-release_eng-v2-%28usd%29.pdf"
      },
      {
       "label": "Ma’aden Q3 2026 官网业绩新闻稿（附 Full Report 链接）",
       "url": "https://www.maaden.com/news-insights/latest-news/maaden-releases-third-quarter-2026-results"
      },
      {
       "label": "Sohar Aluminium About Us（当前产能 >40 万吨/年）",
       "url": "https://www.sohar-aluminium.com/About-us"
      },
      {
       "label": "Sohar Aluminium Facilities（>39.5 万吨、>395 kA）",
       "url": "https://www.sohar-aluminium.com/Facilities"
      },
      {
       "label": "Hydro 2026-03-03 Qatalum 潜在影响公告（铭牌 64.8 万吨）",
       "url": "https://www.hydro.com/en/global/media/news/2026/potential-impact-on-qatalum-aluminium-production"
      },
      {
       "label": "Hydro 2026-03-12 Qatalum 维持约 60% 产能公告",
       "url": "https://www.hydro.com/en/global/media/news/2026/qatalum-maintaining-scaled-down-aluminium-production/"
      },
      {
       "label": "Hydro Q3 2026 季报 PDF（Qatalum 50% 权益产量表 p.12）",
       "url": "https://www.hydro.com/globalassets/06-investors/reports-and-presentations/quarterly-reports/2026/q3u7ns/third-quarter-report-2026.pdf"
      },
      {
       "label": "Hydro 2026-11-25 投资者日（Qatalum 约 70%）",
       "url": "https://www.hydro.com/en/global/media/news/2026/hydro-investor-day-2026/"
      }
     ]
    }
   ],
   "usgsOutYearLabel": "2025e",
   "capPolicyGroups": [
    {
     "group": "3月减产冲击时点规模",
     "subtotal": "-206.76",
     "sumValue": -206.76,
     "numericCount": 3,
     "rowCount": 3,
     "caption": "本组数值行加总（共 3 行带数字）"
    },
    {
     "group": "条件性新增产能规划",
     "subtotal": "6.7",
     "sumValue": 6.7,
     "numericCount": 1,
     "rowCount": 1,
     "caption": "本组数值行加总（共 1 行带数字）"
    },
    {
     "group": "复产进行中（未给剩余吨数）",
     "subtotal": "—",
     "sumValue": null,
     "numericCount": 0,
     "rowCount": 3,
     "caption": "本组数值行加总（共 0 行带数字）"
    },
    {
     "group": "规划替换项目（非净新增）",
     "subtotal": "—",
     "sumValue": null,
     "numericCount": 0,
     "rowCount": 1,
     "caption": "本组数值行加总（共 0 行带数字）"
    }
   ],
   "impactByKind": [
    {
     "tonnage_kind": "conditional_future",
     "row_count": 1,
     "sum_value": 6.7,
     "neg_sum": null,
     "pos_sum": 6.7
    },
    {
     "tonnage_kind": "snapshot_shock",
     "row_count": 3,
     "sum_value": -206.76,
     "neg_sum": -206.76,
     "pos_sum": null
    }
   ],
   "v2": {
    "dataAsOf": "2026-11",
    "curYear": 2026,
    "upto": 11,
    "comparisonYear": "2025",
    "reviewDue": [
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_plancap:gcc:1",
      "title": "Qatalum 装置负荷恢复至满产（存量复产）",
      "due_date": "2026-12-25",
      "date_precision": "day",
      "days_delta": -4,
      "status": "review"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_cappol:gcc:3",
      "title": "EGA E40 电解技术试点及潜在推广增产",
      "due_date": "2026-12-25",
      "date_precision": "day",
      "days_delta": -4,
      "status": "review"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_cappol:gcc:4",
      "title": "EGA Al Taweelah 剩余 275 台电解槽重启（指引 2027Q1 完成）",
      "due_date": "2026-12-01",
      "date_precision": "day",
      "days_delta": -28,
      "status": "active"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_event:gcc:11",
      "title": "Al Taweelah 槽数重启达约 75%（987/1,262 台，Potline 1 全部 404 台完成）；指引 2027Q1 完成全部槽重启",
      "due_date": "2026-12-01",
      "date_precision": "day",
      "days_delta": -28,
      "status": "active"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_cappol:gcc:5",
      "title": "Qatalum 由约 60% 爬坡至约 70% 产能运行",
      "due_date": "2026-11-25",
      "date_precision": "day",
      "days_delta": -34,
      "status": "active"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_event:gcc:10",
      "title": "Hydro 投资者日披露 Qatalum 已爬坡至约 70% 产能（3 月时约 60%）",
      "due_date": "2026-11-25",
      "date_precision": "day",
      "days_delta": -34,
      "status": "active"
     }
    ],
    "reviewDueTotal": 21,
    "kpi": {
     "iai_url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "m_period": "2026-11",
     "m_val": 36.8,
     "m_yoy": -27.6,
     "ytd_label": "2026 年 1—11 月",
     "ytd_val": 393.2,
     "ytd_yoy": -30.3,
     "cap_n": 5,
     "cap_sum": 594.6,
     "cap_pmin": "2026-03-15",
     "cap_pmax": "2026-12-25",
     "usgs_cap_n": 2,
     "usgs_cap_sum": 441.0,
     "same_cov_n": 2,
     "same_cov_cur": 412.3,
     "same_cov_usgs": 441.0,
     "same_cov_ratio": 93.5,
     "reboot_idle": null,
     "perm_idle_exit": null,
     "ongoing_sum": null,
     "realized_sum": null,
     "shock_sum": -206.76
    },
    "countryCap": [
     {
      "country_code": "AE",
      "name": "阿联酋",
      "value": 250.0,
      "unit": "万吨/年",
      "period": "2026-12-01",
      "display_period": "2026-12-01 复产公告 / 2026-12-25 核读",
      "caliber": "[reg:gcc] 建成/批复产能展示原文：约 250｜地区子页：GCC 海湾六国｜EGA：Jebel Ali（约 100 万吨/年）＋ Al Taweelah（约 150 万吨/年）（阿联酋）｜在产说明：Jebel Ali 全期未中断在产；Al Taweelah 复产爬坡中（电解槽已重启 987/1,262 台，约 75%）｜状态：一厂正常运营、一厂事故后恢复爬坡｜EGA 官网两厂运营页铭牌 ~1m + ~1.5m tonnes/year（相加为约数 ~250，非精确测量值；USGS 阿联酋年末产能对照为 279）。色段按产线状态归属：绿段 100 为 Jebel Ali 铭牌，蓝段 150 为 Al Taweelah 整厂铭牌（其内部 75% 槽数已重启，不能将 150 全部当成未恢复产能，也不能当成已达产量）。｜时点说明：2026-12-01 复产公告 / 2026-12-25 核读",
      "source_label": "EGA：Jebel Ali（约 100 万吨/年）＋ Al Taweelah（约 150 万吨/年）",
      "seg_run": 100.0,
      "seg_restart": 150.0,
      "seg_idle": null,
      "seg_sum": 250.0,
      "unsplit_residual": 0.0,
      "usgs_cap": 279.0,
      "usgs_cap_period": "2025-12-31",
      "usgs_out": 270.0,
      "url": "https://www.ega.ae/en/about-us/operations/al-taweelah",
      "assets": [
       {
        "code": "AE_ALTAWEELAH",
        "name_zh": "Al Taweelah 铝厂",
        "name_en": "EGA Al Taweelah",
        "operator_label": "EGA Al Taweelah",
        "power_type": "gas",
        "status": "partial_restart",
        "brief_zh": "阿联酋最大铝厂之一，3 月受袭停产后分阶段重启电解槽",
        "ref_cap": -150.0,
        "ref_period": "2026-03-28",
        "url": "https://media.ega.ae/egas-al-taweelah-smelter-restoration-reaches-75-per-cent-with--potline-1-first-to-be-fully-restarted/"
       }
      ]
     },
     {
      "country_code": "BH",
      "name": "巴林",
      "value": 162.3,
      "unit": "万吨/年",
      "period": "2026-03-15",
      "display_period": "2026-03-15 停产公告 + 2026-11-10 Q3 进展",
      "caliber": "[reg:gcc] 建成/批复产能展示原文：162.3｜地区子页：GCC 海湾六国｜Alba（巴林铝业，L1–L6 共 6 条电解线）（巴林）｜在产说明：L4–6 在产（L4 向满产爬坡中）；L1–3 自 3-15 受控停产后分阶段恢复，未公布恢复比例吨数｜状态：L1–3 受影响，L4–6 在产但含负荷调整与爬坡｜官方 3-15 公告明确给出 Alba 总生产产能 1,623,000 MT/年（162.3 万吨/年）及 L1–3 合计占比 19%，折算 L1–3 = 162.3×19% = 30.837（取 30.84）万吨/年画蓝段；其余 L4–6 折算 131.46 万吨/年画绿段（在产产线口径，但官方 Q2/Q3 说明存在原料约束下的负荷调整且 L4 尚在爬坡，故绿段不代表全部满负荷）。USGS 年末产能对照 162.0 万吨/年。｜时点说明：2026-03-15 停产公告 + 2026-11-10 Q3 进展",
      "source_label": "Alba（巴林铝业，L1–L6 共 6 条电解线）",
      "seg_run": 131.46,
      "seg_restart": 30.84,
      "seg_idle": null,
      "seg_sum": 162.3,
      "unsplit_residual": 0.0,
      "usgs_cap": 162.0,
      "usgs_cap_period": "2025-12-31",
      "usgs_out": 160.0,
      "url": "https://www.albasmelter.com/en/article/alba-initiates-a-controlled-and-safe-shutdown-of-reduction-lines-1-2-and-3",
      "assets": [
       {
        "code": "BH_ALBA",
        "name_zh": "Alba 巴林铝业",
        "name_en": "Aluminium Bahrain (Alba)",
        "operator_label": "Aluminium Bahrain (Alba)",
        "power_type": "gas",
        "status": "curtailed",
        "brief_zh": "巴林核心铝厂，旗下多条电解线受冲击调整负荷",
        "ref_cap": -30.84,
        "ref_period": "2026-03-15",
        "url": "https://www.albasmelter.com/en/article/alba-initiates-a-controlled-and-safe-shutdown-of-reduction-lines-1-2-and-3"
       }
      ]
     },
     {
      "country_code": "SA",
      "name": "沙特阿拉伯",
      "value": 78.0,
      "unit": "万吨/年",
      "period": "2026-11-09",
      "display_period": "2026-11-09 Q3 业绩公告 / 2026-12-25 核读",
      "caliber": "[reg:gcc] 建成/批复产能展示原文：78.0｜地区子页：GCC 海湾六国｜Ma’aden Aluminium Company（MAC，拉斯海尔，2 条电解系列）（沙特）｜在产说明：正常运营、接近满负荷（2026 年 Q1/Q2/Q3 原铝产量 24.8 / 24.2 / 25.0 万吨，全年指引趋上半区）｜状态：正常运营｜Ma’aden 官网铝业务页明确写 MAC 冶炼厂 the smelter produces 780,000 tonnes of primary aluminium annually（78.0 万吨/年原铝）；页面顶部另提 over 1 million tons of premium-grade aluminum 为含下游加工/更高口径铝产品总量表述，本页产能统一取原铝冶炼 78.0 万吨/年。USGS 未在 MCS 2026 单列沙特（并入 Other countries）。｜时点说明：2026-11-09 Q3 业绩公告 / 2026-12-25 核读",
      "source_label": "Ma’aden Aluminium Company（MAC，拉斯海尔，2 条电解系列）",
      "seg_run": 78.0,
      "seg_restart": null,
      "seg_idle": null,
      "seg_sum": 78.0,
      "unsplit_residual": 0.0,
      "usgs_cap": null,
      "usgs_cap_period": null,
      "usgs_out": null,
      "url": "https://www.maaden.com/en/business/aluminium",
      "assets": []
     },
     {
      "country_code": "QA",
      "name": "卡塔尔",
      "value": 64.8,
      "unit": "万吨/年",
      "period": "2026-11-25",
      "display_period": "2026-11-25 Hydro 投资者日 / 铭牌见 3-12 公告",
      "caliber": "[reg:gcc] 建成/批复产能展示原文：64.8｜地区子页：GCC 海湾六国｜Qatalum（Hydro 与 QAMCO 各持股 50% 的合资产能 100% 口径）（卡塔尔）｜在产说明：全厂减产运行中：官方披露产能运行约 70%（3 月曾维持约 60%），满产时点未公布｜状态：整厂处于减产爬坡状态（蓝段 64.8 为整厂铭牌，非零产量）｜Hydro 3-12 公告：Qatalum 原铝 nameplate capacity 648,000 metric tonnes（64.8 万吨/年，铸造产能 68.7 万吨/年不计入电解产能）。因整厂统一在约 70% 负荷下运行，把整厂 64.8 归入蓝段，表示「处于减产状态的装置名义规模」，不是说 64.8 全部停产。蓝段内含约 70% 负荷。产能按 100% 厂口径，不乘 50% 股权比例。｜时点说明：2026-11-25 Hydro 投资者日 / 铭牌见 3-12 公告",
      "source_label": "Qatalum（Hydro 与 QAMCO 各持股 50% 的合资产能 100% 口径）",
      "seg_run": null,
      "seg_restart": 64.8,
      "seg_idle": null,
      "seg_sum": 64.8,
      "unsplit_residual": 0.0,
      "usgs_cap": null,
      "usgs_cap_period": null,
      "usgs_out": null,
      "url": "https://www.hydro.com/en/global/media/news/2026/qatalum-maintaining-scaled-down-aluminium-production/",
      "assets": [
       {
        "code": "QA_QATALUM",
        "name_zh": "Qatalum 铝厂",
        "name_en": "Qatalum",
        "operator_label": "Qatalum",
        "power_type": "gas",
        "status": "curtailed",
        "brief_zh": "卡塔尔核心铝厂，3 月宣布受控减产并维持部分产能运行",
        "ref_cap": -25.92,
        "ref_period": "2026-03-12",
        "url": "https://www.hydro.com/en/global/media/news/2026/qatalum-maintaining-scaled-down-aluminium-production/"
       }
      ]
     },
     {
      "country_code": "OM",
      "name": "阿曼",
      "value": 39.5,
      "unit": "万吨/年",
      "period": "2026-12-25",
      "display_period": "2026-12-25 官网核读",
      "caliber": "[reg:gcc] 建成/批复产能展示原文：39.5｜地区子页：GCC 海湾六国｜Sohar Aluminium（OQ 40% / TAQA 40% / Rio Tinto 20%）（阿曼）｜在产说明：正常运营；官网当前 About Us 表述年产能超过 40 万吨（early design 口径 39.5 万吨/年）｜状态：正常运营（安培电流提升与回收料利用后高于初始设计）｜设计产能 39.5 万吨/年（Sohar 官网业务介绍与历史披露设计值 395,000 吨/年），Facilities 页写运行电流高于 395 kA、年产超过 39.5 万吨高纯铝；当前 About Us 页写 annual production capacity of more than 400,000 tonnes（>40 万吨/年），大事记记载 2024 年成品突破 40 万吨。图中柱长按可精确加总的设计基数 39.5 画，右标签与口径框同时给出 >40 的当前官方表述；USGS 未单列阿曼。｜时点说明：2026-12-25 官网核读",
      "source_label": "Sohar Aluminium（OQ 40% / TAQA 40% / Rio Tinto 20%）",
      "seg_run": 39.5,
      "seg_restart": null,
      "seg_idle": null,
      "seg_sum": 39.5,
      "unsplit_residual": 0.0,
      "usgs_cap": null,
      "usgs_cap_period": null,
      "usgs_out": null,
      "url": "https://www.sohar-aluminium.com/About-us",
      "assets": []
     }
    ],
    "coveredCountryCount": 5,
    "usgsAnnual": [
     {
      "comparison_year": "2025",
      "country_code": "AE",
      "name": "阿联酋",
      "out_value": 270.0,
      "out_is_estimate": 1,
      "out_period": "2025",
      "cap_value": 279.0,
      "cap_period": "2025-12-31",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
     },
     {
      "comparison_year": "2025",
      "country_code": "BH",
      "name": "巴林",
      "out_value": 160.0,
      "out_is_estimate": 1,
      "out_period": "2025",
      "cap_value": 162.0,
      "cap_period": "2025-12-31",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
     }
    ],
    "usgsMybExtra": [],
    "usgsChartMode": "comparison",
    "usgsChartRows": [
     {
      "comparison_year": "2025",
      "country_code": "AE",
      "name": "阿联酋",
      "out_value": 270.0,
      "out_is_estimate": 1,
      "out_period": "2025",
      "cap_value": 279.0,
      "cap_period": "2025-12-31",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
     },
     {
      "comparison_year": "2025",
      "country_code": "BH",
      "name": "巴林",
      "out_value": 160.0,
      "out_is_estimate": 1,
      "out_period": "2025",
      "cap_value": 162.0,
      "cap_period": "2025-12-31",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
     }
    ],
    "planCountry": [
     {
      "country_code": "AE",
      "name": "阿联酋",
      "tonnage_kind": "conditional_future",
      "n": 1,
      "sum_value": 6.7
     }
    ],
    "planItems": [
     {
      "id": 1427,
      "tonnage_kind": "conditional_future",
      "value": 6.7,
      "unit": "万吨/年",
      "display_period": "2026-11-12",
      "period": "2026-11-12",
      "item": "EGA E40 电解技术试点及潜在推广增产",
      "country_name": "阿联酋",
      "url": "https://media.ega.ae/ega-lifts-margin-to-30-per-cent-with-al-taweelah-restoration-on-track-and-global-growth-gathering-pace/"
     }
    ],
    "inShellRefSum": null,
    "impactByKind": [
     {
      "tonnage_kind": "realized_delta",
      "label": "当期已兑现增减（子集）",
      "note": "已核子集小计（万吨/年），非全量净平衡",
      "row_count": 0,
      "sum_value": null,
      "items": []
     },
     {
      "tonnage_kind": "ongoing_nominal",
      "label": "进行中 / 在建名义规模",
      "note": "进行中名义规模，未全部兑现；不与已兑现混加",
      "row_count": 0,
      "sum_value": null,
      "items": []
     },
     {
      "tonnage_kind": "stock_base",
      "label": "存量闲置基数及闲置退出",
      "note": "存量基数或永久退出闲置，不是当期流量",
      "row_count": 0,
      "sum_value": null,
      "items": []
     },
     {
      "tonnage_kind": "snapshot_shock",
      "label": "时点冲击规模（单列跟踪）",
      "note": "时点冲击名义规模，跟踪恢复、不叠加进子集",
      "row_count": 3,
      "sum_value": -206.76,
      "items": [
       {
        "id": 1425,
        "country_name": "阿联酋",
        "value": -150.0,
        "unit": "万吨/年",
        "display_period": "2026-03-28",
        "period": "2026-03-28",
        "item": "EGA Al Taweelah 遇袭受损，全厂设施进入紧急停产",
        "url": "https://media.ega.ae/egas-al-taweelah-smelter-restoration-reaches-75-per-cent-with--potline-1-first-to-be-fully-restarted/"
       },
       {
        "id": 1424,
        "country_name": "巴林",
        "value": -30.84,
        "unit": "万吨/年",
        "display_period": "2026-03-15",
        "period": "2026-03-15",
        "item": "Alba 启动 Reduction Lines 1, 2 and 3 受控安全停产",
        "url": "https://www.albasmelter.com/en/article/alba-initiates-a-controlled-and-safe-shutdown-of-reduction-lines-1-2-and-3"
       },
       {
        "id": 1426,
        "country_name": "卡塔尔",
        "value": -25.92,
        "unit": "万吨/年",
        "display_period": "2026-03-12",
        "period": "2026-03-12",
        "item": "Qatalum 受控减产，确认维持约 60% 产能运行",
        "url": "https://www.hydro.com/en/global/media/news/2026/qatalum-maintaining-scaled-down-aluminium-production/"
       }
      ]
     },
     {
      "tonnage_kind": "in_shell",
      "label": "装机内爬坡与项目内置换",
      "note": "已含现有装机或项目内净置换，不外推为新增长",
      "row_count": 0,
      "sum_value": null,
      "items": []
     },
     {
      "tonnage_kind": "conditional_future",
      "label": "远期 / 条件性规划",
      "note": "远期条件性规划，未满足前提不计供给增量",
      "row_count": 1,
      "sum_value": 6.7,
      "items": [
       {
        "id": 1427,
        "country_name": "阿联酋",
        "value": 6.7,
        "unit": "万吨/年",
        "display_period": "2026-11-12",
        "period": "2026-11-12",
        "item": "EGA E40 电解技术试点及潜在推广增产",
        "url": "https://media.ega.ae/ega-lifts-margin-to-30-per-cent-with-al-taweelah-restoration-on-track-and-global-growth-gathering-pace/"
       }
      ]
     }
    ],
    "lanes": [
     {
      "key": "policy_regulation",
      "label": "泳道 1 · 政策法规与关税",
      "items": []
     },
     {
      "key": "physical_supply",
      "label": "泳道 2 · 物理产能增减与项目",
      "items": [
       {
        "id": 34,
        "event_key": "SE_cappol:gcc:7",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-02-17",
        "end_date": "2026-02-17",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "BH",
        "jurisdiction_scope": "country",
        "title": "Alba 推进 New Replacement Line（NRL）可研",
        "url": "https://www.albasmelter.com/en/article/alba-discloses-its-financial-results-for-the-fourth-quarter-and-12-months-of-2025",
        "org": "Alba",
        "origin_name": null,
        "affected_name": "巴林",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 35,
        "event_key": "SE_event:gcc:0",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-03-03",
        "end_date": "2026-03-03",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "QA",
        "jurisdiction_scope": "country",
        "title": "QatarEnergy 3-02 停 LNG、3-03 宣布停部分下游产品生产，Hydro 提示 Qatalum 影响待评估",
        "url": "https://www.hydro.com/en/global/media/news/2026/potential-impact-on-qatalum-aluminium-production",
        "org": "Norsk Hydro",
        "origin_name": null,
        "affected_name": "卡塔尔",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 30,
        "event_key": "SE_cappol:gcc:2",
        "category": "physical_supply",
        "direction": "cut",
        "start_date": "2026-03-12",
        "end_date": "2026-03-12",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "QA",
        "jurisdiction_scope": "country",
        "title": "Qatalum 受控减产，确认维持约 60% 产能运行",
        "url": "https://www.hydro.com/en/global/media/news/2026/qatalum-maintaining-scaled-down-aluminium-production/",
        "org": "Norsk Hydro",
        "origin_name": null,
        "affected_name": "卡塔尔",
        "realized_sum": null,
        "shock_sum": -25.92
       },
       {
        "id": 28,
        "event_key": "SE_cappol:gcc:0",
        "category": "physical_supply",
        "direction": "cut",
        "start_date": "2026-03-15",
        "end_date": "2026-03-15",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "BH",
        "jurisdiction_scope": "country",
        "title": "Alba 启动 Reduction Lines 1, 2 and 3 受控安全停产",
        "url": "https://www.albasmelter.com/en/article/alba-initiates-a-controlled-and-safe-shutdown-of-reduction-lines-1-2-and-3",
        "org": "Alba",
        "origin_name": null,
        "affected_name": "巴林",
        "realized_sum": null,
        "shock_sum": -30.84
       },
       {
        "id": 37,
        "event_key": "SE_event:gcc:2",
        "category": "physical_supply",
        "direction": "cut",
        "start_date": "2026-03-15",
        "end_date": "2026-03-15",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "BH",
        "jurisdiction_scope": "country",
        "title": "Alba 启动 L1–3 受控安全停产：合计占总生产产能 162.3 万吨/年的 19%（约 30.84 万吨/年）",
        "url": "https://www.albasmelter.com/en/article/alba-initiates-a-controlled-and-safe-shutdown-of-reduction-lines-1-2-and-3",
        "org": "Alba",
        "origin_name": null,
        "affected_name": "巴林",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 29,
        "event_key": "SE_cappol:gcc:1",
        "category": "physical_supply",
        "direction": "cut",
        "start_date": "2026-03-28",
        "end_date": "2026-03-28",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "AE",
        "jurisdiction_scope": "country",
        "title": "EGA Al Taweelah 遇袭受损，全厂设施进入紧急停产",
        "url": "https://media.ega.ae/egas-al-taweelah-smelter-restoration-reaches-75-per-cent-with--potline-1-first-to-be-fully-restarted/",
        "org": "Emirates Global Aluminium（EGA）",
        "origin_name": null,
        "affected_name": "阿联酋",
        "realized_sum": null,
        "shock_sum": -150.0
       },
       {
        "id": 38,
        "event_key": "SE_event:gcc:3",
        "category": "physical_supply",
        "direction": "cut",
        "start_date": "2026-03-28",
        "end_date": "2026-03-28",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "AE",
        "jurisdiction_scope": "country",
        "title": "Al Taweelah 园区在 KEZAD 遭导弹与无人机袭击严重受损，全部设施进入紧急停产；2025 年该厂铸金属 160 万吨",
        "url": "https://media.ega.ae/ega-al-taweelah-site-at-kezad-sustains-significant-damage",
        "org": "Emirates Global Aluminium（EGA）",
        "origin_name": null,
        "affected_name": "阿联酋",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 39,
        "event_key": "SE_event:gcc:4",
        "category": "physical_supply",
        "direction": "cut",
        "start_date": "2026-03-29",
        "end_date": "2026-03-29",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": "IR",
        "affected_country_code": "BH",
        "jurisdiction_scope": "company_crossborder",
        "title": "Alba 确认厂区 3-28 遭伊朗袭击（2 名员工轻伤），正在评估设施受损程度",
        "url": "https://www.albasmelter.com/en/article/alba-facility-was-subject-to-an-iranian-attack-on-saturday-28-march-2026",
        "org": "Alba",
        "origin_name": "伊朗",
        "affected_name": "巴林",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 40,
        "event_key": "SE_event:gcc:5",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-08-04",
        "end_date": "2026-08-04",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "BH",
        "jurisdiction_scope": "country",
        "title": "Alba Q2 净成品产量 155,469 MT（−61%）：官方确认因原料可获得性约束主动下调生产水平",
        "url": "https://www.albasmelter.com/en/article/alba-discloses-its-financial-results-for-the-second-quarter-and-h1-of-2026",
        "org": "Alba",
        "origin_name": null,
        "affected_name": "巴林",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 41,
        "event_key": "SE_event:gcc:6",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-08-12",
        "end_date": "2026-08-12",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "AE",
        "jurisdiction_scope": "country",
        "title": "Al Taweelah 已重启 227 台槽（约 18%，首台 5-26 启动）；H1 集团铸金属 100.6 万吨（−29%）",
        "url": "https://media.ega.ae/ega-delivers-resilient-h1-2026-performance-maintaining-operational-and-supply-chain-continuity-amid-regional-disruption/",
        "org": "Emirates Global Aluminium（EGA）",
        "origin_name": null,
        "affected_name": "阿联酋",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 42,
        "event_key": "SE_event:gcc:7",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-11-09",
        "end_date": "2026-11-09",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "SA",
        "jurisdiction_scope": "country",
        "title": "Ma’aden Q3 原铝产量 250 kmt（同比 +2%、环比 +3%），全年 95—102 万吨指引维持并趋上半区",
        "url": "https://www.maaden.com/news-insights/latest-news/maaden-releases-third-quarter-2026-results",
        "org": "Ma’aden",
        "origin_name": null,
        "affected_name": "沙特阿拉伯",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 33,
        "event_key": "SE_cappol:gcc:6",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-11-10",
        "end_date": "2026-11-10",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "BH",
        "jurisdiction_scope": "country",
        "title": "Alba 逐步恢复受控调整产能、L4 向满产爬坡",
        "url": "https://www.albasmelter.com/uploads/Disclosure_of_MI_Alba_Reports_its_Financial_Results_for_the_Third_Quarter_of_2026_10.11.2026_1.pdf",
        "org": "Alba",
        "origin_name": null,
        "affected_name": "巴林",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 43,
        "event_key": "SE_event:gcc:8",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-11-10",
        "end_date": "2026-11-10",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "BH",
        "jurisdiction_scope": "country",
        "title": "Alba 9M 净成品产量 70.94 万吨（−41%）；Q3 生产稳定性改善，产能逐步恢复、L4 向满产推进",
        "url": "https://www.albasmelter.com/uploads/Disclosure_of_MI_Alba_Reports_its_Financial_Results_for_the_Third_Quarter_of_2026_10.11.2026_1.pdf",
        "org": "Alba",
        "origin_name": null,
        "affected_name": "巴林",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 44,
        "event_key": "SE_event:gcc:9",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-11-12",
        "end_date": "2026-11-12",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "AE",
        "jurisdiction_scope": "country",
        "title": "Al Taweelah 槽数重启达 766 台（61%），9M 集团铸金属 137.6 万吨（−35%）；披露 E40 试点最多可增 6.7 万吨/年",
        "url": "https://media.ega.ae/ega-lifts-margin-to-30-per-cent-with-al-taweelah-restoration-on-track-and-global-growth-gathering-pace/",
        "org": "EGA",
        "origin_name": null,
        "affected_name": "阿联酋",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 27,
        "event_key": "SE_cappol:gcc:3",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-11-12",
        "end_date": "2026-12-25",
        "date_precision": "day",
        "status": "review",
        "origin_country_code": null,
        "affected_country_code": "AE",
        "jurisdiction_scope": "country",
        "title": "EGA E40 电解技术试点及潜在推广增产",
        "url": "https://media.ega.ae/ega-lifts-margin-to-30-per-cent-with-al-taweelah-restoration-on-track-and-global-growth-gathering-pace/",
        "org": "EGA",
        "origin_name": null,
        "affected_name": "阿联酋",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 32,
        "event_key": "SE_cappol:gcc:5",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-11-25",
        "end_date": "2026-11-25",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "QA",
        "jurisdiction_scope": "country",
        "title": "Qatalum 由约 60% 爬坡至约 70% 产能运行",
        "url": "https://www.hydro.com/en/global/media/news/2026/hydro-investor-day-2026/",
        "org": "Norsk Hydro ASA（公司官网新闻稿）",
        "origin_name": null,
        "affected_name": "卡塔尔",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 45,
        "event_key": "SE_event:gcc:10",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-11-25",
        "end_date": "2026-11-25",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "QA",
        "jurisdiction_scope": "country",
        "title": "Hydro 投资者日披露 Qatalum 已爬坡至约 70% 产能（3 月时约 60%）",
        "url": "https://www.hydro.com/en/global/media/news/2026/hydro-investor-day-2026/",
        "org": "Norsk Hydro ASA（公司官网新闻稿）",
        "origin_name": null,
        "affected_name": "卡塔尔",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 31,
        "event_key": "SE_cappol:gcc:4",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-12-01",
        "end_date": "2026-12-01",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "AE",
        "jurisdiction_scope": "country",
        "title": "EGA Al Taweelah 剩余 275 台电解槽重启（指引 2027Q1 完成）",
        "url": "https://media.ega.ae/egas-al-taweelah-smelter-restoration-reaches-75-per-cent-with--potline-1-first-to-be-fully-restarted/",
        "org": "Emirates Global Aluminium（EGA）",
        "origin_name": null,
        "affected_name": "阿联酋",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 46,
        "event_key": "SE_event:gcc:11",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-12-01",
        "end_date": "2026-12-01",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "AE",
        "jurisdiction_scope": "country",
        "title": "Al Taweelah 槽数重启达约 75%（987/1,262 台，Potline 1 全部 404 台完成）；指引 2027Q1 完成全部槽重启",
        "url": "https://media.ega.ae/egas-al-taweelah-smelter-restoration-reaches-75-per-cent-with--potline-1-first-to-be-fully-restarted/",
        "org": "Emirates Global Aluminium（EGA）",
        "origin_name": null,
        "affected_name": "阿联酋",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 26,
        "event_key": "SE_plancap:gcc:1",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-12-25",
        "end_date": "2026-12-25",
        "date_precision": "day",
        "status": "review",
        "origin_country_code": null,
        "affected_country_code": "QA",
        "jurisdiction_scope": "country",
        "title": "Qatalum 装置负荷恢复至满产（存量复产）",
        "url": "https://www.hydro.com/en/global/media/news/2026/hydro-investor-day-2026/",
        "org": "Norsk Hydro ASA（公司官网新闻稿）",
        "origin_name": null,
        "affected_name": "卡塔尔",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 25,
        "event_key": "SE_plancap:gcc:0",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2027-01-01",
        "end_date": "2027-03-31",
        "date_precision": "quarter",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "AE",
        "jurisdiction_scope": "country",
        "title": "EGA Al Taweelah 电解槽全部重启恢复（存量复产）",
        "url": "https://media.ega.ae/egas-al-taweelah-smelter-restoration-reaches-75-per-cent-with--potline-1-first-to-be-fully-restarted/",
        "org": "Emirates Global Aluminium（EGA）",
        "origin_name": null,
        "affected_name": "阿联酋",
        "realized_sum": null,
        "shock_sum": null
       }
      ]
     },
     {
      "key": "power_cost",
      "label": "泳道 3 · 电力与成本事件",
      "items": [
       {
        "id": 36,
        "event_key": "SE_event:gcc:1",
        "category": "power_cost",
        "direction": "neutral",
        "start_date": "2026-03-12",
        "end_date": "2026-03-12",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "QA",
        "jurisdiction_scope": "country",
        "title": "Qatalum 确认天然气供应可维持约 60% 产能，停止进一步减产但重启时点未知",
        "url": "https://www.hydro.com/en/global/media/news/2026/qatalum-maintaining-scaled-down-aluminium-production/",
        "org": "Norsk Hydro",
        "origin_name": null,
        "affected_name": "卡塔尔",
        "realized_sum": null,
        "shock_sum": null
       }
      ]
     }
    ],
    "ownershipItems": [],
    "timelineSpan": {
     "min": "2026-02-17",
     "max": "2027-03-31"
    },
    "fullSpanMax": "2027-03-31",
    "powerPrices": [],
    "powerMix": [
     {
      "power_type": "gas",
      "n": 3
     }
    ],
    "sourceCards": [
     {
      "id": 75,
      "org": "Emirates Global Aluminium（EGA）",
      "title": "EGA’s Al Taweelah smelter restoration reaches 75 per cent, with potline 1 first to be fully restarted",
      "pub_date": "2026-12-01",
      "url": "https://media.ega.ae/egas-al-taweelah-smelter-restoration-reaches-75-per-cent-with--potline-1-first-to-be-fully-restarted/",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 6,
      "excerpts": [
       {
        "locator": "信源台账已核要点（gcc）",
        "quote": "restoration has reached 75 per cent completion；Some 987 reduction cells have now been restarted, including all 404 reduction cells in potline 1（共 1,262 台）；EGA expects to complete the restart of all the Al Taweelah reduction cells during Q1 2027；All EGA’s facilities at Al Taweelah entered emergency shutdown on 28 March；首台修复槽于 5 月 26 日重启；Hot metal production is increasing in line with the reduction cell restart progress。"
       }
      ]
     },
     {
      "id": 80,
      "org": "Alba",
      "title": "Alba Reports its Financial Results for the Third Quarter of 2026（官网 PDF 新闻稿）",
      "pub_date": "2026-11-10",
      "url": "https://www.albasmelter.com/uploads/Disclosure_of_MI_Alba_Reports_its_Financial_Results_for_the_Third_Quarter_of_2026_10.11.2026_1.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 5,
      "excerpts": [
       {
        "locator": "信源台账已核要点（gcc）",
        "quote": "9 Months of 2026 Operational Metrics：Net Finished Production stood at 709,395 MT, down 41% YoY；Sales Volume stood at 800,792 MT, down 33% YoY。Update on Q3 Operational Status：Q3 2026 reflected improving operational stability as Alba progressively restored production capacity following controlled adjustments to address raw-material constraints. Disciplined alumina and supply-chain management protected smelter stability and asset integrity, while Line 4 progressed towards full ramp-up。Alba 2026 Priorities 含 Prioritise the full ramp-up of Reduction Line 4。"
       }
      ]
     },
     {
      "id": 42,
      "org": "美国地质调查局（USGS）",
      "title": "Mineral Commodity Summaries 2026 — Aluminum（MCS 2026 铝分册）",
      "pub_date": "2026-02-06",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 4,
      "excerpts": [
       {
        "locator": "信源台账已核要点（gcc）",
        "quote": "p.2 World Smelter Production and Capacity：Bahrain 2024/2025e 产量 1,620/1,600 kt、2024/2025e 年末产能 1,620/1,620 kt；United Arab Emirates 产量 2,690/2,700 kt、年末产能 2,790/2,790 kt。Oman、Qatar、Saudi Arabia、Kuwait 均未单独列行，包含在 Other countries（产量 6,680/7,000 kt，年末产能 10,500/11,000 kt）中。表注 eEstimated。"
       }
      ]
     },
     {
      "id": 55,
      "org": "Norsk Hydro ASA（公司官网新闻稿）",
      "title": "Hydro Investor Day 2026: Defining the future of aluminium, turning leadership into growth",
      "pub_date": "2026-11-25",
      "url": "https://www.hydro.com/en/global/media/news/2026/hydro-investor-day-2026/",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 4,
      "excerpts": [
       {
        "locator": "信源台账已核要点（gcc）",
        "quote": "The Slovalco restart and the Qatalum ramp up to around 70 percent of capacity, are supporting higher aluminium production throughout the global portfolio。"
       }
      ]
     },
     {
      "id": 74,
      "org": "EGA",
      "title": "EGA lifts margin to 30 per cent with Al Taweelah restoration on track and global growth gathering pace",
      "pub_date": "2026-11-12",
      "url": "https://media.ega.ae/ega-lifts-margin-to-30-per-cent-with-al-taweelah-restoration-on-track-and-global-growth-gathering-pace/",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 4,
      "excerpts": [
       {
        "locator": "信源台账已核要点（gcc）",
        "quote": "To date 766, or 61 per cent, of the reduction cells have been restarted（共 1,262 台），预计 Q1 2027 完成全部重启；9M 2026 集团 cast metal production 1,376 kt（9M 2025 为 2,126 kt，−35%）；Jebel Ali and EGA’s international recycling plants remained uninterrupted；E40 pilot on 13 reduction cells：if successful rollout across 808 DX cells enabling 52 additional cells and up to 67 thousand tonnes per year (+6.7 万吨/年) of hot metal production，约为 EGA primary production capacity 的 2.5%。"
       }
      ]
     },
     {
      "id": 86,
      "org": "Ma’aden",
      "title": "MAADEN RELEASES THIRD QUARTER 2026 RESULTS（官网新闻稿）",
      "pub_date": "2026-11-09",
      "url": "https://www.maaden.com/news-insights/latest-news/maaden-releases-third-quarter-2026-results",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 4,
      "excerpts": [
       {
        "locator": "信源台账已核要点（gcc）",
        "quote": "Full Report DOCX 内 ALUMINUM 表：Aluminum Production volume Q3-FY26 250 kmt（Q3-FY25 246 kmt，+2%；Q2-FY26 242 kmt，环比 +3%）；Alumina 482 kmt（同比 −1%）。Outlook：There is no change to production guidance for the Aluminum business，full-year production trending towards the upper half of aluminum production of 950–1,020 kmt and alumina production of 1,800–1,900 kmt。附注 Numbers presented may not add up precisely to the totals provided due to rounding。"
       }
      ]
     },
     {
      "id": 77,
      "org": "Alba",
      "title": "Alba Initiates a Controlled and Safe Shutdown of Reduction Lines 1, 2 and 3",
      "pub_date": "2026-03-15",
      "url": "https://www.albasmelter.com/en/article/alba-initiates-a-controlled-and-safe-shutdown-of-reduction-lines-1-2-and-3",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 3,
      "excerpts": [
       {
        "locator": "信源台账已核要点（gcc）",
        "quote": "Reduction Lines 1, 2 and 3, which together represent 19% of Alba’s total production capacity of 1,623,000 metric tonnes per annum；原因：preserve business continuity amid supply and transit disruptions affecting the Strait of Hormuz；优先保 L4, L5 and L6；待 overall conditions improve 后决策安全重启。"
       }
      ]
     },
     {
      "id": 90,
      "org": "Norsk Hydro",
      "title": "Qatalum maintaining scaled down aluminium production",
      "pub_date": "2026-03-12",
      "url": "https://www.hydro.com/en/global/media/news/2026/qatalum-maintaining-scaled-down-aluminium-production/",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 3,
      "excerpts": [
       {
        "locator": "信源台账已核要点（gcc）",
        "quote": "QatarEnergy has now confirmed that gas supply will continue until further notice at a level enabling Qatalum to maintain aluminium production at around 60 percent capacity；The curtailment has been carried out in a safe and controlled manner；It is not known when the restart will commence；原铝 nameplate capacity 648,000 metric tonnes。"
       }
      ]
     },
     {
      "id": 72,
      "org": "Emirates Global Aluminium（EGA）",
      "title": "EGA Al Taweelah site at KEZAD sustains significant damage",
      "pub_date": "2026-03-28",
      "url": "https://media.ega.ae/ega-al-taweelah-site-at-kezad-sustains-significant-damage",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（gcc）",
        "quote": "Al Taweelah site sustained significant damage during the Iranian missile and drone attacks at Khalifa Economic Zone Abu Dhabi；员工有人受伤但无生命危险；EGA’s Al Taweelah smelter produced 1.6 million tonnes of cast metal in 2025。"
       }
      ]
     },
     {
      "id": 79,
      "org": "Alba",
      "title": "Alba Discloses its Financial Results for the Second Quarter and H1 of 2026",
      "pub_date": "2026-08-04",
      "url": "https://www.albasmelter.com/en/article/alba-discloses-its-financial-results-for-the-second-quarter-and-h1-of-2026",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（gcc）",
        "quote": "Q2 Net Finished Production stood at 155,469 MT (-61% YoY) primarily due to the controlled shutdown of L1-2-3；Sales volume 280,799 MT (-32% YoY)；Update on Q2 Operational Status：proactively adjusted production levels... address raw material availability constraints；LME 均价 Q2 US$3,576/t (+46% YoY)。"
       }
      ]
     },
     {
      "id": 82,
      "org": "Alba",
      "title": "Alba Discloses its Financial Results for the Fourth Quarter and 12 Months of 2025",
      "pub_date": "2026-02-17",
      "url": "https://www.albasmelter.com/en/article/alba-discloses-its-financial-results-for-the-fourth-quarter-and-12-months-of-2025",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（gcc）",
        "quote": "2025 Net Finished Production 1,623,139 MT (+0.05% YoY)，Sales volume 1,613,360 MT；Alba 2026 Priorities 含 Alba is progressing Class 3 Feasibility Study and Bankable Feasibility Study for the New Replacement Line (NRL)。"
       }
      ]
     },
     {
      "id": 87,
      "org": "Sohar Aluminium",
      "title": "About Us（官网当前页面）",
      "pub_date": null,
      "url": "https://www.sohar-aluminium.com/About-us",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（gcc）",
        "quote": "The smelter has an annual production capacity of more than 400,000 tonnes of high-quality Aluminium；股东 OQ SAOC、TAQA、Rio Tinto；Achievements 表：2024 年 Crossing 400,000 Tonnes for the finished products。"
       }
      ]
     },
     {
      "id": 91,
      "org": "Norsk Hydro",
      "title": "Third Quarter Report 2026（Qatalum financial and operational information, 50 percent）",
      "pub_date": "2026-10",
      "url": "https://www.hydro.com/globalassets/06-investors/reports-and-presentations/quarterly-reports/2026/q3u7ns/third-quarter-report-2026.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（gcc）",
        "quote": "p.12 Qatalum financial and operational information (50 percent)：Primary aluminium production (kmt) Q3 2026 为 44（Q3 2025 为 82，−46%）、Q2 2026 为 45、First 9 months 2026 为 163（2025 同期 242）、Year 2025 为 324。脚注 1 明确含 Hydro 的 proportionate share（50% 权益份额）。p.28 Note 4 描述一季度末状况：operates at around 60 percent of its capacity。"
       }
      ]
     },
     {
      "id": 71,
      "org": "Emirates Global Aluminium（EGA）",
      "title": "Operations · Al Taweelah（~1.5m t/y 铭牌、1,262 槽）",
      "pub_date": "官网现行页（2026-12-25 核对）",
      "url": "https://www.ega.ae/en/about-us/operations/al-taweelah",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（gcc）",
        "quote": "官网指标卡：~1.5m tonnes per year nameplate capacity；1,262 reduction cells；3 条 potline。"
       }
      ]
     },
     {
      "id": 73,
      "org": "Emirates Global Aluminium（EGA）",
      "title": "EGA delivers resilient H1 2026 performance, maintaining operational and supply chain continuity amid regional disruption",
      "pub_date": "2026-08-12",
      "url": "https://media.ega.ae/ega-delivers-resilient-h1-2026-performance-maintaining-operational-and-supply-chain-continuity-amid-regional-disruption/",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（gcc）",
        "quote": "H1 2026 Cast metal production 1,006 kt（H1 2025 1,420 kt，−29%），官方脚注 *** Cast metal production is all finished products from EGA’s primary and recycling plants worldwide；Jebel Ali maintained uninterrupted production throughout the period；227 reduction cells, 18 per cent of the total restarted as of Monday；首台重启槽 5-26 启动，共 1,262 台槽；热金属产量预计 Q1 2027 达事故前水平。"
       }
      ]
     },
     {
      "id": 78,
      "org": "Alba",
      "title": "Alba facility was subject to an Iranian attack on Saturday 28 March 2026",
      "pub_date": "2026-03-29",
      "url": "https://www.albasmelter.com/en/article/alba-facility-was-subject-to-an-iranian-attack-on-saturday-28-march-2026",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（gcc）",
        "quote": "Alba confirms that its facility was subject to an Iranian attack on Saturday 28 March 2026；2 of Alba’s employees sustained minor injuries；Alba is assessing the extent of the damage to its facilities。"
       }
      ]
     },
     {
      "id": 84,
      "org": "Ma’aden（沙特阿拉伯矿业公司）",
      "title": "Aluminum Business（官网业务页）",
      "pub_date": "官网现行页（2026-12-25 核对）",
      "url": "https://www.maaden.com/en/business/aluminium",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（gcc）",
        "quote": "Maaden Aluminum Company (MAC)：the smelter produces 780,000 tonnes of primary aluminium annually（78 万吨/年原铝）；overview 另写 produce over 1 million tons per annum of premium-grade aluminum；MRC 轧制 46 万吨/年、MBAC 氧化铝 180 万吨/年。"
       }
      ]
     },
     {
      "id": 89,
      "org": "Norsk Hydro",
      "title": "Potential impact on Qatalum aluminium production",
      "pub_date": "2026-03-03",
      "url": "https://www.hydro.com/en/global/media/news/2026/potential-impact-on-qatalum-aluminium-production",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（gcc）",
        "quote": "On March 2... QatarEnergy stopped production of LNG and associated products；On March 3... stopping the production of some downstream products... aluminium and other products；Qatalum 为 Hydro 与 QAMCO 各 50% 合资，nameplate capacity of primary aluminium of 648,000 metric tonnes and casthouse capacity of 687,000 metric tonnes，自备燃气电厂。"
       }
      ]
     }
    ]
   }
  },
  "asiaExCn": {
   "name": "亚洲（除中国，不含 GCC）",
   "iaiCol": "Asia (ex China)；2010 年起不含已单列的 GCC 六国",
   "metricId": "os.supply.output.asiaExCn",
   "lead": "本页已按一手公开来源复核修订（核对日 2026-12-25）：现有产能按国家整合，用色块图例区分正常在产装机与装机内新建爬坡；月度序列取自 IAI 官方 CSV，外部锚点用 USGS MCS 2026 同年末产能/产量对照；右下用官方披露的运行/负荷比例替代无统一公开序列的区域电价。未来扩建、远期概念、装机内爬坡与受损恢复分表分组加总，全部数值均可点击官方原文链接核对。",
   "capChartNote": "画柱范围：印度、印度尼西亚、马来西亚、伊朗、哈萨克斯坦五国已核到一手年产能吨数，合计 805.47 万吨/年（绿＋蓝段）；土耳其与塔吉克斯坦因口径问题只列下方折叠核对表不画柱。蓝段是「已含在现有装机内的新建调试/爬坡产线」，不是未来新增产能。",
   "monthlyNote": "月份（2025 年各月 → 2026 年各月；来源：IAI 官方月度导出）",
   "kpis": [
    {
     "label": "IAI Asia (ex China) 产量（2026 年 1—11 月）",
     "value": "455.5",
     "unit": "万吨",
     "sub": "同比 +2.5%（上年同期 444.4 万吨）；2025 全年 485.9 万吨；2026-11 单月 41.7 万吨，约为 1 月的 100%",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/"
    },
    {
     "label": "印度公司口径原铝产能加总",
     "value": "464.37",
     "unit": "万吨/年",
     "sub": "Vedanta 284.37（含 BALCO 新线 43.5 爬坡）+ Hindalco 134 + NALCO 46；USGS 2025e 为 420",
     "url": "https://d2cwogunyrfjf.cloudfront.net/wp-content/uploads/2026/08/Balco-AR-2025-26-Final-Double.pdf"
    },
    {
     "label": "马来西亚 Press Metal 冶炼产能",
     "value": "108",
     "unit": "万吨/年",
     "sub": "2025 下半年熔融铝达铭牌 98%；IAI ** 未报告国，产量不计入左图 IAI 列",
     "url": "https://www.pressmetal.com/pdf/PMetal-IAR2025.pdf"
    },
    {
     "label": "印尼现有装机（含新建爬坡）",
     "value": "125.4",
     "unit": "万吨/年",
     "sub": "INALUM 27.4 在产 + KAI 50 爬坡 + HCAI 48（LME 公告 plant capacity，原稿漏计已补）",
     "url": "https://www.lme.com/-/media/files/news/notices/2026/11/brands-26-285-listing-of-high-grade-primary-aluminium-brand-hcai.pdf"
    }
   ],
   "monthly": [
    {
     "period": "2025-01",
     "v": 41.1,
     "yoy": 0.7
    },
    {
     "period": "2025-02",
     "v": 37.4,
     "yoy": -2.1
    },
    {
     "period": "2025-03",
     "v": 41.5,
     "yoy": 1.2
    },
    {
     "period": "2025-04",
     "v": 39.8,
     "yoy": 1.3
    },
    {
     "period": "2025-05",
     "v": 41.1,
     "yoy": 1.0
    },
    {
     "period": "2025-06",
     "v": 39.8,
     "yoy": 1.0
    },
    {
     "period": "2025-07",
     "v": 41.1,
     "yoy": 1.0
    },
    {
     "period": "2025-08",
     "v": 41.2,
     "yoy": 1.5
    },
    {
     "period": "2025-09",
     "v": 40.0,
     "yoy": 2.0
    },
    {
     "period": "2025-10",
     "v": 41.5,
     "yoy": 2.0
    },
    {
     "period": "2025-11",
     "v": 39.9,
     "yoy": 0.5
    },
    {
     "period": "2025-12",
     "v": 41.5,
     "yoy": 1.5
    },
    {
     "period": "2026-01",
     "v": 41.7,
     "yoy": 1.5
    },
    {
     "period": "2026-02",
     "v": 37.9,
     "yoy": 1.3
    },
    {
     "period": "2026-03",
     "v": 42.1,
     "yoy": 1.4
    },
    {
     "period": "2026-04",
     "v": 40.7,
     "yoy": 2.3
    },
    {
     "period": "2026-05",
     "v": 42.1,
     "yoy": 2.4
    },
    {
     "period": "2026-06",
     "v": 40.9,
     "yoy": 2.8
    },
    {
     "period": "2026-07",
     "v": 42.2,
     "yoy": 2.7
    },
    {
     "period": "2026-08",
     "v": 42.2,
     "yoy": 2.4
    },
    {
     "period": "2026-09",
     "v": 41.0,
     "yoy": 2.5
    },
    {
     "period": "2026-10",
     "v": 43.0,
     "yoy": 3.6
    },
    {
     "period": "2026-11",
     "v": 41.7,
     "yoy": 4.5
    }
   ],
   "usgsCompare": [
    {
     "country": "印度",
     "out": 420.0,
     "cap": 420.0,
     "note": "USGS 2025e 冶炼产量 4,200 kt、年末产能 4,200 kt（均 e 估计值，三位有效数字舍入）"
    },
    {
     "country": "马来西亚",
     "out": 110.0,
     "cap": 108.0,
     "note": "USGS 2025e 冶炼产量 1,100 kt、年末产能 1,080 kt；2024 产量据公司与政府报告大幅修订"
    }
   ],
   "capSegments": [
    {
     "k": "capRun",
     "color": "#0d9488",
     "label": "正常在产 / 常规运行（装机内）"
    },
    {
     "k": "capRestart",
     "color": "#0284c7",
     "label": "新建产线调试 / 爬坡中（装机内）"
    }
   ],
   "capAxisNote": "建成 / 名义年产能（万吨/年）：绿色＋蓝色＝当前装机合计，蓝段已含在装机内",
   "usgsAxisNote": "USGS MCS 2026 同一表国家口径（e 为估计值、三位有效数字舍入）",
   "planBars": [
    {
     "label": "Mempawah 冶炼厂（已动工）",
     "v": 60,
     "kind": "ongoing",
     "tag": "已动工",
     "note": "2026-02-06 动工，60 万吨/年原铝 + SGAR 二期 100 万吨/年氧化铝，总投资 Rp104.55 triliun（约 62.3 亿美元）；未披露投产日，不计入现有装机。",
     "url": "https://www.inalum.id/en/read/inalum-perkuat-hilirisasi-aluminium-nasional-melalui-pengembangan-terintegrasi-bauksit-alumina-aluminium-di-mempawah"
    },
    {
     "label": "Aditya 冶炼扩建（已公告投资）",
     "v": 37.4,
     "kind": "ongoing",
     "tag": "已公告投资",
     "note": "Q2 FY26 演示 Ph1 181 kt（FY2028）+ Ph2 193 kt（FY2029）= 374 kt；BSE 2026-01-27 公告为 3.6 lakh t（36 万吨）₹21,000 crore；集团主席致辞亦写 37.4 万吨。此处取 37.4，36 口径并列留存。",
     "url": "https://www.hindalco.com/Upload/PDF/investor-presentation-q2fy26.pdf"
    },
    {
     "label": "KAI 远期扩产增量（规划目标）",
     "v": 100,
     "kind": "cond",
     "tag": "远期意向",
     "note": "官网里程碑载远期计划满负荷扩至 150 万吨/年，扣除一期 50 万吨（已计入现有装机蓝段）后远期增量为 100 万吨/年；无最终投资决议与投产时点。",
     "url": "https://adarominerals.id/pages/view/sejarah.html"
    },
    {
     "label": "Vedanta 绿地新厂（Dhenkanal 规划）",
     "v": 300,
     "kind": "cond",
     "tag": "远期绿地",
     "note": "Vedanta Aluminium 2026-03-31 官方新闻稿：拟在奥里萨邦 Dhenkanal 与 Rayagada 推进 ₹1.8 lakh crore 绿地项目，含 3 MTPA（300 万吨/年）电解铝厂、4,900 MW 电厂与 6 MTPA 氧化铝厂；原稿误挂 Q4FY26 季报演示链接已更正，未披露 FID 与投产时点。",
     "url": "https://vedantaaluminium.com/media/press-releases/list/vedanta-aluminium-reaffirms-its-commitment-to-odisha-on-utkal-divas/"
    }
   ],
   "planLegend": [
    {
     "color": "#0284c7",
     "label": "已动工 / 已公告投资（未投产）"
    },
    {
     "color": "#d97706",
     "label": "远期意向 / 绿地概念（无 FID 与投产时点）"
    }
   ],
   "planAxisNote": "未投产规划产能（万吨/年）：蓝＝已动工或已公告投资，橙＝远期意向；均不含已计入现有装机的爬坡线",
   "progressBars": [
    {
     "label": "Press Metal 熔融铝",
     "short": "Press Metal 熔融铝/铭牌",
     "legend": "Press Metal：熔融铝 / 铭牌",
     "v": 98.0,
     "color": "#0d9488",
     "tag": "H2 官方披露",
     "period": "2025-H2",
     "org": "Press Metal（IAR 2025）",
     "note": "IAR 2025：2024 年 Samalaju 三期火灾受损电解槽全部修复后，2025 下半年熔融铝产量达到铭牌产能的 98%（官方直接披露比例，非全年产量）。",
     "url": "https://www.pressmetal.com/pdf/PMetal-IAR2025.pdf"
    },
    {
     "label": "BALCO 产能利用率",
     "short": "BALCO 产能利用率",
     "legend": "BALCO：产能利用率（含新线）",
     "v": 60.0,
     "color": "#0284c7",
     "tag": "含新线口径",
     "period": "FY2025-26",
     "org": "BALCO（2025-26 年报）",
     "note": "BALCO 年报关键指标：Installed Smelting Capacity 0.9937 MTPA，Hot Metal Production 598 KT，Capacity Utilisation 60% Including newly commissioned。",
     "url": "https://d2cwogunyrfjf.cloudfront.net/wp-content/uploads/2026/08/Balco-AR-2025-26-Final-Double.pdf"
    },
    {
     "label": "INALUM 产量/装机",
     "short": "INALUM 产量/装机比",
     "legend": "INALUM：年产量 / 技改后装机（本库算）",
     "v": 102.2,
     "color": "#d97706",
     "tag": "本库计算",
     "period": "2025",
     "org": "本库按 INALUM 官方值计算",
     "origin": "tool",
     "note": "本库计算：2025 实际产量 280,082 mt ÷ Pot Upgrading 后官方装机约 274,000 t/年 = 102.22%（超铭牌运行；分母为官方「约」近似值，比例亦为约数）。",
     "url": "https://www.inalum.id/en/read/inalum-cetak-rekor-kinerja-dan-operasional-tertinggi-dalam-setengah-abad-perjalanan-perusahaan"
    }
   ],
   "progressAxisNote": "比例（%）：绿/蓝为年报直接披露比例（定义不同），橙为本库按官方年产量÷技改后装机计算",
   "texts": {
    "sec1Title": "现有产能 · 按国家整合",
    "sec1Lead": "按国家汇总核到一手吨数的原铝产能：印度、印尼、马来西亚、伊朗、哈萨克五国画柱（合计 805.47 万吨/年）；绿段为正常在产装机，蓝段为已含在装机内的新建调试/爬坡产线（不是未来新增）。土耳其与塔吉克斯坦仅列下方折叠核对表、不画柱。",
    "capChartTitle": "亚洲（除中/GCC）主要国家现有原铝产能（万吨/年）",
    "capChartSub": "单位：万吨/年；每根柱总长＝该国当前建成/名义装机，蓝段是从装机中拆出的新建爬坡部分（见色块图例与下方口径框）",
    "sec2Lead": "左图为 IAI 官方 Asia (ex China) 列 2025-01 至 2026-11 月度产量与同比（与库内 v_os_iai_monthly 同源）；右图为 USGS MCS 2026 同表国家年末产能与 2025e 产量对照（单列情况与口径见下方说明）。",
    "monthlyTitle": "IAI 亚洲（2025-01—2026-11）",
    "monthlySub": "柱：月产量（万吨，左轴）；折线：当月同比（%，右轴）；最新 2026-11 为 41.7 万吨（同比 +4.5%）",
    "usgsTitle": "外部官方锚点（USGS）：印度、马来西亚年末产能 vs 2025e 产量",
    "sec3Title": "扩建规划、运行负荷与事件时间线",
    "sec3Lead": "左图把「未计入现有装机」的未来扩建按推进确定性分级（已动工/已公告投资 vs 远期意向）；右图展示官方披露的运行/负荷比例，替代不可比、无统一公开序列的区域电价。下方影响表按性质分组小计，事件卡片均可点开原文链接。",
    "planTitle": "未来扩建项目分级（未计入现有装机，万吨/年）",
    "planSub": "本图列示 4 个规模项（60、37.4、100、300 万吨/年，单位口径见图内标签），颜色对应推进确定性见色块图例；未投产规划不计入在产供给",
    "powerTitle": "官方披露运行 / 负荷比例（%）",
    "powerSub": "Press Metal 熔融铝/铭牌 98%｜BALCO 产能利用率 60%｜INALUM 产量/装机比 102.2%（各条统计定义不同，不可平均）"
   },
   "boxTitles": {
    "capCaliber": "现有产能口径要点（产能 vs 产量、装机内爬坡与口径分歧）",
    "outCaliber": "月度产量口径要点（IAI 报告列、** 未报告国与估算列）",
    "usgsCaliber": "为什么用美国地质调查局（USGS）数据？2025e 代表什么？",
    "planCaliber": "未来规划分级口径要点（为何不再画 BALCO 43.5 与 KAI 50）",
    "powerCaliber": "运行/负荷图口径与电价边界说明"
   },
   "capPolicyNoteText": "加总说明：数字单元格只放纯数字（单位万吨/年），可直接复制进 Excel 求和；无精确吨数显示「—」且不参与加总。四个分组物理含义完全不同、绝不可跨组相加：①已动工/已公告扩建 97.4＝未计入现有装机的近期新增；②远期概念/意向 400＝无 FID 的远期上限（另有 Mahan 评估中无数）；③装机内新线爬坡 141.5＝01 图所有蓝色色段之和（印度 43.5＋印尼 KAI 50＋印尼 HCAI 48），已包含在上方现有产能柱内，不是未来新增；④受损恢复未披露吨数显示「—」。SQL 同源核对：SELECT period_type, SUM(value) FROM datapoint WHERE metric_id='os.supply.region.capImpact' AND caliber LIKE '[reg:asiaExCn]%' GROUP BY period_type。",
   "capByCountry": true,
   "routeTitle": "可追溯方式说明（链接追溯，不留大原件）",
   "route": [
    "按你的要求，本地不保留大体积 PDF / HTML / Excel 原件；每条数据与每张图都附官方原文 URL（图表行链接、底部来源链接墙、al.db 的 source.url 三处一致），点击即可在线打开核对。",
    "本地仅保存小型核对台账：数据库/data/raw/asiaExCn/source_register.json（机构、标题、日期、获取方式、URL、tier=primary、关键数值与口径风险）与 verified_web_excerpts.md（关键段落逐字摘录）；亚洲来源已从 europe 同名文件中分离。",
    "核对优先打开：IAI 全量 CSV（Asia (ex China) 列）、LME 26/285 公告（HCAI 48 万吨）、Press Metal IAR 2025（1.08 Mt 与 98%）、BALCO 年报（0.9937 MTPA 与 60%）、Vedanta 2026-03-31 新闻稿（3 MTPA 绿地）、AlamTri 9M26 财报（5.224 亿美元铝收入与 69,400 吨套保名义量）、USGS 2024 Iran 年鉴设施表。",
    "明确排除的二手口径：券商 UOB 研报的 KAI 9M26 产量 24.9 万吨、全年目标 37 万吨为券商估算/转述，不入可用库；SMM 把 KAI 套保名义吨数 69,400 MT 表述为实物远期合约的说法已按财报附注 10 原文纠正；本区 IAI 列月度值 23 个月已逐月与原 CSV 核对 100% 一致。"
   ],
   "planOutNote": "暂无免费公开的官方机构对亚洲（除中国/GCC）区域未来原铝产量的吨数预测序列（商业机构付费预测无法公开核验原始序列，券商转引不符合信源纪律；公司出货/销售目标也不等于区域产量预测）。未来项目产能见左图与「规划建设或减少产能影响表」。",
   "capCaliber": [
    "产能 vs 产量不混用：本图全部是建成/名义年产能（万吨/年），不把年度产量画进产能柱；氧化铝、氢氧化铝、挤压材、下游 VAP 与自备电厂 MW 均不计入（如 Eti 官网 160,000 t/年 cast products 含铸造加工，不作电解原铝产能）。",
    "蓝段口径全页统一：蓝段＝已计入当前装机、但仍在调试/爬坡的新建产线设计装机（印度 BALCO 新线 43.5、印尼 KAI 50 与 HCAI 48，合计 141.5 万吨/年），绿色＝其余常规运行装机。印度绿段 420.87 为本库按 464.37−43.5 倒算的基数（公司未单列此数），蓝段本身也不是「已经多生产的净产量」。",
    "印度 464.37 = Vedanta 284.37（Jharsuguda 185＋BALCO 年报装机 99.37）+ Hindalco 134（IAR 上游 1.34 million MT）+ NALCO 46（官网 Angul 4,60,000 MT）。Vedanta 运营页仍写 BALCO 0.58 MTPA（旧数），与年报差 41.37 万吨；USGS 2025e 印度年末产能 420 万吨比公司加总低约 44.37 万吨（接近 BALCO 43.5 新线规模），USGS 未给专门脚注，本库并列呈现不强凑。",
    "印尼 125.4 = INALUM 约 27.4（2025 股东会公告 Pot Upgrading 后约 274,000 t/年；官网首页仍写旧整数 275,000）+ KAI 50.0（2025 末起调试爬坡）+ HCAI 48.0（LME 2026-11-25 公告 26/285 明载 Annual plant capacity: 480,000mt，PT Hua Chin Aluminum Indonesia，Morowali）。Hy 原稿漏计 HCAI 48 万吨，本次补入；HCAI 官方未给独立年产量吨数，保守归入新建爬坡蓝段。",
    "马来西亚 108（Press Metal IAR 2025 1.08 million t/年）与伊朗 82.7（USGS 2024 Iran 年鉴四厂 257,000e+40,000e+230,000e+300,000e t/年合计，均带 e 估计标记）在 IAI 都属 ** 未报告国；哈萨克 25（ERG 官网 250 thousand t/年）是 IAI 报告国。",
    "未画柱的两国：土耳其 Eti Alüminyum 官网只给 cast products 16 万吨（非电解口径）；塔吉克 TALCO 在 USGS 2023 年鉴表 2 列年产能 10 万吨（e 估计，2023 产量 6.6 万吨），与历史设计 51.7 万吨口径冲突大，不混进公司名义装机柱图。故本图 5 国合计 805.47 万吨/年 ≠ 地理全区全部物理产能。"
   ],
   "outCaliber": [
    "IAI 官方月度序列（Asia (ex China) 列）由 SQL 规则视图直接供给：Asia (ex China) 液态原铝，单位 kt ÷10 换算万吨。2025 全年 485.9 万吨（2024 全年 481.2 万吨，同比 +1.0%）；2026 年 1—11 月累计 455.5 万吨，上年同期 444.4 万吨，同比 +2.50%；2026-11 单月 41.7 万吨，当月同比 +4.50%。与海外总览页及库内 v_os_iai_* 视图同一序列。",
    "** 未报告国边界：现行 Asia (ex China) 无 ** 的报告国只有印度、印尼、哈萨克、土耳其四国；马来西亚（Press Metal 108 万吨/年产能）、伊朗、塔吉克（2020 起）、阿塞拜疆、日本等标 **，其产量进入全球单列 Estimated Unreported to IAI，不加回 IAI 亚洲列。因此 IAI 2025 年 485.9 万吨与 2026 年 1—11 月 455.5 万吨不是地理全区的总产量，更不能把 USGS 马来西亚 110 万吨直接加进去。",
    "为什么 KAI 大爬坡在 IAI 曲线里不明显：IAI「Estimated Unreported to IAI」列实测为按天数机械估算——2025 年 1—11 月与 2026 年 1—11 月合计完全相同（都是 2,520 kt），每月数值只随月份天数变（31 天月 234 kt、30 天月 226 kt、2 月 212 kt，2025 全年 2,754 kt）。该列不会随某厂投产而跳升，新厂产量体现需要等 IAI 调整国家报告或估算口径；公司季报收入与 LME 交割公告是更及时的旁证。",
    "财年、自然年与出货/产量口径：印度公司财年为 4 月 1 日—次年 3 月 31 日，伊朗财年约 3 月 21 日—次年 3 月 20 日；NALCO 47.2 万吨是 Cast Metal 铸造金属口径，Hindalco 135.0 万吨是上游出货量（非产量），均已单独标注，不与 IAI 自然年液态原铝列相加。USGS 2025e（420、110 万吨）为独立国家估计锚点，仅作交叉验证。"
   ],
   "usgsCaliber": [
    "为什么用美国地质调查局（USGS）的数据：USGS National Minerals Information Center 的 Mineral Commodity Summaries（MCS 2026，DOI 10.3133/mcs2026，CC0 公共领域免费开放）与 Minerals Yearbook 是全球各国非燃料矿产统计的权威官方出版物。IAI 免费公开数据只有报告国产量、没有分国「年末产能」，USGS 提供同表「冶炼产量 vs 年末冶炼产能」，可作独立官方交叉锚点（本库也用它补 IAI ** 国伊朗、塔吉克的官方产能参照）。",
    "右图为什么只画印度与马来西亚两列：USGS MCS 2026 铝章节的国家表里，亚洲除中/GCC 只单列印度和马来西亚（印尼、哈萨克、土耳其并入 Other countries 合计行，不拆单国），所以按同表口径只画这两国，不从别的来源凑第三国。伊朗与塔吉克的一手年产能来自 USGS 各国 Minerals Yearbook 分册设施表，已画在上方 01 现有产能图（口径不同，不与本图混）。",
    "2025 标 e 与修订节奏：USGS 不是没用新数据，而是 MCS 每年 2 月初发布时多数国家上一年报尚未定稿，按国际统计惯例标 e（Estimated）并保留三位有效数字（4,200、1,100 都是舍入值）。MCS 2026 正文已明确说明马来西亚 2024 产量因公司与政府报告大幅修订；2025 的最终核定数一般要到 2027 年初 MCS 2027 或更晚的 Minerals Yearbook 才落定。"
   ],
   "planCaliber": [
    "未来规划与装机内爬坡严格分开：分级图只画「尚未计入现有装机（01 图 builtNum）」的未来项目——蓝色为已动工或已公告投资未投产（Mempawah 60、Aditya 37.4），橙色为远期意向/绿地概念（KAI 远期增量 100、Vedanta 绿地 300）。",
    "BALCO 43.5 与 KAI 50 为什么从本图移到 01 蓝段：BALCO 年报装机 0.9937 MTPA（99.37 万吨）已含 43.5 万吨新线，KAI 50 万吨也已计入印尼现有装机，Hy 原稿既把它们画在现有装机柱里、又放进未来规划图和「进行中」影响组小计 +93.5，造成口径重复。本次改为只在 01 蓝段与影响表第 3 组体现，其规模不再进入 planCap 数值指标（落库为定性行说明）。",
    "Aditya 扩建 37.4 与 36 万吨并列：Q2 FY26 演示分期 181 kt（FY2028）+193 kt（FY2029）= 37.4 万吨，Aditya Birla 集团主席 AGM 致辞亦写 37.4 万吨；BSE 法定公告为 3.6 lakh t（36 万吨、₹21,000 crore）。本库主用分期合计 37.4（图、planCap、影响表一致），同时保留 BSE 36 万吨说明，不取平均、不重复相加。",
    "Vedanta 300 万吨出处更正：Hy 原稿写「additional 3 MTPA of greenfield expansion in planning」并把链接指向 Q4FY26 季报演示，经下载全 PDF（47 页）检索该文件并无此句。Vedanta Aluminium 2026-03-31 官方新闻稿明确给出 Dhenkanal/Rayagada ₹1.8 lakh crore 绿地项目含 3 MTPA 电解铝厂（配 4,900 MW 电厂与 6 MTPA 氧化铝厂），本页已改用该真实一手链接。另 Hindalco Mahan 扩建官方称「正在评估中」未给单厂吨数，影响表以「—」登记。下方影响表与折叠核对表均与本节同源。"
   ],
   "powerCaliber": [
    "为什么右下改成运行/负荷比例图：本区（除中国/GCC）没有 Eurostat 那样免费公开、统一档位的官方非居民电价序列。与其放一张文字说明框占图位，本页用三项核到原文的运行/负荷指标：Press Metal 2025 下半年熔融铝达铭牌 98%（官方原文）、BALCO FY2025-26 含新线产能利用率 60%（官方原文）、INALUM 2025 产量÷技改后装机 = 102.2%（本库按官方 280,082 mt ÷ 约 274,000 t/年计算，超铭牌运行，橙色表示本库计算值）。三者分母与时间口径不同，不可平均或相加。",
    "区域电力结构背景（定性）：印度主力冶炼厂多靠自备煤电（如 BALCO 自备 1,740 MW，Jharsuguda 3,615 MW），马来西亚 Press Metal 依托砂拉越水电 PPA，印尼 INALUM 依托多巴湖水电、KAI 初期依托园区配套电力（远期规划 Mentarang 水电）。电价多属内部发电成本或长期商业合同，公开二手均价无法核验单厂结算电价，故不填电价数字；后续若取得监管批复电价或年报披露购电单价再补。"
   ],
   "curCap": [
    {
     "country": "印度",
     "company": "国家加总：Vedanta 284.37 + Hindalco 134 + NALCO 46",
     "built": "464.37",
     "builtNum": 464.37,
     "operating": "三家冶炼主体均运行；BALCO 43.5 万吨新线爬坡（含新线利用率 60%）",
     "opNum": null,
     "capRun": 420.87,
     "capRestart": 43.5,
     "status": "无披露闲置电解产能；蓝段 43.5 为装机内爬坡新线，绿段 420.87 为扣减后基数",
     "caliber": "Vedanta 284.37 = Jharsuguda 185（官网 1.85 MTPA）+ BALCO 年报装机 99.37（官网运营页仍写旧值 0.58 MTPA，差 41.37 万吨）；Hindalco 134（IAR 上游 1.34 million MT）；NALCO 46（官网 Angul 4,60,000 MT）。绿段 420.87＝本库按 464.37−43.5 倒算，非公司单列数。USGS 2025e 年末产能 420 万吨。",
     "asof": "FY2025-26 年报 / 官网 2026-12 核读",
     "url": "https://d2cwogunyrfjf.cloudfront.net/wp-content/uploads/2026/08/Balco-AR-2025-26-Final-Double.pdf"
    },
    {
     "country": "印度尼西亚",
     "company": "INALUM 27.4 + KAI 50.0 + HCAI 48.0",
     "built": "125.4",
     "builtNum": 125.4,
     "operating": "INALUM 正常在产（2025 产 28.01 万吨）；KAI 50 调试爬坡、HCAI 48 新建爬坡",
     "opNum": null,
     "capRun": 27.4,
     "capRestart": 98.0,
     "status": "无披露停产闲置；蓝段 98＝KAI 50＋HCAI 48 新建产线装机",
     "caliber": "INALUM 取 2025 股东会公告 Pot Upgrading 后约 274,000 t/年（官网首页仍写旧整数 275,000）。KAI 50 为 ADMR 官网一期设计产能（2025 末起部分测试调试）。HCAI 48 为 LME 公告 26/285 明载 Annual plant capacity: 480,000mt（PT Hua Chin Aluminum Indonesia，Morowali，青山/华峰合资）——Hy 原稿漏计已补。另有 Mempawah 60 动工未投产，不在本柱。",
     "asof": "2025 年报 / 2026-11-25 LME 公告",
     "url": "https://www.lme.com/-/media/files/news/notices/2026/11/brands-26-285-listing-of-high-grade-primary-aluminium-brand-hcai.pdf"
    },
    {
     "country": "马来西亚",
     "company": "Press Metal（Mukah + Samalaju 系列冶炼厂）",
     "built": "108",
     "builtNum": 108.0,
     "operating": "2025 下半年熔融铝产量达铭牌 98%（官方只给比例不给绝对吨数）",
     "opNum": null,
     "capRun": 108.0,
     "capRestart": 0.0,
     "status": "2024 年 Samalaju 三期火灾受损槽已全部修复，无披露闲置产能",
     "caliber": "Press Metal IAR 2025：midstream smelting capacity of 1.08 million tonnes per annum as at the end of 2025（熔融铝 98% 是下半年产量比铭牌比例，不折算成在产产能数）。马来西亚在 IAI 标 ** 未报告国，USGS 2025e 产量 110 万吨不在 IAI Asia (ex China) 列内。",
     "asof": "2025-12-31（IAR 2025）",
     "url": "https://www.pressmetal.com/pdf/PMetal-IAR2025.pdf"
    },
    {
     "country": "伊朗",
     "company": "四家电解厂：SALCO 30 + Almahdi 25.7 + IRALCO 23 + Jajarm 4",
     "built": "82.7",
     "builtNum": 82.7,
     "operating": "伊历 FY2024 四厂原铝产量合计 60.45 万吨（USGS 表 1 为 604,526 t）",
     "opNum": null,
     "capRun": 82.7,
     "capRestart": 0.0,
     "status": "USGS 设施表年产能均带 e（估计值）；未披露停产闲置槽吨数",
     "caliber": "USGS Minerals Yearbook 2024 Iran 设施表：Almahdi 257,000e、IAC Jajarm 40,000e、IRALCO Arak 230,000e、SALCO 300,000e t/年，合计 827,000 t/年（82.7 万吨/年，e 为 USGS 估计值）。伊朗在 IAI 标 Iran**（1/1997-Present），其产量不计入左图 IAI 列。",
     "asof": "USGS 2024 年鉴（伊历 FY2024）",
     "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-iran.pdf"
    },
    {
     "country": "哈萨克斯坦",
     "company": "Kazakhstan Aluminium Smelter JSC（ERG，巴甫洛达尔）",
     "built": "25",
     "builtNum": 25.0,
     "operating": "25（哈萨克斯坦唯一原铝生产商，90% 产品出口）",
     "opNum": 25.0,
     "capRun": 25.0,
     "capRestart": 0.0,
     "status": "正常运行（ERG 官网口径）",
     "caliber": "ERG 官网企业页「250 thousand tonnes of high-grade aluminium per annum」，URL 已改为实测可打开的规范地址（不带 www/index.php）。KAS 为 IAI Asia (ex China) 无 ** 报告国。",
     "asof": "ERG 官网当前页（2026-12 核读）",
     "url": "https://erg.kz/en/enterprises/ao-kazaxstanskii-elektroliznyi-zavod-kez"
    },
    {
     "country": "土耳其",
     "company": "Eti Alüminyum（Seydişehir 综合厂）",
     "built": "官网未披露电解原铝吨数",
     "builtNum": null,
     "operating": "土耳其唯一全流程铝生产商，持续在产",
     "opNum": null,
     "capRun": 0,
     "capRestart": 0,
     "status": "不画柱：官网 160,000 t/年 cast products 含铸造加工非电解产能",
     "caliber": "Eti Alüminyum 官网 About Us：铝土矿处理 550,000 t/年、氢氧化铝 400,000 t/年、氧化铝 260,000 t/年、cast products 160,000 t/年（含合金与回收铸造，不作电解原铝产能）。土耳其在 IAI 为无 ** 报告国（Turkey 3/1976-Present），产量在 IAI 列内。",
     "asof": "官网当前页（2026-12 核读）",
     "url": "https://www.etialuminyum.com/en/hakkimizda"
    },
    {
     "country": "塔吉克斯坦",
     "company": "OJSC TALCO（Tursunzoda 冶炼厂）",
     "built": "USGS 估 10 万吨(e) / 历史设计 51.7 万吨",
     "builtNum": null,
     "operating": "USGS 年鉴产量：2023 年 6.6 万吨、2022 年 6.2 万吨",
     "opNum": null,
     "capRun": 0,
     "capRestart": 0,
     "status": "产能口径冲突大，不画进公司名义装机柱图（避免把受限有效产能与铭牌混画）",
     "caliber": "USGS Minerals Yearbook 2023 Tajikistan 表 2 列 TALCO Annual capacity 100 kt（表头注 e 估计），而常引历史设计产能 517 kt；前者更接近受限有效产能估计。塔吉克在 IAI 标 Tajikistan**（1/2020-Present），不在 IAI 报告列。",
     "asof": "USGS 2023 年鉴",
     "url": "https://pubs.usgs.gov/myb/vol3/2023/myb3-2023-tajikistan.pdf"
    }
   ],
   "curOut": [
    {
     "metric": "亚洲（除中国，不含 GCC）区域合计（IAI Asia (ex China)）",
     "country": "亚洲（除中国，不含 GCC）",
     "period": "2025",
     "pkey": "2025",
     "ptype": "年度(月加总)",
     "value": "485.9",
     "num": 485.9,
     "unit": "万吨",
     "caliber": "IAI Asia (ex China) 列 2025 年 12 个月官方月度值加总（4,859 kt ÷10）＝485.9 万吨，同比 +1.0%；由 SQL 视图 v_os_iai_period 实时给出，与海外总览页同源。",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "_src": "v_os_iai_period"
    },
    {
     "metric": "亚洲（除中国，不含 GCC）区域合计（IAI Asia (ex China)）",
     "country": "亚洲（除中国，不含 GCC）",
     "period": "2026 年 1—11 月",
     "pkey": "2026-01/2026-11",
     "ptype": "累计(月加总)",
     "value": "455.5",
     "num": 455.5,
     "unit": "万吨",
     "caliber": "IAI Asia (ex China) 列 2026 年 1—11 月官方月度值累计（4,555 kt ÷10）＝455.5 万吨；上年同期 444.4 万吨，同比 +2.50%。与海外总览页 1—11 月区域列同一 SQL 序列。",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "_src": "v_os_iai_period"
    },
    {
     "metric": "亚洲（除中国，不含 GCC）月度值（IAI Asia (ex China)）",
     "country": "亚洲（除中国，不含 GCC）",
     "period": "2026-11",
     "pkey": "2026-11",
     "ptype": "月度",
     "value": "41.7",
     "num": 41.7,
     "unit": "万吨",
     "caliber": "IAI Asia (ex China) 列 2026-11 单月官方值（417 kt ÷10）＝41.7 万吨，当月同比 +4.5%；与月度柱线图最后一根柱同源。",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "_src": "v_os_iai_monthly"
    },
    {
     "metric": "印度原铝冶炼产量（USGS 2025e）",
     "country": "印度",
     "period": "2025e",
     "pkey": "2025e",
     "ptype": "年度(USGS估计)",
     "value": "420.0",
     "num": 420.0,
     "unit": "万吨",
     "caliber": "USGS MCS 2026 铝章节 4,200 kt（e 估计值、三位有效数字舍入）；年末冶炼产能同为 4,200 kt。",
     "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
    },
    {
     "metric": "马来西亚原铝冶炼产量（USGS 2025e）",
     "country": "马来西亚",
     "period": "2025e",
     "pkey": "2025e",
     "ptype": "年度(USGS估计)",
     "value": "110.0",
     "num": 110.0,
     "unit": "万吨",
     "caliber": "USGS MCS 2026 铝章节 1,100 kt（2024 为 e1,050 kt 且经公司/政府报告大幅修订）；该国为 IAI ** 国，不在 IAI Asia (ex China) 报告列内。",
     "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
    },
    {
     "metric": "Vedanta Limited 原铝总产量（FY26）",
     "country": "印度",
     "period": "FY2026（2025-04—2026-03）",
     "pkey": "FY2026",
     "ptype": "财年产量",
     "value": "245.6",
     "num": 245.6,
     "unit": "万吨",
     "caliber": "Q4FY26 演示 Segment Summary：Total Aluminum Production 2,456 kt（FY25 2,422 kt，+1%）；Jharsuguda 1,857 kt + BALCO 599 kt。财年口径，不与 IAI 自然年列直接相加。",
     "url": "https://www.vedantalimited.com/uploads/investor-overview/financial-results/Q4FY26_Earnings_Presentation_final.pdf"
    },
    {
     "metric": "BALCO 热金属产量（FY2025-26）",
     "country": "印度",
     "period": "FY2025-26",
     "pkey": "FY2025-26",
     "ptype": "财年产量",
     "value": "59.8",
     "num": 59.8,
     "unit": "万吨",
     "caliber": "BALCO 年报 598 KT Hot Metal Production（Vedanta 演示列 599 kt，差 0.1 万吨舍入/口径差）；装机 0.9937 MTPA，含新线产能利用率 60%。与上行 Vedanta 含 BALCO 的口径重叠，不可相加。",
     "url": "https://d2cwogunyrfjf.cloudfront.net/wp-content/uploads/2026/08/Balco-AR-2025-26-Final-Double.pdf"
    },
    {
     "metric": "Hindalco 印度铝上游出货量（FY26，出货非产量）",
     "country": "印度",
     "period": "FY26（2025-04—2026-03）",
     "pkey": "FY26",
     "ptype": "财年出货(非产量)",
     "value": "135.0",
     "num": 135.0,
     "unit": "万吨",
     "caliber": "Q4 FY26 新闻稿 Aluminium Upstream Shipments 1,350 KT（FY25 1,327 KT）。这是出货量不是产量，仅作规模旁证，不与产量相加。",
     "url": "https://hindalco.com/media/press-releases/hindalco-results-q4-fy26"
    },
    {
     "metric": "NALCO 铸造金属产量（FY2025-26）",
     "country": "印度",
     "period": "FY2025-26",
     "pkey": "FY2025-26",
     "ptype": "财年铸造金属产量",
     "value": "47.2",
     "num": 47.2,
     "unit": "万吨",
     "caliber": "NALCO 2026-04-02 公告 Highest-ever Cast Metal: 4.72 Lakh Tonne（472 kt）。铸造金属口径与 IAI 液态原铝不同；Angul 电解装机 46 万吨。",
     "url": "https://nalcoindia.com/pre-rel/nalco-delivers-historic-fy26-performance-setting-new-benchmarks-in-production-and-sale?lang=or"
    },
    {
     "metric": "INALUM 原铝产量（2025，历史最高）",
     "country": "印度尼西亚",
     "period": "2025",
     "pkey": "2025",
     "ptype": "年度产量",
     "value": "28.0082",
     "num": 28.0082,
     "unit": "万吨",
     "caliber": "INALUM 2025 股东会公告 280,082 mt（销量 280,141 mt）；Pot Upgrading 后装机约 27.4 万吨/年，产量略超装机。KAI 产量官方未在财报披露吨数（ADRO 仅披露铝收入 5.224 亿美元）。",
     "url": "https://www.inalum.id/en/read/inalum-cetak-rekor-kinerja-dan-operasional-tertinggi-dalam-setengah-abad-perjalanan-perusahaan"
    },
    {
     "metric": "伊朗原铝产量（USGS 年鉴 FY2024）",
     "country": "伊朗",
     "period": "伊历 FY2024",
     "pkey": "FY2024-IR",
     "ptype": "财年产量(USGS年鉴)",
     "value": "60.4526",
     "num": 60.4526,
     "unit": "万吨",
     "caliber": "USGS MYB 2024 Iran 表 1 为 604,526 t（÷10,000＝60.4526 万吨），与四厂正文加总一致；伊朗在 IAI 为 ** 未报告国，不在左图 IAI 列内。",
     "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-iran.pdf"
    }
   ],
   "planOut": [],
   "planCap": [
    {
     "project": "INALUM Mempawah 铝冶炼厂（西加里曼丹）",
     "country": "印度尼西亚",
     "pkey": "2026-02-06",
     "kind": "在建未投产",
     "addition": "60.0 万吨/年原铝（未来新增，未计入现有装机）",
     "addNum": 60.0,
     "start": "2026-02-06 已动工；未披露投产日期",
     "status": "在建（配 SGAR 二期 100 万吨/年氧化铝与 Bukit Asam 供电，总投资约 62.3 亿美元）",
     "caliber": "未计入当前 INALUM 27.4 装机，属于未投产未来新增产能。",
     "url": "https://www.inalum.id/en/read/inalum-perkuat-hilirisasi-aluminium-nasional-melalui-pengembangan-terintegrasi-bauksit-alumina-aluminium-di-mempawah"
    },
    {
     "project": "Hindalco Aditya 冶炼厂分阶段扩建",
     "country": "印度",
     "pkey": "FY2028 / FY2029",
     "kind": "已公告投资未投产",
     "addition": "37.4 万吨/年（Ph1 18.1 + Ph2 19.3；BSE 公告约数 36）",
     "addNum": 37.4,
     "start": "Ph1 目标 FY2028、Ph2 目标 FY2029（Q2 FY26 演示）",
     "status": "已公告投资 ₹21,000 crore（BSE 2026-01-27）；未投产",
     "caliber": "取 Q2 FY26 演示与集团主席致辞一致的 37.4 万吨/年，BSE 公告 3.6 lakh t（36 万吨）为另一表述，差 1.4 万吨不强对齐。未计入现有 134 万吨上游装机。",
     "url": "https://www.hindalco.com/Upload/PDF/investor-presentation-q2fy26.pdf"
    },
    {
     "project": "KAI 北加里曼丹远期扩至 150 万吨/年（远期增量）",
     "country": "印度尼西亚",
     "pkey": "远期未定",
     "kind": "远期意向",
     "addition": "100 万吨/年（150 目标 − 50 一期，增量口径）",
     "addNum": 100.0,
     "start": "无投产日期（官网里程碑远期规划）",
     "status": "远期概念目标，无投资决议落地证明",
     "caliber": "150 万吨远期总目标中的一期 50 万吨已计入现有装机，本行只计剩余 100 万吨增量，避免与现有蓝段重复。",
     "url": "https://adarominerals.id/pages/view/sejarah.html"
    },
    {
     "project": "Vedanta Dhenkanal / Rayagada 绿地电解铝项目",
     "country": "印度",
     "pkey": "远期未定",
     "kind": "远期绿地",
     "addition": "300 万吨/年（3 MTPA smelter）",
     "addNum": 300.0,
     "start": "2026-03-31 官方新闻稿列为 pipeline；无投产日期",
     "status": "绿地概念推进（配 4,900 MW 电厂与 6 MTPA 氧化铝厂，总投资 ₹1.8 lakh crore）",
     "caliber": "出处为 Vedanta Aluminium 2026-03-31 官方新闻稿（非 Q4FY26 季报演示）；未披露 FID 与投产时点，不计入当前供给。",
     "url": "https://vedantaaluminium.com/media/press-releases/list/vedanta-aluminium-reaffirms-its-commitment-to-odisha-on-utkal-divas/"
    },
    {
     "project": "BALCO 新 525 kA 产线（装机内爬坡，不作未来新增）",
     "country": "印度",
     "pkey": "FY2026 起爬坡",
     "kind": "装机内爬坡",
     "addition": "43.5 万吨/年（已含在印度 464.37 与蓝段内，非未来新增）",
     "addNum": null,
     "start": "FY2026 内启动调试、产出首铝",
     "status": "装机内爬坡中（BALCO 含新线产能利用率 60%）",
     "caliber": "addNum 故意留空转定性落库，防止与 01 图现有装机重复计入数值型规划产能指标；设计规模 43.5 万吨已画在 01 蓝段与影响表第 3 组。",
     "url": "https://www.vedantalimited.com/uploads/investor-overview/financial-results/Q4FY26_Earnings_Presentation_final.pdf"
    },
    {
     "project": "KAI 北加里曼丹一期（装机内爬坡，不作未来新增）",
     "country": "印度尼西亚",
     "pkey": "2025年末起",
     "kind": "装机内爬坡",
     "addition": "50.0 万吨/年（已含在印尼 125.4 与蓝段内，非未来新增）",
     "addNum": null,
     "start": "2025 年末启动部分测试与调试",
     "status": "装机内爬坡中（目标 2026 年逐步达到满产）",
     "caliber": "addNum 留空转定性落库；50 万吨设计规模已在 01 印尼蓝段与影响表第 3 组体现。",
     "url": "https://adarominerals.id/pages/view/sejarah.html"
    }
   ],
   "capPolicy": [
    {
     "date": "2026-02-06",
     "pkey": "2026-02-06",
     "group": "已动工/已公告扩建（未计入现有装机）",
     "item": "INALUM Mempawah 铝冶炼厂 60 万吨/年动工",
     "capNum": 60.0,
     "valueText": "60",
     "condition": "正数＝未投产未来新增：2026-02-06 动工，配 100 万吨/年氧化铝（SGAR 二期）与 Bukit Asam 供电，未披露投产日；不计入当前装机。",
     "org": "PT INALUM（Persero）",
     "url": "https://www.inalum.id/en/read/inalum-perkuat-hilirisasi-aluminium-nasional-melalui-pengembangan-terintegrasi-bauksit-alumina-aluminium-di-mempawah"
    },
    {
     "date": "2026-01-27（分期见 Q2 演示）",
     "pkey": "2026-01-27",
     "group": "已动工/已公告扩建（未计入现有装机）",
     "item": "Hindalco Aditya 冶炼厂扩建（取分期 37.4，BSE 约数 36）",
     "capNum": 37.4,
     "valueText": "37.4",
     "condition": "正数＝已公告投资未投产：取 Q2 FY26 分期 181 kt（FY28）+193 kt（FY29）与主席致辞 37.4 万吨；BSE 公告 36 万吨/年、₹21,000 crore 并列。未计入现有 134 万吨装机。",
     "org": "Hindalco Industries",
     "url": "https://www.hindalco.com/Upload/PDF/se-intimation-hindalco-announces-rs21000cr-frp-facilities-odisha.pdf"
    },
    {
     "date": "2026-03-31",
     "pkey": "2026-03-31",
     "group": "远期概念/意向扩产（未计入现有装机，无 FID）",
     "item": "Vedanta 奥里萨邦 Dhenkanal/Rayagada 绿地 3 MTPA 电解铝项目",
     "capNum": 300.0,
     "valueText": "300",
     "condition": "正数＝远期绿地概念上限：官方新闻稿列 ₹1.8 lakh crore 投资管线（含 3 MTPA 铝厂、4,900 MW 电厂、6 MTPA 氧化铝厂），无 FID 与投产时点（已更正原稿错误链接）。",
     "org": "Vedanta Aluminium Metal Limited",
     "url": "https://vedantaaluminium.com/media/press-releases/list/vedanta-aluminium-reaffirms-its-commitment-to-odisha-on-utkal-divas/"
    },
    {
     "date": "官网里程碑（2026-12 核）",
     "pkey": "2026-12-25",
     "group": "远期概念/意向扩产（未计入现有装机，无 FID）",
     "item": "KAI 远期由 50 万吨扩至 150 万吨/年（本行只计增量 100）",
     "capNum": 100.0,
     "valueText": "100",
     "condition": "正数＝远期意向增量：一期 50 万吨已计入现有装机蓝段，这里只计 150−50 的远期增量；无投产日期与投资决议公告。",
     "org": "PT Alamtri Minerals Indonesia Tbk",
     "url": "https://adarominerals.id/pages/view/sejarah.html"
    },
    {
     "date": "第 67 届 AGM 致辞（2026 核）",
     "pkey": "2026-12-25",
     "group": "远期概念/意向扩产（未计入现有装机，无 FID）",
     "item": "Hindalco Mahan 冶炼厂扩建处于评估中（无单厂吨数）",
     "capNum": null,
     "valueText": "—",
     "condition": "官方致辞称 Mahan 类似扩建「正在评估中」，仅说 Aditya＋Mahan 使冶炼产能超 200 万吨/年，未给 Mahan 精确吨数；不以 200−134−37.4 反推填数。",
     "org": "Aditya Birla 集团 / Hindalco",
     "url": "https://www.adityabirla.com/zh/media/stories/chairman-kumar-mangalam-birlas-speech-at-the-67th-agm-of-hindalco-industries-limited"
    },
    {
     "date": "FY2026 起（年报核）",
     "pkey": "FY2026",
     "group": "装机内新线爬坡（已含于现有产能）",
     "item": "BALCO 43.5 万吨新线调试爬坡（装机内规模）",
     "capNum": 43.5,
     "valueText": "43.5",
     "condition": "装机口径非未来新增：已含在印度 464.37 装机与本图 01 蓝段内；是设计装机而非净增产量，绝不可再加到现有产能或第 1 组上（含新线利用率 60%）。",
     "org": "Vedanta Limited / BALCO",
     "url": "https://d2cwogunyrfjf.cloudfront.net/wp-content/uploads/2026/08/Balco-AR-2025-26-Final-Double.pdf"
    },
    {
     "date": "2025 年末起调试",
     "pkey": "2025-12",
     "group": "装机内新线爬坡（已含于现有产能）",
     "item": "KAI 北加里曼丹一期 50 万吨/年调试爬坡（装机内规模）",
     "capNum": 50.0,
     "valueText": "50",
     "condition": "装机口径非未来新增：已含在印尼 125.4 装机与 01 蓝段内；官方披露 2026 年逐步扩槽达满产，但未给精确已达产吨数，数字为设计装机。",
     "org": "AlamTri Minerals / KAI",
     "url": "https://adarominerals.id/pages/view/sejarah.html"
    },
    {
     "date": "2026-11-25（LME 公告）",
     "pkey": "2026-11-25",
     "group": "装机内新线爬坡（已含于现有产能）",
     "item": "HCAI Morowali 厂 48 万吨/年装机（LME 公告口径，补原稿漏计）",
     "capNum": 48.0,
     "valueText": "48",
     "condition": "装机口径非未来新增：数字为 LME 26/285 公告 plant capacity 480,000 mt，已含在印尼 125.4 装机与 01 蓝段内，不代表当年净增产量。",
     "org": "伦敦金属交易所（LME）/ PT HCAI",
     "url": "https://www.lme.com/-/media/files/news/notices/2026/11/brands-26-285-listing-of-high-grade-primary-aluminium-brand-hcai.pdf"
    },
    {
     "date": "2024-09 火灾 → 2025 修复",
     "pkey": "2025-H2",
     "group": "减少/受损恢复事件（未披露精确吨数）",
     "item": "Press Metal Samalaju 三期火灾停产与全部修复",
     "capNum": null,
     "valueText": "—",
     "condition": "年报确认受损电解槽已全部修复、2025 下半年熔融铝产量恢复至铭牌 98%；IAR 未给受损槽产能吨数，故不按比例倒推减产或恢复吨数（显示 — 而非 0）。",
     "org": "Press Metal Aluminium Holdings Berhad",
     "url": "https://www.pressmetal.com/pdf/PMetal-IAR2025.pdf"
    }
   ],
   "events": [
    {
     "date": "2026-11-25",
     "org": "伦敦金属交易所（LME 公告 26/285）",
     "type": "品牌上市 / 产能锚点",
     "tone": "policy",
     "title": "LME 批准印尼 HCAI 高纯铝品牌，官方公告载年产能 48 万吨",
     "impact": "PT Hua Chin Aluminum Indonesia（Morowali，480,000 mt/年）立即获准交割，仓单自 12 月 2 日签发；补入印尼现有装机",
     "url": "https://www.lme.com/-/media/files/news/notices/2026/11/brands-26-285-listing-of-high-grade-primary-aluminium-brand-hcai.pdf"
    },
    {
     "date": "截至 2026-09-30（9M26 财报）",
     "org": "Alamtri Resources Indonesia（ADRO）",
     "type": "官方财报披露",
     "tone": "good",
     "title": "KAI 铝业务 9M2026 实现销售收入 5.224 亿美元（其中出口 5.116 亿美元）",
     "impact": "期末铝存货 2.382 亿美元；69,400 吨为 LME 铝价套保衍生品名义吨数（非实物销量），官方未给产量吨数，券商 24.9 万吨产量估计不入库",
     "url": "https://www.alamtri.com/files/news/berkas_eng/2365/FS%20Alamtri%20Resources%20Indonesia%20Tbk%2030%20Sep%202026.pdf"
    },
    {
     "date": "2026-06-19",
     "org": "INALUM（2025 年度股东会）",
     "type": "产量纪录 / 技改",
     "tone": "good",
     "title": "2025 产量 280,082 mt 创 50 年新高；Pot Upgrading 后装机约 27.4 万吨/年",
     "impact": "170 台 Potline 2 槽升至 235 kA；销量 280,141 mt，产量超技改后装机（负荷比约 102.2%）",
     "url": "https://www.inalum.id/en/read/inalum-cetak-rekor-kinerja-dan-operasional-tertinggi-dalam-setengah-abad-perjalanan-perusahaan"
    },
    {
     "date": "2026-04-02",
     "org": "NALCO（印度国企）",
     "type": "产量纪录",
     "tone": "good",
     "title": "FY2025-26 铸造金属产量 4.72 lakh 吨（47.2 万吨）创历史新高",
     "impact": "Cast Metal 铸造口径，Angul 电解装机 46 万吨/年；氧化铝煅烧 22.75 LT、铝销量 4.74 LT",
     "url": "https://nalcoindia.com/pre-rel/nalco-delivers-historic-fy26-performance-setting-new-benchmarks-in-production-and-sale?lang=or"
    },
    {
     "date": "2026-03-31",
     "org": "Vedanta Aluminium Metal Limited",
     "type": "远期绿地规划",
     "tone": "policy",
     "title": "官方新闻稿重申奥里萨邦 ₹1.8 lakh crore 绿地投资管线（含 300 万吨/年电解铝）",
     "impact": "Dhenkanal/Rayagada 项目含 3 MTPA 铝厂＋4,900 MW 电厂＋6 MTPA 氧化铝厂；属远期概念无 FID，已更正原稿误挂链接",
     "url": "https://vedantaaluminium.com/media/press-releases/list/vedanta-aluminium-reaffirms-its-commitment-to-odisha-on-utkal-divas/"
    },
    {
     "date": "2026-02-06",
     "org": "INALUM / MIND ID",
     "type": "项目动工",
     "tone": "policy",
     "title": "Mempawah 60 万吨/年铝冶炼厂与 100 万吨/年氧化铝（SGAR 二期）正式动工",
     "impact": "总投资 Rp104.55 triliun（约 62.3 亿美元）；未披露投产日，计入未来扩建组（未计入现有装机）",
     "url": "https://www.inalum.id/en/read/inalum-perkuat-hilirisasi-aluminium-nasional-melalui-pengembangan-terintegrasi-bauksit-alumina-aluminium-di-mempawah"
    },
    {
     "date": "2026-02-06",
     "org": "USGS（MCS 2026）",
     "type": "官方统计发布",
     "tone": "neutral",
     "title": "2025e 印度产量/年末产能均 420 万吨、马来西亚产量 110 万吨（产能 108 万吨）",
     "impact": "2025e 为估计值；马来西亚 2024 产量据公司与政府报告大幅修订",
     "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
    },
    {
     "date": "2026-01-27",
     "org": "Hindalco（BSE/NSE 披露）",
     "type": "扩建公告",
     "tone": "policy",
     "title": "宣布 ₹21,000 crore、36 万吨/年 Aditya 冶炼厂扩建（分期演示 37.4 万吨）",
     "impact": "Q2 演示 Ph1 18.1 万吨 FY28 + Ph2 19.3 万吨 FY29 与主席致辞 37.4 万吨一致；BSE 36 万为约数口径差",
     "url": "https://www.hindalco.com/Upload/PDF/se-intimation-hindalco-announces-rs21000cr-frp-facilities-odisha.pdf"
    },
    {
     "date": "FY2026（截至 2026-03）",
     "org": "Vedanta Limited / BALCO",
     "type": "产量纪录 / 新线爬坡",
     "tone": "good",
     "title": "Vedanta FY26 原铝产量 2,456 kt 创纪录；BALCO 装机升至 0.9937 MTPA",
     "impact": "Jharsuguda 1,857 kt＋BALCO 599 kt；BALCO 新 525 kA 线 43.5 万吨装机内爬坡，含新线利用率 60%",
     "url": "https://www.vedantalimited.com/uploads/investor-overview/financial-results/Q4FY26_Earnings_Presentation_final.pdf"
    },
    {
     "date": "2025 下半年（IAR 2025 披露）",
     "org": "Press Metal",
     "type": "火灾修复 / 满负荷",
     "tone": "good",
     "title": "Samalaju 三期火灾受损槽全数修复，熔融铝产量达铭牌 98%",
     "impact": "总冶炼产能 1.08 Mt/年；属既有产能恢复而非新增装机，受损吨数官方未披露",
     "url": "https://www.pressmetal.com/pdf/PMetal-IAR2025.pdf"
    }
   ],
   "sourceGroups": [
    {
     "group": "官方统计、矿产年鉴与 LME 交易所公告",
     "items": [
      {
       "label": "IAI Primary Aluminium Production（Includes 与月度 CSV）",
       "url": "https://international-aluminium.org/statistics/primary-aluminium-production/"
      },
      {
       "label": "USGS MCS 2026 铝章节（印度/马来西亚 2025e）",
       "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
      },
      {
       "label": "USGS 2024 Iran 矿产年鉴（四厂产能 82.7 万吨、产量 60.45 万吨）",
       "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-iran.pdf"
      },
      {
       "label": "USGS 2023 Tajikistan 矿产年鉴（TALCO 表 2 产能 10 万吨 e）",
       "url": "https://pubs.usgs.gov/myb/vol3/2023/myb3-2023-tajikistan.pdf"
      },
      {
       "label": "LME 公告 26/285（批准 HCAI 品牌，产能 48 万吨/年）",
       "url": "https://www.lme.com/-/media/files/news/notices/2026/11/brands-26-285-listing-of-high-grade-primary-aluminium-brand-hcai.pdf"
      }
     ]
    },
    {
     "group": "印度企业年报、交易所披露与官方新闻稿",
     "items": [
      {
       "label": "Vedanta Q4FY26 业绩演示（产量 2,456 kt）",
       "url": "https://www.vedantalimited.com/uploads/investor-overview/financial-results/Q4FY26_Earnings_Presentation_final.pdf"
      },
      {
       "label": "BALCO 2025-26 年报（装机 0.9937 MTPA、利用率 60%）",
       "url": "https://d2cwogunyrfjf.cloudfront.net/wp-content/uploads/2026/08/Balco-AR-2025-26-Final-Double.pdf"
      },
      {
       "label": "Vedanta Aluminium 运营页（旧 BALCO 口径对照）",
       "url": "https://vedantaaluminium.com/?p=19/"
      },
      {
       "label": "Vedanta 2026-03-31 官方新闻稿（3 MTPA 绿地出处）",
       "url": "https://vedantaaluminium.com/media/press-releases/list/vedanta-aluminium-reaffirms-its-commitment-to-odisha-on-utkal-divas/"
      },
      {
       "label": "Hindalco IAR 业务概览（上游产能 134 万吨）",
       "url": "https://www.hindalco.com/iar-summary-online-report-2026/pdf/Our%20Business%20at%20a%20Glance.pdf"
      },
      {
       "label": "Hindalco Q4 FY26 业绩稿（上游出货 1,350 KT）",
       "url": "https://hindalco.com/media/press-releases/hindalco-results-q4-fy26"
      },
      {
       "label": "Hindalco Q2 FY26 演示（Aditya 181+193 kt）",
       "url": "https://www.hindalco.com/Upload/PDF/investor-presentation-q2fy26.pdf"
      },
      {
       "label": "Hindalco BSE 公告（2026-01-27 ₹21,000 cr / 36 万吨）",
       "url": "https://www.hindalco.com/Upload/PDF/se-intimation-hindalco-announces-rs21000cr-frp-facilities-odisha.pdf"
      },
      {
       "label": "Aditya Birla 主席 67 届 AGM 致辞（37.4 与 Mahan 评估）",
       "url": "https://www.adityabirla.com/zh/media/stories/chairman-kumar-mangalam-birlas-speech-at-the-67th-agm-of-hindalco-industries-limited"
      },
      {
       "label": "NALCO FY26 业绩公告（铸造金属 4.72 LT）",
       "url": "https://nalcoindia.com/pre-rel/nalco-delivers-historic-fy26-performance-setting-new-benchmarks-in-production-and-sale?lang=or"
      },
      {
       "label": "NALCO 官网（Angul 冶炼 460,000 MT）",
       "url": "https://nalcoindia.com/"
      }
     ]
    },
    {
     "group": "马来西亚与印尼企业一手年报、公告与财报",
     "items": [
      {
       "label": "Press Metal IAR 2025（1.08 Mt 与熔融铝 98%）",
       "url": "https://www.pressmetal.com/pdf/PMetal-IAR2025.pdf"
      },
      {
       "label": "INALUM 官网首页（275,000 t/年宣传口径）",
       "url": "https://inalum.id/en/"
      },
      {
       "label": "INALUM 2025 股东会公告（280,082 mt、技改后约 27.4 万吨）",
       "url": "https://www.inalum.id/en/read/inalum-cetak-rekor-kinerja-dan-operasional-tertinggi-dalam-setengah-abad-perjalanan-perusahaan"
      },
      {
       "label": "INALUM Mempawah 60 万吨冶炼厂动工公告",
       "url": "https://www.inalum.id/en/read/inalum-perkuat-hilirisasi-aluminium-nasional-melalui-pengembangan-terintegrasi-bauksit-alumina-aluminium-di-mempawah"
      },
      {
       "label": "AlamTri Minerals 历程页（KAI 50 万吨调试与 150 万吨远期）",
       "url": "https://adarominerals.id/pages/view/sejarah.html"
      },
      {
       "label": "ADRO 9M2026 合并财报（铝收入 5.224 亿美元、套保名义 69,400 吨）",
       "url": "https://www.alamtri.com/files/news/berkas_eng/2365/FS%20Alamtri%20Resources%20Indonesia%20Tbk%2030%20Sep%202026.pdf"
      },
      {
       "label": "ADRO 关于 KAI 套保的法定披露（2025 末起调试扩槽）",
       "url": "https://www.alamtri.com/files/news/berkas_eng/2363/ADRO_Keterbukaan%20Informasi_AlamTri%20-%20KAI_English.pdf"
      }
     ]
    },
    {
     "group": "哈萨克斯坦与土耳其公司官方产能页",
     "items": [
      {
       "label": "ERG 官网 Kazakhstan Aluminium Smelter（25 万吨/年）",
       "url": "https://erg.kz/en/enterprises/ao-kazaxstanskii-elektroliznyi-zavod-kez"
      },
      {
       "label": "Eti Alüminyum 官网 About Us（cast products 16 万吨非电解）",
       "url": "https://www.etialuminyum.com/en/hakkimizda"
      }
     ]
    }
   ],
   "usgsOutYearLabel": "2025e",
   "powerPrices": [],
   "capPolicyGroups": [
    {
     "group": "已动工/已公告扩建（未计入现有装机）",
     "subtotal": "97.4",
     "sumValue": 97.4,
     "numericCount": 2,
     "rowCount": 2,
     "caption": "本组数值行加总（共 2 行带数字）"
    },
    {
     "group": "远期概念/意向扩产（未计入现有装机，无 FID）",
     "subtotal": "400",
     "sumValue": 400.0,
     "numericCount": 2,
     "rowCount": 3,
     "caption": "本组数值行加总（共 2 行带数字）"
    },
    {
     "group": "装机内新线爬坡（已含于现有产能）",
     "subtotal": "141.5",
     "sumValue": 141.5,
     "numericCount": 3,
     "rowCount": 3,
     "caption": "本组数值行加总（共 3 行带数字）"
    },
    {
     "group": "减少/受损恢复事件（未披露精确吨数）",
     "subtotal": "—",
     "sumValue": null,
     "numericCount": 0,
     "rowCount": 1,
     "caption": "本组数值行加总（共 0 行带数字）"
    }
   ],
   "impactByKind": [
    {
     "tonnage_kind": "conditional_future",
     "row_count": 2,
     "sum_value": 400.0,
     "neg_sum": null,
     "pos_sum": 400.0
    },
    {
     "tonnage_kind": "in_shell",
     "row_count": 3,
     "sum_value": 141.5,
     "neg_sum": null,
     "pos_sum": 141.5
    },
    {
     "tonnage_kind": "ongoing_nominal",
     "row_count": 2,
     "sum_value": 97.4,
     "neg_sum": null,
     "pos_sum": 97.4
    }
   ],
   "v2": {
    "dataAsOf": "2026-11",
    "curYear": 2026,
    "upto": 11,
    "comparisonYear": "2025",
    "reviewDue": [
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_cappol:asiaExCn:3",
      "title": "KAI 远期由 50 万吨扩至 150 万吨/年（本行只计增量 100）",
      "due_date": "2026-12-25",
      "date_precision": "day",
      "days_delta": -4,
      "status": "review"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_cappol:asiaExCn:2",
      "title": "Vedanta 奥里萨邦 Dhenkanal/Rayagada 绿地 3 MTPA 电解铝项目",
      "due_date": "2026-12-25",
      "date_precision": "day",
      "days_delta": -4,
      "status": "review"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_cappol:asiaExCn:4",
      "title": "Hindalco Mahan 冶炼厂扩建处于评估中（无单厂吨数）",
      "due_date": "2026-12-25",
      "date_precision": "day",
      "days_delta": -4,
      "status": "active"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_cappol:asiaExCn:7",
      "title": "HCAI Morowali 厂 48 万吨/年装机（LME 公告口径，补原稿漏计）",
      "due_date": "2026-11-25",
      "date_precision": "day",
      "days_delta": -34,
      "status": "active"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_event:asiaExCn:0",
      "title": "LME 批准印尼 HCAI 高纯铝品牌，官方公告载年产能 48 万吨",
      "due_date": "2026-11-25",
      "date_precision": "day",
      "days_delta": -34,
      "status": "active"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_event:asiaExCn:3",
      "title": "FY2025-26 铸造金属产量 4.72 lakh 吨（47.2 万吨）创历史新高",
      "due_date": "2026-04-02",
      "date_precision": "day",
      "days_delta": -271,
      "status": "active"
     }
    ],
    "reviewDueTotal": 16,
    "kpi": {
     "iai_url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "m_period": "2026-11",
     "m_val": 41.7,
     "m_yoy": 4.5,
     "ytd_label": "2026 年 1—11 月",
     "ytd_val": 455.5,
     "ytd_yoy": 2.5,
     "cap_n": 5,
     "cap_sum": 805.47,
     "cap_pmin": "2024-03",
     "cap_pmax": "2026-12",
     "usgs_cap_n": 2,
     "usgs_cap_sum": 528.0,
     "same_cov_n": 2,
     "same_cov_cur": 572.37,
     "same_cov_usgs": 528.0,
     "same_cov_ratio": 108.4,
     "reboot_idle": null,
     "perm_idle_exit": null,
     "ongoing_sum": 97.4,
     "realized_sum": null,
     "shock_sum": null
    },
    "countryCap": [
     {
      "country_code": "IN",
      "name": "印度",
      "value": 464.37,
      "unit": "万吨/年",
      "period": "2025-04",
      "display_period": "FY2025-26 年报 / 官网 2026-12 核读",
      "caliber": "[reg:asiaExCn] 建成/批复产能展示原文：464.37｜地区子页：亚洲（除中国，不含 GCC）｜国家加总：Vedanta 284.37 + Hindalco 134 + NALCO 46（印度）｜在产说明：三家冶炼主体均运行；BALCO 43.5 万吨新线爬坡（含新线利用率 60%）｜状态：无披露闲置电解产能；蓝段 43.5 为装机内爬坡新线，绿段 420.87 为扣减后基数｜Vedanta 284.37 = Jharsuguda 185（官网 1.85 MTPA）+ BALCO 年报装机 99.37（官网运营页仍写旧值 0.58 MTPA，差 41.37 万吨）；Hindalco 134（IAR 上游 1.34 million MT）；NALCO 46（官网 Angul 4,60,000 MT）。绿段 420.87＝本库按 464.37−43.5 倒算，非公司单列数。USGS 2025e 年末产能 420 万吨。｜时点说明：FY2025-26 年报 / 官网 2026-12 核读",
      "source_label": "国家加总：Vedanta 284.37 + Hindalco 134 + NALCO 46",
      "seg_run": 420.87,
      "seg_restart": 43.5,
      "seg_idle": null,
      "seg_sum": 464.37,
      "unsplit_residual": 0.0,
      "usgs_cap": 420.0,
      "usgs_cap_period": "2025-12-31",
      "usgs_out": 420.0,
      "url": "https://d2cwogunyrfjf.cloudfront.net/wp-content/uploads/2026/08/Balco-AR-2025-26-Final-Double.pdf",
      "assets": [
       {
        "code": "IN_ADITYA",
        "name_zh": "Aditya 冶炼厂扩建",
        "name_en": "Hindalco Aditya Smelter Expansion",
        "operator_label": "Hindalco Aditya Smelter Expansion",
        "power_type": "coal",
        "status": "planned",
        "brief_zh": "印度 Hindalco 旗下冶炼厂扩建项目",
        "ref_cap": 37.4,
        "ref_period": "FY2028",
        "url": "https://www.hindalco.com/Upload/PDF/se-intimation-hindalco-announces-rs21000cr-frp-facilities-odisha.pdf"
       },
       {
        "code": "IN_DHENKANAL",
        "name_zh": "Vedanta Dhenkanal 绿地项目",
        "name_en": "Vedanta Dhenkanal Greenfield Project",
        "operator_label": "Vedanta Dhenkanal Greenfield Project",
        "power_type": "coal",
        "status": "planned",
        "brief_zh": "印度 Vedanta 远期绿地新建 3 MTPA 电解铝意向项目",
        "ref_cap": 300.0,
        "ref_period": "远期未定",
        "url": "https://vedantaaluminium.com/media/press-releases/list/vedanta-aluminium-reaffirms-its-commitment-to-odisha-on-utkal-divas/"
       },
       {
        "code": "IN_BALCO",
        "name_zh": "BALCO 新线",
        "name_en": "BALCO Expansion Line",
        "operator_label": "BALCO Expansion Line",
        "power_type": "coal",
        "status": "ramping",
        "brief_zh": "印度 BALCO 43.5 万吨新线调试爬坡（装机内规模）",
        "ref_cap": 43.5,
        "ref_period": "FY2026",
        "url": "https://d2cwogunyrfjf.cloudfront.net/wp-content/uploads/2026/08/Balco-AR-2025-26-Final-Double.pdf"
       }
      ]
     },
     {
      "country_code": "ID",
      "name": "印度尼西亚",
      "value": 125.4,
      "unit": "万吨/年",
      "period": "2026-11-25",
      "display_period": "2025 年报 / 2026-11-25 LME 公告",
      "caliber": "[reg:asiaExCn] 建成/批复产能展示原文：125.4｜地区子页：亚洲（除中国，不含 GCC）｜INALUM 27.4 + KAI 50.0 + HCAI 48.0（印度尼西亚）｜在产说明：INALUM 正常在产（2025 产 28.01 万吨）；KAI 50 调试爬坡、HCAI 48 新建爬坡｜状态：无披露停产闲置；蓝段 98＝KAI 50＋HCAI 48 新建产线装机｜INALUM 取 2025 股东会公告 Pot Upgrading 后约 274,000 t/年（官网首页仍写旧整数 275,000）。KAI 50 为 ADMR 官网一期设计产能（2025 末起部分测试调试）。HCAI 48 为 LME 公告 26/285 明载 Annual plant capacity: 480,000mt（PT Hua Chin Aluminum Indonesia，Morowali，青山/华峰合资）——Hy 原稿漏计已补。另有 Mempawah 60 动工未投产，不在本柱。｜时点说明：2025 年报 / 2026-11-25 LME 公告",
      "source_label": "INALUM 27.4 + KAI 50.0 + HCAI 48.0",
      "seg_run": 27.4,
      "seg_restart": 98.0,
      "seg_idle": null,
      "seg_sum": 125.4,
      "unsplit_residual": 0.0,
      "usgs_cap": null,
      "usgs_cap_period": null,
      "usgs_out": null,
      "url": "https://www.lme.com/-/media/files/news/notices/2026/11/brands-26-285-listing-of-high-grade-primary-aluminium-brand-hcai.pdf",
      "assets": [
       {
        "code": "ID_MEMPAWAH",
        "name_zh": "Mempawah 铝厂（INALUM）",
        "name_en": "INALUM Mempawah Smelter",
        "operator_label": "INALUM Mempawah Smelter",
        "power_type": "hydro",
        "status": "planned",
        "brief_zh": "印尼 INALUM 60 万吨/年新建冶炼项目，已动工",
        "ref_cap": 60.0,
        "ref_period": "2026-02-06",
        "url": "https://www.inalum.id/en/read/inalum-perkuat-hilirisasi-aluminium-nasional-melalui-pengembangan-terintegrasi-bauksit-alumina-aluminium-di-mempawah"
       },
       {
        "code": "ID_KAI",
        "name_zh": "KAI 北加里曼丹铝厂",
        "name_en": "Kaltara Aluminium Indonesia (KAI)",
        "operator_label": "Kaltara Aluminium Indonesia (KAI)",
        "power_type": "hydro",
        "status": "ramping",
        "brief_zh": "印尼北加里曼丹一期 50 万吨/年项目爬坡，远期规划扩至 150 万吨/年",
        "ref_cap": 100.0,
        "ref_period": "远期未定",
        "url": "https://adarominerals.id/pages/view/sejarah.html"
       },
       {
        "code": "ID_HCAI",
        "name_zh": "HCAI Morowali 铝厂",
        "name_en": "HCAI Morowali",
        "operator_label": "HCAI Morowali",
        "power_type": "coal",
        "status": "ramping",
        "brief_zh": "印尼 Morowali 48 万吨/年铝厂装机爬坡",
        "ref_cap": 48.0,
        "ref_period": "2026-11-25",
        "url": "https://www.lme.com/-/media/files/news/notices/2026/11/brands-26-285-listing-of-high-grade-primary-aluminium-brand-hcai.pdf"
       }
      ]
     },
     {
      "country_code": "MY",
      "name": "马来西亚",
      "value": 108.0,
      "unit": "万吨/年",
      "period": "2025-12-31",
      "display_period": "2025-12-31（IAR 2025）",
      "caliber": "[reg:asiaExCn] 建成/批复产能展示原文：108｜地区子页：亚洲（除中国，不含 GCC）｜Press Metal（Mukah + Samalaju 系列冶炼厂）（马来西亚）｜在产说明：2025 下半年熔融铝产量达铭牌 98%（官方只给比例不给绝对吨数）｜状态：2024 年 Samalaju 三期火灾受损槽已全部修复，无披露闲置产能｜Press Metal IAR 2025：midstream smelting capacity of 1.08 million tonnes per annum as at the end of 2025（熔融铝 98% 是下半年产量比铭牌比例，不折算成在产产能数）。马来西亚在 IAI 标 ** 未报告国，USGS 2025e 产量 110 万吨不在 IAI Asia (ex China) 列内。｜时点说明：2025-12-31（IAR 2025）",
      "source_label": "Press Metal（Mukah + Samalaju 系列冶炼厂）",
      "seg_run": 108.0,
      "seg_restart": null,
      "seg_idle": null,
      "seg_sum": 108.0,
      "unsplit_residual": 0.0,
      "usgs_cap": 108.0,
      "usgs_cap_period": "2025-12-31",
      "usgs_out": 110.0,
      "url": "https://www.pressmetal.com/pdf/PMetal-IAR2025.pdf",
      "assets": []
     },
     {
      "country_code": "IR",
      "name": "伊朗",
      "value": 82.7,
      "unit": "万吨/年",
      "period": "2024-03",
      "display_period": "USGS 2024 年鉴（伊历 FY2024）",
      "caliber": "[reg:asiaExCn] 建成/批复产能展示原文：82.7｜地区子页：亚洲（除中国，不含 GCC）｜四家电解厂：SALCO 30 + Almahdi 25.7 + IRALCO 23 + Jajarm 4（伊朗）｜在产说明：伊历 FY2024 四厂原铝产量合计 60.45 万吨（USGS 表 1 为 604,526 t）｜状态：USGS 设施表年产能均带 e（估计值）；未披露停产闲置槽吨数｜USGS Minerals Yearbook 2024 Iran 设施表：Almahdi 257,000e、IAC Jajarm 40,000e、IRALCO Arak 230,000e、SALCO 300,000e t/年，合计 827,000 t/年（82.7 万吨/年，e 为 USGS 估计值）。伊朗在 IAI 标 Iran**（1/1997-Present），其产量不计入左图 IAI 列。｜时点说明：USGS 2024 年鉴（伊历 FY2024）",
      "source_label": "四家电解厂：SALCO 30 + Almahdi 25.7 + IRALCO 23 + Jajarm 4",
      "seg_run": 82.7,
      "seg_restart": null,
      "seg_idle": null,
      "seg_sum": 82.7,
      "unsplit_residual": 0.0,
      "usgs_cap": null,
      "usgs_cap_period": null,
      "usgs_out": null,
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-iran.pdf",
      "assets": []
     },
     {
      "country_code": "KZ",
      "name": "哈萨克斯坦",
      "value": 25.0,
      "unit": "万吨/年",
      "period": "2026-12",
      "display_period": "ERG 官网当前页（2026-12 核读）",
      "caliber": "[reg:asiaExCn] 建成/批复产能展示原文：25｜地区子页：亚洲（除中国，不含 GCC）｜Kazakhstan Aluminium Smelter JSC（ERG，巴甫洛达尔）（哈萨克斯坦）｜在产说明：25（哈萨克斯坦唯一原铝生产商，90% 产品出口）｜状态：正常运行（ERG 官网口径）｜ERG 官网企业页「250 thousand tonnes of high-grade aluminium per annum」，URL 已改为实测可打开的规范地址（不带 www/index.php）。KAS 为 IAI Asia (ex China) 无 ** 报告国。｜时点说明：ERG 官网当前页（2026-12 核读）",
      "source_label": "Kazakhstan Aluminium Smelter JSC（ERG，巴甫洛达尔）",
      "seg_run": 25.0,
      "seg_restart": null,
      "seg_idle": null,
      "seg_sum": 25.0,
      "unsplit_residual": 0.0,
      "usgs_cap": null,
      "usgs_cap_period": null,
      "usgs_out": null,
      "url": "https://erg.kz/en/enterprises/ao-kazaxstanskii-elektroliznyi-zavod-kez",
      "assets": []
     }
    ],
    "coveredCountryCount": 5,
    "usgsAnnual": [
     {
      "comparison_year": "2025",
      "country_code": "IN",
      "name": "印度",
      "out_value": 420.0,
      "out_is_estimate": 1,
      "out_period": "2025",
      "cap_value": 420.0,
      "cap_period": "2025-12-31",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
     },
     {
      "comparison_year": "2025",
      "country_code": "MY",
      "name": "马来西亚",
      "out_value": 110.0,
      "out_is_estimate": 1,
      "out_period": "2025",
      "cap_value": 108.0,
      "cap_period": "2025-12-31",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
     }
    ],
    "usgsMybExtra": [
     {
      "year_key": "FY2024",
      "country_code": "IR",
      "name": "伊朗",
      "value": 60.4526,
      "is_estimate": 1,
      "period": "FY2024",
      "scope_basis": "usgs_myb_est",
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-iran.pdf",
      "comparison_year": "FY2024",
      "out_value": 60.4526,
      "out_is_estimate": 1,
      "out_period": "FY2024"
     }
    ],
    "usgsChartMode": "comparison",
    "usgsChartRows": [
     {
      "comparison_year": "2025",
      "country_code": "IN",
      "name": "印度",
      "out_value": 420.0,
      "out_is_estimate": 1,
      "out_period": "2025",
      "cap_value": 420.0,
      "cap_period": "2025-12-31",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
     },
     {
      "comparison_year": "2025",
      "country_code": "MY",
      "name": "马来西亚",
      "out_value": 110.0,
      "out_is_estimate": 1,
      "out_period": "2025",
      "cap_value": 108.0,
      "cap_period": "2025-12-31",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
     }
    ],
    "planCountry": [
     {
      "country_code": "IN",
      "name": "印度",
      "tonnage_kind": "conditional_future",
      "n": 1,
      "sum_value": 300.0
     },
     {
      "country_code": "ID",
      "name": "印度尼西亚",
      "tonnage_kind": "conditional_future",
      "n": 1,
      "sum_value": 100.0
     },
     {
      "country_code": "ID",
      "name": "印度尼西亚",
      "tonnage_kind": "ongoing_nominal",
      "n": 1,
      "sum_value": 60.0
     },
     {
      "country_code": "IN",
      "name": "印度",
      "tonnage_kind": "ongoing_nominal",
      "n": 1,
      "sum_value": 37.4
     }
    ],
    "planItems": [
     {
      "id": 1469,
      "tonnage_kind": "conditional_future",
      "value": 300.0,
      "unit": "万吨/年",
      "display_period": "2026-03-31",
      "period": "2026-03-31",
      "item": "Vedanta 奥里萨邦 Dhenkanal/Rayagada 绿地 3 MTPA 电解铝项目",
      "country_name": "印度",
      "url": "https://vedantaaluminium.com/media/press-releases/list/vedanta-aluminium-reaffirms-its-commitment-to-odisha-on-utkal-divas/"
     },
     {
      "id": 1470,
      "tonnage_kind": "conditional_future",
      "value": 100.0,
      "unit": "万吨/年",
      "display_period": "官网里程碑（2026-12 核）",
      "period": "2026-12-25",
      "item": "KAI 远期由 50 万吨扩至 150 万吨/年（本行只计增量 100）",
      "country_name": "印度尼西亚",
      "url": "https://adarominerals.id/pages/view/sejarah.html"
     },
     {
      "id": 1467,
      "tonnage_kind": "ongoing_nominal",
      "value": 60.0,
      "unit": "万吨/年",
      "display_period": "2026-02-06",
      "period": "2026-02-06",
      "item": "INALUM Mempawah 铝冶炼厂 60 万吨/年动工",
      "country_name": "印度尼西亚",
      "url": "https://www.inalum.id/en/read/inalum-perkuat-hilirisasi-aluminium-nasional-melalui-pengembangan-terintegrasi-bauksit-alumina-aluminium-di-mempawah"
     },
     {
      "id": 1468,
      "tonnage_kind": "ongoing_nominal",
      "value": 37.4,
      "unit": "万吨/年",
      "display_period": "2026-01-27（分期见 Q2 演示）",
      "period": "2026-01-27",
      "item": "Hindalco Aditya 冶炼厂扩建（取分期 37.4，BSE 约数 36）",
      "country_name": "印度",
      "url": "https://www.hindalco.com/Upload/PDF/se-intimation-hindalco-announces-rs21000cr-frp-facilities-odisha.pdf"
     }
    ],
    "inShellRefSum": 141.5,
    "impactByKind": [
     {
      "tonnage_kind": "realized_delta",
      "label": "当期已兑现增减（子集）",
      "note": "已核子集小计（万吨/年），非全量净平衡",
      "row_count": 0,
      "sum_value": null,
      "items": []
     },
     {
      "tonnage_kind": "ongoing_nominal",
      "label": "进行中 / 在建名义规模",
      "note": "进行中名义规模，未全部兑现；不与已兑现混加",
      "row_count": 2,
      "sum_value": 97.4,
      "items": [
       {
        "id": 1467,
        "country_name": "印度尼西亚",
        "value": 60.0,
        "unit": "万吨/年",
        "display_period": "2026-02-06",
        "period": "2026-02-06",
        "item": "INALUM Mempawah 铝冶炼厂 60 万吨/年动工",
        "url": "https://www.inalum.id/en/read/inalum-perkuat-hilirisasi-aluminium-nasional-melalui-pengembangan-terintegrasi-bauksit-alumina-aluminium-di-mempawah"
       },
       {
        "id": 1468,
        "country_name": "印度",
        "value": 37.4,
        "unit": "万吨/年",
        "display_period": "2026-01-27（分期见 Q2 演示）",
        "period": "2026-01-27",
        "item": "Hindalco Aditya 冶炼厂扩建（取分期 37.4，BSE 约数 36）",
        "url": "https://www.hindalco.com/Upload/PDF/se-intimation-hindalco-announces-rs21000cr-frp-facilities-odisha.pdf"
       }
      ]
     },
     {
      "tonnage_kind": "stock_base",
      "label": "存量闲置基数及闲置退出",
      "note": "存量基数或永久退出闲置，不是当期流量",
      "row_count": 0,
      "sum_value": null,
      "items": []
     },
     {
      "tonnage_kind": "snapshot_shock",
      "label": "时点冲击规模（单列跟踪）",
      "note": "时点冲击名义规模，跟踪恢复、不叠加进子集",
      "row_count": 0,
      "sum_value": null,
      "items": []
     },
     {
      "tonnage_kind": "in_shell",
      "label": "装机内爬坡与项目内置换",
      "note": "已含现有装机或项目内净置换，不外推为新增长",
      "row_count": 3,
      "sum_value": 141.5,
      "items": [
       {
        "id": 1473,
        "country_name": "印度尼西亚",
        "value": 50.0,
        "unit": "万吨/年",
        "display_period": "2025 年末起调试",
        "period": "2025-12",
        "item": "KAI 北加里曼丹一期 50 万吨/年调试爬坡（装机内规模）",
        "url": "https://adarominerals.id/pages/view/sejarah.html"
       },
       {
        "id": 1474,
        "country_name": "印度尼西亚",
        "value": 48.0,
        "unit": "万吨/年",
        "display_period": "2026-11-25（LME 公告）",
        "period": "2026-11-25",
        "item": "HCAI Morowali 厂 48 万吨/年装机（LME 公告口径，补原稿漏计）",
        "url": "https://www.lme.com/-/media/files/news/notices/2026/11/brands-26-285-listing-of-high-grade-primary-aluminium-brand-hcai.pdf"
       },
       {
        "id": 1472,
        "country_name": "印度",
        "value": 43.5,
        "unit": "万吨/年",
        "display_period": "FY2026 起（年报核）",
        "period": "FY2026",
        "item": "BALCO 43.5 万吨新线调试爬坡（装机内规模）",
        "url": "https://d2cwogunyrfjf.cloudfront.net/wp-content/uploads/2026/08/Balco-AR-2025-26-Final-Double.pdf"
       }
      ]
     },
     {
      "tonnage_kind": "conditional_future",
      "label": "远期 / 条件性规划",
      "note": "远期条件性规划，未满足前提不计供给增量",
      "row_count": 2,
      "sum_value": 400.0,
      "items": [
       {
        "id": 1469,
        "country_name": "印度",
        "value": 300.0,
        "unit": "万吨/年",
        "display_period": "2026-03-31",
        "period": "2026-03-31",
        "item": "Vedanta 奥里萨邦 Dhenkanal/Rayagada 绿地 3 MTPA 电解铝项目",
        "url": "https://vedantaaluminium.com/media/press-releases/list/vedanta-aluminium-reaffirms-its-commitment-to-odisha-on-utkal-divas/"
       },
       {
        "id": 1470,
        "country_name": "印度尼西亚",
        "value": 100.0,
        "unit": "万吨/年",
        "display_period": "官网里程碑（2026-12 核）",
        "period": "2026-12-25",
        "item": "KAI 远期由 50 万吨扩至 150 万吨/年（本行只计增量 100）",
        "url": "https://adarominerals.id/pages/view/sejarah.html"
       }
      ]
     }
    ],
    "lanes": [
     {
      "key": "policy_regulation",
      "label": "泳道 1 · 政策法规与关税",
      "items": []
     },
     {
      "key": "physical_supply",
      "label": "泳道 2 · 物理产能增减与项目",
      "items": [
       {
        "id": 65,
        "event_key": "SE_event:asiaExCn:9",
        "category": "physical_supply",
        "direction": "cut",
        "start_date": "2025-01-01",
        "end_date": "2025-12-31",
        "date_precision": "year",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "MY",
        "jurisdiction_scope": "country",
        "title": "Samalaju 三期火灾受损槽全数修复，熔融铝产量达铭牌 98%",
        "url": "https://www.pressmetal.com/pdf/PMetal-IAR2025.pdf",
        "org": "Press Metal Aluminium Holdings Berhad",
        "origin_name": null,
        "affected_name": "马来西亚",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 52,
        "event_key": "SE_cappol:asiaExCn:5",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2025-04-01",
        "end_date": "2026-03-31",
        "date_precision": "year",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "IN",
        "jurisdiction_scope": "country",
        "title": "BALCO 43.5 万吨新线调试爬坡（装机内规模）",
        "url": "https://d2cwogunyrfjf.cloudfront.net/wp-content/uploads/2026/08/Balco-AR-2025-26-Final-Double.pdf",
        "org": "Bharat Aluminium Co.（BALCO）",
        "origin_name": null,
        "affected_name": "印度",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 55,
        "event_key": "SE_cappol:asiaExCn:8",
        "category": "physical_supply",
        "direction": "cut",
        "start_date": "2025-07-01",
        "end_date": "2025-12-31",
        "date_precision": "quarter",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "MY",
        "jurisdiction_scope": "country",
        "title": "Press Metal Samalaju 三期火灾停产与全部修复",
        "url": "https://www.pressmetal.com/pdf/PMetal-IAR2025.pdf",
        "org": "Press Metal Aluminium Holdings Berhad",
        "origin_name": null,
        "affected_name": "马来西亚",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 53,
        "event_key": "SE_cappol:asiaExCn:6",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2025-12-01",
        "end_date": "2025-12-31",
        "date_precision": "month",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "ID",
        "jurisdiction_scope": "country",
        "title": "KAI 北加里曼丹一期 50 万吨/年调试爬坡（装机内规模）",
        "url": "https://adarominerals.id/pages/view/sejarah.html",
        "org": "PT Alamtri Minerals Indonesia Tbk（ADMR）",
        "origin_name": null,
        "affected_name": "印度尼西亚",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 63,
        "event_key": "SE_event:asiaExCn:7",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-01-27",
        "end_date": "2026-01-27",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "IN",
        "jurisdiction_scope": "country",
        "title": "宣布 ₹21,000 crore、36 万吨/年 Aditya 冶炼厂扩建（分期演示 37.4 万吨）",
        "url": "https://www.hindalco.com/Upload/PDF/se-intimation-hindalco-announces-rs21000cr-frp-facilities-odisha.pdf",
        "org": "Hindalco Industries（BSE/NSE 法定披露）",
        "origin_name": null,
        "affected_name": "印度",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 48,
        "event_key": "SE_cappol:asiaExCn:1",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-01-27",
        "end_date": "2028-03-31",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "IN",
        "jurisdiction_scope": "country",
        "title": "Hindalco Aditya 冶炼厂扩建（取分期 37.4，BSE 约数 36）",
        "url": "https://www.hindalco.com/Upload/PDF/se-intimation-hindalco-announces-rs21000cr-frp-facilities-odisha.pdf",
        "org": "Hindalco Industries（BSE/NSE 法定披露）",
        "origin_name": null,
        "affected_name": "印度",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 47,
        "event_key": "SE_cappol:asiaExCn:0",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-02-06",
        "end_date": "2026-02-06",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "ID",
        "jurisdiction_scope": "country",
        "title": "INALUM Mempawah 铝冶炼厂 60 万吨/年动工",
        "url": "https://www.inalum.id/en/read/inalum-perkuat-hilirisasi-aluminium-nasional-melalui-pengembangan-terintegrasi-bauksit-alumina-aluminium-di-mempawah",
        "org": "PT INALUM (Persero)",
        "origin_name": null,
        "affected_name": "印度尼西亚",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 61,
        "event_key": "SE_event:asiaExCn:5",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-02-06",
        "end_date": "2026-02-06",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "ID",
        "jurisdiction_scope": "country",
        "title": "Mempawah 60 万吨/年铝冶炼厂与 100 万吨/年氧化铝（SGAR 二期）正式动工",
        "url": "https://www.inalum.id/en/read/inalum-perkuat-hilirisasi-aluminium-nasional-melalui-pengembangan-terintegrasi-bauksit-alumina-aluminium-di-mempawah",
        "org": "PT INALUM (Persero)",
        "origin_name": null,
        "affected_name": "印度尼西亚",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 62,
        "event_key": "SE_event:asiaExCn:6",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-02-06",
        "end_date": "2026-02-06",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "IN",
        "jurisdiction_scope": "country",
        "title": "2025e 印度产量/年末产能均 420 万吨、马来西亚产量 110 万吨（产能 108 万吨）",
        "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf",
        "org": "美国地质调查局（USGS）",
        "origin_name": null,
        "affected_name": "印度",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 64,
        "event_key": "SE_event:asiaExCn:8",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-03-01",
        "end_date": "2026-03-31",
        "date_precision": "month",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "IN",
        "jurisdiction_scope": "country",
        "title": "Vedanta FY26 原铝产量 2,456 kt 创纪录；BALCO 装机升至 0.9937 MTPA",
        "url": "https://www.vedantalimited.com/uploads/investor-overview/financial-results/Q4FY26_Earnings_Presentation_final.pdf",
        "org": "Vedanta Limited",
        "origin_name": null,
        "affected_name": "印度",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 60,
        "event_key": "SE_event:asiaExCn:4",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-03-31",
        "end_date": "2026-03-31",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "IN",
        "jurisdiction_scope": "country",
        "title": "官方新闻稿重申奥里萨邦 ₹1.8 lakh crore 绿地投资管线（含 300 万吨/年电解铝）",
        "url": "https://vedantaaluminium.com/media/press-releases/list/vedanta-aluminium-reaffirms-its-commitment-to-odisha-on-utkal-divas/",
        "org": "Vedanta Aluminium Metal Limited",
        "origin_name": null,
        "affected_name": "印度",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 50,
        "event_key": "SE_cappol:asiaExCn:2",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-03-31",
        "end_date": "2026-12-25",
        "date_precision": "day",
        "status": "review",
        "origin_country_code": null,
        "affected_country_code": "IN",
        "jurisdiction_scope": "country",
        "title": "Vedanta 奥里萨邦 Dhenkanal/Rayagada 绿地 3 MTPA 电解铝项目",
        "url": "https://vedantaaluminium.com/media/press-releases/list/vedanta-aluminium-reaffirms-its-commitment-to-odisha-on-utkal-divas/",
        "org": "Vedanta Aluminium Metal Limited",
        "origin_name": null,
        "affected_name": "印度",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 59,
        "event_key": "SE_event:asiaExCn:3",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-04-02",
        "end_date": "2026-04-02",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "IN",
        "jurisdiction_scope": "country",
        "title": "FY2025-26 铸造金属产量 4.72 lakh 吨（47.2 万吨）创历史新高",
        "url": "https://nalcoindia.com/pre-rel/nalco-delivers-historic-fy26-performance-setting-new-benchmarks-in-production-and-sale?lang=or",
        "org": "NALCO（印度国家铝业公司）",
        "origin_name": null,
        "affected_name": "印度",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 54,
        "event_key": "SE_cappol:asiaExCn:7",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-11-25",
        "end_date": "2026-11-25",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "ID",
        "jurisdiction_scope": "country",
        "title": "HCAI Morowali 厂 48 万吨/年装机（LME 公告口径，补原稿漏计）",
        "url": "https://www.lme.com/-/media/files/news/notices/2026/11/brands-26-285-listing-of-high-grade-primary-aluminium-brand-hcai.pdf",
        "org": "伦敦金属交易所（LME）",
        "origin_name": null,
        "affected_name": "印度尼西亚",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 56,
        "event_key": "SE_event:asiaExCn:0",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-11-25",
        "end_date": "2026-11-25",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "ID",
        "jurisdiction_scope": "country",
        "title": "LME 批准印尼 HCAI 高纯铝品牌，官方公告载年产能 48 万吨",
        "url": "https://www.lme.com/-/media/files/news/notices/2026/11/brands-26-285-listing-of-high-grade-primary-aluminium-brand-hcai.pdf",
        "org": "伦敦金属交易所（LME）",
        "origin_name": null,
        "affected_name": "印度尼西亚",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 49,
        "event_key": "SE_cappol:asiaExCn:3",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-12-25",
        "end_date": "2026-12-25",
        "date_precision": "day",
        "status": "review",
        "origin_country_code": null,
        "affected_country_code": "ID",
        "jurisdiction_scope": "country",
        "title": "KAI 远期由 50 万吨扩至 150 万吨/年（本行只计增量 100）",
        "url": "https://adarominerals.id/pages/view/sejarah.html",
        "org": "PT Alamtri Minerals Indonesia Tbk（ADMR）",
        "origin_name": null,
        "affected_name": "印度尼西亚",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 51,
        "event_key": "SE_cappol:asiaExCn:4",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-12-25",
        "end_date": "2026-12-25",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "IN",
        "jurisdiction_scope": "country",
        "title": "Hindalco Mahan 冶炼厂扩建处于评估中（无单厂吨数）",
        "url": "https://www.adityabirla.com/zh/media/stories/chairman-kumar-mangalam-birlas-speech-at-the-67th-agm-of-hindalco-industries-limited",
        "org": "Aditya Birla 集团 / Hindalco",
        "origin_name": null,
        "affected_name": "印度",
        "realized_sum": null,
        "shock_sum": null
       }
      ]
     },
     {
      "key": "power_cost",
      "label": "泳道 3 · 电力与成本事件",
      "items": []
     }
    ],
    "ownershipItems": [
     {
      "id": 57,
      "start_date": "2026-09-30",
      "end_date": "2026-09-30",
      "date_precision": "day",
      "title": "KAI 铝业务 9M2026 实现销售收入 5.224 亿美元（其中出口 5.116 亿美元）",
      "origin_country_code": null,
      "url": "https://www.alamtri.com/files/news/berkas_eng/2365/FS%20Alamtri%20Resources%20Indonesia%20Tbk%2030%20Sep%202026.pdf"
     },
     {
      "id": 58,
      "start_date": "2026-06-19",
      "end_date": "2026-06-19",
      "date_precision": "day",
      "title": "2025 产量 280,082 mt 创 50 年新高；Pot Upgrading 后装机约 27.4 万吨/年",
      "origin_country_code": null,
      "url": "https://www.inalum.id/en/read/inalum-cetak-rekor-kinerja-dan-operasional-tertinggi-dalam-setengah-abad-perjalanan-perusahaan"
     }
    ],
    "timelineSpan": {
     "min": "2025-01-01",
     "max": "2026-12-25"
    },
    "fullSpanMax": "2028-03-31",
    "powerPrices": [],
    "powerMix": [
     {
      "power_type": "coal",
      "n": 4
     },
     {
      "power_type": "hydro",
      "n": 2
     }
    ],
    "sourceCards": [
     {
      "id": 42,
      "org": "美国地质调查局（USGS）",
      "title": "Mineral Commodity Summaries 2026 — Aluminum（MCS 2026 铝分册）",
      "pub_date": "2026-02-06",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 5,
      "excerpts": [
       {
        "locator": "信源台账已核要点（asiaExCn）",
        "quote": "World Smelter Production and Capacity 表：印度 2024 e4,200 / 2025e 4,200（产量）、年末产能 2024 4,200 / 2025e 4,200 kt；马来西亚 2024 e1,050 / 2025e 1,100（产量）、产能 1,080 / 1,080 kt。正文注明马来西亚 2024 产量据公司与政府报告大幅修订；印尼、哈萨克、土耳其并入 Other countries。另载印尼北加里曼丹 500,000 t/yr 冶炼厂预计 2025 年末开始运行。"
       }
      ]
     },
     {
      "id": 96,
      "org": "Bharat Aluminium Co.（BALCO）",
      "title": "Integrated Annual Report 2025-26",
      "pub_date": "2026-08",
      "url": "https://d2cwogunyrfjf.cloudfront.net/wp-content/uploads/2026/08/Balco-AR-2025-26-Final-Double.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 4,
      "excerpts": [
       {
        "locator": "信源台账已核要点（asiaExCn）",
        "quote": "p.6：0.9937 MTPA Installed Smelting Capacity；598 KT Hot Metal Production (FY2025-26)；60% Capacity Utilisation (FY2025-26) Including newly commissioned。p.13 销量 599 KT。新线 525 kA（PL3 持续爬坡）、自备电厂 1,740 MW。"
       }
      ]
     },
     {
      "id": 106,
      "org": "Press Metal Aluminium Holdings Berhad",
      "title": "Integrated Annual Report 2025（PMetal-IAR2025）",
      "pub_date": "2026-02",
      "url": "https://www.pressmetal.com/pdf/PMetal-IAR2025.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 4,
      "excerpts": [
       {
        "locator": "信源台账已核要点（asiaExCn）",
        "quote": "p.8/p.10：midstream smelting capacity of 1.08 million tonnes per annum as at the end of 2025（挤压 230,000 t/年）。p.23（CEO MD&A）：2024 年 Samalaju 三期火灾受影响电解槽全部修复后，「in the second half of 2025… molten aluminium production reached 98% of nameplate capacity」。"
       }
      ]
     },
     {
      "id": 110,
      "org": "PT Alamtri Minerals Indonesia Tbk（ADMR）",
      "title": "公司官网 History（PT KAI 里程碑）",
      "pub_date": null,
      "url": "https://adarominerals.id/pages/view/sejarah.html",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 4,
      "excerpts": [
       {
        "locator": "信源台账已核要点（asiaExCn）",
        "quote": "「At the end of 2025… start of partial testing and commissioning of its aluminium smelter… ramp up… full production capacity of 500,000 tons per year」；「plans to expand to 1.5 million tons per year at full capacity」。"
       }
      ]
     },
     {
      "id": 94,
      "org": "伦敦金属交易所（LME）",
      "title": "LME Notice 26/285 — Listing of High Grade Primary Aluminium Brand HCAI",
      "pub_date": "2026-11-25",
      "url": "https://www.lme.com/-/media/files/news/notices/2026/11/brands-26-285-listing-of-high-grade-primary-aluminium-brand-hcai.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 3,
      "excerpts": [
       {
        "locator": "信源台账已核要点（asiaExCn）",
        "quote": "「An annual plant capacity: 480,000mt」——Brand: HCAI，Producer: PT. Hua Chin Aluminum Indonesia，Plant 位于 Labota, Bahodopi, Kab. Morowali, Sulawesi Tengah（印尼 Morowali 工业园）。品牌立即获准用于 LME 高纯铝合约交割，仓单自 2026-12-02 起可签发。"
       }
      ]
     },
     {
      "id": 95,
      "org": "Vedanta Limited",
      "title": "Q4 & FY26 Earnings Presentation（Segment Summary – Aluminium）",
      "pub_date": "2026-05",
      "url": "https://www.vedantalimited.com/uploads/investor-overview/financial-results/Q4FY26_Earnings_Presentation_final.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 3,
      "excerpts": [
       {
        "locator": "信源台账已核要点（asiaExCn）",
        "quote": "p.11/p.33：FY26 Total Aluminum Production 2,456 kt（FY25 2,422 kt，+1%），Jharsuguda 1,857 kt、BALCO 599 kt；Aluminum Sales 2,451 kt（FY25 2,414 kt）。p.17 项目进展：BALCO Smelter Expansion (commissioning initiated)。"
       }
      ]
     },
     {
      "id": 98,
      "org": "Vedanta Aluminium Metal Limited",
      "title": "Vedanta Aluminium Reaffirms its Commitment to Odisha on Utkal Divas（官方新闻稿）",
      "pub_date": "2026-03-31",
      "url": "https://vedantaaluminium.com/media/press-releases/list/vedanta-aluminium-reaffirms-its-commitment-to-odisha-on-utkal-divas/",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 3,
      "excerpts": [
       {
        "locator": "信源台账已核要点（asiaExCn）",
        "quote": "「₹1.8 lakh crore new investments in pipeline across Odisha」；「advancing a ₹1.8 lakh crore greenfield project in Odisha’s Dhenkanal and Rayagada district… The project includes a 3 MTPA aluminium smelter, a 4,900 MW power plant, a 6 MTPA alumina refinery, and a world-class downstream Aluminium Park」。"
       }
      ]
     },
     {
      "id": 108,
      "org": "PT INALUM (Persero)",
      "title": "Inalum Cetak Rekor Kinerja dan Operasional Tertinggi（2025 年度股东会公告）",
      "pub_date": "2026-06-19（页面标 22 Jun）",
      "url": "https://www.inalum.id/en/read/inalum-cetak-rekor-kinerja-dan-operasional-tertinggi-dalam-setengah-abad-perjalanan-perusahaan",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 3,
      "excerpts": [
       {
        "locator": "信源台账已核要点（asiaExCn）",
        "quote": "2025 年产量 280,082 mt（约 +2% yoy，50 年最高）、销量 280,141 mt；Pot Upgrading 将 Potline 2 的 170 台电解槽提至 235 kA，「menjadi sekitar 274.000 ton per tahun」。"
       }
      ]
     },
     {
      "id": 109,
      "org": "PT INALUM (Persero)",
      "title": "Inalum Perkuat Hilirisasi Aluminium Nasional（Mempawah 项目动工公告）",
      "pub_date": "2026-02-06",
      "url": "https://www.inalum.id/en/read/inalum-perkuat-hilirisasi-aluminium-nasional-melalui-pengembangan-terintegrasi-bauksit-alumina-aluminium-di-mempawah",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 3,
      "excerpts": [
       {
        "locator": "信源台账已核要点（asiaExCn）",
        "quote": "2026-02-06 groundbreaking：Smelter 产能 600,000 ton per tahun（60 万吨/年）+ SGAR 二期 100 万吨/年氧化铝；总投资 Rp104,55 triliun（约 USD 6.23 billion）；供电来自 PT Bukit Asam；建成后 INALUM 铝总产能约 90 万吨/年。"
       }
      ]
     },
     {
      "id": 92,
      "org": "美国地质调查局（USGS）",
      "title": "The Mineral Industry of Iran (Minerals Yearbook 2024)",
      "pub_date": null,
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-iran.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（asiaExCn）",
        "quote": "正文 Aluminum：伊历 FY2024 原铝产量 SALCO 243,705 t、IRALCO 175,119 t、Almahdi 152,478 t、Iran Alumina Co. (IAC) 33,224 t；表 1 Aluminum, primary, metal 2024 = 604,526 t（四厂加总精确一致）。设施表：Almahdi 257,000e t、IAC Jajarm 40,000e t、IRALCO Arak 230,000e t、SALCO 300,000e t，产能合计 827,000 t/年（82.7 万吨/年）。"
       }
      ]
     },
     {
      "id": 102,
      "org": "Hindalco Industries（BSE/NSE 法定披露）",
      "title": "Hindalco announces Rs. 21,000 cr FRP facilities in Odisha（Aditya 冶炼扩建）",
      "pub_date": "2026-01-27",
      "url": "https://www.hindalco.com/Upload/PDF/se-intimation-hindalco-announces-rs21000cr-frp-facilities-odisha.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（asiaExCn）",
        "quote": "p.2：「₹21,000-crore, 3.6 lakh-tonne-per-annum smelter expansion at its Aditya Aluminium complex」（用词 flagged）；同时宣布投产 1.7 lakh 吨 FRP 设施。"
       }
      ]
     },
     {
      "id": 104,
      "org": "NALCO（印度国家铝业公司）",
      "title": "NALCO Delivers Historic FY26 Performance（业绩新闻稿）",
      "pub_date": "2026-04-02",
      "url": "https://nalcoindia.com/pre-rel/nalco-delivers-historic-fy26-performance-setting-new-benchmarks-in-production-and-sale?lang=or",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（asiaExCn）",
        "quote": "「Highest-ever Cast Metal: 4.72 Lakh Tonne」；Calcined Alumina 22.75 LT；铝销量 4.74 LT。"
       }
      ]
     },
     {
      "id": 113,
      "org": "Eurasian Resources Group（ERG）",
      "title": "Kazakhstan Aluminium Smelter JSC（企业官方页）",
      "pub_date": null,
      "url": "https://erg.kz/en/enterprises/ao-kazaxstanskii-elektroliznyi-zavod-kez",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（asiaExCn）",
        "quote": "「250 thousand tonnes of high-grade aluminium per annum」；哈萨克斯坦唯一高品位原铝生产商；90% 产品出口。"
       }
      ]
     },
     {
      "id": 93,
      "org": "美国地质调查局（USGS）",
      "title": "The Mineral Industry of Tajikistan (Minerals Yearbook 2023)",
      "pub_date": null,
      "url": "https://pubs.usgs.gov/myb/vol3/2023/myb3-2023-tajikistan.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（asiaExCn）",
        "quote": "表 2 Structure of the Mineral Industry：TALCO Tursunzoda smelter Annual capacity 100（千吨，表头注 e 估计值）；表 1 原铝产量 2022 62,000 t、2023 66,000 t（正文称同比增 6%）。正文提及与中国 CMEC 的 TALCO 现代化改造协议。"
       }
      ]
     },
     {
      "id": 100,
      "org": "Hindalco Industries",
      "title": "Hindalco Results Q4 FY26（业绩新闻稿）",
      "pub_date": null,
      "url": "https://hindalco.com/media/press-releases/hindalco-results-q4-fy26",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（asiaExCn）",
        "quote": "Upstream 表仅披露 Shipments：FY26 1,350 KT（FY25 1,327 KT）；正文称 All Upstream expansion projects progressing well。"
       }
      ]
     },
     {
      "id": 101,
      "org": "Hindalco Industries",
      "title": "Investor Presentation Q2 FY26（产能扩建分期表）",
      "pub_date": null,
      "url": "https://www.hindalco.com/Upload/PDF/investor-presentation-q2fy26.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（asiaExCn）",
        "quote": "p.27 Target Commissioning：Aditya Aluminium Smelter Ph 1 (181Kt) FY 2028、Ph 2 (193Kt) FY 2029，合计 374 kt（37.4 万吨/年）。"
       }
      ]
     },
     {
      "id": 103,
      "org": "Aditya Birla 集团 / Hindalco",
      "title": "Kumar Mangalam Birla 在第 67 届 Hindalco AGM 主席致辞",
      "pub_date": null,
      "url": "https://www.adityabirla.com/zh/media/stories/chairman-kumar-mangalam-birlas-speech-at-the-67th-agm-of-hindalco-industries-limited",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（asiaExCn）",
        "quote": "「Aditya冶炼厂的分阶段扩建项目正在按计划进行，扩建后将增加37.4万吨产能，而Mahan冶炼厂的类似扩建项目则正在评估中。这些项目加在一起，将使Hindalco的铝冶炼产能超过200万吨。」"
       }
      ]
     },
     {
      "id": 111,
      "org": "PT Alamtri Resources Indonesia Tbk（ADRO）",
      "title": "Interim Consolidated Financial Statements 30 September 2026（9M26 合并财报）",
      "pub_date": null,
      "url": "https://www.alamtri.com/files/news/berkas_eng/2365/FS%20Alamtri%20Resources%20Indonesia%20Tbk%2030%20Sep%202026.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（asiaExCn）",
        "quote": "附注 27 Revenue：9M2026 Penjualan aluminium（铝销售收入）第三方出口 511,562 + 国内 10,849 = Sub-total 522,411（千美元，即 5.224 亿美元，上年同期为 0）；成本 337,792 千美元。附注 9：期末铝存货 238,223 千美元、铝原料 88,829 千美元。附注 10：KAI 与 DBS、Morgan Stanley Capital Group (Singapore)、Standard Chartered 签订 LME 铝价商品远期套保合约，名义数量 69,400 MT（2026 年 10 月至 2027 年 5 月），KAI 收固定价付浮动价。p.16 集团结构表 KAI 业务 Metal processing，ADRO 有效权益 56%（2025 末 55%）。"
       }
      ]
     },
     {
      "id": 114,
      "org": "Eti Alüminyum A.Ş.",
      "title": "About Us — Turkey’s Driving Force in Aluminum（官网产能页）",
      "pub_date": null,
      "url": "https://www.etialuminyum.com/en/hakkimizda",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（asiaExCn）",
        "quote": "「production capacity of 400,000 tons of aluminum hydroxide, 260,000 tons of alumina, and 160,000 tons of cast products per year」；铝土矿处理 550,000 t/年；太阳能 777 MW、风电 129 MW。"
       }
      ]
     }
    ]
   }
  },
  "northAmerica": {
   "name": "北美洲",
   "iaiCol": "North America",
   "metricId": "os.supply.output.northAmerica",
   "lead": "按 IAI「North America」列覆盖的加拿大、美国两国整合原铝产能与产量（不含墨西哥）。全部数值取自 IAI 官方 CSV、USGS（MCS 与 2024 矿产年鉴）、SEC 法定披露（10-K / 10-Q / 20-F / 6-K）与公司/政府官网原文；本地不留大体积原件，各模块下方口径框、核对表与来源墙均可点击原文追溯（复核修订日 2026-12-28）。",
   "capChartNote": "注：柱长为国家年末产能基准口径（美国为 USGS 2025 年末产能 131.0 万吨/年；加拿大为公司年报 100% 厂级铭牌加总 329.6 万吨/年，USGS 2025 年末对照 331.0）。美国绿色色段为 4 座有产冶炼厂铭牌加总（内部仍含部分槽限产），橙色色段为 2 座整厂停产冶炼厂铭牌；具体含义见图上色块图例。",
   "monthlyNote": "月份（2025 年各月 → 2026 年各月；来源：IAI 官方月度导出）",
   "kpis": [
    {
     "label": "IAI North America 产量（2026 年 1—11 月）",
     "value": "358.2",
     "unit": "万吨",
     "sub": "同比 -0.6%（上年同期 360.5 万吨）；2025 全年 393.8 万吨；2026-11 单月 32.3 万吨，约为 1 月的 96.1%",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/"
    },
    {
     "label": "美国年末冶炼产能（USGS 2025e）",
     "value": "131.0",
     "unit": "万吨/年",
     "sub": "2025e 产量 66.0 万吨（产量/产能约 50.4%）；其中 Hawesville 25.2 万吨铭牌已于 2026-02 出售永久退出铝业",
     "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
    },
    {
     "label": "加拿大 100% 厂级铭牌加总",
     "value": "329.6",
     "unit": "万吨/年",
     "sub": "Alcoa 三厂 107.8 + Alouette 63.0 + 力拓其余 158.8；USGS 2025e 年末产能对照 331.0；2025e 产量 330.0 万吨",
     "url": "https://www.sec.gov/Archives/edgar/data/863064/000162828026009531/rio-20251231.htm"
    },
    {
     "label": "Inola 条件性新建规划",
     "value": "75.0",
     "unit": "万吨/年",
     "sub": "EGA 60% / Century 40%，尚未动工；须先完成详细设计、PSO 长期供电协议与合资最终协议",
     "url": "https://www.sec.gov/Archives/edgar/data/949157/000162828026071033/cenx-20260930.htm"
    }
   ],
   "monthly": [
    {
     "period": "2025-01",
     "v": 33.7,
     "yoy": -0.6
    },
    {
     "period": "2025-02",
     "v": 30.4,
     "yoy": -4.4
    },
    {
     "period": "2025-03",
     "v": 33.7,
     "yoy": -1.2
    },
    {
     "period": "2025-04",
     "v": 32.6,
     "yoy": -1.5
    },
    {
     "period": "2025-05",
     "v": 33.8,
     "yoy": 0.0
    },
    {
     "period": "2025-06",
     "v": 32.3,
     "yoy": -0.6
    },
    {
     "period": "2025-07",
     "v": 33.0,
     "yoy": -1.2
    },
    {
     "period": "2025-08",
     "v": 33.4,
     "yoy": 0.3
    },
    {
     "period": "2025-09",
     "v": 32.0,
     "yoy": -1.2
    },
    {
     "period": "2025-10",
     "v": 33.4,
     "yoy": -0.3
    },
    {
     "period": "2025-11",
     "v": 32.2,
     "yoy": -1.5
    },
    {
     "period": "2025-12",
     "v": 33.3,
     "yoy": -1.5
    },
    {
     "period": "2026-01",
     "v": 33.6,
     "yoy": -0.3
    },
    {
     "period": "2026-02",
     "v": 30.2,
     "yoy": -0.7
    },
    {
     "period": "2026-03",
     "v": 33.3,
     "yoy": -1.2
    },
    {
     "period": "2026-04",
     "v": 32.2,
     "yoy": -1.2
    },
    {
     "period": "2026-05",
     "v": 33.5,
     "yoy": -0.9
    },
    {
     "period": "2026-06",
     "v": 32.4,
     "yoy": 0.3
    },
    {
     "period": "2026-07",
     "v": 33.0,
     "yoy": 0.0
    },
    {
     "period": "2026-08",
     "v": 32.9,
     "yoy": -1.5
    },
    {
     "period": "2026-09",
     "v": 31.8,
     "yoy": -0.6
    },
    {
     "period": "2026-10",
     "v": 33.0,
     "yoy": -1.2
    },
    {
     "period": "2026-11",
     "v": 32.3,
     "yoy": 0.3
    }
   ],
   "usgsCompare": [
    {
     "country": "美国",
     "out": 66.0,
     "cap": 131.0,
     "note": "USGS MCS 2026（2026-02-06 发布）：美国 2025e 产量 660 kt（66.0 万吨）、2025e 年末产能 1,310 kt（131.0 万吨/年）；2024 为 676 kt、产能 1,310 kt。USGS 正文说明 2025 年美国由 3 家公司在 5 个州运营 6 座原铝厂，其中 2 座满产、2 座减产、2 座自 2022（Hawesville）和 2024（New Madrid）起临时停产。"
    },
    {
     "country": "加拿大",
     "out": 330.0,
     "cap": 331.0,
     "note": "USGS MCS 2026：加拿大 2025e 产量 3,300 kt（330.0 万吨）、2025e 年末产能 3,310 kt（331.0 万吨/年）；2024 为 3,320 kt（USGS 2024 加拿大矿产年鉴报告精确值 3,314,960 t＝331.496 万吨）。MCS 产能数据与公司和政府报告核对后修订。"
    }
   ],
   "usgsAxisNote": "USGS MCS 2026 同一表国家口径（e 为估计值、三位有效数字舍入）",
   "planBars": [
    {
     "label": "Mt. Holly 复产对照",
     "v": 5.75,
     "kind": "done",
     "tag": "已兑现",
     "note": "Century 10-K 载 Mt. Holly 铭牌 230,000 tpy（23.0 万吨/年），此前恢复至 75%（172,500 tpy），剩余 57,500 tpy（5.75 万吨/年）于 2025-08 宣布重启、2026-04-16 首热金属、2026-08-06 Q2 业绩稿确认最后 90 台槽重启完成。已计入当前在产，仅作规模对照，不计未来新增。",
     "url": "https://centuryaluminum.com/insights/century-aluminum-company-reports-second-quarter-2026-results/"
    },
    {
     "label": "AP60 扩建置换",
     "v": 16,
     "kind": "ongoing",
     "tag": "爬坡中",
     "note": "力拓 2026-10-14 Q3 运营报告：AP60 扩建新增 160,000 tpy（16.0 万吨/年）原铝产能（AP60 总产能约 220,000 tpy）；2026-03 首热金属，Q3 2026 100% 产量 22 kt（2.2 万吨）；施工接近收尾、调试爬坡延续至 2026 年内，满产目标更新为 2027 年内（较 5 月公告的 2026 年底有所顺延）。与 Arvida 老车间置换。",
     "url": "https://www.sec.gov/Archives/edgar/data/863064/000086306426000041/ex1prodresults.htm"
    },
    {
     "label": "Inola 新冶炼厂",
     "v": 75,
     "kind": "cond",
     "tag": "条件规划",
     "note": "EGA 60% / Century 40%，规划 750,000 tpy（75.0 万吨/年）原铝，采用 EGA EX 技术；尚未动工，Century 2026 Q3 10-Q 明确开工取决于详细设计完成、与 PSO 竞争性长期供电协议谈判完成、与 EGA 最终合资协议签署三项先决条件。项目方初估首热金属 2030Q3、满产 2031Q3。",
     "url": "https://centuryaluminum.com/insights/century-joins-ega-project-oklahoma"
    }
   ],
   "progressBars": [
    {
     "label": "美国 2025e 产量/产能",
     "short": "美国 2025e 产量÷年末产能",
     "v": 50.4,
     "period": "2025e",
     "tag": "本库自算",
     "color": "#d97706",
     "legend": "美国 · 2025e 产量÷年末产能（本库自算）",
     "origin": "tool",
     "note": "按 USGS MCS 2026 同表 660 kt ÷ 1,310 kt = 50.4%（本库自算）。反映 2025 年 Hawesville、New Madrid 两座厂全年停产（合计 51.5 万吨铭牌）及 Mt. Holly、Warrick 部分产能未开足的状态，非当前实时负荷（Mt. Holly 已于 2026 年中恢复满产）。",
     "org": "USGS MCS 2026（数值源自 USGS，比例为本库计算）",
     "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
    },
    {
     "label": "加拿大 2025e 产量/产能",
     "short": "加拿大 2025e 产量÷年末产能",
     "v": 99.7,
     "period": "2025e",
     "tag": "本库自算",
     "color": "#0d9488",
     "legend": "加拿大 · 2025e 产量÷年末产能（本库自算）",
     "origin": "tool",
     "note": "按 USGS MCS 2026 同表 3,300 kt ÷ 3,310 kt = 99.7%（本库自算），反映加拿大水电铝接近满负荷运行（Alcoa 2025 10-K 与 Q3 10-Q 加拿大三厂 Curtailed 均为「—」即 0）。注意此为产量÷年末产能比值，非官方开工率调查。",
     "org": "USGS MCS 2026（数值源自 USGS，比例为本库计算）",
     "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
    },
    {
     "label": "Warrick 权益未限产比例",
     "short": "Alcoa Warrick 未限产比例（2026Q3 末）",
     "v": 74.9,
     "period": "2026-09-30",
     "tag": "本库自算",
     "color": "#0284c7",
     "legend": "Warrick · Alcoa 未限产比例（2026Q3 末，本库自算）",
     "origin": "tool",
     "note": "按 Alcoa 2026 Q3 Form 10-Q 产能表自算：Warrick 行 Capacity（Alcoa 权益口径）215 kmt、Curtailed 54 kmt，未限产比例 = (215−54)÷215 = 74.9%（2026-06-30 与 2025-09-30 Curtailed 也均为 54 kt）。Warrick 总铭牌 21.5 万吨中含这 5.4 万吨闲置，不要重复相加。",
     "org": "Alcoa Corporation（SEC 10-Q，比例为本库计算）",
     "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm"
    }
   ],
   "texts": {
    "sec1Title": "现有产能 · 按国家整合",
    "sec1Lead": "北美洲 IAI 报告列只含加拿大与美国两国。产能柱按国家整合、以年末铭牌为统一基准：美国 131.0 万吨/年（USGS 2025 年末产能，拆出 51.5 万吨两座全停厂铭牌）、加拿大 329.6 万吨/年（公司 10-K / 20-F 100% 厂级铭牌加总，基准时点均在产）。2026 年内的复产与关停变化在下方文字和口径框单独说明，不与年末基准柱混加。",
    "capChartTitle": "北美洲分国原铝产能结构（万吨/年，100% 厂级口径）",
    "capChartSub": "美国 131.0（4 座有产厂 79.5 + 2 座全停厂 51.5，2025 年末基准）｜加拿大 329.6（9 座冶炼厂加总，USGS 对照 331.0）；色段对应见色块图例",
    "sec2Lead": "左图为 IAI 官方 North America 列 2025-01 至 2026-11 月度产量与同比（与库内 v_os_iai_monthly 同源）；右图为 USGS MCS 2026 同表国家年末产能与 2025e 产量对照（单列情况与口径见下方说明）。",
    "monthlyTitle": "IAI 北美洲原铝月度产量与同比（2025-01—2026-11）",
    "monthlySub": "柱：月产量（万吨，左轴）；折线：当月同比（%，右轴）；最新 2026-11 为 32.3 万吨（同比 +0.3%）",
    "usgsTitle": "外部官方锚点（USGS MCS 2026）：美加年末产能 vs 2025e 产量",
    "usgsSub": "USGS MCS 2026（2026-02-06 发布）：美加 2025e 年末产能 vs 2025e 产量；e = Estimated 估计值，原因与年鉴差异见下方口径框",
    "sec3Title": "产能规划与影响、运行比例与事件时间线",
    "sec3Lead": "左图把「已兑现复产对照 / 爬坡中置换扩建 / 条件性新建规划」分开着色，只为规模对比（不可把三条简单相加作未来增量）；右图并列三个口径不同的运行/产量比例（不可平均）。下方影响表按互斥性质分组并对数字列给组内小计。",
    "planTitle": "复产对照与规划项目分级（万吨/年产能）",
    "planSub": "本图列示 3 个规模项（5.75、16、75 万吨/年，单位口径见图内标签），颜色对应推进确定性见色块图例；未投产规划不计入在产供给",
    "powerTitle": "运行与利用比例对照（口径与时点不同）",
    "powerSub": "美国 2025e 产量÷年末产能 50.4%｜加拿大 2025e 产量÷年末产能 99.7%｜Alcoa Warrick 未限产比例（2026Q3 末） 74.9%（各条统计定义不同，不可平均）"
   },
   "boxTitles": {
    "capCaliber": "现有产能口径要点（100% 厂级与股东权益隔离、时点说明）",
    "outCaliber": "产量口径要点（自然年、月度、厂级加总与防重复）",
    "usgsCaliber": "为什么用 USGS 数据？2025e 是什么？年鉴数据为何不同？",
    "planCaliber": "规划分级与影响表加总口径要点",
    "powerCaliber": "运行比例与北美电力合同口径要点"
   },
   "capSegments": [
    {
     "k": "capRun",
     "color": "#0d9488",
     "label": "在产冶炼厂铭牌产能（含厂内部分槽限产）"
    },
    {
     "k": "capIdle",
     "color": "#d97706",
     "label": "全厂停产 / 已永久退出冶炼铭牌产能"
    }
   ],
   "capAxisNote": "原铝年末产能（万吨/年，100% 厂级口径）：美国为 USGS 2025 年末产能，加拿大为 2025 年末公司年报 100% 铭牌加总",
   "planLegend": [
    {
     "color": "#0d9488",
     "label": "已兑现复产（对照，已计入当前在产）"
    },
    {
     "color": "#0284c7",
     "label": "调试爬坡 / 置换扩建中"
    },
    {
     "color": "#d97706",
     "label": "条件性新建规划（未动工）"
    }
   ],
   "planAxisNote": "规模对比（万吨/年）：含已兑现对照与爬坡项目，三条不可相加作未来供给增量",
   "progressAxisNote": "单位：%（产量÷产能、权益未限产比例定义与时点均不同，不可求均值）",
   "capPolicyNoteText": "加总说明：数字列只填纯数字（单位万吨/年，正数为新增/扩建方向、负数为关停/退出方向），可直接复制到 Excel 求和。「条件性新建规划」「置换扩建与配套关停」「存量复产（已兑现）」「永久退出铝冶炼」「政策与产业支持」性质互斥，底部只对每组非空数字给组内小计，无数值组显示「—」而不写 0，不提供跨组混合净合计。Warrick 5.4 万吨与 New Madrid 26.3 万吨等存量闲置属于当前在产产能的扣减背景而非当期新增减产事件，不放入负数列重复冲减。SQL 复核：SELECT period_type, COUNT(value) AS n_val, SUM(value) AS sum_wt FROM datapoint WHERE metric_id='os.supply.region.capImpact' AND caliber LIKE '[reg:northAmerica]%' GROUP BY period_type;",
   "capByCountry": true,
   "routeTitle": "可追溯方式说明（链接追溯模式）",
   "route": [
    "本地不保留大体积原始 PDF / HTML 副本；每条数据均附官方或公司原始网页/PDF 链接（核对表、影响表、事件时间线、来源墙与数据库 source.url 一致），点击即可在线核对。",
    "本区全部链接均为 tier=primary：IAI 官方统计、USGS MCS 与 Minerals Yearbook、SEC EDGAR 法定文件（Alcoa、Century 10-K/10-Q、Rio Tinto 20-F/6-K）、白宫与加拿大 ISED 政府官网、公司官网业绩公告。券商与媒体转引仅作线索，不落可用数值。",
    "本地台账与原文摘录位置：data/raw/northAmerica/source_register.json 与 verified_web_excerpts.md（小型文本文件），与 regions.js 本页引用 URL 严格一一对应。",
    "复核修订说明：本次重核纠正了 Hy 初稿中美国/加拿大 USGS 产量重复落库、Century 子母项重复相加、Alouette 股东误写 Alcoa（官网实为五家股东、Rio Tinto 40%）、加拿大 159.9 万吨不明残差、Warrick 闲置叠加重复、Hawesville 怪链接与影响表存量/流量混加等问题。"
   ],
   "planOutNote": "本表登记项目方披露的远期产量节点估算（非已实现产量，也不是区域总产量预测）；Oklahoma Primary Aluminum 2026-09 经济影响报告进度表给出首热金属 2030Q3、满产 2031Q3（对应满产产能 75.0 万吨/年），但明确标注为初步工程估算且受供电与合资协议先决条件约束。",
   "capCaliber": [
    "国家口径与年末基准：IAI 官网 Includes 表确认 North America = Canada + United States of America（不含墨西哥，也不含格陵兰等）。IAI 免费公开序列只给区域月度产量、不给分国产能；本图柱统一锚定 2025 年末铭牌时点，便于与右图 USGS MCS 2025e 年末产能直接对照。",
    "美国 131.0 万吨/年的构成与停产拆解：USGS MCS 2026（2026-02-06 发布，p.2 表）列美国 2025e 年末产能 1,310 kt＝131.0 万吨/年（2024 为 1,310 kt；USGS MCS 2025 曾列 2024 产能 1,360 kt，MCS 2026 注明产能已按公司与政府报告修订）。拆解如下：① 4 座 2025 年有产出的冶炼厂 100% 铭牌合计 79.5 万吨——Massena West 13.0（Alcoa 10-K Nameplate 130 kt）＋ Warrick 21.5（Alcoa 10-K Evansville (Warrick) Nameplate 215 kt）＋ Sebree 22.0（Century 10-K Annual Production Capacity 220,000 tpy；注意 Sebree 的 21.7 万吨是 2025 实际产量而非铭牌，Hy 曾混用）＋ Mt. Holly 23.0（Century 10-K 230,000 tpy），计入在产厂铭牌段；② 2 座整厂停产冶炼厂铭牌合计 51.5 万吨——Hawesville 25.2（Century 2016 10-K：annual production capacity of approximately 252,000 tonnes，自 2022-08 全停）＋ New Madrid 26.3（USGS MCS 2025 p.2 原文：a 263,000-ton-per-year primary aluminum smelter in New Madrid, MO, shut down its full production with no scheduled restart，自 2024-01 停产），计入全厂停产段（25.2+26.3=51.5，与 131.0 恰好闭合，无灰色未拆分残差）。",
    "美国柱内必须分清的三点细节：第一，79.5 是「4 家有产厂的整厂铭牌」而非满负荷运行产能——Alcoa 10-K 披露截至 2025-12-31 Warrick 有 54,000 mtpy（5.4 万吨）闲置（含在 21.5 铭牌之内，Warrick 运行部分为 16.1 万吨），Alcoa 2026 Q3 10-Q 显示截至 2026-09-30 Warrick Curtailed 仍为 54 kt（Massena West 为 130 kt Capacity、Curtailed 为「—」即 0）；第二，Mt. Holly 在 2025 年末尚未完成剩余 5.75 万吨重启（2026 年才完成），2026 年中已达满产；第三，Hawesville 25.2 万吨铭牌已于 2026-02-02 出售给 TeraWulf 关联方改建数据中心，永久退出铝冶炼（USGS 2025 年末 131.0 基数仍含它，但不能再视为可复产产能）。因各厂运行槽时点交错，在产产能数值列（operatingCap）不强填单一推算数（opNum 留空），避免把本库推算冒充官方披露。",
    "加拿大 329.6 万吨/年逐厂加总（全部为 100% 厂级铭牌、2025-12-31 时点）：① Alcoa 在加三厂按 Alcoa 2025 10-K Nameplate Capacity：Baie-Comeau 32.4（324 kt）＋ Bécancour 全厂 46.7（467 kt，Alcoa 权益 35.0 万吨＝350 kt；Rio Tinto 20-F 列 468,000 t/y、持股 25.1%，两数仅 0.1 万吨舍入差）＋ Deschambault 28.7（287 kt）＝ 107.8 万吨；② Alouette（Sept-Îles）63.0 万吨（Rio Tinto 20-F 设施表列 630,000 tonnes per year；Alouette 官网自述产能 more than 630,000 t、加拿大 ISED 新闻稿称年产约 633,000 t）；③ 力拓其余加拿大冶炼厂按 Rio Tinto 2025 Form 20-F「Capacity (based on 100% ownership)」表：Alma 48.0（480,000 t/y）＋ Arvida 老厂 12.6（126,000 t/y）＋ Arvida AP60 6.0（60,000 t/y，扩建前基数）＋ Grande-Baie 23.5（235,000 t/y）＋ Kitimat 43.2（432,000 t/y，位于 BC 省）＋ Laterrière 25.5（255,000 t/y）＝ 158.8 万吨。三项相加 107.8+63.0+158.8 = 329.6 万吨/年（3,296 kt），与 USGS MCS 2025e 年末产能 331.0 万吨差 1.4 万吨（约 0.4%，属盘点口径与舍入差异）。",
    "加拿大厂数、股权与后续变化（防重复计算）：① 厂数核对——加拿大工业部（ISED）2026-10-23 新闻稿明确加拿大共有 9 座原铝冶炼厂（魁北克省 8 座、BC 省 Kitimat 1 座）；Arvida 老车间与 AP60 位于同一 Complexe Arvida 厂区（故上段按 10 个铭牌单元列示、按 9 座厂统计），Bécancour 由 Alcoa（约 75%）与力拓（25.1%）合资，全厂只计一次 46.7 万吨，绝不在 Alcoa 与力拓名下各加一遍。② Alouette 股权更正——Hy 初稿备注或 USGS 年鉴设施表曾误将 Alouette 标为 Rio Tinto 100% 或误写 Alcoa 持股；经 Alouette 官网股东页核实，五家股东为 Rio Tinto 40%、AMAG Austria Metall 20%、Hydro Aluminium 20%、Marubeni 13.33%、QUALIUM 6.67%（无 Alcoa）。③ 2025 年末时点加拿大各厂均在产出（Alcoa Q3 10-Q 显示三厂 2025-09 至 2026-09 三期 Curtailed 均为「—」），但 2026 年内发生重要变化：Arvida 老车间剩余电解槽已于 2026 年 6 月全部按计划关闭（力拓 Q3 报告确认 Q3 老 Arvida 产量为 0 kt，9M 2026 累计 33 kt），AP60 扩建新槽正在爬坡（Q3 产量 22 kt），故当前时点老厂铭牌不能再视作在产。",
    "USGS 加拿大矿产年鉴设施表为何不直接照抄：USGS 2024 Canada Minerals Yearbook（2026-08 出版，p.11）设施表虽给出总量背景，但部分冶炼厂容量陈旧或与年报不符（如把 Alcoa Baie-Comeau 写 235,000 t、Deschambault 235,000 t、Bécancour 207,000 t，Alouette 写 602,000 t 且挂在 Rio Tinto 100% 名下；其原铝产量表 2024 精确值 3,314,960 t 则与总量吻合）。因此本页产量表引用该年鉴的 2024 报告产量，而产能柱采用 Alcoa 10-K、Rio Tinto 20-F 的最新法定设施容量加 USGS MCS 总量锚点，各口径差异如实披露不强行凑齐。"
   ],
   "outCaliber": [
    "IAI 官方月度序列（North America 列）由 SQL 规则视图直接供给：North America 液态原铝，单位 kt ÷10 换算万吨。2025 全年 393.8 万吨（2024 全年 398.3 万吨，同比 -1.1%）；2026 年 1—11 月累计 358.2 万吨，上年同期 360.5 万吨，同比 -0.64%；2026-11 单月 32.3 万吨，当月同比 +0.30%。与海外总览页及库内 v_os_iai_* 视图同一序列。",
    "本表「原铝产量」指标防重复纪律：① USGS MCS 2026 的 2025e 产量（美国 66.0 万吨、加拿大 330.0 万吨）只通过右图 usgsCompare 落库一次（pkey=2025e），不在下表重复列示（Hy 初稿曾两边各放一次导致库内重复）；② 公司数据按国家/主体整合列示，Century 只列美国两厂合计 37.8 万吨一行，不再把 Sebree 21.7 与 Mt. Holly 16.1 子项重复列出（Hy 初稿三行同列会使 SQL SUM 翻倍）；③ 加一行 USGS 2024 加拿大矿产年鉴报告精确产量 331.496 万吨（3,314,960 t，不带 e）作 2024 年国家官方锚点，与 IAI 区域值年份和口径区分明确。",
    "公司与国家口径对照（不跨口径相加）：Century 2025 10-K 美国两厂 Sebree 217,000 t＋Mt. Holly 161,000 t＝378,000 t（37.8 万吨，Sebree 铭牌 22.0 万吨对应产量 21.7 万吨；Mt. Holly 铭牌 23.0 万吨对应 2025 年产量 16.1 万吨）。Century 另一冶炼厂 Grundartangi 在冰岛（2025 实际产量 260,000 t、产能 320,000 t），不属北美。Alcoa 10-K 不单列各冶炼厂产量，故美国全国产量锚点采用 USGS 官方统计。IAI 北美 2025 393.8 万吨与 USGS 2025e 美加合计 396.0 万吨（66.0+330.0）相差 2.2 万吨，源于 USGS 估计舍入与统计口径差异，并列呈现。",
    "2026 年最新季度交叉背景：力拓 Q3 运营报告（SEC 6-K 附件）披露其加拿大冶炼体系 Q3 2026（100% 厂级，kt）Alma 123、Alouette 158（全厂）、Arvida 老厂 0、Arvida AP60 22、Bécancour 115（全厂）、Grande-Baie 58、Kitimat 110、Laterrière 63；可清晰看到老 Arvida 关停（Q2 13 kt → Q3 0 kt）与 AP60 爬坡（Q2 17 kt → Q3 22 kt）的接续过程。"
   ],
   "usgsCaliber": [
    "为什么引用 USGS（美国地质调查局）数据：USGS National Minerals Information Center 编制的《Mineral Commodity Summaries》（MCS）与《Minerals Yearbook》（矿产年鉴）是美国政府公开、免费、公共领域的官方矿产统计，提供 IAI 免费序列所没有的「分国冶炼产能」。在北美页，IAI 只有美加合计月度产量，USGS 能拆出美国与加拿大各自的年末产能和年度产量，故作为独立官方交叉锚点。",
    "2025e 是什么、2025 年已结束为什么还是 e：MCS 表头 2025e 的 e 代表 Estimated（估计值）。MCS 2026 于 2026 年 2 月出版，2025 自然年虽已过，但各国最终产量汇编与年末产能盘点尚未完成，USGS 先按当时可得资料给出估计值（因此 66.0 万吨、330.0 万吨、131.0/331.0 万吨均为官方估计口径，不是假数据；2025 年虽已结束，USGS 初值标 e 并会在后续版本中修订，如美国 2024 产量在 MCS 2025 初值为 670 kt（估计值）、MCS 2026 修订为 676 kt，2024 产能由 1,360 kt 修订为 1,310 kt）。同理矿产年鉴中带 e 的数字（如埃及 300,000e）也是估计值。",
    "为什么加拿大还有 331.496 万吨与 330.0 万吨两个数：331.496 万吨（3,314,960 t）来自 USGS《2024 Minerals Yearbook: Canada》（封面 2026 年 8 月出版，p.9）的 2024 年报告产量（表注 All data are reported unless otherwise noted，不带 e），精确到吨；330.0 万吨（3,300 kt）是 MCS 2026 对 2025 年的估计值（e）；而 MCS 2026 表内 2024 列写 3,320 kt 是把 3,314,960 t 按三位有效数字舍入并兼顾修订后的展示值。年份不同、精度规则不同，本页明确标清不混用。",
    "MCS 的 Other countries 与 IAI 区域列不可混：MCS 铝表只单列约 12 个主要国家，美加均已单列，不在 Other countries 里；Other countries（2024 产量 6,680 kt、2025e 7,000 kt、2025e 年末产能 10,500 kt）是全球其余未单列国家的合计，绝非某个地区的数据。IAI North America（2025 为 393.8 万吨）与 USGS 美加 2025e 之和（396.0 万吨）相差 2.2 万吨，按各自口径并列使用。"
   ],
   "planCaliber": [
    "左图三条颜色与物理含义不同，不可整图相加：Mt. Holly 5.75 万吨/年（57,500 tpy）已在 2026 年二季度完成重启（2026-04-16 首热金属，8-06 Q2 业绩稿确认最后 90 台槽重启完成），属于已兑现并计入当前在产的存量恢复，画绿段只作规模对照；AP60 +16 万吨/年是在建调试置换项目（与 Arvida 老车间关停配套），画蓝段；Inola 75 万吨/年是尚未动工的条件性新建项目，画橙段。只有 Inola 计入影响表「条件性新建规划」小计（+75）。",
    "Inola 时间表与先决条件（三层官方文件对齐）：① 2026-01-26 EGA/Century 联合开发协议新闻稿（Century 官网原文已核）：EGA 持股 60%、Century 40%，Inola（俄克拉荷马 Tulsa Port of Inola）规划 750,000 tpy、采用 EGA EX 技术，当时新闻稿表述「Construction ... expected to start by the end of 2026」；② 项目方 2026-09 经济影响报告 PDF p.5 进度表（已下载核读）列：Main construction (42 months) = Q2 2027 to Q3 2030、First hot metal = Q3 2030、Full production capacity = Q3 2031（p.16 脚注 3 明确 capacity/timeline 为 preliminary engineering estimates 初步工程估算）——解释「2026 年底开工」对应前期准备目标，主体施工表列 2027Q2 起；③ Century 2026 Q3 Form 10-Q 最新法定表述：Construction of the project will begin subject to the completion of detailed engineering work, completion of negotiations with Public Service Company of Oklahoma on a competitive long-term power supply agreement and the negotiation of a definitive joint venture agreement with EGA（三项先决条件），并披露争取最高 5 亿美元 IRA 资金（DOE Industrial Demonstrations Program）。未满足先决条件前 75 万吨不计入任何现有供给。",
    "AP60 进度以 2026-10-14 Q3 报告为最新口径：力拓 5-29 公告原预计 2026 年底 96 台新槽全部运行；但 10-14 Q3 运营报告（SEC 6-K 附件）更新为「Construction is nearing completion and demobilisation is underway. Pot commissioning and ramp-up will continue through 2026, with full capacity targeted during 2027」，且 Arvida 回收中心（30,000 t 再生铝产能，非原铝）投产推迟至 H1 2027。原铝扩建 +16 万吨/年在此如实标为爬坡中、满产目标 2027 年内。Arvida 老车间 −17 万吨为力拓 2023 公告的项目整体置换口径（自 2024 年起逐步关停累计减少 170,000 t 原铝产能；其中 2025 年末剩余铭牌 12.6 万吨已于 2026-06 全关），与 +16 万吨同组对冲后组内小计为 −1.0 万吨/年（另有 +3.0 万吨再生铝回收中心不属原铝、不计入本表）。",
    "Mt. Holly 为什么记「—」而非 +5.75 进影响表小计：影响表加总列用于衡量影响产能规模的方向与分组小计。Mt. Holly 的 5.75 万吨已经完成复产并包含在当前美国冶炼厂在产能力中，若在未来新增/规划分组中写 +5.75 会被误读为尚未兑现的增量，因此单设「存量复产（已兑现并计入当前在产）」组并将 capNum 记为空（显示 —），具体吨数 5.75（官方新闻稿表述超过 50,000 MT、使美国产量增加约 10%）写入文字条件列。"
   ],
   "powerCaliber": [
    "三条比例定义不同、不可平均或排名：① 美国 50.4% 与 ② 加拿大 99.7% 均为本库按 USGS MCS 2026 同表「2025e 年度产量 ÷ 2025e 年末产能」计算的年度比值（origin=tool），反映 2025 全年平均产出相对年末产能的水平；③ Warrick 74.9% 为本库按 Alcoa 2026 Q3 10-Q 自算的 2026-09-30 期末 Alcoa 权益未限产比例（(215−54)/215，origin=tool），口径为期末时点且含厂内闲置电解槽概念。三者时间窗与定义不同。",
    "为什么不画电价图：北美电解铝厂用电以长期电力合同、水电或公用事业专属电价为主，没有像欧洲 Eurostat nrg_pc_205 那样免费公开、档位统一的大工业含税电价序列，因此右下槽位画官方数据/自算比例并在本框列出经 SEC 文件核实的电力合同条款，不用二手电价报价填充。",
    "美国电力合同一手条款（SEC 法定文件）：① Mt. Holly——Century 2026 Q3 10-Q 载与 Santee Cooper（South Carolina Public Service Authority）电力供应协议有效期至 2031 年 12 月，100% 电力按 Santee Cooper 成本加成电价（cost of service based rates）供应，协议保障电量足以支持 Mt. Holly 按满产产能运行（10-Q 原文 sufficient energy to allow Mt. Holly to operate at full production capacity）；② Sebree——Century 2025 10-K 电力表列供电方为 Kenergy，协议至 2028-05-31，电价为基于市场价格的浮动费率（Variable rate based on market prices）；③ Alcoa Warrick（印第安纳 Evansville）与 Massena West——Alcoa 10-K/10-Q 披露铭牌与闲置情况，具体电费单价未公开。",
    "加拿大水电与 Alcoa PPA：加拿大原铝冶炼高度依赖魁北克与 BC 水电（Alouette 官网及加政府新闻稿确认大型水电铝基地）。Alcoa 10-K 披露其加拿大冶炼厂通过长期购电安排保障水电供应。加拿大 ISED 2026-10-23 对 Alouette 的 C$28.5M 资助明确用于电解环节现代化与能效提升、降低温室气体排放，不是扩建新电解槽产能。"
   ],
   "sourceGroups": [
    {
     "group": "官方统计：IAI 与 USGS（MCS 与 2024 矿产年鉴）",
     "items": [
      {
       "label": "IAI Primary Aluminium Production（Includes 表与官方 CSV）",
       "url": "https://international-aluminium.org/statistics/primary-aluminium-production/"
      },
      {
       "label": "USGS MCS 2026 铝分册（美加 2025e 产量与年末产能）",
       "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
      },
      {
       "label": "USGS MCS 2025 铝分册（New Madrid 263,000 tpy 停产原文）",
       "url": "https://pubs.usgs.gov/periodicals/mcs2025/mcs2025-aluminum.pdf"
      },
      {
       "label": "USGS 2024 矿产年鉴·加拿大卷（2024 报告产量 3,314,960 t）",
       "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-canada.pdf"
      }
     ]
    },
    {
     "group": "SEC 法定披露（10-K / 10-Q / 20-F / 6-K）",
     "items": [
      {
       "label": "Alcoa 2025 Form 10-K（北美与加拿大三厂 Nameplate）",
       "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526077167/aa-20251231.htm"
      },
      {
       "label": "Alcoa 2026 Q3 Form 10-Q（Warrick/Massena Curtailed 最新时点）",
       "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm"
      },
      {
       "label": "Rio Tinto 2025 Form 20-F（加拿大各厂 100% 铭牌与 2025 产量）",
       "url": "https://www.sec.gov/Archives/edgar/data/863064/000162828026009531/rio-20251231.htm"
      },
      {
       "label": "Rio Tinto 2026 Q3 运营报告（SEC 6-K 附件：Arvida 关闭、AP60 满产更新至 2027）",
       "url": "https://www.sec.gov/Archives/edgar/data/863064/000086306426000041/ex1prodresults.htm"
      },
      {
       "label": "Century 2025 Form 10-K（Sebree 22 万/Mt. Holly 23 万、Hawesville 出售 2 亿美元）",
       "url": "https://www.sec.gov/Archives/edgar/data/949157/000162828026013788/cenx-20251231.htm"
      },
      {
       "label": "Century 2026 Q3 Form 10-Q（Inola 三先决条件、Santee Cooper 至 2031）",
       "url": "https://www.sec.gov/Archives/edgar/data/949157/000162828026071033/cenx-20260930.htm"
      },
      {
       "label": "Century 2016 Form 10-K（Hawesville 铭牌约 252,000 t 出处）",
       "url": "https://www.sec.gov/Archives/edgar/data/949157/000094915717000028/a20161231q410-k.htm"
      }
     ]
    },
    {
     "group": "公司官方新闻稿与项目方报告",
     "items": [
      {
       "label": "Alouette 官网介绍页（年产能超过 63 万吨）",
       "url": "https://www.alouette.com/en/about---press-release"
      },
      {
       "label": "Alouette 官网股东页（五家股东：力拓 40% 等，无 Alcoa）",
       "url": "https://www.alouette.com/en/our-company/shareholders"
      },
      {
       "label": "力拓 AP60 扩建 2023 原始公告（+16 万吨 / 置换 −17 万吨）",
       "url": "https://www.riotinto.com/en/news/releases/2023/rio-tinto-to-expand-its-ap60-low-carbon-aluminium-smelter-in-quebec"
      },
      {
       "label": "力拓 AP60 2026-05-29 启动调试公告",
       "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-commissions-1-5-billion-ap60-smelter-expansion-in-quebec"
      },
      {
       "label": "Century 2026 Q2 业绩公告（最后 90 台槽重启完成）",
       "url": "https://centuryaluminum.com/insights/century-aluminum-company-reports-second-quarter-2026-results/"
      },
      {
       "label": "Century Mt. Holly 2026-04-16 首热金属公告",
       "url": "https://centuryaluminum.com/insights/century-aluminum-commences-expanded-production-at-mt-holly-smelter"
      },
      {
       "label": "EGA/Century 2026-01-26 Inola 联合开发协议新闻稿",
       "url": "https://centuryaluminum.com/insights/century-joins-ega-project-oklahoma"
      },
      {
       "label": "Oklahoma Primary Aluminum 经济影响报告（2026-09，2030Q3/2031Q3 节点）",
       "url": "https://oklahomaprimaryaluminum.com/media/yxdioed1/oklahoma-primary-aluminum-economic-impact-report-092026.pdf"
      }
     ]
    },
    {
     "group": "政府政策官网（白宫、加拿大 ISED）",
     "items": [
      {
       "label": "白宫 2026-04-02 第 232 条关税计税规则 Fact Sheet",
       "url": "https://www.whitehouse.gov/fact-sheets/2026/04/fact-sheet-president-donald-j-trump-strengthens-tariffs-on-steel-aluminum-and-copper-imports/"
      },
      {
       "label": "加拿大 ISED 2026-10-23 战略应对基金 1.933 亿加元新闻稿",
       "url": "https://www.canada.ca/en/innovation-science-economic-development/news/2026/10/government-of-canada-invests-over-190-million-to-advance-canadas-critical-minerals-sector-and-strengthen-aluminum-processing.html"
      }
     ]
    }
   ],
   "curCap": [
    {
     "country": "美国",
     "company": "USGS MCS 2025 年末冶炼产能口径（6 座冶炼厂，100% 厂级）：4 座有产厂铭牌 79.5 + 2 座全停厂铭牌 51.5",
     "operating": "4 厂有产出：Massena West（13.0 铭牌，Alcoa 权益 Curtailed=0）、Sebree（22.0 铭牌）、Mt. Holly（23.0 铭牌，2026 年中恢复满产）、Warrick（21.5 铭牌，其中 Alcoa 口径闲置 5.4 万吨，运行约 16.1 万吨）；2 厂整厂停产：New Madrid 26.3（2024-01 起）与 Hawesville 25.2（自 2022 停，2026-02-02 已出售永久退出）",
     "built": "131.0",
     "builtNum": 131.0,
     "opNum": null,
     "capRun": 79.5,
     "capRestart": 0,
     "capIdle": 51.5,
     "status": "年末基准（2025-12-31）：79.5 计入有产冶炼厂铭牌（注意厂内仍含 Warrick 5.4 闲置与 Mt. Holly 当时未完成的 5.75 复产槽位），51.5 计入两座整厂停产厂铭牌（Hawesville 25.2 此后已于 2026-02 出售退出）。operatingCap 不填单一推算数，避免混淆时点。",
     "caliber": "USGS MCS 2026 美国 2025e 年末产能 1,310 kt＝131.0 万吨。4 厂铭牌 79.5 = Massena West 13.0 + Warrick 21.5（Alcoa 10-K Nameplate 130 / 215 kt）+ Sebree 22.0 + Mt. Holly 23.0（Century 10-K 220,000 / 230,000 tpy）；2 厂全停铭牌 51.5 = Hawesville 25.2（Century 2016 10-K 约 252,000 t）+ New Madrid 26.3（USGS MCS 2025 p.2 263,000 t）。Warrick 闲置 5.4 包含在 21.5 内，不另加。",
     "asof": "2025-12-31（USGS 年末产能基准）",
     "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
    },
    {
     "country": "加拿大",
     "company": "9 座原铝冶炼厂 100% 厂级加总：Alcoa 三厂 107.8 + Alouette 63.0 + 力拓其余五厂铭牌单元 158.8",
     "operating": "2025 年末基准时点各厂均在产出（Alcoa 三厂 2025-09 至 2026-09 Curtailed 均为 0；2025e 产量 330.0 万吨接近 331.0 产能）。后续变化：Arvida 老厂剩余 12.6 万吨已于 2026-06 全关，AP60 +16.0 扩建爬坡中（满产目标 2027 年内）",
     "built": "329.6",
     "builtNum": 329.6,
     "opNum": null,
     "capRun": 329.6,
     "capRestart": 0,
     "capIdle": 0.0,
     "status": "2025-12-31 基准全部计入在产冶炼厂铭牌段（与 USGS 331.0 同年末时点对照，差 1.4 万吨为舍入/盘点口径差）。注意 Arvida 老车间 12.6 万吨在基准日后（2026-06）已关停，故当前时点不能简单把 329.6 全当在产。",
     "caliber": "Alcoa 2025 10-K：Baie-Comeau 32.4、Bécancour 全厂 46.7（Alcoa 权益 35.0，力拓 25.1% 不重复计）、Deschambault 28.7 = 107.8；Rio Tinto 20-F 100% 表：Alouette 63.0、Alma 48.0、Arvida 老厂 12.6、Arvida AP60 6.0、Grande-Baie 23.5、Kitimat 43.2、Laterrière 25.5（Bécancour 已含在 Alcoa 三厂中不重复计）。Alouette 官网股权为 Rio Tinto 40%、AMAG 20%、Hydro 20%、Marubeni 13.33%、QUALIUM 6.67%。",
     "asof": "2025-12-31（公司年报铭牌基准）",
     "url": "https://www.sec.gov/Archives/edgar/data/863064/000162828026009531/rio-20251231.htm"
    }
   ],
   "curOut": [
    {
     "metric": "北美洲区域合计（IAI North America）",
     "country": "北美洲",
     "period": "2025",
     "pkey": "2025",
     "ptype": "年度(月加总)",
     "value": "393.8",
     "num": 393.8,
     "unit": "万吨",
     "caliber": "IAI North America 列 2025 年 12 个月官方月度值加总（3,938 kt ÷10）＝393.8 万吨，同比 -1.1%；由 SQL 视图 v_os_iai_period 实时给出，与海外总览页同源。",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "_src": "v_os_iai_period"
    },
    {
     "metric": "北美洲区域合计（IAI North America）",
     "country": "北美洲",
     "period": "2026 年 1—11 月",
     "pkey": "2026-01/2026-11",
     "ptype": "累计(月加总)",
     "value": "358.2",
     "num": 358.2,
     "unit": "万吨",
     "caliber": "IAI North America 列 2026 年 1—11 月官方月度值累计（3,582 kt ÷10）＝358.2 万吨；上年同期 360.5 万吨，同比 -0.64%。与海外总览页 1—11 月区域列同一 SQL 序列。",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "_src": "v_os_iai_period"
    },
    {
     "metric": "北美洲月度值（IAI North America）",
     "country": "北美洲",
     "period": "2026-11",
     "pkey": "2026-11",
     "ptype": "月度",
     "value": "32.3",
     "num": 32.3,
     "unit": "万吨",
     "caliber": "IAI North America 列 2026-11 单月官方值（323 kt ÷10）＝32.3 万吨，当月同比 +0.3%；与月度柱线图最后一根柱同源。",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "_src": "v_os_iai_monthly"
    },
    {
     "metric": "加拿大原铝产量（USGS 2024 矿产年鉴）",
     "country": "加拿大",
     "period": "2024（USGS 年鉴报告值）",
     "pkey": "2024",
     "ptype": "年度(USGS年鉴)",
     "value": "331.496",
     "num": 331.496,
     "unit": "万吨",
     "caliber": "USGS Minerals Yearbook 2024 Canada（2026-08 出版）p.9 PRODUCTION TABLE：Aluminum, primary, metal 2024 为 3,314,960 t（不带 e，报告值；精确换算 331.496 万吨），年鉴正文称较 2023 增长 1.2%。MCS 2026 表内 2024 的 3,320 kt 为三位有效数字舍入展示。与 MCS 2025e（330.0 万吨）年份与口径不同。",
     "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-canada.pdf"
    },
    {
     "metric": "Century 美国两厂原铝产量合计（Sebree＋Mt. Holly）",
     "country": "美国",
     "period": "2025 自然年",
     "pkey": "2025",
     "ptype": "年度(公司披露)",
     "value": "37.8",
     "num": 37.8,
     "unit": "万吨",
     "caliber": "Century 2025 Form 10-K「Overview of Facilities」表 Actual 2025 Annual Production：Sebree 217,000 t＋Mt. Holly 161,000 t＝378,000 t（37.8 万吨，公司两厂披露值相加）。仅列合计一行防子母项重复；不含冰岛 Grundartangi（260,000 t），Hawesville 已列终止经营不含在内。",
     "url": "https://www.sec.gov/Archives/edgar/data/949157/000162828026013788/cenx-20251231.htm"
    }
   ],
   "planCap": [
    {
     "project": "Rio Tinto AP60 低碳铝冶炼厂扩建（Complexe Arvida）",
     "country": "加拿大",
     "addition": "+16.0 万吨/年（96 台新 AP60 槽；AP60 总产能由约 6 万吨基数扩至约 22 万吨/年）",
     "addNum": 16.0,
     "start": "2026-03 首热金属并调试；满产目标 2027 年内（Q3 报告最新口径）",
     "status": "调试爬坡中：2026Q3 100% 产量 22 kt；与 Arvida 老电解车间整体置换（老厂最后槽 2026-06 已关闭）",
     "caliber": "力拓 2023 公告与 2026 Q3 报告：新增约 160,000 tpy 原铝；另 +30,000 t 为再生铝回收中心（非原铝）推迟至 2027H1，不计入原铝规模。",
     "url": "https://www.sec.gov/Archives/edgar/data/863064/000086306426000041/ex1prodresults.htm"
    },
    {
     "project": "Oklahoma Primary Aluminum（Inola, 俄克拉荷马）",
     "country": "美国",
     "addition": "+75.0 万吨/年（750,000 tpy 原铝，EGA EX 技术）",
     "addNum": 75.0,
     "start": "初估主体施工 2027Q2—2030Q3（42 个月）；首热金属 2030Q3、满产 2031Q3（初步估算）",
     "status": "条件性规划、未动工：取决于详细设计完成、PSO 竞争性长期供电协议与 EGA 最终合资协议三项先决条件（Q3 10-Q）",
     "caliber": "EGA 60% / Century 40%；JDA 于 2026-01-26 签署；项目方争取最高 5 亿美元 IRA 资金。75 万吨仅为规划产能，不计入现有在产。",
     "url": "https://oklahomaprimaryaluminum.com/media/yxdioed1/oklahoma-primary-aluminum-economic-impact-report-092026.pdf"
    }
   ],
   "planOut": [
    {
     "org": "Oklahoma Primary Aluminum 项目方（初步工程估算）",
     "horizon": "2030Q3 首热金属 / 2031Q3 满产",
     "value": "75.0",
     "unit": "万吨/年（满产产能规模）",
     "assumption": "经济影响报告 p.5 表列 First hot metal Q3 2030、Full production capacity Q3 2031；p.16 脚注明确属初步工程估算（preliminary engineering estimates），且开工受详细设计、PSO 长期供电协议与 EGA 合资最终协议三项先决条件约束，不代表已承诺产量。",
     "url": "https://oklahomaprimaryaluminum.com/media/yxdioed1/oklahoma-primary-aluminum-economic-impact-report-092026.pdf"
    }
   ],
   "capPolicy": [
    {
     "date": "2026-01-26 / 2026-11-05",
     "group": "条件性新建规划（未动工）",
     "item": "EGA 与 Century 合建 Inola（俄克拉荷马）新原铝冶炼厂",
     "capNum": 75.0,
     "valueText": "75",
     "condition": "正数=规划新建产能：官方披露 750,000 tpy（75.0 万吨/年）。尚未动工；Century Q3 10-Q 明确须完成详细工程设计、与 PSO 竞争性长期供电协议谈判及 EGA 最终合资协议谈判方可开工，并争取最高 5 亿美元 IRA 资金。项目方初估 2030Q3 首热金属、2031Q3 满产。",
     "org": "EGA / Century Aluminum（SEC 10-Q）",
     "pkey": "2030Q3",
     "url": "https://www.sec.gov/Archives/edgar/data/949157/000162828026071033/cenx-20260930.htm"
    },
    {
     "date": "2026-05-29 / 2026-10-14",
     "group": "置换扩建与配套关停（Complexe Arvida 项目内）",
     "item": "Rio Tinto AP60 扩建新增 96 台槽原铝产能（爬坡中）",
     "capNum": 16.0,
     "valueText": "16",
     "condition": "正数=新增扩建产能：新增约 160,000 tpy（16.0 万吨/年）原铝，使 AP60 技术总产能达约 220,000 tpy。2026-03 首热金属，Q3 产量 22 kt；力拓 Q3 报告最新预计满产目标为 2027 年内（早于 5 月公告的 2026 年底口径已更新）。不含 3.0 万吨/年再生铝回收中心。",
     "org": "Rio Tinto（SEC 6-K 附件）",
     "pkey": "2027",
     "url": "https://www.sec.gov/Archives/edgar/data/863064/000086306426000041/ex1prodresults.htm"
    },
    {
     "date": "2024 起—2026-06",
     "group": "置换扩建与配套关停（Complexe Arvida 项目内）",
     "item": "Rio Tinto Arvida 老电解车间逐步关停（项目整体口径）",
     "capNum": -17.0,
     "valueText": "-17",
     "condition": "负数=关停减少原铝产能：力拓 2023 公告明确项目整体置换口径为逐步关停 Arvida 老电解车间累计减少 170,000 t/年（17.0 万吨，自 2024 年起分批执行），非 2026 年单年一次性减量。2025 年末剩余老厂铭牌为 12.6 万吨（20-F），最后老槽于 2026 年 6 月全部关闭、Q3 产量已为 0。",
     "org": "Rio Tinto（官方项目公告 + Q3 6-K 核实关闭）",
     "pkey": "2024-2026",
     "url": "https://www.riotinto.com/en/news/releases/2023/rio-tinto-to-expand-its-ap60-low-carbon-aluminium-smelter-in-quebec"
    },
    {
     "date": "2026-04-16 / 2026-08-06",
     "group": "存量复产（已兑现并计入当前在产）",
     "item": "Century Mt. Holly 剩余 25%（57,500 tpy＝5.75 万吨/年）产能重启",
     "capNum": null,
     "valueText": "—",
     "condition": "记「—」不参与加总（防与当前在产重复计算）：铭牌 230,000 tpy 中原 75% 在产，剩余 57,500 tpy（官方新闻稿表述超过 50,000 MT、使美国产量增加约 10%）2026-04-16 产出首热金属、Q2 完成最后 90 台槽重启。已体现在当前在产能力中，不作为未来新增。",
     "org": "Century Aluminum（官网 Q2 业绩公告）",
     "url": "https://centuryaluminum.com/insights/century-aluminum-company-reports-second-quarter-2026-results/"
    },
    {
     "date": "2026-02-02",
     "group": "永久退出铝冶炼（铭牌移除）",
     "item": "Century Hawesville 冶炼厂出售给 TeraWulf 关联方改建数据中心",
     "capNum": -25.2,
     "valueText": "-25.2",
     "condition": "负数=铝冶炼铭牌永久移除：Hawesville 自 2022 年起全停（2022-08 后无产出），2026-02-02 以 2.0 亿美元现金＋数据中心项目 6.8% 非稀释股权出售（SEC 10-K 确认 $200.0M 与 6.8%），买方拟建 HPC/AI 数据中心。铭牌 25.2 万吨/年（252,000 t，2016 10-K）。USGS 2025 年末 131.0 产能基数仍含它，故列示移除量；但因早已停产，不减少出售时在产供给。",
     "org": "Century Aluminum（SEC 10-K/10-Q；铭牌引 2016 10-K）",
     "pkey": "2026-02-02",
     "url": "https://www.sec.gov/Archives/edgar/data/949157/000162828026013788/cenx-20251231.htm"
    },
    {
     "date": "2026-04-02",
     "group": "政策与产业支持（未公告精确吨数）",
     "item": "白宫第 232 条关税计税规则调整（按全额海关价值分档）",
     "capNum": null,
     "valueText": "—",
     "condition": "政策文件未给出具体新增或关停产能吨数，记「—」。白宫原文：全部或几乎全部铝/钢/铜制品按全额价值 50% 税率；衍生品按全额价值 25%；特定金属密集型工业与电网设备 2027 年前 15%；全部用美国金属生产的产品 10%；金属含量 ≤15% 产品不再征 232 金属关税。",
     "org": "The White House",
     "pkey": "2026-04-02",
     "url": "https://www.whitehouse.gov/fact-sheets/2026/04/fact-sheet-president-donald-j-trump-strengthens-tariffs-on-steel-aluminum-and-copper-imports/"
    },
    {
     "date": "2026-10-23",
     "group": "政策与产业支持（未公告精确吨数）",
     "item": "加拿大战略应对基金 1.933 亿加元支持力拓与 Alouette",
     "capNum": null,
     "valueText": "—",
     "condition": "官方未公告原铝产能吨数增减，记「—」：总额 C$193.3M——其中 C$164.8M 投向 Rio Tinto C$818.5M 项目（Alma 新铸锭中心＋Grande-Baie 阳极焙烧炉现代化，属下游铸造与阳极环节而非新增原铝电解产能）；C$28.5M 投向 Alouette C$135M 电解现代化项目（提升能效与降碳，未给新增产能吨数）。",
     "org": "Innovation, Science and Economic Development Canada（ISED）",
     "pkey": "2026-10-23",
     "url": "https://www.canada.ca/en/innovation-science-economic-development/news/2026/10/government-of-canada-invests-over-190-million-to-advance-canadas-critical-minerals-sector-and-strengthen-aluminum-processing.html"
    }
   ],
   "events": [
    {
     "date": "2026-10-23",
     "org": "加拿大 ISED",
     "type": "产业资助",
     "tone": "policy",
     "title": "加拿大宣布 1.933 亿加元战略应对基金：支持力拓铸造/阳极与 Alouette 电解现代化",
     "impact": "稳定存量运营与能效，无原铝新增产能吨数",
     "url": "https://www.canada.ca/en/innovation-science-economic-development/news/2026/10/government-of-canada-invests-over-190-million-to-advance-canadas-critical-minerals-sector-and-strengthen-aluminum-processing.html"
    },
    {
     "date": "2026-10-14",
     "org": "Rio Tinto（SEC 6-K）",
     "type": "置换进度更新",
     "tone": "warn",
     "title": "力拓 Q3 报告：Arvida 最后老电解槽已于 6 月按计划关闭（Q3 产量 0）；AP60 满产目标更新为 2027 年内",
     "impact": "置换进入收尾爬坡期，AP60 Q3 产量 22 kt（100% 厂级）",
     "url": "https://www.sec.gov/Archives/edgar/data/863064/000086306426000041/ex1prodresults.htm"
    },
    {
     "date": "2026-09",
     "org": "Oklahoma Primary Aluminum",
     "type": "项目进度估算",
     "tone": "policy",
     "title": "Inola 项目方经济影响报告列主体施工 2027Q2—2030Q3、首热金属 2030Q3、满产 2031Q3（初步估算）",
     "impact": "远期条件性 +75 万吨/年，先决条件未满足前不计入供给",
     "url": "https://oklahomaprimaryaluminum.com/media/yxdioed1/oklahoma-primary-aluminum-economic-impact-report-092026.pdf"
    },
    {
     "date": "2026-08-06",
     "org": "Century Aluminum",
     "type": "复产完成",
     "tone": "good",
     "title": "Century Q2 业绩确认 Mt. Holly 最后 90 台电解槽重启完成，扩产恢复满产",
     "impact": "恢复 5.75 万吨/年存量产能（已含在现有在产内）",
     "url": "https://centuryaluminum.com/insights/century-aluminum-company-reports-second-quarter-2026-results/"
    },
    {
     "date": "2026-05-29",
     "org": "Rio Tinto",
     "type": "扩建调试",
     "tone": "good",
     "title": "力拓公告 15 亿美元 AP60 扩建启动调试：96 台新槽、+16 万吨/年原铝",
     "impact": "与 Arvida 老车间关停形成低碳产能置换",
     "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-commissions-1-5-billion-ap60-smelter-expansion-in-quebec"
    },
    {
     "date": "2026-04-16",
     "org": "Century Aluminum",
     "type": "复产节点",
     "tone": "good",
     "title": "Mt. Holly 扩产项目产出首批热金属，目标 6 月底满产（提升美国产量约 10%）",
     "impact": "美国本土供给开始回升",
     "url": "https://centuryaluminum.com/insights/century-aluminum-commences-expanded-production-at-mt-holly-smelter"
    },
    {
     "date": "2026-04-02",
     "org": "The White House",
     "type": "关税政策",
     "tone": "policy",
     "title": "白宫签署第 232 条关税强化公告：铝制品按全额海关价值 50%、衍生品 25% 等分档计征",
     "impact": "改变进口计税基础，支撑美国本土冶炼经济性（未给产能吨数）",
     "url": "https://www.whitehouse.gov/fact-sheets/2026/04/fact-sheet-president-donald-j-trump-strengthens-tariffs-on-steel-aluminum-and-copper-imports/"
    },
    {
     "date": "2026-02-02",
     "org": "Century Aluminum（SEC）",
     "type": "永久退出",
     "tone": "warn",
     "title": "Hawesville 闲置冶炼厂售予 TeraWulf 关联方改建数据中心，自终止经营移除",
     "impact": "25.2 万吨/年铝冶炼铭牌永久退出行业",
     "url": "https://www.sec.gov/Archives/edgar/data/949157/000162828026013788/cenx-20251231.htm"
    },
    {
     "date": "2026-01-26",
     "org": "EGA / Century Aluminum",
     "type": "联合开发协议",
     "tone": "policy",
     "title": "EGA（60%）与 Century（40%）签署 Inola 75 万吨/年冶炼厂联合开发协议",
     "impact": "美国自 1980 年以来首个拟建大型新原铝厂（条件性规划）",
     "url": "https://centuryaluminum.com/insights/century-joins-ega-project-oklahoma"
    },
    {
     "date": "2024-01",
     "org": "USGS（引述停产事件）",
     "type": "停产事件",
     "tone": "warn",
     "title": "New Madrid（密苏里州，26.3 万吨/年）于 2024 年 1 月全面停产且无既定复产计划（USGS MCS 2025 原文）",
     "impact": "美国 26.3 万吨/年产能自 2024 起持续停产至 MCS 2026 发布时",
     "url": "https://pubs.usgs.gov/periodicals/mcs2025/mcs2025-aluminum.pdf"
    }
   ],
   "usgsOutYearLabel": "2025e",
   "powerPrices": [],
   "capPolicyGroups": [
    {
     "group": "条件性新建规划（未动工）",
     "subtotal": "75",
     "sumValue": 75.0,
     "numericCount": 1,
     "rowCount": 1,
     "caption": "本组数值行加总（共 1 行带数字）"
    },
    {
     "group": "置换扩建与配套关停（Complexe Arvida 项目内）",
     "subtotal": "-1",
     "sumValue": -1.0,
     "numericCount": 2,
     "rowCount": 2,
     "caption": "本组数值行加总（共 2 行带数字）"
    },
    {
     "group": "存量复产（已兑现并计入当前在产）",
     "subtotal": "—",
     "sumValue": null,
     "numericCount": 0,
     "rowCount": 1,
     "caption": "本组数值行加总（共 0 行带数字）"
    },
    {
     "group": "永久退出铝冶炼（铭牌移除）",
     "subtotal": "-25.2",
     "sumValue": -25.2,
     "numericCount": 1,
     "rowCount": 1,
     "caption": "本组数值行加总（共 1 行带数字）"
    },
    {
     "group": "政策与产业支持（未公告精确吨数）",
     "subtotal": "—",
     "sumValue": null,
     "numericCount": 0,
     "rowCount": 2,
     "caption": "本组数值行加总（共 0 行带数字）"
    }
   ],
   "impactByKind": [
    {
     "tonnage_kind": "conditional_future",
     "row_count": 1,
     "sum_value": 75.0,
     "neg_sum": null,
     "pos_sum": 75.0
    },
    {
     "tonnage_kind": "in_shell",
     "row_count": 2,
     "sum_value": -1.0,
     "neg_sum": -17.0,
     "pos_sum": 16.0
    },
    {
     "tonnage_kind": "stock_base",
     "row_count": 1,
     "sum_value": -25.2,
     "neg_sum": -25.2,
     "pos_sum": null
    }
   ],
   "v2": {
    "dataAsOf": "2026-11",
    "curYear": 2026,
    "upto": 11,
    "comparisonYear": "2025",
    "reviewDue": [
     {
      "due_type": "project_target_window",
      "item_key": "SE_cappol:northAmerica:2",
      "title": "Rio Tinto Arvida 老电解车间逐步关停（项目整体口径）",
      "due_date": "2026-12-31",
      "date_precision": "year",
      "days_delta": 2,
      "status": "active"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_cappol:northAmerica:6",
      "title": "加拿大战略应对基金 1.933 亿加元支持力拓与 Alouette",
      "due_date": "2026-10-23",
      "date_precision": "day",
      "days_delta": -67,
      "status": "active"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_event:northAmerica:0",
      "title": "加拿大宣布 1.933 亿加元战略应对基金：支持力拓铸造/阳极与 Alouette 电解现代化",
      "due_date": "2026-10-23",
      "date_precision": "day",
      "days_delta": -67,
      "status": "active"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_event:northAmerica:1",
      "title": "力拓 Q3 报告：Arvida 最后老电解槽已于 6 月按计划关闭（Q3 产量 0）；AP60 满产目标更新为 2027 年内",
      "due_date": "2026-10-14",
      "date_precision": "day",
      "days_delta": -76,
      "status": "active"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_event:northAmerica:2",
      "title": "Inola 项目方经济影响报告列主体施工 2027Q2—2030Q3、首热金属 2030Q3、满产 2031Q3（初步估算）",
      "due_date": "2026-09-30",
      "date_precision": "month",
      "days_delta": -90,
      "status": "active"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_cappol:northAmerica:3",
      "title": "Century Mt. Holly 剩余 25%（57,500 tpy＝5.75 万吨/年）产能重启",
      "due_date": "2026-08-06",
      "date_precision": "month",
      "days_delta": -145,
      "status": "active"
     }
    ],
    "reviewDueTotal": 14,
    "kpi": {
     "iai_url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "m_period": "2026-11",
     "m_val": 32.3,
     "m_yoy": 0.3,
     "ytd_label": "2026 年 1—11 月",
     "ytd_val": 358.2,
     "ytd_yoy": -0.6,
     "cap_n": 2,
     "cap_sum": 460.6,
     "cap_pmin": "2025-12-31",
     "cap_pmax": "2025-12-31",
     "usgs_cap_n": 2,
     "usgs_cap_sum": 462.0,
     "same_cov_n": 2,
     "same_cov_cur": 460.6,
     "same_cov_usgs": 462.0,
     "same_cov_ratio": 99.7,
     "reboot_idle": 0.0,
     "perm_idle_exit": 25.2,
     "ongoing_sum": null,
     "realized_sum": null,
     "shock_sum": null
    },
    "countryCap": [
     {
      "country_code": "CA",
      "name": "加拿大",
      "value": 329.6,
      "unit": "万吨/年",
      "period": "2025-12-31",
      "display_period": "2025-12-31（公司年报铭牌基准）",
      "caliber": "[reg:northAmerica] 建成/批复产能展示原文：329.6｜地区子页：北美洲｜9 座原铝冶炼厂 100% 厂级加总：Alcoa 三厂 107.8 + Alouette 63.0 + 力拓其余五厂铭牌单元 158.8（加拿大）｜在产说明：2025 年末基准时点各厂均在产出（Alcoa 三厂 2025-09 至 2026-09 Curtailed 均为 0；2025e 产量 330.0 万吨接近 331.0 产能）。后续变化：Arvida 老厂剩余 12.6 万吨已于 2026-06 全关，AP60 +16.0 扩建爬坡中（满产目标 2027 年内）｜状态：2025-12-31 基准全部计入在产冶炼厂铭牌段（与 USGS 331.0 同年末时点对照，差 1.4 万吨为舍入/盘点口径差）。注意 Arvida 老车间 12.6 万吨在基准日后（2026-06）已关停，故当前时点不能简单把 329.6 全当在产。｜Alcoa 2025 10-K：Baie-Comeau 32.4、Bécancour 全厂 46.7（Alcoa 权益 35.0，力拓 25.1% 不重复计）、Deschambault 28.7 = 107.8；Rio Tinto 20-F 100% 表：Alouette 63.0、Alma 48.0、Arvida 老厂 12.6、Arvida AP60 6.0、Grande-Baie 23.5、Kitimat 43.2、Laterrière 25.5（Bécancour 已含在 Alcoa 三厂中不重复计）。Alouette 官网股权为 Rio Tinto 40%、AMAG 20%、Hydro 20%、Marubeni 13.33%、QUALIUM 6.67%。｜时点说明：2025-12-31（公司年报铭牌基准）",
      "source_label": "9 座原铝冶炼厂 100% 厂级加总：Alcoa 三厂 107.8 + Alouette 63.0 + 力拓其余五厂铭牌单元 158.8",
      "seg_run": 329.6,
      "seg_restart": null,
      "seg_idle": null,
      "seg_sum": 329.6,
      "unsplit_residual": 0.0,
      "usgs_cap": 331.0,
      "usgs_cap_period": "2025-12-31",
      "usgs_out": 330.0,
      "url": "https://www.sec.gov/Archives/edgar/data/863064/000162828026009531/rio-20251231.htm",
      "assets": [
       {
        "code": "CA_AP60",
        "name_zh": "Rio Tinto AP60 扩建",
        "name_en": "Rio Tinto AP60 Expansion",
        "operator_label": "Rio Tinto AP60 Expansion",
        "power_type": "hydro",
        "status": "ramping",
        "brief_zh": "加拿大魁北克 AP60 新增电解槽项目，与 Arvida 老线关停属同一置换计划",
        "ref_cap": 16.0,
        "ref_period": "2027",
        "url": "https://www.sec.gov/Archives/edgar/data/863064/000086306426000041/ex1prodresults.htm"
       },
       {
        "code": "CA_ARVIDA",
        "name_zh": "Rio Tinto Arvida 老车间",
        "name_en": "Rio Tinto Arvida Legacy Pots",
        "operator_label": "Rio Tinto Arvida Legacy Pots",
        "power_type": "hydro",
        "status": "curtailed",
        "brief_zh": "加拿大魁北克 Arvida 老电解车间逐步关停（项目内置换关停腿）",
        "ref_cap": -17.0,
        "ref_period": "2024-2026",
        "url": "https://www.riotinto.com/en/news/releases/2023/rio-tinto-to-expand-its-ap60-low-carbon-aluminium-smelter-in-quebec"
       }
      ]
     },
     {
      "country_code": "US",
      "name": "美国",
      "value": 131.0,
      "unit": "万吨/年",
      "period": "2025-12-31",
      "display_period": "2025-12-31（USGS 年末产能基准）",
      "caliber": "[reg:northAmerica] 建成/批复产能展示原文：131.0｜地区子页：北美洲｜USGS MCS 2025 年末冶炼产能口径（6 座冶炼厂，100% 厂级）：4 座有产厂铭牌 79.5 + 2 座全停厂铭牌 51.5（美国）｜在产说明：4 厂有产出：Massena West（13.0 铭牌，Alcoa 权益 Curtailed=0）、Sebree（22.0 铭牌）、Mt. Holly（23.0 铭牌，2026 年中恢复满产）、Warrick（21.5 铭牌，其中 Alcoa 口径闲置 5.4 万吨，运行约 16.1 万吨）；2 厂整厂停产：New Madrid 26.3（2024-01 起）与 Hawesville 25.2（自 2022 停，2026-02-02 已出售永久退出）｜状态：年末基准（2025-12-31）：79.5 计入有产冶炼厂铭牌（注意厂内仍含 Warrick 5.4 闲置与 Mt. Holly 当时未完成的 5.75 复产槽位），51.5 计入两座整厂停产厂铭牌（Hawesville 25.2 此后已于 2026-02 出售退出）。operatingCap 不填单一推算数，避免混淆时点。｜USGS MCS 2026 美国 2025e 年末产能 1,310 kt＝131.0 万吨。4 厂铭牌 79.5 = Massena West 13.0 + Warrick 21.5（Alcoa 10-K Nameplate 130 / 215 kt）+ Sebree 22.0 + Mt. Holly 23.0（Century 10-K 220,000 / 230,000 tpy）；2 厂全停铭牌 51.5 = Hawesville 25.2（Century 2016 10-K 约 252,000 t）+ New Madrid 26.3（USGS MCS 2025 p.2 263,000 t）。Warrick 闲置 5.4 包含在 21.5 内，不另加。｜时点说明：2025-12-31（USGS 年末产能基准）",
      "source_label": "USGS MCS 2025 年末冶炼产能口径（6 座冶炼厂，100% 厂级）：4 座有产厂铭牌 79.5 + 2 座全停厂铭牌 51.5",
      "seg_run": 79.5,
      "seg_restart": null,
      "seg_idle": 51.5,
      "seg_sum": 131.0,
      "unsplit_residual": 0.0,
      "usgs_cap": 131.0,
      "usgs_cap_period": "2025-12-31",
      "usgs_out": 66.0,
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf",
      "assets": [
       {
        "code": "US_INOLA",
        "name_zh": "Inola 新建铝厂项目",
        "name_en": "Oklahoma Primary Aluminum (Inola)",
        "operator_label": "Oklahoma Primary Aluminum (Inola)",
        "power_type": "gas",
        "status": "planned",
        "brief_zh": "EGA 与 Century 在美国俄克拉荷马 Inola 规划的 75 万吨/年新原铝项目（尚未动工）",
        "ref_cap": 75.0,
        "ref_period": "初估主体施工 2027Q2—2030Q3（42 个月）",
        "url": "https://centuryaluminum.com/insights/century-joins-ega-project-oklahoma"
       },
       {
        "code": "US_HAWESVILLE",
        "name_zh": "Hawesville 铝厂（已售改建）",
        "name_en": "Century Hawesville",
        "operator_label": "Century Hawesville",
        "power_type": "coal",
        "status": "closed_permanent",
        "brief_zh": "美国肯塔基州原闲置铝厂，2026 年 2 月售予 TeraWulf 关联方改建数据中心并永久退出铝冶炼",
        "ref_cap": -25.2,
        "ref_period": "2026-02-02",
        "url": "https://www.sec.gov/Archives/edgar/data/949157/000162828026013788/cenx-20251231.htm"
       }
      ]
     }
    ],
    "coveredCountryCount": 2,
    "usgsAnnual": [
     {
      "comparison_year": "2025",
      "country_code": "CA",
      "name": "加拿大",
      "out_value": 330.0,
      "out_is_estimate": 1,
      "out_period": "2025",
      "cap_value": 331.0,
      "cap_period": "2025-12-31",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
     },
     {
      "comparison_year": "2025",
      "country_code": "US",
      "name": "美国",
      "out_value": 66.0,
      "out_is_estimate": 1,
      "out_period": "2025",
      "cap_value": 131.0,
      "cap_period": "2025-12-31",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
     }
    ],
    "usgsMybExtra": [
     {
      "year_key": "2024",
      "country_code": "CA",
      "name": "加拿大",
      "value": 331.496,
      "is_estimate": 0,
      "period": "2024",
      "scope_basis": "usgs_myb_reported",
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-canada.pdf",
      "comparison_year": "2024",
      "out_value": 331.496,
      "out_is_estimate": 0,
      "out_period": "2024"
     }
    ],
    "usgsChartMode": "comparison",
    "usgsChartRows": [
     {
      "comparison_year": "2025",
      "country_code": "CA",
      "name": "加拿大",
      "out_value": 330.0,
      "out_is_estimate": 1,
      "out_period": "2025",
      "cap_value": 331.0,
      "cap_period": "2025-12-31",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
     },
     {
      "comparison_year": "2025",
      "country_code": "US",
      "name": "美国",
      "out_value": 66.0,
      "out_is_estimate": 1,
      "out_period": "2025",
      "cap_value": 131.0,
      "cap_period": "2025-12-31",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
     }
    ],
    "planCountry": [
     {
      "country_code": "US",
      "name": "美国",
      "tonnage_kind": "conditional_future",
      "n": 1,
      "sum_value": 75.0
     }
    ],
    "planItems": [
     {
      "id": 1496,
      "tonnage_kind": "conditional_future",
      "value": 75.0,
      "unit": "万吨/年",
      "display_period": "2026-01-26 / 2026-11-05",
      "period": "2030-Q3",
      "item": "EGA 与 Century 合建 Inola（俄克拉荷马）新原铝冶炼厂",
      "country_name": "美国",
      "url": "https://www.sec.gov/Archives/edgar/data/949157/000162828026071033/cenx-20260930.htm"
     }
    ],
    "inShellRefSum": -1.0,
    "impactByKind": [
     {
      "tonnage_kind": "realized_delta",
      "label": "当期已兑现增减（子集）",
      "note": "已核子集小计（万吨/年），非全量净平衡",
      "row_count": 0,
      "sum_value": null,
      "items": []
     },
     {
      "tonnage_kind": "ongoing_nominal",
      "label": "进行中 / 在建名义规模",
      "note": "进行中名义规模，未全部兑现；不与已兑现混加",
      "row_count": 0,
      "sum_value": null,
      "items": []
     },
     {
      "tonnage_kind": "stock_base",
      "label": "存量闲置基数及闲置退出",
      "note": "存量基数或永久退出闲置，不是当期流量",
      "row_count": 1,
      "sum_value": -25.2,
      "items": [
       {
        "id": 1500,
        "country_name": "美国",
        "value": -25.2,
        "unit": "万吨/年",
        "display_period": "2026-02-02",
        "period": "2026-02-02",
        "item": "Century Hawesville 冶炼厂出售给 TeraWulf 关联方改建数据中心",
        "url": "https://www.sec.gov/Archives/edgar/data/949157/000162828026013788/cenx-20251231.htm"
       }
      ]
     },
     {
      "tonnage_kind": "snapshot_shock",
      "label": "时点冲击规模（单列跟踪）",
      "note": "时点冲击名义规模，跟踪恢复、不叠加进子集",
      "row_count": 0,
      "sum_value": null,
      "items": []
     },
     {
      "tonnage_kind": "in_shell",
      "label": "装机内爬坡与项目内置换",
      "note": "已含现有装机或项目内净置换，不外推为新增长",
      "row_count": 2,
      "sum_value": -1.0,
      "items": [
       {
        "id": 1498,
        "country_name": "加拿大",
        "value": -17.0,
        "unit": "万吨/年",
        "display_period": "2024 起—2026-06",
        "period": "2024-2026",
        "item": "Rio Tinto Arvida 老电解车间逐步关停（项目整体口径）",
        "url": "https://www.riotinto.com/en/news/releases/2023/rio-tinto-to-expand-its-ap60-low-carbon-aluminium-smelter-in-quebec"
       },
       {
        "id": 1497,
        "country_name": "加拿大",
        "value": 16.0,
        "unit": "万吨/年",
        "display_period": "2026-05-29 / 2026-10-14",
        "period": "2027",
        "item": "Rio Tinto AP60 扩建新增 96 台槽原铝产能（爬坡中）",
        "url": "https://www.sec.gov/Archives/edgar/data/863064/000086306426000041/ex1prodresults.htm"
       }
      ]
     },
     {
      "tonnage_kind": "conditional_future",
      "label": "远期 / 条件性规划",
      "note": "远期条件性规划，未满足前提不计供给增量",
      "row_count": 1,
      "sum_value": 75.0,
      "items": [
       {
        "id": 1496,
        "country_name": "美国",
        "value": 75.0,
        "unit": "万吨/年",
        "display_period": "2026-01-26 / 2026-11-05",
        "period": "2030-Q3",
        "item": "EGA 与 Century 合建 Inola（俄克拉荷马）新原铝冶炼厂",
        "url": "https://www.sec.gov/Archives/edgar/data/949157/000162828026071033/cenx-20260930.htm"
       }
      ]
     }
    ],
    "lanes": [
     {
      "key": "policy_regulation",
      "label": "泳道 1 · 政策法规与关税",
      "items": [
       {
        "id": 71,
        "event_key": "SE_cappol:northAmerica:5",
        "category": "policy_regulation",
        "direction": "neutral",
        "start_date": "2026-04-02",
        "end_date": "2026-04-02",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "白宫第 232 条关税计税规则调整（按全额海关价值分档）",
        "url": "https://www.whitehouse.gov/fact-sheets/2026/04/fact-sheet-president-donald-j-trump-strengthens-tariffs-on-steel-aluminum-and-copper-imports/",
        "org": "The White House（美国白宫）",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 79,
        "event_key": "SE_event:northAmerica:6",
        "category": "policy_regulation",
        "direction": "neutral",
        "start_date": "2026-04-02",
        "end_date": "2026-04-02",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "白宫签署第 232 条关税强化公告：铝制品按全额海关价值 50%、衍生品 25% 等分档计征",
        "url": "https://www.whitehouse.gov/fact-sheets/2026/04/fact-sheet-president-donald-j-trump-strengthens-tariffs-on-steel-aluminum-and-copper-imports/",
        "org": "The White House（美国白宫）",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 72,
        "event_key": "SE_cappol:northAmerica:6",
        "category": "policy_regulation",
        "direction": "neutral",
        "start_date": "2026-10-23",
        "end_date": "2026-10-23",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "CA",
        "jurisdiction_scope": "country",
        "title": "加拿大战略应对基金 1.933 亿加元支持力拓与 Alouette",
        "url": "https://www.canada.ca/en/innovation-science-economic-development/news/2026/10/government-of-canada-invests-over-190-million-to-advance-canadas-critical-minerals-sector-and-strengthen-aluminum-processing.html",
        "org": "Innovation, Science and Economic Development Canada（加拿大工业部 ISED）",
        "origin_name": null,
        "affected_name": "加拿大",
        "realized_sum": null,
        "shock_sum": null
       }
      ]
     },
     {
      "key": "physical_supply",
      "label": "泳道 2 · 物理产能增减与项目",
      "items": [
       {
        "id": 81,
        "event_key": "SE_event:northAmerica:9",
        "category": "physical_supply",
        "direction": "cut",
        "start_date": "2024-01-01",
        "end_date": "2024-01-31",
        "date_precision": "month",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "New Madrid（密苏里州，26.3 万吨/年）于 2024 年 1 月全面停产且无既定复产计划（USGS MCS 2025 原文）",
        "url": "https://pubs.usgs.gov/periodicals/mcs2025/mcs2025-aluminum.pdf",
        "org": "美国地质调查局（USGS）",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 68,
        "event_key": "SE_cappol:northAmerica:2",
        "category": "physical_supply",
        "direction": "cut",
        "start_date": "2024-01-01",
        "end_date": "2026-12-31",
        "date_precision": "year",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "CA",
        "jurisdiction_scope": "country",
        "title": "Rio Tinto Arvida 老电解车间逐步关停（项目整体口径）",
        "url": "https://www.riotinto.com/en/news/releases/2023/rio-tinto-to-expand-its-ap60-low-carbon-aluminium-smelter-in-quebec",
        "org": "Rio Tinto",
        "origin_name": null,
        "affected_name": "加拿大",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 67,
        "event_key": "EVT_INOLA",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-01-26",
        "end_date": "2030-09-30",
        "date_precision": "quarter",
        "status": "active",
        "origin_country_code": "AE",
        "affected_country_code": "US",
        "jurisdiction_scope": "company_crossborder",
        "title": "EGA 与 Century 合建 Inola（俄克拉荷马）新原铝冶炼厂",
        "url": "https://www.sec.gov/Archives/edgar/data/949157/000162828026071033/cenx-20260930.htm",
        "org": "Century Aluminum Company（SEC EDGAR）",
        "origin_name": "阿联酋",
        "affected_name": "美国",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 70,
        "event_key": "SE_cappol:northAmerica:4",
        "category": "physical_supply",
        "direction": "cut",
        "start_date": "2026-02-02",
        "end_date": "2026-02-02",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "US",
        "jurisdiction_scope": "country",
        "title": "Century Hawesville 冶炼厂出售给 TeraWulf 关联方改建数据中心",
        "url": "https://www.sec.gov/Archives/edgar/data/949157/000162828026013788/cenx-20251231.htm",
        "org": "Century Aluminum Company（SEC EDGAR）",
        "origin_name": null,
        "affected_name": "美国",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 80,
        "event_key": "SE_event:northAmerica:7",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-02-02",
        "end_date": "2026-02-02",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "Hawesville 闲置冶炼厂售予 TeraWulf 关联方改建数据中心，自终止经营移除",
        "url": "https://www.sec.gov/Archives/edgar/data/949157/000162828026013788/cenx-20251231.htm",
        "org": "Century Aluminum Company（SEC EDGAR）",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 66,
        "event_key": "SE_cappol:northAmerica:1",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-03-01",
        "end_date": "2027-12-31",
        "date_precision": "year",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "CA",
        "jurisdiction_scope": "country",
        "title": "Rio Tinto AP60 扩建新增 96 台槽原铝产能（爬坡中）",
        "url": "https://www.sec.gov/Archives/edgar/data/863064/000086306426000041/ex1prodresults.htm",
        "org": "Rio Tinto plc / Limited（SEC EDGAR Form 6-K Exhibit 99.1）",
        "origin_name": null,
        "affected_name": "加拿大",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 78,
        "event_key": "SE_event:northAmerica:5",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-04-16",
        "end_date": "2026-04-16",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "US",
        "jurisdiction_scope": "country",
        "title": "Mt. Holly 扩产项目产出首批热金属，目标 6 月底满产（提升美国产量约 10%）",
        "url": "https://centuryaluminum.com/insights/century-aluminum-commences-expanded-production-at-mt-holly-smelter",
        "org": "Century Aluminum Company",
        "origin_name": null,
        "affected_name": "美国",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 69,
        "event_key": "SE_cappol:northAmerica:3",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-04-16",
        "end_date": "2026-08-06",
        "date_precision": "month",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "Century Mt. Holly 剩余 25%（57,500 tpy＝5.75 万吨/年）产能重启",
        "url": "https://centuryaluminum.com/insights/century-aluminum-company-reports-second-quarter-2026-results/",
        "org": "Century Aluminum Company",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 77,
        "event_key": "SE_event:northAmerica:4",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-05-29",
        "end_date": "2026-05-29",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "力拓公告 15 亿美元 AP60 扩建启动调试：96 台新槽、+16 万吨/年原铝",
        "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-commissions-1-5-billion-ap60-smelter-expansion-in-quebec",
        "org": "Rio Tinto",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 76,
        "event_key": "SE_event:northAmerica:3",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-08-06",
        "end_date": "2026-08-06",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "Century Q2 业绩确认 Mt. Holly 最后 90 台电解槽重启完成，扩产恢复满产",
        "url": "https://centuryaluminum.com/insights/century-aluminum-company-reports-second-quarter-2026-results/",
        "org": "Century Aluminum Company",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 75,
        "event_key": "SE_event:northAmerica:2",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-09-01",
        "end_date": "2026-09-30",
        "date_precision": "month",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "Inola 项目方经济影响报告列主体施工 2027Q2—2030Q3、首热金属 2030Q3、满产 2031Q3（初步估算）",
        "url": "https://oklahomaprimaryaluminum.com/media/yxdioed1/oklahoma-primary-aluminum-economic-impact-report-092026.pdf",
        "org": "Oklahoma Primary Aluminum（EGA/Century 项目方）",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 74,
        "event_key": "SE_event:northAmerica:1",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-10-14",
        "end_date": "2026-10-14",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "力拓 Q3 报告：Arvida 最后老电解槽已于 6 月按计划关闭（Q3 产量 0）；AP60 满产目标更新为 2027 年内",
        "url": "https://www.sec.gov/Archives/edgar/data/863064/000086306426000041/ex1prodresults.htm",
        "org": "Rio Tinto plc / Limited（SEC EDGAR Form 6-K Exhibit 99.1）",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 73,
        "event_key": "SE_event:northAmerica:0",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-10-23",
        "end_date": "2026-10-23",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "CA",
        "jurisdiction_scope": "country",
        "title": "加拿大宣布 1.933 亿加元战略应对基金：支持力拓铸造/阳极与 Alouette 电解现代化",
        "url": "https://www.canada.ca/en/innovation-science-economic-development/news/2026/10/government-of-canada-invests-over-190-million-to-advance-canadas-critical-minerals-sector-and-strengthen-aluminum-processing.html",
        "org": "Innovation, Science and Economic Development Canada（加拿大工业部 ISED）",
        "origin_name": null,
        "affected_name": "加拿大",
        "realized_sum": null,
        "shock_sum": null
       }
      ]
     },
     {
      "key": "power_cost",
      "label": "泳道 3 · 电力与成本事件",
      "items": []
     }
    ],
    "ownershipItems": [],
    "timelineSpan": {
     "min": "2024-01-01",
     "max": "2026-12-31"
    },
    "fullSpanMax": "2030-09-30",
    "powerPrices": [],
    "powerMix": [
     {
      "power_type": "hydro",
      "n": 2
     },
     {
      "power_type": "gas",
      "n": 1
     },
     {
      "power_type": "coal",
      "n": 1
     }
    ],
    "sourceCards": [
     {
      "id": 42,
      "org": "美国地质调查局（USGS）",
      "title": "Mineral Commodity Summaries 2026 — Aluminum（MCS 2026 铝分册）",
      "pub_date": "2026-02-06",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 7,
      "excerpts": [
       {
        "locator": "信源台账已核要点（northAmerica）",
        "quote": "p.1：In 2025, three companies operated six primary aluminum smelters in five States；2 座满产、2 座减产，Hawesville, KY 与 New Madrid, MO 两座分别自 2022 与 2024 临时停产；2025 冶炼产能 1.31 million tons per year\np.2 World Smelter Production and Capacity：United States 2024 676 / 2025e 660 kt，年末产能 1,310 / 1,310 kt；Canada 2024 3,320 / 2025e 3,300 kt，年末产能 3,310 / 3,310 kt\n表注/说明：Capacity data for the United States, China, and other countries were revised based on company and Government reports；Other countries 2025e 7,000 kt 产量 / 10,500 kt 产能为全球余项"
       }
      ]
     },
     {
      "id": 46,
      "org": "Century Aluminum Company（SEC EDGAR）",
      "title": "Form 10-K for fiscal year ended December 31, 2025",
      "pub_date": "2026-02（SEC accession 0001628280-26-013788）",
      "url": "https://www.sec.gov/Archives/edgar/data/949157/000162828026013788/cenx-20251231.htm",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 3,
      "excerpts": [
       {
        "locator": "信源台账已核要点（northAmerica）",
        "quote": "设施表（Annual Production Capacity tpy / Actual 2025 Annual Production tpy）：Grundartangi Iceland 320,000 / 260,000；Sebree KY 220,000 / 217,000；Mt. Holly SC 230,000 / 161,000（合计 770,000 / 638,000）\nSale of Hawesville 段：On February 2, 2026, we completed the sale of our Hawesville, Kentucky facility to an affiliate of Terawulf, Inc. for $200.0 million in cash and a 6.8% non-dilutive minority equity interest...（high-performance computing/artificial intelligence data center on the site）\n电力表：Sebree Kenergy Through May 31, 2028 Variable rate based on market prices；Mt. Holly Santee Cooper Through December 31, 2031 Service-based rates"
       }
      ]
     },
     {
      "id": 119,
      "org": "Rio Tinto plc / Limited（SEC EDGAR Form 6-K Exhibit 99.1）",
      "title": "Rio Tinto Third quarter operations review（2026 年第三季度运营报告）",
      "pub_date": "2026-10-14",
      "url": "https://www.sec.gov/Archives/edgar/data/863064/000086306426000041/ex1prodresults.htm",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 3,
      "excerpts": [
       {
        "locator": "信源台账已核要点（northAmerica）",
        "quote": "正文：AP60 and Arvida: AP60 continued to ramp up, while the final Arvida potlines closed in June 2026 as planned\n项目表：Low-carbon AP60 aluminium smelter — Capacity: add 96 new AP60 pots, increasing AP60 capacity by 160,000 tonnes of primary aluminium per annum；First hot metal achieved in March 2026；30,000 tonnes of new recycling capacity at Arvida rescheduled to open in H1 2027；Pot commissioning and ramp-up will continue through 2026, with full capacity targeted during 2027\nRio Tinto operational data（100% basis，列顺序 Q3 2025 / Q4 2025 / Q1 2026 / Q2 2026 / Q3 2026 / 9MTHS 2025 / 9MTHS 2026，kt）：Arvida smelter 34, 24, 20, 13, 0, 106, 33；Arvida AP60 15, 16, 15, 17, 22, 45, 53"
       }
      ]
     },
     {
      "id": 128,
      "org": "Oklahoma Primary Aluminum（EGA/Century 项目方）",
      "title": "Oklahoma Primary Aluminum Economic Impact Report（Inola 项目经济影响报告）",
      "pub_date": "2026-09",
      "url": "https://oklahomaprimaryaluminum.com/media/yxdioed1/oklahoma-primary-aluminum-economic-impact-report-092026.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 3,
      "excerpts": [
       {
        "locator": "信源台账已核要点（northAmerica）",
        "quote": "p.5 进度表：Main construction (42 months) Q2 2027 to Q3 2030；First hot metal Q3 2030；Full production capacity Q3 2031\np.4/p.5：first hot metal in Q3 2030 and full capacity by Q3 2031；At 750,000 metric tons of annual capacity, OPA would roughly double U.S. primary aluminum production capacity\np.16 脚注 3：Project parameters (capital cost, timeline, capacity) reflect preliminary engineering estimates. They are subject to refinement"
       }
      ]
     },
     {
      "id": 125,
      "org": "Century Aluminum Company",
      "title": "Century Aluminum Company Reports Second Quarter 2026 Results（2026 Q2 业绩公告）",
      "pub_date": "2026-08-06",
      "url": "https://centuryaluminum.com/insights/century-aluminum-company-reports-second-quarter-2026-results/",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（northAmerica）",
        "quote": "Business Highlights 首条：Completed restart of last 90 pots at Mt. Holly\n正文确认 Q2 销量/产量增长部分来自 Mt. Holly expansion；2026 前六个月美国原铝出货量 Q2 95,057 t、Q1 93,668 t（注意：shipments 为销量非产量，不当作产量落库）"
       }
      ]
     },
     {
      "id": 129,
      "org": "The White House（美国白宫）",
      "title": "Fact Sheet: President Donald J. Trump Strengthens Tariffs on Steel, Aluminum, and Copper Imports",
      "pub_date": "2026-04-02",
      "url": "https://www.whitehouse.gov/fact-sheets/2026/04/fact-sheet-president-donald-j-trump-strengthens-tariffs-on-steel-aluminum-and-copper-imports/",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（northAmerica）",
        "quote": "Articles made entirely or almost entirely of aluminum, steel, or copper will pay a flat 50% on their full value\nDerivative articles ... flat 25% on their full value；Certain metal-intensive industrial equipment and electrical grid equipment will pay 15% through 2027；Products made abroad but entirely with American steel, aluminum, and copper ... 10%；Products made of 15% or less ... no longer be subject"
       }
      ]
     },
     {
      "id": 130,
      "org": "Innovation, Science and Economic Development Canada（加拿大工业部 ISED）",
      "title": "Government of Canada invests over $190 million to advance Canada’s critical minerals sector and strengthen aluminum processing",
      "pub_date": "2026-10-23",
      "url": "https://www.canada.ca/en/innovation-science-economic-development/news/2026/10/government-of-canada-invests-over-190-million-to-advance-canadas-critical-minerals-sector-and-strengthen-aluminum-processing.html",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（northAmerica）",
        "quote": "宣布 Strategic Response Fund 投资 C$193.3 million：$164.8M 投向 Rio Tinto $818.5M 项目（Alma new billet casting centre＋Grande-Baie anode baking furnaces modernization）；$28.5M 投向 Alouette $135M project to modernize and optimize its electrolysis operations\nQuick facts：In Canada, there are nine primary aluminum smelters, with one in Kitimat, British Columbia, and the other eight in Quebec\nQuick facts：Alouette ... producing approximately 633,000 tonnes of primary aluminum annually"
       }
      ]
     },
     {
      "id": 45,
      "org": "Alcoa Corporation（SEC EDGAR）",
      "title": "Alcoa Corporation Form 10-Q for quarterly period ended September 30, 2026（Note C AliGroup Acquisition）",
      "pub_date": "2026-10-29",
      "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（northAmerica）",
        "quote": "产能表三个时点（2026-09-30 / 2026-06-30 / 2025-09-30）：Massena West 130 / Curtailed —；Warrick 215 / Curtailed 54（三期均 54）；加拿大 Baie-Comeau 324、Bécancour 350、Deschambault 287 的 Curtailed 三期均为「—」（0）\n表内总 Capacity 2,645 包含 Curtailed（2026-09-30 总 Curtailed 66 = Portland 12 + Warrick 54）"
       }
      ]
     },
     {
      "id": 47,
      "org": "Century Aluminum Company（SEC EDGAR）",
      "title": "Form 10-Q for quarterly period ended September 30, 2026（Grundartangi Equipment Failure）",
      "pub_date": "2026Q3 季报（对应期末 2026-09-30）",
      "url": "https://www.sec.gov/Archives/edgar/data/949157/000162828026071033/cenx-20260930.htm",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（northAmerica）",
        "quote": "Inola（EGA 60% / Century 40%，expected to produce 750,000 tonnes of aluminum per year）开工先决条件原文：Construction of the project will begin subject to the completion of detailed engineering work, completion of negotiations with Public Service Company of Oklahoma on a competitive long-term power supply agreement and the negotiation of a definitive joint venture agreement with EGA\n美国联邦 IRA 资金：for up to $500 million in IRA funding（Industrial Demonstrations Program）\nMt. Holly Santee Cooper 协议 term through December 2031，100% electrical power at cost of service based rates，sufficient energy to allow Mt. Holly to operate at full production capacity\nHawesville 2026 年前九个月确认 Gain on the sale of Hawesville ($287.9M)，XBRL 处置日 2026-02-02（已终止经营出售）"
       }
      ]
     },
     {
      "id": 115,
      "org": "美国地质调查局（USGS）",
      "title": "Mineral Commodity Summaries 2025 — Aluminum（MCS 2025 铝分册）",
      "pub_date": "2025（MCS 2025 版出版年，具体日见 USGS 页）",
      "url": "https://pubs.usgs.gov/periodicals/mcs2025/mcs2025-aluminum.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（northAmerica）",
        "quote": "p.2 Events, Trends, and Issues 原文：In January 2024, a 263,000-ton-per-year primary aluminum smelter in New Madrid, MO, shut down its full production with no scheduled restart\np.1：2024 美国冶炼产能 1.36 million tons per year（后在 MCS 2026 修订为 1.31 百万吨）\np.2 表：United States 2024e 冶炼产量估计为 670 kt（后被 MCS 2026 修订为 676 kt）"
       }
      ]
     },
     {
      "id": 116,
      "org": "美国地质调查局（USGS）",
      "title": "2024 Minerals Yearbook — Canada（加拿大 2024 矿产年鉴，Volume III 国家报告）",
      "pub_date": "2026-08",
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-canada.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（northAmerica）",
        "quote": "封面：U.S. Department of the Interior, August 2026；DOI 10.5066/P1KEQASH\np.9 Production Table：Aluminum, primary, metal 2020–2024 = 3,118,710 / 3,137,490 / 3,033,966 / 3,276,054 / 3,314,960 t（2024 不带 e，报告值）\np.5 正文：Canada’s aluminum smelters produced 3.31 million metric tons (Mt) of aluminum, an increase of 1.2% compared with that in 2023\np.11 设施表：Alcoa 三厂及力拓五厂、Alouette 等行，但 Alcoa 三厂容量（235k/235k/207k）与 Alouette（602k、股权 100% 写错）陈旧/不准"
       }
      ]
     },
     {
      "id": 118,
      "org": "Rio Tinto plc / Limited（SEC EDGAR）",
      "title": "Rio Tinto 2025 Form 20-F Annual Report（2025 年报）",
      "pub_date": "2026-02-19",
      "url": "https://www.sec.gov/Archives/edgar/data/863064/000162828026009531/rio-20251231.htm",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（northAmerica）",
        "quote": "设施产能表（Capacity based on 100% ownership）：Alma 480,000；Alouette (40%) 630,000；Arvida 126,000；Arvida AP60 60,000；Bécancour (25.1%) 468,000；Grande-Baie 235,000；Kitimat 432,000；Laterrière 255,000 tonnes per year\n2025 原铝产量表（Total 100% basis，kt）：Alma 485、Alouette 616、Arvida 130、Arvida AP60 60、Bécancour 470、Grande-Baie 229、Kitimat 406、Laterrière 251"
       }
      ]
     },
     {
      "id": 123,
      "org": "Rio Tinto",
      "title": "Rio Tinto to expand its AP60 low-carbon aluminium smelter in Quebec",
      "pub_date": "2023-06-12",
      "url": "https://www.riotinto.com/en/news/releases/2023/rio-tinto-to-expand-its-ap60-low-carbon-aluminium-smelter-in-quebec",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（northAmerica）",
        "quote": "投资 $1.1 billion（CAN$1.4 billion）；add 96 new AP60 pots, increasing capacity by approximately 160,000 metric tonnes of primary aluminium per year（总 134 槽、约 220,000 tpy）\nThis new capacity will offset the 170,000 tonnes of capacity lost through the gradual closure of potrooms at the Arvida smelter from 2024\nIn addition ... 30,000 tonnes of new capacity ... recycling facility at Arvida（再生铝，非原铝）"
       }
      ]
     },
     {
      "id": 124,
      "org": "Rio Tinto",
      "title": "Rio Tinto commissions $1.5 billion AP60 smelter expansion in Quebec",
      "pub_date": "2026-05-29",
      "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-commissions-1-5-billion-ap60-smelter-expansion-in-quebec",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（northAmerica）",
        "quote": "2026 年 3 月开始调试；expected to be completed by the end of 2026 with all 96 new pots operating（后于 10-14 Q3 报告更新满产目标至 2027 年内）\nincrease the plant’s production capacity by approximately 160,000 metric tonnes of primary aluminium annually for a total of 220,000 metric tonnes produced with the AP60 technology"
       }
      ]
     },
     {
      "id": 126,
      "org": "Century Aluminum Company",
      "title": "Century Aluminum Announces Expanded Production at Mt. Holly Smelter（首热金属公告）",
      "pub_date": "2026-04-16",
      "url": "https://centuryaluminum.com/insights/century-aluminum-commences-expanded-production-at-mt-holly-smelter",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（northAmerica）",
        "quote": "2026-04-16 公告 Mt. Holly 首热金属投产；expects to reach full production by the end of June 2026；Expansion Project Adds 10% to Total U.S. Production\nInola 新闻背景：new Oklahoma-based smelter ... 750,000 tonnes of primary aluminum production"
       }
      ]
     },
     {
      "id": 127,
      "org": "Century Aluminum Company / EGA",
      "title": "EGA and Century Aluminum enter into joint development agreement for Inola smelter（Inola 合资开发新闻稿）",
      "pub_date": "2026-01-26",
      "url": "https://centuryaluminum.com/insights/century-joins-ega-project-oklahoma",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（northAmerica）",
        "quote": "Jan. 26, 2026 DUBAI and CHICAGO：joint development agreement；EGA will own 60 percent ... Century ... 40 percent；Inola, Oklahoma ... expected to produce 750,000 tonnes of aluminum per year；EGA’s latest ... EX technology\n早期进度表述：Construction of the project is expected to start by the end of 2026. Production is expected to begin by the end of the decade（与 9 月报告主体施工 Q2 2027 起并列说明）"
       }
      ]
     }
    ]
   }
  },
  "southAmerica": {
   "name": "南美洲",
   "iaiCol": "South America",
   "metricId": "os.supply.output.southAmerica",
   "lead": "按 IAI「South America」列覆盖的阿根廷、巴西、委内瑞拉（历史区间另含墨西哥至 2003-12、苏里南至 2001-07）整合原铝产能与产量。全部数值取自 IAI、USGS（MCS 与 2024 矿产年鉴）、SEC 法定披露及公司年报/官网季报 PDF；本地不保留大体积原件，每个模块下方口径框与页面底部来源墙均可直接点开原文核对（复核日 2026-12-28）。",
   "capChartNote": "注：柱长为各国 100% 厂级产能口径加总（巴西、阿根廷为公司披露当前在产口径；委内瑞拉为 USGS 2024 矿产年鉴设施表口径，全部属非正常运行段）；悬停色块查看构成，国家口径差异见本模块下方口径框。",
   "monthlyNote": "月份（2025 年各月 → 2026 年各月；来源：IAI 官方月度导出）",
   "kpis": [
    {
     "label": "IAI South America 产量（2026 年 1—11 月）",
     "value": "142.2",
     "unit": "万吨",
     "sub": "同比 +0.3%（上年同期 141.8 万吨）；2025 全年 155.1 万吨；2026-11 单月 12.9 万吨，约为 1 月的 100.8%",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/"
    },
    {
     "label": "巴西三厂当前在产产能加总",
     "value": "128.9",
     "unit": "万吨/年",
     "sub": "Alumar 44.7（2026Q3 完成重启）+ Albras 46.6 + CBA 37.6；USGS 2025e 年末产能对照 128.0",
     "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm"
    },
    {
     "label": "阿根廷 Aluar 产能 / FY2026 利用率",
     "value": "46.0",
     "unit": "万吨/年",
     "sub": "官方招募说明书 460,000 tpa；FY2026 液态铝 45.07 万吨（450,677 t）、装机平均利用率 97.9%（财年 7 月—次年 6 月）",
     "url": "https://cdn.aluar.com.ar/assets/uploads/EEFF_Aluar_Ejercicio_2025_2026_4_T_c41c605c28.pdf"
    },
    {
     "label": "委内瑞拉设施产能（非正常运行）",
     "value": "61.0",
     "unit": "万吨/年",
     "sub": "USGS 2024 矿产年鉴设施表 Alcasa 17.0 + Venalum 44.0；Alcasa 标 Inactive，2024 全国原铝产量估计仅 0.8 万吨（e 值）",
     "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-venezuela.pdf"
    }
   ],
   "monthly": [
    {
     "period": "2025-01",
     "v": 13.1,
     "yoy": 3.1
    },
    {
     "period": "2025-02",
     "v": 11.9,
     "yoy": -0.8
    },
    {
     "period": "2025-03",
     "v": 13.1,
     "yoy": 3.1
    },
    {
     "period": "2025-04",
     "v": 12.5,
     "yoy": 1.6
    },
    {
     "period": "2025-05",
     "v": 13.0,
     "yoy": 0.8
    },
    {
     "period": "2025-06",
     "v": 12.7,
     "yoy": 1.6
    },
    {
     "period": "2025-07",
     "v": 13.4,
     "yoy": 3.1
    },
    {
     "period": "2025-08",
     "v": 13.2,
     "yoy": 1.5
    },
    {
     "period": "2025-09",
     "v": 12.8,
     "yoy": 3.2
    },
    {
     "period": "2025-10",
     "v": 13.3,
     "yoy": 2.3
    },
    {
     "period": "2025-11",
     "v": 12.8,
     "yoy": 1.6
    },
    {
     "period": "2025-12",
     "v": 13.3,
     "yoy": 2.3
    },
    {
     "period": "2026-01",
     "v": 12.8,
     "yoy": -2.3
    },
    {
     "period": "2026-02",
     "v": 11.8,
     "yoy": -0.8
    },
    {
     "period": "2026-03",
     "v": 13.2,
     "yoy": 0.8
    },
    {
     "period": "2026-04",
     "v": 12.7,
     "yoy": 1.6
    },
    {
     "period": "2026-05",
     "v": 13.2,
     "yoy": 1.5
    },
    {
     "period": "2026-06",
     "v": 12.8,
     "yoy": 0.8
    },
    {
     "period": "2026-07",
     "v": 13.3,
     "yoy": -0.7
    },
    {
     "period": "2026-08",
     "v": 13.3,
     "yoy": 0.8
    },
    {
     "period": "2026-09",
     "v": 12.9,
     "yoy": 0.8
    },
    {
     "period": "2026-10",
     "v": 13.3,
     "yoy": 0.0
    },
    {
     "period": "2026-11",
     "v": 12.9,
     "yoy": 0.8
    }
   ],
   "usgsCompare": [
    {
     "country": "巴西",
     "out": 120.0,
     "cap": 128.0,
     "note": "USGS MCS 2026（2026-02 发布）：Brazil 2025e 产量 1,200 kt（120.0 万吨）、2025e 年末产能 1,280 kt（128.0 万吨/年）；2024 为 e1,100 kt、年末产能 1,280 kt。南美其他国家（含阿根廷、委内瑞拉）未在 MCS 单列，进入全球余项 Other countries。"
    }
   ],
   "planBars": [
    {
     "label": "CBA Salas Fornos 扩建",
     "v": 5.4,
     "kind": "cond",
     "tag": "条件性扩建",
     "note": "CBA 2026-03 机构演示 p.9 脚注：须投资才能把 Salas Fornos 产能由 376 ktpa（37.6 万吨/年）提升至 430 ktpa（43.0 万吨/年），净增 54 ktpa（5.4 万吨/年）。p.26 另列的 Sala Forno 1 重启 +50 ktpa 为同一车间扩产体系内的重叠子项目（须先完成 Sala Pasta Upgrade 与 Licor Purification），不重复加总。",
     "url": "https://api.mziq.com/mzfilemanager/v2/d/73a23c6c-b1fd-4abb-beba-056de474f2ec/6cb969cb-da91-5014-4a2d-03d9871e0943?origin=2"
    }
   ],
   "progressBars": [
    {
     "label": "Aluar 财年装机利用率",
     "short": "Aluar FY2026 装机平均利用率",
     "v": 97.9,
     "period": "FY2026",
     "tag": "官方披露",
     "color": "#0d9488",
     "legend": "Aluar · FY2026 装机平均利用率",
     "note": "Aluar Memoria 2026（PDF p.5）：La utilización media de la capacidad instalada durante el ejercicio que se reseña fue del 97,9%（上年 96,8%）；同财年液态铝产量 450.677 t（450,677 t）。财年为 2025-07—2026-06。",
     "org": "Aluar Aluminio Argentino",
     "url": "https://cdn.aluar.com.ar/assets/uploads/EEFF_Aluar_Ejercicio_2025_2026_4_T_c41c605c28.pdf"
    },
    {
     "label": "Alcoa Alumar 权益未限产比例",
     "short": "Alcoa Alumar 权益产能未限产比例（2026Q3 末）",
     "v": 100.0,
     "period": "2026-09-30",
     "tag": "Curtailed=0 自算",
     "color": "#0284c7",
     "legend": "Alcoa · Alumar 权益未限产比例（2026Q3 末）",
     "origin": "tool",
     "note": "本库按 Alcoa 2026 Q3 Form 10-Q 产能表 Alumar 行自算：截至 2026-09-30 Alcoa 权益 Capacity 268 kmt、Curtailed 为「—」（0 kmt），未限产比例 = (268−0)÷268 = 100%（此前 2026-06-30 Curtailed 20 kmt、2025-09-30 为 25 kmt）。10-Q 正文确认 2026Q3 完成 268 kmt 权益重启。权益口径，非 100% 厂级全年利用率。",
     "org": "Alcoa Corporation（SEC 10-Q）",
     "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm"
    },
    {
     "label": "Hydro Albras 产量/产能",
     "short": "Albras 2025 原铝产量÷电解产能",
     "v": 96.1,
     "period": "2025",
     "tag": "本库自算",
     "color": "#d97706",
     "legend": "Albras · 2025 原铝产量÷电解产能",
     "origin": "tool",
     "note": "本库按 Hydro Integrated Annual Report 2025（PDF p.302「Production capacity Hydro Aluminium Metal」附表）自算：Albras 2025 Primary aluminium production 448 kmt ÷ Electrolysis capacity 466 kmt（100% basis）= 96.14%（保留一位小数为 96.1%）；Hydro 持股 51%，产量与财务全额合并。",
     "org": "Norsk Hydro ASA",
     "url": "https://www.hydro.com/globalassets/06-investors/reports-and-presentations/annual-report/ar-2025/integrated-annual-report-2025.pdf"
    }
   ],
   "texts": {
    "sec1Title": "现有产能 · 按国家整合",
    "sec1Lead": "按国家整合巴西、阿根廷、委内瑞拉的原铝产能（万吨/年）。巴西三厂与阿根廷 Aluar 当前均处正常运行状态（Alumar 重启已于 2026Q3 完成）；委内瑞拉按 USGS 2024 矿产年鉴设施表产能列示 61.0 万吨/年，因 Alcasa 标注 Inactive、Bauxilum 氧化铝厂故障中断 Venalum 原料且全国产量估计仅 0.8 万吨，全部归入非正常运行段。色段对应关系见图上色块图例。",
    "capChartTitle": "南美洲分国现有原铝产能结构（万吨/年）",
    "capChartSub": "巴西 44.7+46.6+37.6=128.9（USGS 2025e 对照 128.0）、阿根廷 46.0、委内瑞拉设施口径 61.0（非正常运行）；色段之和等于柱长",
    "sec2Lead": "左图为 IAI 官方 South America 列 2025-01 至 2026-11 月度产量与同比（与库内 v_os_iai_monthly 同源）；右图为 USGS MCS 2026 同表国家年末产能与 2025e 产量对照（单列情况与口径见下方说明）。",
    "monthlyTitle": "IAI 南美洲原铝月度产量与同比（2025-01—2026-11）",
    "monthlySub": "柱：月产量（万吨，左轴）；折线：当月同比（%，右轴）；最新 2026-11 为 12.9 万吨（同比 +0.8%）",
    "usgsTitle": "外部官方锚点（USGS MCS 2026）：巴西年末产能 vs 2025e 产量",
    "usgsSub": "USGS MCS 2026（2026 年 2 月发布）：巴西 2025e 年末产能 vs 2025e 产量；e = Estimated 估计值，原因见下方口径框",
    "sec3Title": "产能规划与影响、运行比例与事件时间线",
    "sec3Lead": "左图只列尚未计入现有在产产能的官方条件性扩建；右图并列三家主体各自披露或本库按官方数自算的运行/利用率指标（定义与时点不同，不可平均或排名）。下方影响表按性质分组并对数字列给组内小计。",
    "planTitle": "规划与条件性扩建产能（万吨/年）",
    "planSub": "本图列示 1 个规模项（5.4 万吨/年，单位口径见图内标签），颜色对应推进确定性见色块图例；未投产规划不计入在产供给",
    "powerTitle": "运行与利用比例对照（各主体口径不同）",
    "powerSub": "Aluar FY2026 装机平均利用率 97.9%｜Alcoa Alumar 权益产能未限产比例（2026Q3 末） 100%｜Albras 2025 原铝产量÷电解产能 96.1%（各条统计定义不同，不可平均）"
   },
   "boxTitles": {
    "capCaliber": "现有产能口径要点（国家整合与厂级/权益隔离）",
    "outCaliber": "产量口径要点（自然年、财年、季度与权益隔离）",
    "usgsCaliber": "为什么用 USGS 数据？2025e 与年鉴 e 是什么？",
    "planCaliber": "规划扩建与影响表加总口径要点",
    "powerCaliber": "运行比例与电力成本口径要点"
   },
   "capSegments": [
    {
     "k": "capRun",
     "color": "#0d9488",
     "label": "正常运营 / 在产产能"
    },
    {
     "k": "capIdle",
     "color": "#d97706",
     "label": "非正常运行 / 停产受限产能（USGS 设施口径）"
    }
   ],
   "capAxisNote": "原铝产能（万吨/年，100% 厂级/设施口径；巴西、阿根廷为公司当前在产口径，委内瑞拉为 USGS 2024 年鉴设施表口径，详见下方口径框）",
   "usgsAxisNote": "USGS MCS 2026 同一表国家口径（e 为估计值、三位有效数字舍入）",
   "planLegend": [
    {
     "color": "#d97706",
     "label": "条件性扩建（须投资与前置技改，未计入当前供给）"
    }
   ],
   "planAxisNote": "产能增量（万吨/年）：只画未兑现的条件性扩建，不与现有 01 图产能相加",
   "progressAxisNote": "单位：%（三条定义、时点与权益口径均不同，不可求均值或横向排名）",
   "capPolicyNoteText": "加总说明：数字列单元格只有纯数字，可直接复制到 Excel 求和（单位均为万吨/年；正数为产能增加方向、负数为减少方向）。「条件性规划扩建」「存量复产（已兑现）」「股权与控制权变更」「政策与原料/电力约束」物理含义不同，底部只对每组非空数字给组内算术小计，无数值组显示「—」而不写 0，且不提供跨组混合净合计。CBA 的 Sala Forno 1 子项目 +50 ktpa 与 376→430 ktpa 目标重叠，不重复计列；Alumar 权益闲置由 25 kt 恢复至 0 属已兑现存量复产且已包含在 01 现有产能内，也不重复计入未来增量。SQL 复核：SELECT period_type, COUNT(value) AS n_val, SUM(value) AS sum_wt FROM datapoint WHERE metric_id='os.supply.region.capImpact' AND caliber LIKE '[reg:southAmerica]%' GROUP BY period_type;",
   "capByCountry": true,
   "routeTitle": "可追溯方式说明（链接追溯模式）",
   "route": [
    "本地不保留大体积原始 PDF / HTML 副本；每条数据均附官方或公司原始网页/PDF 链接（图表下方核对表、来源链接墙、数据库 source.url 三处一致），点击即可在线打开原文核对。",
    "本区全部链接均为 tier=primary：IAI 官方统计与 CSV、USGS 官方 MCS 与 Minerals Yearbook、SEC EDGAR 法定文件（10-K / 10-Q / 6-K）、公司官网年报与业绩/季度报告 PDF。媒体、券商研报与付费咨询机构估算只作查找线索，不写入任何图表数值。",
    "本地台账与原文摘录位置：data/raw/southAmerica/source_register.json（来源元数据与关键事实）和 verified_web_excerpts.md（核对时读到的关键原文句与页码），与 regions.js 中本页引用的 URL 一一对应。",
    "复核修订说明：本次在 Hy 初稿基础上逐项重核原文，修正了 Alumar 重启状态（已由爬坡更新为 2026Q3 完成）、Aluar 风电投产时点（2026 年 8 月而非 FY2026）、CBA 液态铝产量与销量拆分、Hydro 年报发布日期与 Albras 页码、CBA 股权交易签约日与最新交割状态，并用 USGS 2024 矿产年鉴补齐委内瑞拉官方产能与产量估计。"
   ],
   "planOutNote": "官方区域级未来产量预测序列在免费公开渠道暂缺；此处登记一条公司官方产量指引作参考——South32 对 Brazil Aluminium（40% 非运营权益口径）的 FY2027 产量指引为 140 kt（14.0 万吨），系股东权益口径而非区域总量预测，不与 IAI 自然年产量相加。",
   "capCaliber": [
    "IAI 覆盖与 USGS 单列边界：IAI 官网 Includes 表明确 South America = Argentina, Brazil, Mexico (1/1973-12/2003), Suriname (1/1973-7/2001), Venezuela；现行列无「**」未报告国，委内瑞拉在 IAI 报告列内，墨西哥与苏里南早已退出本列。IAI 免费公开数据只有区域月度产量、没有分国产能；USGS MCS 2026 在南美仅单列巴西，阿根廷、委内瑞拉进入 Other countries（该列为全球余项：2025e 产量 7,000 kt、年末产能 11,000 kt，切勿误当成南美或亚洲数据）。",
    "巴西 128.9 万吨/年的厂级构成与运行状态：① Albras（Hydro 持 51%，产量与财务全额合并）电解产能 46.6 万吨/年（Hydro AR 2025 p.302：Electrolysis capacity 466 kmt，100% basis；铸造产能 460 kmt 不属电解产能）；② Alumar / São Luís（Alcoa 60% / South32 40%）铭牌 44.7 万吨/年（Alcoa 2025 10-K Nameplate 447 kt；South32 官网 Brazil Aluminium 页亦载 447 kt/年）——Alcoa 2026 Q3 10-Q 披露 2026Q3 已完成其权益 268 kt（26.8 万吨）重启、权益 Curtailed 降至「—」（0），South32 2026-10-19 季报确认季末全部电解槽投入运行，故整厂 44.7 计入在产产能（2025 年末「权益 91% 运行、25 kt 闲置」为 Alcoa 60% 权益口径旧时点数据，不折算进厂级柱）；③ CBA Salas Fornos（Alumínio, SP）当前 37.6 万吨/年（CBA 2026-03 机构演示 p.9：当前 376 ktpa、投资后 430 ktpa）。三厂合计 44.7+46.6+37.6 = 128.9 万吨/年。",
    "为什么巴西不把 Poços de Caldas 算进电解产能：Alcoa 2025 10-K 冶炼产能表中 Brazil Poços de Caldas 一行产能为 N/A，脚注 (2) 原文明确「The Poços de Caldas facility is a casthouse and does not include a smelter」（铸造厂，不含电解冶炼厂；其 390 kt 属氧化铝精炼产能）。故巴西在产电解铝厂只有 Albras、Alumar、CBA 三家，与 CBA 演示口径一致。",
    "巴西官方口径交叉对比（并列呈现，不强行凑成同一数）：USGS MCS 2026 巴西年末产能 128.0 万吨/年（1,280 kt）与公司三厂加总 128.9 万吨差 0.9 万吨/年（约 0.7%，属口径、时点与舍入差异）；USGS 2024 巴西矿产年鉴（2026-08 出版）设施表另列 Albras Barcarena 460,000e t、Alumar 447,000e t、CBA Alumínio City smelter 440,000e t（均带 e 估计标记，合计 134.7 万吨/年）。其中 USGS 对 CBA 的 44.0 万吨估计高于 CBA 自报的当前运行产能 37.6 万吨——而 CBA 官方 3T26 液态铝产量为 94 kt/季（年化约 37.6 万吨/年），与公司自报的 376 ktpa 相互印证。本图主柱因此采用公司披露的当前产能口径，USGS 数值作独立官方锚点。",
    "阿根廷 46.0 万吨/年：Aluar 官方 Prospecto（p.10/p.25）载 Puerto Madryn 原铝装机 460,000 tpa（784 台电解槽，2011 年完成 Ampliación de Planta II），为阿根廷唯一原铝生产商，FY2026 装机平均利用率 97.9%。注意风电时点修正：风电总装机 582 MW 是在 2026 年 8 月（即 FY2026 于 6 月 30 日结束之后、FY2027 初）完成第四期 56 台×6 MW（+336 MW）建设并投产后才达到的容量（此前已投运 245.8 MW），并非 FY2026 年内扩至 582 MW。",
    "委内瑞拉 61.0 万吨/年设施产能与极低点产状态：USGS 2024 委内瑞拉矿产年鉴（2026-08 出版，数据收录截至 2026-04-27）设施表列 Alcasa 170,000 t/年与 Venalum 440,000 t/年（均位于 Puerto Ordaz，CVG 控股），合计 61.0 万吨/年。状态证据：Alcasa 行带脚注「1 Inactive」（非在产）；Venalum 设施名称栏为「do.」承接上行，而年鉴正文明确记载 2024 年 11 月全国唯一氧化铝厂 Bauxilum（设施表亦标 1 Inactive）唯一活性焙烧炉 Calciner 102 故障致该厂停产，中断了 Venalum 炼铝用冶金级氧化铝供应，且截至 2024 年末尚无该厂未来进展更新；产量表估计 2024 全国原铝产量仅 8,000e t（0.8 万吨，e 估计值），2023 同 8,000e t、2022 为 8,400e t、2020/2021 为 20,000e t。据此 61.0 全部归入非正常运行段，opNum（在产产能）不填精确值。CVG 官网 2026-12-28 核读仍显示「Nueva Versión en Construcción」，无更新的官方复产披露；媒体与咨询机构转引数字不采用。",
    "地理边界排除：Mozal 铝厂位于莫桑比克 Maputo（South32 持 63.7%，2026 年 3 月进入维护保养 care and maintenance），属于非洲，不在 IAI South America 列内，本页产能、产量与规划图表均不纳入（仅在并购事项中注明交易范围「不含 Mozal」）。"
   ],
   "outCaliber": [
    "IAI 官方月度序列（South America 列）由 SQL 规则视图直接供给：South America 液态原铝，单位 kt ÷10 换算万吨。2025 全年 155.1 万吨（2024 全年 152.1 万吨，同比 +2.0%）；2026 年 1—11 月累计 142.2 万吨，上年同期 141.8 万吨，同比 +0.28%；2026-11 单月 12.9 万吨，当月同比 +0.80%。与海外总览页及库内 v_os_iai_* 视图同一序列。",
    "公司披露产量须按各自口径分开看（不能与 IAI 自然年合计直接相加）：① Hydro Albras 2025 原铝产量 44.8 万吨（448 kmt，100% 厂级自然年口径；铸造产量 370 kmt 不是原铝，不并入）；② South32 Brazil Aluminium FY26（2025-07—2026-06）产量 14.4 万吨（144 kt，为 40% 非运营权益口径，FY25 为 138 kt），2026 年 7—9 月（1Q FY27）同口径产量 4.0 万吨（40 kt，同比 +8%），官方未乘 2.5 推算全厂自然年产量；③ Aluar Puerto Madryn FY2026（2025-07—2026-06）液态铝产量 45.0677 万吨（450,677 t，同比 +5,350 t）；④ CBA 3T26（2026Q3）液态铝产量 9.4 万吨（94 kt，3T25 为 93 kt、2T26 为 94 kt）。",
    "重要更正与防误读：CBA 3T26 演示 p.10 上方的 72 / 73 / 73 kt 是「Primários」原铝销量（73+31+28 与 34/31/31、26/27/28 分别加总为 132/131/132 kt 总销量），而右下方「Volume de Produção de Alumínio Líquido (kt)」才是液态铝产量（93 / 94 / 94 kt），CBA 官方 3T26 业绩发布稿 p.3 文字亦确认「alumínio líquido de 94 mil toneladas」。CBA 每季液态铝约 94 kt，年化约 37.6 万吨，与其当前 376 ktpa 产能吻合。",
    "为什么 IAI 南美 155.1 万吨与 USGS 巴西 120.0 万吨相差 35.1 万吨：这 35.1 万吨同时受①阿根廷与委内瑞拉的产出、②IAI 报告企业覆盖口径与③USGS 对巴西 2025e 的三位有效数字估计差异共同影响，且年份/财年区间不完全一致（例如单 Aluar 一个财年液态铝就达 45.07 万吨），因此不能把 35.1 万吨简单等同于阿根廷＋委内瑞拉的精确产量。",
    "USGS 官方产量锚点：巴西 2025e 产量 120.0 万吨（1,200 kt）只通过右侧 USGS 图（usgsCompare）落库一次，不在本表重复列示；USGS 2024 矿产年鉴给出巴西 2024 原铝产量 1,100,000e t（110.0 万吨，与 MCS e1,100 kt 一致）与委内瑞拉 2024 原铝产量 8,000e t（0.8 万吨，e 估计值）。"
   ],
   "usgsCaliber": [
    "为什么引用美国地质调查局（USGS）：USGS National Minerals Information Center 的《Mineral Commodity Summaries》（MCS）与《Minerals Yearbook》（矿产年鉴）是美国政府公开、免费、公共领域的官方矿产统计出版物。IAI 免费公开数据只有区域月度产量而没有分国年末产能，USGS 提供同表的各国冶炼产能与产量，是官方且免费的独立交叉验证锚点。",
    "2025e 是什么、为什么 2025 结束了还写 e：MCS 表头「2025e」中的 e 代表 Estimated（估计值）。MCS 2026 于 2026 年 2 月出版，2025 年虽已结束，但各国年末产能盘点与企业全年最终产量数据尚未全部正式汇编完成，USGS 依据当时可获得的企业报告与政府资料给出估计值，并在修订说明中写明美国、中国等国产能依据公司与政府报告修订（历年 MCS 会在后续版本回溯修订上一年估计）。因此 1,200 kt / 1,280 kt 要按 USGS 官方估计口径理解，不是伪造或过期数据；同理矿产年鉴产量表中的 8,000e t、1,100,000e t 与设施表中的 460,000e t 等，带 e 即为估计值，且 USGS 估计数按不超过三位有效数字舍入。",
    "USGS MCS 的 Other countries 是全球余项而非地区合计：MCS 铝表只单列约 12 个主要国家（南美只有巴西），Other countries 产量 6,680 / 7,000 kt、年末产能 10,500 / 11,000 kt 是全世界其余未单列国家的合计（含中国以外与欧洲以外的全球产铝国），绝不能误读为南美或亚洲的数据。",
    "矿产年鉴补位与发布时间：USGS《Minerals Yearbook 2024》巴西卷与委内瑞拉卷封面出版时间为 2026 年 8 月（USGS Reston, Virginia: 2026；表注数据分别收录至 2026-05-13 与 2026-04-27，PDF 文件生成为 2026 年 10—11 月系官方后续数据发布包制作时间）。年鉴补齐了 MCS 未单列的委内瑞拉产量与 Alcasa/Venalum 设施产能，并提供设施级状态脚注（1 Inactive）。"
   ],
   "planCaliber": [
    "规划图只画未计入现有产能的未来扩产：CBA 2026-03 机构演示 p.9 脚注 (1) 原文「O investimento é necessário para aumentar a capacidade 376 ktpa para 430 ktpa na Salas Fornos」，说明由当前 376 ktpa（37.6 万吨/年）提升至 430 ktpa（43.0 万吨/年）必须先投资，净增 54 ktpa＝5.4 万吨/年。该项目尚无已公布的投资完成与投产日期，不计入 01 现有在产产能。",
    "重叠子项目不重复加总：同一演示 p.26 列有「Restart da Sala Forno 1* — Adiciona 50ktpa de capacidade na produção de alumínio líquido」，脚注「* Projeto a ser executado após a conclusão do Upgrade da Sala Pasta e da Purificação do Licor」（须先完成阳极糊车间升级与精炼厂铝液净化后执行）。它与 376→430 ktpa 目标同属 Salas Fornos 扩产/重启安排，官方两处数字 376+50=426 与 430 本身存在 4 kt 差额，属范围重叠口径，故影响表与规划图只计一次 +5.4 万吨/年，不把 +50 ktpa（5.0 万吨/年）再叠加一遍。同理 p.25 的「Restart de 78 fornos Sala Fornos 3 — Adiciona 30ktpa de capacidade」明确标注「Concluído em 2022」（2022 年已完成），属于历史已实现项目，绝不列入未来规划数值。",
    "Alumar 复产是已兑现存量恢复而非未来新增：Alcoa 权益 268 kt 重启在 2025 年末约 91% 运行（Curtailed 25 kt）、2026-06-30 Curtailed 降至 20 kt、2026Q3 全部完成（2026-09-30 Curtailed 为 0），South32 季报确认季末全部电解槽运行。该恢复已经体现在本页当前 128.9 万吨在产产能中，若把权益恢复的 2.5 万吨（或折算值）当作未来新增产能加进规划合计，就会重复计算，故影响表将其单列为「存量复产（已兑现，非新增产能）」组并记「—」。",
    "股权交易与政策事项为什么不填产能吨数：Alcoa 收购 South32 的 Alumar 40% 权益（使 Alcoa 权益由 60% 增至 100%，预计 2027 上半年交割）、Chalco 与 Rio Tinto 合资收购 CBA 68.596% 控股权（截至 2026-11-04 官方报告仍未交割）均属股东变更，物理电解产能不随股权过户而增减；Futaleufú 水电特许权延期、Bauxilum 氧化铝厂故障与美国 50% 关税影响电力保障、原料供应或出口流向，官方文件未给出新增或关停的具体产能吨数，故全部记「—」，也不以委内瑞拉「61.0−0.8」这类本库差值冒充官方减产数字。",
    "加总纪律：底部只对同一分组内的非空 capNum 数值求和，无数值组显示「—」（不以 0 代替）；条件性扩建 5.4 万吨/年是唯一进入数值加总列的未来产能增量，不与已计入 01 现有产能的复产或已建成项目相加。"
   ],
   "powerCaliber": [
    "三条比例各自定义不同、不可平均：① Aluar 97.9% 为 Memoria 2026 官方披露的 FY2026 装机平均利用率（上年 96.8%，财年 2025-07—2026-06）；② Alcoa Alumar 100% 为本库按 Alcoa 2026 Q3 10-Q 产能表自算的期末权益未限产比例（2026-09-30 Capacity 268 kmt、Curtailed 为「—」即 0，(268−0)/268=100%，本库自算 origin=tool）；③ Albras 96.1% 为本库按 Hydro AR 2025 自算的 2025 自然年原铝产量÷电解产能（448÷466 kmt，100% 厂级，origin=tool）。三者在计算定义、时间窗口（财年均值/期末时点/自然年比值）和权益范围（100% 厂级与 Alcoa 60% 权益）上均不同，仅并列展示。",
    "为什么右下槽位不画区域电价图：南美没有像欧洲 Eurostat nrg_pc_205 那样免费公开、口径统一的非居民大工业档位电价统计序列，各厂用电高度依赖自备水电/热电、长期 PPA 或自有风电。本页因此用官方运行比例占据该图位，电力成本与电力结构只引用公司一手报告中的具体数字并注明口径，不拿媒体电价报价填充。",
    "CBA 官方披露的电力成本（2026-11-04 3T26 业绩演示 p.11）：平均电力成本（CUSTO MÉDIO, R$/MWh）——自有发电（GERAÇÃO PRÓPRIA）3T26 为 R$112/MWh（3T25 为 R$107/MWh、2T26 为 R$114/MWh、2025 全年 R$108/MWh）；外购合同（CONTRATOS）3T26 为 R$381/MWh（3T25 为 R$399/MWh、2T26 为 R$373/MWh）。官方标题原文：「Geração própria cresceu 15% vs. 3T25, atendendo 100% das necessidades de energia na produção de alumínio」（自有发电同比增长 15%，满足铝生产 100% 的能源需求；不用于液态铝生产的余电外售并计入能源板块收入）。注意这是公司自有发电与外购合同平均成本，不是电网统一目录电价。",
    "CBA 液态铝生产成本（3T26 演示 p.12 修正口径标注）：3T26 含折旧生产总成本为 R$11,845/t（其中折旧 R$1,470/t、现金成本 R$10,375/t），而 US$2,018/t 是「不含折旧的现金成本（cash cost）」按当季平均汇率折算值（3T25 为 US$1,959/t、2T26 为 US$2,077/t；对应 USD/BRL 季均汇率 3T26 5.14、2T26 5.05、3T25 5.45）。Hy 初稿只写「生产成本 US$2,018/t」未注明是不含折旧的 cash cost，此处已修正标注。",
    "巴西其他主体电力保障（一手披露）：Alumar 通过数份长期电力购买协议（PPA）购电，到期年份为 2038 年，锁定电力来自可再生来源（Alcoa 2025 10-K）；South32 官网 Brazil Aluminium 页说明其 40% 权益份额电力 100% 为可再生电力、冶炼厂具备 447 kt/年金属产能。CBA 整体拥有约 1.6 GW 可再生发电资产组合（含 21 座水电厂及风电场），铝业务使用 100% 可再生电力（Rio Tinto 2026-01-30 SEC 6-K 公告）。",
    "Aluar 电力结构与水电特许权延期风险（Memoria 2026 p.3/p.5/p.8/p.11）：FY2026 全厂用电 6,819,827 MWh，其中自备热电 3,048,718 MWh、Hidroeléctrica Futaleufú 水电 2,946,785 MWh（约占总用电 43.2%）、自有风电 824,324 MWh；电厂用电中可再生电力占比 55.3%。风电 Etapa II–Fase IV（56 台 6 MW，投资约 4 亿美元）于 2026 年 8 月完成建设、安装与调试并投入运行后，风电总装机达 582 MW，使风场成为阿根廷最大风电场（约占阿根廷风电装机的 13%）。Futaleufú 水电特许权原于 2025-06-15 到期，经 Resolución 231/2025、374/2025（2025-09-15）、503/2025（2025-12-11）依次短期延长后，阿根廷能源秘书处 Resolución 130/2026（2026-06-05）将其延至最长 2026-12-15（或新一轮全国及国际公开招标完成之日孰先，届时可提前 90 天终止）；在特许权延长有效期间，Aluar 与 Hidroeléctrica Futaleufú S.A. 的购电合同继续有效。2026-12-15 之后的新特许权归属与电价条款是跟踪 Aluar 电力成本的关键节点。"
   ],
   "sourceGroups": [
    {
     "group": "官方统计：IAI 与 USGS（MCS 与 2024 矿产年鉴）",
     "items": [
      {
       "label": "IAI Primary Aluminium Production（Includes 表与官方 CSV 导出）",
       "url": "https://international-aluminium.org/statistics/primary-aluminium-production/"
      },
      {
       "label": "USGS MCS 2026 铝分册（巴西 2025e：1,200 / 1,280 kt）",
       "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
      },
      {
       "label": "USGS 2024 矿产年鉴·巴西卷（2026-08 出版，产量表与设施表）",
       "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-brazil.pdf"
      },
      {
       "label": "USGS 2024 矿产年鉴·委内瑞拉卷（产量 8,000e t、设施 170k/440k 与 Inactive）",
       "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-venezuela.pdf"
      }
     ]
    },
    {
     "group": "SEC 法定披露（10-K / 10-Q / 6-K）",
     "items": [
      {
       "label": "Alcoa 2025 Form 10-K（Alumar 铭牌 447 / 权益 268 / PPA 至 2038）",
       "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526077167/aa-20251231.htm"
      },
      {
       "label": "Alcoa 2026 Q3 Form 10-Q（2026Q3 完成 Alumar 重启、Curtailed 0；South32 交易进展）",
       "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm"
      },
      {
       "label": "Rio Tinto Form 6-K 附件（2026-01-30 宣布与 Chalco 合资收购 CBA 68.596%）",
       "url": "https://www.sec.gov/Archives/edgar/data/863064/000086306426000008/ex16d30rtchalcovotorantim2.htm"
      }
     ]
    },
    {
     "group": "巴西公司官方年报、季报与重大事实公告",
     "items": [
      {
       "label": "Hydro Integrated Annual Report 2025（PDF p.302 Albras 466 / 448 kmt）",
       "url": "https://www.hydro.com/globalassets/06-investors/reports-and-presentations/annual-report/ar-2025/integrated-annual-report-2025.pdf"
      },
      {
       "label": "Hydro 官方新闻稿：Annual Report 2025 发布（2026-02-13）",
       "url": "https://www.hydro.com/en/global/media/news/2026/integrated-annual-report-2025-increasing-resilience-to-reach-2030-ambitions/"
      },
      {
       "label": "South32 Brazil Aluminium 官方资产页（Alcoa 60% / South32 40%、447 kt/年）",
       "url": "https://www.south32.net/what-we-do/our-locations/americas/brazil-aluminium"
      },
      {
       "label": "CBA Material Fact（2026-01-29，向 Chalco / Rio Tinto 出售 68.596% 股权签约）",
       "url": "https://api.mziq.com/mzfilemanager/v2/d/73a23c6c-b1fd-4abb-beba-056de474f2ec/36274b00-e274-7ec1-3525-f4424febc5f5?origin=2"
      },
      {
       "label": "CBA 机构演示 2026-03（p.9 376→430 ktpa、p.25 已完成 30ktpa、p.26 Sala Forno 1 +50）",
       "url": "https://api.mziq.com/mzfilemanager/v2/d/73a23c6c-b1fd-4abb-beba-056de474f2ec/6cb969cb-da91-5014-4a2d-03d9871e0943?origin=2"
      },
      {
       "label": "CBA 3T26 官方业绩发布稿（2026-11-04：液态铝 94 kt、成本 R$11,845/t、交易未完成）",
       "url": "https://filemanager-cdn.mziq.com/published/73a23c6c-b1fd-4abb-beba-056de474f2ec/7f897cc8-15e4-4306-899d-ea63f20ba39d"
      },
      {
       "label": "CBA 3T26 业绩演示 PDF（p.10–12 产量、自有/外购电价与现金成本）",
       "url": "https://filemanager-cdn.mziq.com/published/73a23c6c-b1fd-4abb-beba-056de474f2ec/97cbb407-2353-460e-973c-2c35092d2dfe"
      }
     ]
    },
    {
     "group": "South32 官方季报（Brazil Aluminium 40% 权益与并购审批）",
     "items": [
      {
       "label": "South32 Quarterly Report June 2026（PDF：FY26 权益产量 144 kt）",
       "url": "https://www.south32.net/docs/default-source/all-financial-results/quarterly-report---june-2026.pdf?sfvrsn=af822f49_3"
      },
      {
       "label": "South32 Quarterly Report June 2026 官方发布页（2026-07-20）",
       "url": "https://www.south32.net/news-media/latest-news/quarterly-report-june-2026"
      },
      {
       "label": "South32 Quarterly Report September 2026（PDF：1Q FY27 40 kt、全部槽在运、FY27 指引 140 kt）",
       "url": "https://www.south32.net/docs/default-source/exchange-releases/quarterly-report-september-2026-0x37edaf39755acccf.pdf?sfvrsn=67df574c_0"
      },
      {
       "label": "South32 September 2026 季报官方新闻页（股东批准出售铝资产、预计 2027 年上半年交割）",
       "url": "https://www.south32.net/news-media/latest-news/quarterly-report-september-2026"
      }
     ]
    },
    {
     "group": "阿根廷公司一手报告与委内瑞拉官方渠道状态",
     "items": [
      {
       "label": "Aluar Memoria y Estados Financieros 2025-2026（450,677 t / 97.9% / 风电 582 MW / 特许权）",
       "url": "https://cdn.aluar.com.ar/assets/uploads/EEFF_Aluar_Ejercicio_2025_2026_4_T_c41c605c28.pdf"
      },
      {
       "label": "Aluar Prospecto de Actualización（Puerto Madryn 460,000 tpa、784 台电解槽）",
       "url": "https://cdn.aluar.com.ar/files/inversores/Prospecto%20de%20Actualizaci%C3%B3n.pdf"
      },
      {
       "label": "Aluar Inversores 官方投资者页（财报下载入口）",
       "url": "https://www.aluar.com.ar/inversores"
      },
      {
       "label": "CVG 官网（核读时处于改版维护页，解释为何委内瑞拉采 USGS 年鉴口径）",
       "url": "https://www.cvg.com.ve/"
      }
     ]
    }
   ],
   "curCap": [
    {
     "country": "巴西",
     "company": "三厂 100% 厂级加总：Alumar 44.7 + Albras 46.6 + CBA Salas Fornos 37.6",
     "operating": "三厂当前全部正常运行：Alumar 2026Q3 完成重启（Alcoa 权益 Curtailed=0，全部电解槽在运行）；Albras 2025 原铝产量 44.8 万吨；CBA 当前 Salas Fornos 37.6（3T26 液态铝 9.4 万吨/季）",
     "built": "128.9",
     "builtNum": 128.9,
     "opNum": 128.9,
     "capRun": 128.9,
     "capRestart": 0,
     "capIdle": 0.0,
     "status": "三厂均计入正常运行段：Alumar 44.7（重启完成，Alcoa Q3 10-Q 与 South32 季报确认）；Albras 46.6（100% basis 电解产能）；CBA Salas Fornos 37.6（公司披露当前运行产能）。USGS MCS 2025e 年末产能对照 128.0；USGS 2024 年鉴设施表估计口径合计 134.7（其中 CBA 44.0e 与公司当前口径不同），差异并列说明见下方口径框。",
     "caliber": "Alcoa 2025 10-K São Luís (Alumar) Nameplate 447 kt（Alcoa 权益 268 kt、South32 40%；2026 Q3 10-Q 确认 2026Q3 完成 268 kt 权益重启、Curtailed 为 —/0）；Hydro AR 2025 PDF p.302 Albras Electrolysis capacity 466 kmt（100% basis，Hydro 持 51% 但全额合并）；CBA 2026-03 机构演示 p.9 Salas Fornos 当前 376 ktpa。Poços de Caldas 在 10-K 中脚注明确为不含冶炼厂的铸造厂（casthouse），不计电解产能。",
     "asof": "2026Q3–2026-11（各公司最新披露）",
     "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm"
    },
    {
     "country": "阿根廷",
     "company": "Aluar Puerto Madryn（阿根廷唯一原铝生产商）",
     "operating": "FY2026 装机平均利用率 97.9%（上年 96.8%），液态铝产量 450,677 t（45.0677 万吨，同比 +5,350 t）",
     "built": "46.0",
     "builtNum": 46.0,
     "opNum": 46.0,
     "capRun": 46.0,
     "capRestart": 0,
     "capIdle": 0.0,
     "status": "全部计入正常运行段。风电 Etapa II–Fase IV（56×6=336 MW）于 2026 年 8 月建成投产后，自有风电总装机达到 582 MW（此前在运 245.8 MW），属 FY2027 初投产而非 FY2026 年内。财年为 7 月—次年 6 月，不与 IAI/USGS 自然年产量直接相加。",
     "caliber": "Aluar Prospecto de Actualización（2025-11-20 版）p.10/p.25：Puerto Madryn 原铝产能 460,000 tpa（784 台电解槽，Ampliación de Planta II 2011 年完成）；Memoria 2026（PDF p.5）载 FY2026 利用率 97.9%、液态铝 450.677（西语千分位）吨。USGS MCS 2026 未单列阿根廷，并入 Other countries。",
     "asof": "FY2026（截至 2026-06-30）/ 2026-08 风电投产",
     "url": "https://cdn.aluar.com.ar/assets/uploads/EEFF_Aluar_Ejercicio_2025_2026_4_T_c41c605c28.pdf"
    },
    {
     "country": "委内瑞拉",
     "company": "USGS 2024 矿产年鉴设施表口径：Alcasa 17.0 + Venalum 44.0",
     "operating": "非正常运行：Alcasa 在 USGS 设施表中标 1 Inactive；Bauxilum 氧化铝厂 2024-11 焙烧炉故障中断 Venalum 氧化铝供应；2024 全国原铝产量估计仅 0.8 万吨（8,000e t）",
     "built": "61.0",
     "builtNum": 61.0,
     "opNum": null,
     "capRun": 0.0,
     "capRestart": 0,
     "capIdle": 61.0,
     "status": "61.0 全部计入非正常运行段。依据 USGS 官方年鉴：Alcasa 带 Inactive 脚注，Venalum 炼铝原料受 Bauxilum 焙烧炉停产中断，全国 2024 原铝产量估计（0.8 万吨）仅约为设施产能（61.0 万吨）的 1.3%；无 CVG 更新官方复产披露，故不宣称精确在产产能（opNum 留空）。",
     "caliber": "USGS Minerals Yearbook 2024 Venezuela（封面 2026 年 8 月出版，表注数据截至 2026-04-27）：FACILITIES TABLE 列 Metal 行 Alcasa Capacity 170,000 t（带脚注 1 Inactive）、Venalum 440,000 t（Facility name 栏 do. 承接上行；正文明确其氧化铝原料被 Bauxilum 故障中断）；PRODUCTION TABLE 列 Aluminum, primary, metal, unalloyed 2024 为 8,000e t（单位 Metric tons，e=Estimated）。61.0 为设施铭牌/参考产能而非当前有效产出。",
     "asof": "2024 年末口径（USGS 年鉴 2026-08 出版）",
     "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-venezuela.pdf"
    }
   ],
   "curOut": [
    {
     "metric": "南美洲区域合计（IAI South America）",
     "country": "南美洲",
     "period": "2025",
     "pkey": "2025",
     "ptype": "年度(月加总)",
     "value": "155.1",
     "num": 155.1,
     "unit": "万吨",
     "caliber": "IAI South America 列 2025 年 12 个月官方月度值加总（1,551 kt ÷10）＝155.1 万吨，同比 +2.0%；由 SQL 视图 v_os_iai_period 实时给出，与海外总览页同源。",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "_src": "v_os_iai_period"
    },
    {
     "metric": "南美洲区域合计（IAI South America）",
     "country": "南美洲",
     "period": "2026 年 1—11 月",
     "pkey": "2026-01/2026-11",
     "ptype": "累计(月加总)",
     "value": "142.2",
     "num": 142.2,
     "unit": "万吨",
     "caliber": "IAI South America 列 2026 年 1—11 月官方月度值累计（1,422 kt ÷10）＝142.2 万吨；上年同期 141.8 万吨，同比 +0.28%。与海外总览页 1—11 月区域列同一 SQL 序列。",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "_src": "v_os_iai_period"
    },
    {
     "metric": "南美洲区域合计（IAI South America）",
     "country": "南美洲",
     "period": "2026-11",
     "pkey": "2026-11",
     "ptype": "月度",
     "value": "12.9",
     "num": 12.9,
     "unit": "万吨",
     "caliber": "IAI South America 列 2026-11 单月官方值（129 kt ÷10）＝12.9 万吨，当月同比 +0.8%；与月度柱线图最后一根柱同源。",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "_src": "v_os_iai_monthly"
    },
    {
     "metric": "Albras 2025 原铝产量（100% 厂级）",
     "country": "巴西",
     "period": "2025",
     "pkey": "2025",
     "ptype": "年度(公司年报)",
     "value": "44.8",
     "num": 44.8,
     "unit": "万吨",
     "caliber": "Hydro Integrated Annual Report 2025 PDF p.302「Production capacity Hydro Aluminium Metal」表 Albras Brazil 行：Primary aluminium production 448 kmt（100% basis，即 44.8 万吨）；Hydro 持股 51% 但产量与财务全额合并；铸造产量 370 kmt（37.0 万吨）不属原铝，不并入。",
     "url": "https://www.hydro.com/globalassets/06-investors/reports-and-presentations/annual-report/ar-2025/integrated-annual-report-2025.pdf"
    },
    {
     "metric": "Brazil Aluminium 产量（South32 40% 非运营权益）",
     "country": "巴西",
     "period": "FY26（2025-07—2026-06）",
     "pkey": "FY26",
     "ptype": "年度(公司财年/权益)",
     "value": "14.4",
     "num": 14.4,
     "unit": "万吨",
     "caliber": "South32 Quarterly Report June 2026（2026-07-20 发布）p.7：BRAZIL ALUMINIUM (40% SHARE, NON-OPERATED) FY26 144 kt（14.4 万吨），FY25 为 138 kt，同比 +6 kt（+4%），超修订后指引 7%；财年为 2025-07—2026-06，不乘 2.5 推算全厂，也不与自然年 IAI/USGS 相加。",
     "url": "https://www.south32.net/docs/default-source/all-financial-results/quarterly-report---june-2026.pdf?sfvrsn=af822f49_3"
    },
    {
     "metric": "Brazil Aluminium 产量（South32 40% 权益，季度）",
     "country": "巴西",
     "period": "1Q FY27（2026 年 7—9 月）",
     "pkey": "2026Q3(FY27Q1)",
     "ptype": "季度(公司财年/权益)",
     "value": "4.0",
     "num": 4.0,
     "unit": "万吨",
     "caliber": "South32 Quarterly Report September 2026（2026-10-19 发布）p.5：BRAZIL ALUMINIUM (40% SHARE, NON-OPERATED) 1Q27 Aluminium production 40 kt（4.0 万吨），上年同季 1Q26 为 37 kt，同比 +8%（+3 kt）；官方原文确认季末全部电解槽投入运行（all pots in operation by the end of the quarter）。40% 权益季度口径。",
     "url": "https://www.south32.net/docs/default-source/exchange-releases/quarterly-report-september-2026-0x37edaf39755acccf.pdf?sfvrsn=67df574c_0"
    },
    {
     "metric": "Aluar Puerto Madryn 液态铝产量",
     "country": "阿根廷",
     "period": "FY2026（2025-07—2026-06）",
     "pkey": "FY2026",
     "ptype": "年度(公司财年)",
     "value": "45.0677",
     "num": 45.0677,
     "unit": "万吨",
     "caliber": "Aluar Memoria 2026 PDF p.5：La producción total de aluminio líquido alcanzó las 450.677 toneladas（西语点分千位，即 450,677 t＝45.0677 万吨），同比多 5,350 t（上年 445,327 t），装机平均利用率 97.9%；财年为 7 月—次年 6 月，不与 IAI/USGS 自然年合计。",
     "url": "https://cdn.aluar.com.ar/assets/uploads/EEFF_Aluar_Ejercicio_2025_2026_4_T_c41c605c28.pdf"
    },
    {
     "metric": "CBA 液态铝产量（季度公司口径）",
     "country": "巴西",
     "period": "3T26（2026Q3）",
     "pkey": "2026Q3",
     "ptype": "季度(公司季报)",
     "value": "9.4",
     "num": 9.4,
     "unit": "万吨",
     "caliber": "CBA 官方 3T26 RESULTADOS 业绩发布稿（2026-11-04）p.3 原文确认液态铝产量 94 mil toneladas（94 kt＝9.4 万吨），3T26 演示 p.10 右下液态铝产量图同为 94 kt（3T25 93 kt、2T26 94 kt）；同页 73 kt 的 Primários 为原铝销量不是产量。单季液态铝口径，不与 IAI 自然年直接相加。",
     "url": "https://filemanager-cdn.mziq.com/published/73a23c6c-b1fd-4abb-beba-056de474f2ec/7f897cc8-15e4-4306-899d-ea63f20ba39d"
    },
    {
     "metric": "委内瑞拉原铝产量（USGS 矿产年鉴估计）",
     "country": "委内瑞拉",
     "period": "2024",
     "pkey": "2024",
     "ptype": "年度(USGS年鉴估计)",
     "value": "0.8",
     "num": 0.8,
     "unit": "万吨",
     "caliber": "USGS Minerals Yearbook 2024 Venezuela PRODUCTION TABLE（p.5，Metric tons）：Aluminum, primary, metal, unalloyed 2024 = 8,000e t（0.8 万吨，e=USGS 官方估计值）；2023 为 8,000e t、2022 为 8,400e t、2021/2020 为 20,000e t。2026 年尚无委内瑞拉官方年度产量发布，此列为最新官方年鉴可比口径。",
     "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-venezuela.pdf"
    }
   ],
   "planCap": [
    {
     "project": "CBA Salas Fornos 产能提升（投资后 376 → 430 ktpa）",
     "country": "巴西",
     "pkey": "条件性",
     "kind": "条件性规划",
     "addition": "5.4 万吨/年（37.6 → 43.0 万吨/年，即 376 → 430 ktpa）",
     "addNum": 5.4,
     "start": "须先完成投资及前置技改；未公布确定投产日期",
     "status": "条件性规划：未计入当前有效供给（当前按 37.6 万吨/年计入 01 图）",
     "caliber": "CBA 2026-03 机构演示 p.9 脚注 (1) 明确需投资才能由 376 ktpa 提至 430 ktpa；p.26 的 Restart da Sala Forno 1（+50 ktpa）为须先完成 Sala Pasta Upgrade 与 Licor Purification 的重叠子项目（376+50=426 与 430 差 4 kt），不重复计入数值列；p.25 的 Sala Fornos 3 重启 +30 ktpa 已于 2022 年完成，不在规划内。",
     "url": "https://api.mziq.com/mzfilemanager/v2/d/73a23c6c-b1fd-4abb-beba-056de474f2ec/6cb969cb-da91-5014-4a2d-03d9871e0943?origin=2"
    }
   ],
   "planOut": [
    {
     "org": "South32 Limited（Brazil Aluminium 40% 非运营权益指引）",
     "horizon": "FY2027（2026-07—2027-06）",
     "pkey": "FY2027",
     "value": "14.0",
     "unit": "万吨",
     "assumption": "South32 Quarterly Report September 2026（2026-10-19）p.5 官方产量指引：FY27 production guidance remains unchanged at 140kt（140 kt＝14.0 万吨，对应 South32 持有的 40% 非运营权益份额，非 100% 厂级产量，也非南美区域总产量预测；同报告预计 1Q27 末全部电解槽已运行）。",
     "url": "https://www.south32.net/docs/default-source/exchange-releases/quarterly-report-september-2026-0x37edaf39755acccf.pdf?sfvrsn=67df574c_0"
    }
   ],
   "capPolicy": [
    {
     "date": "2026-03（机构演示）",
     "pkey": "2026-03",
     "group": "条件性规划扩建（未计入现有供给）",
     "item": "CBA Salas Fornos 电解产能投资后由 376 ktpa 提升至 430 ktpa（37.6 → 43.0 万吨/年）",
     "capNum": 5.4,
     "valueText": "5.4",
     "condition": "正数为需投资实现的扩产净增量 430−376=54 ktpa（5.4 万吨/年）。p.26 另述的 Sala Forno 1 重启 +50 ktpa 为同一车间扩产体系中的重叠子项目（须先完成 Sala Pasta Upgrade 与 Licor Purification），只在此计一次、不另加 5.0；p.25 的 +30 ktpa 已于 2022 年完成不计入。尚未建成，不计入当前供给。",
     "org": "Companhia Brasileira de Alumínio（CBA）",
     "url": "https://api.mziq.com/mzfilemanager/v2/d/73a23c6c-b1fd-4abb-beba-056de474f2ec/6cb969cb-da91-5014-4a2d-03d9871e0943?origin=2"
    },
    {
     "date": "2025—2026Q3（2026Q3 完成）",
     "pkey": "2026Q3",
     "group": "存量复产（已兑现，非新增产能）",
     "item": "Alumar（São Luís）电解铝重启全部完成：Alcoa 权益 268 kt 复产到位",
     "capNum": null,
     "valueText": "—",
     "condition": "Alcoa 2026 Q3 10-Q 确认 2026Q3 完成其 268 kmt（26.8 万吨）权益重启；权益 Curtailed 从 2025-09-30 的 25 kt 降至 2026-06-30 的 20 kt、再降至 2026-09-30 的「—」（0），South32 季报确认季末全部电解槽运行。属存量闲置恢复且已包含在现有 128.9 万吨在产产能中，不作为未来新增产能加总，记「—」。",
     "org": "Alcoa Corporation（SEC 10-Q）",
     "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm"
    },
    {
     "date": "2026-10-15 / 2026-10-29（Q3 10-Q）",
     "pkey": "2026-10-15",
     "group": "股权与控制权变更（非产能增减）",
     "item": "Alcoa 收购 South32 铝价值链资产（含 Alumar 电解 40% 权益，不含 Mozal）：股东已批准，待交割",
     "capNum": null,
     "valueText": "—",
     "condition": "2026-06-30 签 Umbrella Implementation Deed（07-01 公告），2026-10-15 South32 股东批准；Alcoa S-4 已生效、2026-09 完成 26 亿美元发债筹资。预计 2027 年上半年（Closing expected in the first half of 2027）交割，仍须监管批准。交易含 South32 在 MRN 33%、Alumar 精炼 36%、Alumar 电解 40% 等权益；对价为 31 亿美元现金＋约 1,700 万股 Alcoa 股票（约定值约 10 亿美元）＋最高 7.5 亿美元或有对价（现金部分自 10-15 起另计 5% 年化 ticking fee）。交割后 Alcoa 持 Alumar 电解 100% 权益（原 60%），属股权归集，不增减物理产能。",
     "org": "Alcoa Corporation（SEC 10-Q）",
     "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm"
    },
    {
     "date": "2026-01-29 签约 / 2026-11-04 未交割",
     "pkey": "2026-01-29",
     "group": "股权与控制权变更（非产能增减）",
     "item": "Votorantim 拟向 Chalco（67%）与 Rio Tinto（33%）合资公司出售 CBA 68.596% 控股权",
     "capNum": null,
     "valueText": "—",
     "condition": "CBA 2026-01-29 Material Fact 披露 SPA 签署（446,606,615 股＝总股本与表决权的 68.596%；Rio Tinto 公告 R$10.50/股、对应约 9.026 亿美元），交割须获 CADE、中国/德国/韩国/乌拉圭反垄断机构及 ANEEL/CCEE 等批准。CBA 2026-11-04 3T26 报告明确「截至本报告发布日交易尚未完成」。属股权变更，不直接改变 CBA 当前 37.6 万吨电解产能，记「—」。",
     "org": "CBA（Material Fact 与 3T26 报告）",
     "url": "https://filemanager-cdn.mziq.com/published/73a23c6c-b1fd-4abb-beba-056de474f2ec/7f897cc8-15e4-4306-899d-ea63f20ba39d"
    },
    {
     "date": "2026-06-05（决议）/ 2026-12-15（期限点）",
     "pkey": "2026-06-05",
     "group": "政策与原料/电力约束（未公告精确产能吨数）",
     "item": "阿根廷能源秘书处 Resolución 130/2026 将 Aluar 电力来源 Futaleufú 水电特许权延至最长 2026-12-15",
     "capNum": null,
     "valueText": "—",
     "condition": "Aluar Memoria 2026 p.3 披露：Futaleufú 水电特许权原 2025-06-15 到期，经 Resolución 231/2025、374/2025、503/2025 多次短期延长后，由 2026-06-05 第 130/2026 号决议延至最长 2026-12-15 或新一轮全国及国际公开招标完成孰先（届时可提前 90 天终止）。FY2026 该水电供 Aluar 2,946,785 MWh（约占总用电 43.2%），影响电力保障与成本，但未公告减产吨数，记「—」。",
     "org": "Aluar（引阿根廷能源秘书处决议）",
     "url": "https://cdn.aluar.com.ar/assets/uploads/EEFF_Aluar_Ejercicio_2025_2026_4_T_c41c605c28.pdf"
    },
    {
     "date": "2024-11（故障）/ 2026-08（年鉴出版）",
     "pkey": "2024-11",
     "group": "政策与原料/电力约束（未公告精确产能吨数）",
     "item": "委内瑞拉唯一氧化铝厂 Bauxilum 焙烧炉故障，中断 Venalum 冶金级氧化铝供应",
     "capNum": null,
     "valueText": "—",
     "condition": "USGS 2024 委内瑞拉矿产年鉴正文记载：2024 年 11 月 Bauxilum 唯一活性焙烧炉 Calciner 102 故障使该唯一氧化铝厂停止运行，中断了供应给 C.V.G. Venalum 炼铝的冶金级氧化铝生产（halted production of metallurgical-grade alumina used by C.V.G. Venalum for aluminum production），截至 2024 年底无未来进展更新；2024 全国原铝产量估计仅 8,000e t（0.8 万吨）。官方未公告当期减产吨数，不以设施产能 61.0 与产量的差值冒充官方减产数字加总，记「—」。",
     "org": "USGS Minerals Yearbook 2024 Venezuela",
     "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-venezuela.pdf"
    },
    {
     "date": "2025-03 / 2025-06（税率生效）",
     "pkey": "2025-06",
     "group": "政策与原料/电力约束（未公告精确产能吨数）",
     "item": "美国对铝及铝制品进口关税由 25% 上调至 50%，持续影响南美铝出口流向",
     "capNum": null,
     "valueText": "—",
     "condition": "USGS MCS 2026 Events and Trends 载：2025 年 3 月美国对铝及铝衍生品征收 25% 关税并取消国别豁免，6 月关税翻倍至 50%（英国维持 25%）。Aluar Memoria 2026 p.3 亦确认其最大出口目的地美国的 50% 铝关税持续适用、直接影响其供需关系。属贸易与价格政策，未伴随本区电解产能增减吨数公告，记「—」。",
     "org": "USGS / Aluar（官方文件）",
     "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
    }
   ],
   "events": [
    {
     "date": "2026-11-04",
     "org": "Companhia Brasileira de Alumínio（CBA）",
     "type": "季度业绩与股权进展",
     "tone": "neutral",
     "title": "3T26 官方报告：液态铝产量 94 kt、平均生产成本 R$11,845/t；Chalco/Rio Tinto 股权交易仍未完成",
     "impact": "自有发电同比增 15% 并满足铝生产 100% 用电（自发电均价 R$112/MWh、外购合同均价 R$381/MWh）；不含折旧现金成本 US$2,018/t（含折旧总成本 R$11,845/t）；股权交割仍待先决条件与监管批准",
     "url": "https://filemanager-cdn.mziq.com/published/73a23c6c-b1fd-4abb-beba-056de474f2ec/7f897cc8-15e4-4306-899d-ea63f20ba39d"
    },
    {
     "date": "2026-10-29",
     "org": "Alcoa Corporation（SEC 10-Q）",
     "type": "法定披露：复产完成",
     "tone": "good",
     "title": "2026 Q3 10-Q：完成 Alumar 冶炼厂重启（268 kt Alcoa 权益），Curtailed 降至「—」（0）",
     "impact": "10-Q 产能表 Alumar 权益 Curtailed 由 2025-09-30 的 25 kt、2026-06-30 的 20 kt 降至 0；Alumar 由存量爬坡转为全部权益产能完成重启，01 图按全厂在产列示",
     "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm"
    },
    {
     "date": "2026-10-19",
     "org": "South32 Limited（官网季报）",
     "type": "季度产量与指引",
     "tone": "good",
     "title": "September 2026 季报：Brazil Aluminium 1Q FY27 权益产量 40 kt（+8%），季末全部电解槽在运行",
     "impact": "40% 非运营权益口径产量 40 kt（上年同季 37 kt）；FY2027 全年 40% 权益产量指引维持 140 kt（14.0 万吨）；不含已停产的 Mozal",
     "url": "https://www.south32.net/docs/default-source/exchange-releases/quarterly-report-september-2026-0x37edaf39755acccf.pdf?sfvrsn=67df574c_0"
    },
    {
     "date": "2026-10-15",
     "org": "South32 Limited（官网新闻）",
     "type": "并购股东批准",
     "tone": "policy",
     "title": "South32 股东大会批准向 Alcoa 出售铝价值链资产（不含 Mozal）",
     "impact": "管理层表示交易按计划预计在 2027 年上半年（June 2027 half year）完成交割，仍须相关监管批准；Alcoa 对 Alumar 电解权益将由 60% 升至 100%",
     "url": "https://www.south32.net/news-media/latest-news/quarterly-report-september-2026"
    },
    {
     "date": "2026-09-04（审计报告日）",
     "org": "Aluar Aluminio Argentino S.A.I.C.",
     "type": "年度财报（公司财年）",
     "tone": "good",
     "title": "Memoria 2026：Puerto Madryn 液态铝 450,677 t（+5,350 t），装机平均利用率 97.9%",
     "impact": "FY2026（2025-07—2026-06）利用率高于上年 96.8%；风电第四期 56×6 MW 于 2026 年 8 月投产，风电总装机达 582 MW（晚于 FY2026 结束日，修正 Hy 财年归属）",
     "url": "https://cdn.aluar.com.ar/assets/uploads/EEFF_Aluar_Ejercicio_2025_2026_4_T_c41c605c28.pdf"
    },
    {
     "date": "2026-08（封面出版月）",
     "org": "美国地质调查局（USGS）",
     "type": "官方矿产年鉴·委内瑞拉",
     "tone": "warn",
     "title": "2024 矿产年鉴委内瑞拉卷：设施产能 Alcasa 17 万吨（Inactive）、Venalum 44 万吨，全国原铝产量估计仅 0.8 万吨",
     "impact": "2024-11 Bauxilum 唯一活性焙烧炉故障中断 Venalum 氧化铝供应；弥补 USGS MCS 不单列委内瑞拉与 CVG 官网维护的数据缺口，支撑委内瑞拉 61.0 万吨设施产能归入非正常运行段",
     "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-venezuela.pdf"
    },
    {
     "date": "2026-08（封面出版月）",
     "org": "美国地质调查局（USGS）",
     "type": "官方矿产年鉴·巴西",
     "tone": "neutral",
     "title": "2024 矿产年鉴巴西卷：2024 原铝产量 1,100,000e t；设施表列 Albras 46.0e / Alumar 44.7e / CBA 44.0e 万吨",
     "impact": "巴西 2024 产量与 MCS 的 e1,100 kt 一致；设施表 CBA 44.0 万吨估计值高于 CBA 自报当前运行产能 37.6 万吨，本页按公司当前在产口径画主柱并并列披露差异",
     "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-brazil.pdf"
    },
    {
     "date": "2026-07-20",
     "org": "South32 Limited（官网季报）",
     "type": "财年产量（40% 权益）",
     "tone": "neutral",
     "title": "Quarterly Report June 2026：Brazil Aluminium FY26 权益产量 144 kt，同比 +6 kt",
     "impact": "较 FY25 的 138 kt 增长 4%，超修订后指引 7%（South32 财年 2025-07—2026-06）；股权出售给 Alcoa 的交易当时预计 H2 FY27 完成（后经 10 月股东批准维持 2027 上半年）",
     "url": "https://www.south32.net/news-media/latest-news/quarterly-report-june-2026"
    },
    {
     "date": "2026-06-05",
     "org": "Aluar（披露阿根廷能源秘书处 Resolución 130/2026）",
     "type": "电力特许权政策",
     "tone": "warn",
     "title": "Futaleufú 水电特许权延期上限确定为 2026-12-15 或新公开招标完成孰先",
     "impact": "Aluar FY2026 约 43.2% 用电来自该水电；新特许权招标结果与后续电价条款将影响其电力成本与生产稳定性（本集团尚无产能吨数变动公告）",
     "url": "https://cdn.aluar.com.ar/assets/uploads/EEFF_Aluar_Ejercicio_2025_2026_4_T_c41c605c28.pdf"
    },
    {
     "date": "2026-03（PDF 生成 2026-03-19）",
     "org": "Companhia Brasileira de Alumínio（CBA）",
     "type": "条件性扩产规划",
     "tone": "policy",
     "title": "机构演示披露 Salas Fornos 需投资由 376 ktpa 提至 430 ktpa；Sala Forno 1 重启拟 +50 ktpa",
     "impact": "净扩产目标 +54 ktpa（+5.4 万吨/年）未计入当前在产产能；Sala Forno 1 重启须先完成 Sala Pasta Upgrade 与 Licor Purification，与 376→430 目标重叠不重复加总",
     "url": "https://api.mziq.com/mzfilemanager/v2/d/73a23c6c-b1fd-4abb-beba-056de474f2ec/6cb969cb-da91-5014-4a2d-03d9871e0943?origin=2"
    },
    {
     "date": "2026-02-13",
     "org": "Norsk Hydro ASA",
     "type": "年度报告发布",
     "tone": "neutral",
     "title": "Hydro 发布 Integrated Annual Report 2025：Albras 电解产能 466 kmt、2025 原铝产量 448 kmt",
     "impact": "Hydro 官方新闻稿确认发布日为 2026-02-13（修正 Hy 误用的网页 Updated 2026-06-30）；Albras 数据位于 PDF p.302 附表（修正 Hy 误写的 p.155/156），Hydro 持股 51% 全额合并",
     "url": "https://www.hydro.com/en/global/media/news/2026/integrated-annual-report-2025-increasing-resilience-to-reach-2030-ambitions/"
    },
    {
     "date": "2026-02（MCS 2026）",
     "org": "美国地质调查局（USGS）",
     "type": "官方年度统计锚点",
     "tone": "neutral",
     "title": "MCS 2026 铝分册：巴西 2025e 产量 1,200 kt、年末产能 1,280 kt（2024 为 e1,100 / 1,280 kt）",
     "impact": "本页按同表计算 2025e 产量/年末产能比值 93.8%（120/128）；2025e 为 USGS 在 2026-02 刊印时点的官方估计口径（e=Estimated），非本库臆造",
     "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
    },
    {
     "date": "2026-01-30",
     "org": "Rio Tinto（SEC Form 6-K 附件公告）",
     "type": "法定公告：并购条款与资产概况",
     "tone": "policy",
     "title": "Rio Tinto 公告与 Chalco 组成 33%/67% 合资公司收购 Votorantim 所持 CBA 68.596% 股份",
     "impact": "现金对价 R$10.50/股（对应 Votorantim 持股约 9.026 亿美元，Rio Tinto 份额约 2.978 亿美元）；公告描述 CBA 拥有 1.6 GW 可再生发电组合、约 0.4 Mt 冶炼产能（属约数描述，精确当前产能以 CBA 自报 37.6 万吨为准）",
     "url": "https://www.sec.gov/Archives/edgar/data/863064/000086306426000008/ex16d30rtchalcovotorantim2.htm"
    },
    {
     "date": "2026-01-29",
     "org": "Companhia Brasileira de Alumínio（CBA Material Fact）",
     "type": "重大事实公告：SPA 签署",
     "tone": "policy",
     "title": "CBA 披露控股股东 Votorantim 签署股权购买协议，出售全部 68.596% 持股（修正日期）",
     "impact": "正式签约日为 2026-01-29（修正 Hy 把 4T25 演示 PDF 生成时间 2026-03-05 当成事件日期）；交割须获 CADE、中/德/韩/乌拉圭反垄断及 ANEEL/CCEE 等批准，并触发后续强制要约收购 OPA",
     "url": "https://api.mziq.com/mzfilemanager/v2/d/73a23c6c-b1fd-4abb-beba-056de474f2ec/36274b00-e274-7ec1-3525-f4424febc5f5?origin=2"
    },
    {
     "date": "2026-12-28 核读",
     "org": "Corporación Venezolana de Guayana（CVG）",
     "type": "官方渠道状态留痕",
     "tone": "warn",
     "title": "CVG 官网仍处改版维护（Nueva Versión en Construcción），委内瑞拉最新官方锚点采用 USGS 年鉴",
     "impact": "CVG 未发布可在线核验的 Venalum/Alcasa 2025/2026 产能或复产公告，故不采用媒体/咨询机构二手估算，改用 2026-08 出版的 USGS 官方矿产年鉴口径并标明时点",
     "url": "https://www.cvg.com.ve/"
    }
   ],
   "usgsOutYearLabel": "2025e",
   "powerPrices": [],
   "capPolicyGroups": [
    {
     "group": "条件性规划扩建（未计入现有供给）",
     "subtotal": "5.4",
     "sumValue": 5.4,
     "numericCount": 1,
     "rowCount": 1,
     "caption": "本组数值行加总（共 1 行带数字）"
    },
    {
     "group": "存量复产（已兑现，非新增产能）",
     "subtotal": "—",
     "sumValue": null,
     "numericCount": 0,
     "rowCount": 1,
     "caption": "本组数值行加总（共 0 行带数字）"
    },
    {
     "group": "股权与控制权变更（非产能增减）",
     "subtotal": "—",
     "sumValue": null,
     "numericCount": 0,
     "rowCount": 2,
     "caption": "本组数值行加总（共 0 行带数字）"
    },
    {
     "group": "政策与原料/电力约束（未公告精确产能吨数）",
     "subtotal": "—",
     "sumValue": null,
     "numericCount": 0,
     "rowCount": 3,
     "caption": "本组数值行加总（共 0 行带数字）"
    }
   ],
   "impactByKind": [
    {
     "tonnage_kind": "conditional_future",
     "row_count": 1,
     "sum_value": 5.4,
     "neg_sum": null,
     "pos_sum": 5.4
    }
   ],
   "v2": {
    "dataAsOf": "2026-11",
    "curYear": 2026,
    "upto": 11,
    "comparisonYear": "2025",
    "reviewDue": [
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_event:southAmerica:14",
      "title": "CVG 官网仍处改版维护（Nueva Versión en Construcción），委内瑞拉最新官方锚点采用 USGS 年鉴",
      "due_date": "2026-12-28",
      "date_precision": "day",
      "days_delta": -1,
      "status": "active"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_cappol:southAmerica:0",
      "title": "CBA Salas Fornos 电解产能投资后由 376 ktpa 提升至 430 ktpa（37.6 → 43.0 万吨/年）",
      "due_date": "2026-12-25",
      "date_precision": "month",
      "days_delta": -4,
      "status": "review"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_event:southAmerica:1",
      "title": "2026 Q3 10-Q：完成 Alumar 冶炼厂重启（268 kt Alcoa 权益），Curtailed 降至「—」（0）",
      "due_date": "2026-10-29",
      "date_precision": "day",
      "days_delta": -61,
      "status": "active"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_event:southAmerica:2",
      "title": "September 2026 季报：Brazil Aluminium 1Q FY27 权益产量 40 kt（+8%），季末全部电解槽在运行",
      "due_date": "2026-10-19",
      "date_precision": "day",
      "days_delta": -71,
      "status": "active"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_cappol:southAmerica:1",
      "title": "Alumar（São Luís）电解铝重启全部完成：Alcoa 权益 268 kt 复产到位",
      "due_date": "2026-09-30",
      "date_precision": "quarter",
      "days_delta": -90,
      "status": "active"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_event:southAmerica:4",
      "title": "Memoria 2026：Puerto Madryn 液态铝 450,677 t（+5,350 t），装机平均利用率 97.9%",
      "due_date": "2026-09-04",
      "date_precision": "day",
      "days_delta": -116,
      "status": "active"
     }
    ],
    "reviewDueTotal": 14,
    "kpi": {
     "iai_url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "m_period": "2026-11",
     "m_val": 12.9,
     "m_yoy": 0.8,
     "ytd_label": "2026 年 1—11 月",
     "ytd_val": 142.2,
     "ytd_yoy": 0.3,
     "cap_n": 3,
     "cap_sum": 235.9,
     "cap_pmin": "2025-07",
     "cap_pmax": "2026-08",
     "usgs_cap_n": 1,
     "usgs_cap_sum": 128.0,
     "same_cov_n": 1,
     "same_cov_cur": 128.9,
     "same_cov_usgs": 128.0,
     "same_cov_ratio": 100.7,
     "reboot_idle": null,
     "perm_idle_exit": null,
     "ongoing_sum": null,
     "realized_sum": null,
     "shock_sum": null
    },
    "countryCap": [
     {
      "country_code": "BR",
      "name": "巴西",
      "value": 128.9,
      "unit": "万吨/年",
      "period": "2026-07",
      "display_period": "2026Q3–2026-11（各公司最新披露）",
      "caliber": "[reg:southAmerica] 建成/批复产能展示原文：128.9｜地区子页：南美洲｜三厂 100% 厂级加总：Alumar 44.7 + Albras 46.6 + CBA Salas Fornos 37.6（巴西）｜在产说明：三厂当前全部正常运行：Alumar 2026Q3 完成重启（Alcoa 权益 Curtailed=0，全部电解槽在运行）；Albras 2025 原铝产量 44.8 万吨；CBA 当前 Salas Fornos 37.6（3T26 液态铝 9.4 万吨/季）｜状态：三厂均计入正常运行段：Alumar 44.7（重启完成，Alcoa Q3 10-Q 与 South32 季报确认）；Albras 46.6（100% basis 电解产能）；CBA Salas Fornos 37.6（公司披露当前运行产能）。USGS MCS 2025e 年末产能对照 128.0；USGS 2024 年鉴设施表估计口径合计 134.7（其中 CBA 44.0e 与公司当前口径不同），差异并列说明见下方口径框。｜Alcoa 2025 10-K São Luís (Alumar) Nameplate 447 kt（Alcoa 权益 268 kt、South32 40%；2026 Q3 10-Q 确认 2026Q3 完成 268 kt 权益重启、Curtailed 为 —/0）；Hydro AR 2025 PDF p.302 Albras Electrolysis capacity 466 kmt（100% basis，Hydro 持 51% 但全额合并）；CBA 2026-03 机构演示 p.9 Salas Fornos 当前 376 ktpa。Poços de Caldas 在 10-K 中脚注明确为不含冶炼厂的铸造厂（casthouse），不计电解产能。｜时点说明：2026Q3–2026-11（各公司最新披露）",
      "source_label": "三厂 100% 厂级加总：Alumar 44.7 + Albras 46.6 + CBA Salas Fornos 37.6",
      "seg_run": 128.9,
      "seg_restart": null,
      "seg_idle": null,
      "seg_sum": 128.9,
      "unsplit_residual": 0.0,
      "usgs_cap": 128.0,
      "usgs_cap_period": "2025-12-31",
      "usgs_out": 120.0,
      "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm",
      "assets": [
       {
        "code": "BR_CBA_SALAS",
        "name_zh": "CBA Salas Fornos 技改",
        "name_en": "CBA Salas Fornos Capacity Project",
        "operator_label": "CBA Salas Fornos Capacity Project",
        "power_type": "hydro",
        "status": "planned",
        "brief_zh": "巴西 CBA 电解产能技改投资项目",
        "ref_cap": 5.4,
        "ref_period": "条件性",
        "url": "https://api.mziq.com/mzfilemanager/v2/d/73a23c6c-b1fd-4abb-beba-056de474f2ec/6cb969cb-da91-5014-4a2d-03d9871e0943?origin=2"
       },
       {
        "code": "BR_ALUMAR",
        "name_zh": "Alumar（São Luís）铝厂",
        "name_en": "Alumar Smelter",
        "operator_label": "Alumar Smelter",
        "power_type": "grid",
        "status": "operating",
        "brief_zh": "巴西 São Luís 铝厂（Alcoa 运营），2026 年复产完成",
        "ref_cap": null,
        "ref_period": null,
        "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm"
       }
      ]
     },
     {
      "country_code": "VE",
      "name": "委内瑞拉",
      "value": 61.0,
      "unit": "万吨/年",
      "period": "2026-08",
      "display_period": "2024 年末口径（USGS 年鉴 2026-08 出版）",
      "caliber": "[reg:southAmerica] 建成/批复产能展示原文：61.0｜地区子页：南美洲｜USGS 2024 矿产年鉴设施表口径：Alcasa 17.0 + Venalum 44.0（委内瑞拉）｜在产说明：非正常运行：Alcasa 在 USGS 设施表中标 1 Inactive；Bauxilum 氧化铝厂 2024-11 焙烧炉故障中断 Venalum 氧化铝供应；2024 全国原铝产量估计仅 0.8 万吨（8,000e t）｜状态：61.0 全部计入非正常运行段。依据 USGS 官方年鉴：Alcasa 带 Inactive 脚注，Venalum 炼铝原料受 Bauxilum 焙烧炉停产中断，全国 2024 原铝产量估计（0.8 万吨）仅约为设施产能（61.0 万吨）的 1.3%；无 CVG 更新官方复产披露，故不宣称精确在产产能（opNum 留空）。｜USGS Minerals Yearbook 2024 Venezuela（封面 2026 年 8 月出版，表注数据截至 2026-04-27）：FACILITIES TABLE 列 Metal 行 Alcasa Capacity 170,000 t（带脚注 1 Inactive）、Venalum 440,000 t（Facility name 栏 do. 承接上行；正文明确其氧化铝原料被 Bauxilum 故障中断）；PRODUCTION TABLE 列 Aluminum, primary, metal, unalloyed 2024 为 8,000e t（单位 Metric tons，e=Estimated）。61.0 为设施铭牌/参考产能而非当前有效产出。｜时点说明：2024 年末口径（USGS 年鉴 2026-08 出版）",
      "source_label": "USGS 2024 矿产年鉴设施表口径：Alcasa 17.0 + Venalum 44.0",
      "seg_run": null,
      "seg_restart": null,
      "seg_idle": 61.0,
      "seg_sum": 61.0,
      "unsplit_residual": 0.0,
      "usgs_cap": null,
      "usgs_cap_period": null,
      "usgs_out": null,
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-venezuela.pdf",
      "assets": []
     },
     {
      "country_code": "AR",
      "name": "阿根廷",
      "value": 46.0,
      "unit": "万吨/年",
      "period": "2025-07",
      "display_period": "FY2026（截至 2026-06-30）/ 2026-08 风电投产",
      "caliber": "[reg:southAmerica] 建成/批复产能展示原文：46.0｜地区子页：南美洲｜Aluar Puerto Madryn（阿根廷唯一原铝生产商）（阿根廷）｜在产说明：FY2026 装机平均利用率 97.9%（上年 96.8%），液态铝产量 450,677 t（45.0677 万吨，同比 +5,350 t）｜状态：全部计入正常运行段。风电 Etapa II–Fase IV（56×6=336 MW）于 2026 年 8 月建成投产后，自有风电总装机达到 582 MW（此前在运 245.8 MW），属 FY2027 初投产而非 FY2026 年内。财年为 7 月—次年 6 月，不与 IAI/USGS 自然年产量直接相加。｜Aluar Prospecto de Actualización（2025-11-20 版）p.10/p.25：Puerto Madryn 原铝产能 460,000 tpa（784 台电解槽，Ampliación de Planta II 2011 年完成）；Memoria 2026（PDF p.5）载 FY2026 利用率 97.9%、液态铝 450.677（西语千分位）吨。USGS MCS 2026 未单列阿根廷，并入 Other countries。｜时点说明：FY2026（截至 2026-06-30）/ 2026-08 风电投产",
      "source_label": "Aluar Puerto Madryn（阿根廷唯一原铝生产商）",
      "seg_run": 46.0,
      "seg_restart": null,
      "seg_idle": null,
      "seg_sum": 46.0,
      "unsplit_residual": 0.0,
      "usgs_cap": null,
      "usgs_cap_period": null,
      "usgs_out": null,
      "url": "https://cdn.aluar.com.ar/assets/uploads/EEFF_Aluar_Ejercicio_2025_2026_4_T_c41c605c28.pdf",
      "assets": []
     }
    ],
    "coveredCountryCount": 3,
    "usgsAnnual": [
     {
      "comparison_year": "2025",
      "country_code": "BR",
      "name": "巴西",
      "out_value": 120.0,
      "out_is_estimate": 1,
      "out_period": "2025",
      "cap_value": 128.0,
      "cap_period": "2025-12-31",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
     }
    ],
    "usgsMybExtra": [
     {
      "year_key": "2024",
      "country_code": "VE",
      "name": "委内瑞拉",
      "value": 0.8,
      "is_estimate": 1,
      "period": "2024",
      "scope_basis": "usgs_myb_est",
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-venezuela.pdf",
      "comparison_year": "2024",
      "out_value": 0.8,
      "out_is_estimate": 1,
      "out_period": "2024"
     }
    ],
    "usgsChartMode": "comparison",
    "usgsChartRows": [
     {
      "comparison_year": "2025",
      "country_code": "BR",
      "name": "巴西",
      "out_value": 120.0,
      "out_is_estimate": 1,
      "out_period": "2025",
      "cap_value": 128.0,
      "cap_period": "2025-12-31",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
     }
    ],
    "planCountry": [
     {
      "country_code": "BR",
      "name": "巴西",
      "tonnage_kind": "conditional_future",
      "n": 1,
      "sum_value": 5.4
     }
    ],
    "planItems": [
     {
      "id": 1529,
      "tonnage_kind": "conditional_future",
      "value": 5.4,
      "unit": "万吨/年",
      "display_period": "2026-03（机构演示）",
      "period": "2026-03",
      "item": "CBA Salas Fornos 电解产能投资后由 376 ktpa 提升至 430 ktpa（37.6 → 43.0 万吨/年）",
      "country_name": "巴西",
      "url": "https://api.mziq.com/mzfilemanager/v2/d/73a23c6c-b1fd-4abb-beba-056de474f2ec/6cb969cb-da91-5014-4a2d-03d9871e0943?origin=2"
     }
    ],
    "inShellRefSum": null,
    "impactByKind": [
     {
      "tonnage_kind": "realized_delta",
      "label": "当期已兑现增减（子集）",
      "note": "已核子集小计（万吨/年），非全量净平衡",
      "row_count": 0,
      "sum_value": null,
      "items": []
     },
     {
      "tonnage_kind": "ongoing_nominal",
      "label": "进行中 / 在建名义规模",
      "note": "进行中名义规模，未全部兑现；不与已兑现混加",
      "row_count": 0,
      "sum_value": null,
      "items": []
     },
     {
      "tonnage_kind": "stock_base",
      "label": "存量闲置基数及闲置退出",
      "note": "存量基数或永久退出闲置，不是当期流量",
      "row_count": 0,
      "sum_value": null,
      "items": []
     },
     {
      "tonnage_kind": "snapshot_shock",
      "label": "时点冲击规模（单列跟踪）",
      "note": "时点冲击名义规模，跟踪恢复、不叠加进子集",
      "row_count": 0,
      "sum_value": null,
      "items": []
     },
     {
      "tonnage_kind": "in_shell",
      "label": "装机内爬坡与项目内置换",
      "note": "已含现有装机或项目内净置换，不外推为新增长",
      "row_count": 0,
      "sum_value": null,
      "items": []
     },
     {
      "tonnage_kind": "conditional_future",
      "label": "远期 / 条件性规划",
      "note": "远期条件性规划，未满足前提不计供给增量",
      "row_count": 1,
      "sum_value": 5.4,
      "items": [
       {
        "id": 1529,
        "country_name": "巴西",
        "value": 5.4,
        "unit": "万吨/年",
        "display_period": "2026-03（机构演示）",
        "period": "2026-03",
        "item": "CBA Salas Fornos 电解产能投资后由 376 ktpa 提升至 430 ktpa（37.6 → 43.0 万吨/年）",
        "url": "https://api.mziq.com/mzfilemanager/v2/d/73a23c6c-b1fd-4abb-beba-056de474f2ec/6cb969cb-da91-5014-4a2d-03d9871e0943?origin=2"
       }
      ]
     }
    ],
    "lanes": [
     {
      "key": "policy_regulation",
      "label": "泳道 1 · 政策法规与关税",
      "items": [
       {
        "id": 87,
        "event_key": "SE_cappol:southAmerica:5",
        "category": "policy_regulation",
        "direction": "neutral",
        "start_date": "2024-11-01",
        "end_date": "2024-11-30",
        "date_precision": "month",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "VE",
        "jurisdiction_scope": "country",
        "title": "委内瑞拉唯一氧化铝厂 Bauxilum 焙烧炉故障，中断 Venalum 冶金级氧化铝供应",
        "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-venezuela.pdf",
        "org": "美国地质调查局（USGS）",
        "origin_name": null,
        "affected_name": "委内瑞拉",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 88,
        "event_key": "SE_cappol:southAmerica:6",
        "category": "policy_regulation",
        "direction": "neutral",
        "start_date": "2025-06-01",
        "end_date": "2025-06-30",
        "date_precision": "month",
        "status": "active",
        "origin_country_code": "US",
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "美国对铝及铝制品进口关税由 25% 上调至 50%，持续影响南美铝出口流向",
        "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf",
        "org": "美国地质调查局（USGS）",
        "origin_name": "美国",
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 86,
        "event_key": "SE_cappol:southAmerica:4",
        "category": "policy_regulation",
        "direction": "neutral",
        "start_date": "2026-06-05",
        "end_date": "2026-06-05",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "AR",
        "jurisdiction_scope": "country",
        "title": "阿根廷能源秘书处 Resolución 130/2026 将 Aluar 电力来源 Futaleufú 水电特许权延至最长 2026-12-15",
        "url": "https://cdn.aluar.com.ar/assets/uploads/EEFF_Aluar_Ejercicio_2025_2026_4_T_c41c605c28.pdf",
        "org": "Aluar Aluminio Argentino S.A.I.C.",
        "origin_name": null,
        "affected_name": "阿根廷",
        "realized_sum": null,
        "shock_sum": null
       }
      ]
     },
     {
      "key": "physical_supply",
      "label": "泳道 2 · 物理产能增减与项目",
      "items": [
       {
        "id": 100,
        "event_key": "SE_event:southAmerica:11",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-02-01",
        "end_date": "2026-02-28",
        "date_precision": "month",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "BR",
        "jurisdiction_scope": "country",
        "title": "MCS 2026 铝分册：巴西 2025e 产量 1,200 kt、年末产能 1,280 kt（2024 为 e1,100 / 1,280 kt）",
        "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf",
        "org": "美国地质调查局（USGS）",
        "origin_name": null,
        "affected_name": "巴西",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 99,
        "event_key": "SE_event:southAmerica:10",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-02-13",
        "end_date": "2026-02-13",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "BR",
        "jurisdiction_scope": "country",
        "title": "Hydro 发布 Integrated Annual Report 2025：Albras 电解产能 466 kmt、2025 原铝产量 448 kmt",
        "url": "https://www.hydro.com/en/global/media/news/2026/integrated-annual-report-2025-increasing-resilience-to-reach-2030-ambitions/",
        "org": "Norsk Hydro ASA",
        "origin_name": null,
        "affected_name": "巴西",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 82,
        "event_key": "SE_cappol:southAmerica:0",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-03-01",
        "end_date": "2026-12-25",
        "date_precision": "month",
        "status": "review",
        "origin_country_code": null,
        "affected_country_code": "BR",
        "jurisdiction_scope": "country",
        "title": "CBA Salas Fornos 电解产能投资后由 376 ktpa 提升至 430 ktpa（37.6 → 43.0 万吨/年）",
        "url": "https://api.mziq.com/mzfilemanager/v2/d/73a23c6c-b1fd-4abb-beba-056de474f2ec/6cb969cb-da91-5014-4a2d-03d9871e0943?origin=2",
        "org": "Companhia Brasileira de Alumínio（CBA）",
        "origin_name": null,
        "affected_name": "巴西",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 98,
        "event_key": "SE_event:southAmerica:9",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-03-19",
        "end_date": "2026-03-19",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "BR",
        "jurisdiction_scope": "country",
        "title": "机构演示披露 Salas Fornos 需投资由 376 ktpa 提至 430 ktpa；Sala Forno 1 重启拟 +50 ktpa",
        "url": "https://api.mziq.com/mzfilemanager/v2/d/73a23c6c-b1fd-4abb-beba-056de474f2ec/6cb969cb-da91-5014-4a2d-03d9871e0943?origin=2",
        "org": "Companhia Brasileira de Alumínio（CBA）",
        "origin_name": null,
        "affected_name": "巴西",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 83,
        "event_key": "SE_cappol:southAmerica:1",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-07-01",
        "end_date": "2026-09-30",
        "date_precision": "quarter",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "BR",
        "jurisdiction_scope": "country",
        "title": "Alumar（São Luís）电解铝重启全部完成：Alcoa 权益 268 kt 复产到位",
        "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm",
        "org": "Alcoa Corporation（SEC EDGAR）",
        "origin_name": null,
        "affected_name": "巴西",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 94,
        "event_key": "SE_event:southAmerica:5",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-08-01",
        "end_date": "2026-08-31",
        "date_precision": "month",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "VE",
        "jurisdiction_scope": "country",
        "title": "2024 矿产年鉴委内瑞拉卷：设施产能 Alcasa 17 万吨（Inactive）、Venalum 44 万吨，全国原铝产量估计仅 0.8 万吨",
        "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-venezuela.pdf",
        "org": "美国地质调查局（USGS）",
        "origin_name": null,
        "affected_name": "委内瑞拉",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 95,
        "event_key": "SE_event:southAmerica:6",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-08-01",
        "end_date": "2026-08-31",
        "date_precision": "month",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "BR",
        "jurisdiction_scope": "country",
        "title": "2024 矿产年鉴巴西卷：2024 原铝产量 1,100,000e t；设施表列 Albras 46.0e / Alumar 44.7e / CBA 44.0e 万吨",
        "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-brazil.pdf",
        "org": "美国地质调查局（USGS）",
        "origin_name": null,
        "affected_name": "巴西",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 93,
        "event_key": "SE_event:southAmerica:4",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-09-04",
        "end_date": "2026-09-04",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "AR",
        "jurisdiction_scope": "country",
        "title": "Memoria 2026：Puerto Madryn 液态铝 450,677 t（+5,350 t），装机平均利用率 97.9%",
        "url": "https://cdn.aluar.com.ar/assets/uploads/EEFF_Aluar_Ejercicio_2025_2026_4_T_c41c605c28.pdf",
        "org": "Aluar Aluminio Argentino S.A.I.C.",
        "origin_name": null,
        "affected_name": "阿根廷",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 91,
        "event_key": "SE_event:southAmerica:2",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-10-19",
        "end_date": "2026-10-19",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "September 2026 季报：Brazil Aluminium 1Q FY27 权益产量 40 kt（+8%），季末全部电解槽在运行",
        "url": "https://www.south32.net/docs/default-source/exchange-releases/quarterly-report-september-2026-0x37edaf39755acccf.pdf?sfvrsn=67df574c_0",
        "org": "South32 Limited",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 90,
        "event_key": "SE_event:southAmerica:1",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-10-29",
        "end_date": "2026-10-29",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "BR",
        "jurisdiction_scope": "country",
        "title": "2026 Q3 10-Q：完成 Alumar 冶炼厂重启（268 kt Alcoa 权益），Curtailed 降至「—」（0）",
        "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm",
        "org": "Alcoa Corporation（SEC EDGAR）",
        "origin_name": null,
        "affected_name": "巴西",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 103,
        "event_key": "SE_event:southAmerica:14",
        "category": "physical_supply",
        "direction": "cut",
        "start_date": "2026-12-28",
        "end_date": "2026-12-28",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "VE",
        "jurisdiction_scope": "country",
        "title": "CVG 官网仍处改版维护（Nueva Versión en Construcción），委内瑞拉最新官方锚点采用 USGS 年鉴",
        "url": "https://www.cvg.com.ve/",
        "org": "Corporación Venezolana de Guayana（CVG）",
        "origin_name": null,
        "affected_name": "委内瑞拉",
        "realized_sum": null,
        "shock_sum": null
       }
      ]
     },
     {
      "key": "power_cost",
      "label": "泳道 3 · 电力与成本事件",
      "items": [
       {
        "id": 97,
        "event_key": "SE_event:southAmerica:8",
        "category": "power_cost",
        "direction": "neutral",
        "start_date": "2026-06-05",
        "end_date": "2026-06-05",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "AR",
        "jurisdiction_scope": "country",
        "title": "Futaleufú 水电特许权延期上限确定为 2026-12-15 或新公开招标完成孰先",
        "url": "https://cdn.aluar.com.ar/assets/uploads/EEFF_Aluar_Ejercicio_2025_2026_4_T_c41c605c28.pdf",
        "org": "Aluar Aluminio Argentino S.A.I.C.",
        "origin_name": null,
        "affected_name": "阿根廷",
        "realized_sum": null,
        "shock_sum": null
       }
      ]
     }
    ],
    "ownershipItems": [
     {
      "id": 89,
      "start_date": "2026-11-04",
      "end_date": "2026-11-04",
      "date_precision": "day",
      "title": "3T26 官方报告：液态铝产量 94 kt、平均生产成本 R$11,845/t；Chalco/Rio Tinto 股权交易仍未完成",
      "origin_country_code": null,
      "url": "https://filemanager-cdn.mziq.com/published/73a23c6c-b1fd-4abb-beba-056de474f2ec/7f897cc8-15e4-4306-899d-ea63f20ba39d"
     },
     {
      "id": 84,
      "start_date": "2026-10-15",
      "end_date": "2026-10-15",
      "date_precision": "day",
      "title": "Alcoa 收购 South32 铝价值链资产（含 Alumar 电解 40% 权益，不含 Mozal）：股东已批准，待交割",
      "origin_country_code": null,
      "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm"
     },
     {
      "id": 92,
      "start_date": "2026-10-15",
      "end_date": "2026-10-15",
      "date_precision": "day",
      "title": "South32 股东大会批准向 Alcoa 出售铝价值链资产（不含 Mozal）",
      "origin_country_code": null,
      "url": "https://www.south32.net/news-media/latest-news/quarterly-report-september-2026"
     },
     {
      "id": 96,
      "start_date": "2026-07-20",
      "end_date": "2026-07-20",
      "date_precision": "day",
      "title": "Quarterly Report June 2026：Brazil Aluminium FY26 权益产量 144 kt，同比 +6 kt",
      "origin_country_code": null,
      "url": "https://www.south32.net/news-media/latest-news/quarterly-report-june-2026"
     },
     {
      "id": 101,
      "start_date": "2026-01-30",
      "end_date": "2026-01-30",
      "date_precision": "day",
      "title": "Rio Tinto 公告与 Chalco 组成 33%/67% 合资公司收购 Votorantim 所持 CBA 68.596% 股份",
      "origin_country_code": null,
      "url": "https://www.sec.gov/Archives/edgar/data/863064/000086306426000008/ex16d30rtchalcovotorantim2.htm"
     },
     {
      "id": 85,
      "start_date": "2026-01-29",
      "end_date": "2026-01-29",
      "date_precision": "day",
      "title": "Votorantim 拟向 Chalco（67%）与 Rio Tinto（33%）合资公司出售 CBA 68.596% 控股权",
      "origin_country_code": null,
      "url": "https://filemanager-cdn.mziq.com/published/73a23c6c-b1fd-4abb-beba-056de474f2ec/7f897cc8-15e4-4306-899d-ea63f20ba39d"
     },
     {
      "id": 102,
      "start_date": "2026-01-29",
      "end_date": "2026-01-29",
      "date_precision": "day",
      "title": "CBA 披露控股股东 Votorantim 签署股权购买协议，出售全部 68.596% 持股（修正日期）",
      "origin_country_code": null,
      "url": "https://api.mziq.com/mzfilemanager/v2/d/73a23c6c-b1fd-4abb-beba-056de474f2ec/36274b00-e274-7ec1-3525-f4424febc5f5?origin=2"
     }
    ],
    "timelineSpan": {
     "min": "2024-11-01",
     "max": "2026-12-28"
    },
    "fullSpanMax": "2026-12-28",
    "powerPrices": [],
    "powerMix": [
     {
      "power_type": "hydro",
      "n": 1
     },
     {
      "power_type": "grid",
      "n": 1
     }
    ],
    "sourceCards": [
     {
      "id": 144,
      "org": "Aluar Aluminio Argentino S.A.I.C.",
      "title": "Memoria y Estados Financieros Consolidados al 30 de junio de 2026（2025-2026 财年年报）",
      "pub_date": "2026-09-04（审计报告签署日）",
      "url": "https://cdn.aluar.com.ar/assets/uploads/EEFF_Aluar_Ejercicio_2025_2026_4_T_c41c605c28.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 7,
      "excerpts": [
       {
        "locator": "信源台账已核要点（southAmerica）",
        "quote": "p.5 LA PRODUCCIÓN — PLANTA DE PUERTO MADRYN：La utilización media de la capacidad instalada durante el ejercicio que se reseña fue del 97,9% (comparable con el 96,8% del ejercicio anterior). La producción total de aluminio líquido alcanzó las 450.677 toneladas, siendo este volumen superior en 5.350 toneladas respecto del ejercicio anterior.（西语点分千位：450,677 t，上年 445,327 t）\np.3 / p.8 风电：Etapa II – Fase IV 于 2026 年 8 月完成建设、安装与调试（finalizó durante el mes de agosto de 2026 la construcción...），56 台×6 MW＝336 MW，投资约 USD 400 millones；Con la finalización de este proyecto, se dispone de una capacidad total de generación eólica de 582 MW.（此前已运行风电 245.8 MW 见 Prospecto）\np.5 用电结构：总耗电 6.819.827 MWh，其中 Futaleufú 水电 2.946.785 MWh、自备热电 3.048.718 MWh、自有风电 824.324 MWh；p.11 可再生电力消费占 55,3%（占阿根廷全国风电装机 13%）\np.3 特许权：Futaleufú 特许权原 2025-06-15 到期，经 Resolución 231/2025、374/2025（2025-09-15）、503/2025（2025-12-11）延长至 2026-06-15 后，最终经 Resolución 130/2026（2026-06-05）延至最长 2026-12-15 inclusive（或新公开招标完成孰先，可提前 90 天终止）；购电合同随特许权延长继续执行\np.3 关税：美国（公司最大出口目的地）对铝进口持续适用 50% 关税（aranceles del 50%）"
       }
      ]
     },
     {
      "id": 45,
      "org": "Alcoa Corporation（SEC EDGAR）",
      "title": "Alcoa Corporation Form 10-Q for quarterly period ended September 30, 2026（Note C AliGroup Acquisition）",
      "pub_date": "2026-10-29",
      "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 6,
      "excerpts": [
       {
        "locator": "信源台账已核要点（southAmerica）",
        "quote": "Capacity Restarts 段：During the third quarter of 2026, the Company completed the restart of the Alumar (Brazil) smelter after the continued progress in the second quarter of 2026. The total annual capacity of the site is 268 kmt (Alcoa share).\n产能表 São Luís (Alumar) (3) Brazil：September 30, 2026 Capacity 268 / Curtailed —；June 30, 2026 Capacity 268 / Curtailed 20；September 30, 2025 Capacity 268 / Curtailed 25。脚注 (3)：In the third quarter of 2026, the Company completed the restart of its 268 kmt share of capacity at the Alumar smelter... The restart was announced in the third quarter of 2021 and production began in the second quarter of 2022.\nAliGroup Acquisition（Note C）：收购 South32 在 Worsley 86%、Hillside 100%、MRN 33%、Alumar refinery 36%、Alumar smelter 40% 权益（不含 Mozal）；S-4 已生效、2026 年 9 月完成 26 亿美元发债；On October 15, 2026, South32 shareholders approved the Transaction；对价 $3,100M 现金＋约 17M 股 Alcoa 股票（约定值约 $1,000M）＋最高 $750M 或有对价＋自 2026-10-15 起现金部分 5% 年化 ticking fee；Closing is expected in the first half of 2027, subject to... regulatory approvals"
       }
      ]
     },
     {
      "id": 42,
      "org": "美国地质调查局（USGS）",
      "title": "Mineral Commodity Summaries 2026 — Aluminum（MCS 2026 铝分册）",
      "pub_date": "2026-02-06",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 4,
      "excerpts": [
       {
        "locator": "信源台账已核要点（southAmerica）",
        "quote": "World Smelter Production and Capacity 表：Brazil Smelter production 2024 e1,100、2025e 1,200；Yearend capacity 2024 1,280、2025e 1,280（单位 thousand metric tons，即 kt）\nOther countries 产量 6,680 / 7,000 kt、年末产能 10,500 / 11,000 kt（全球余项，非南美合计）；World total (rounded) 产量 72,800 / 74,000 kt、产能 78,800 / 79,700 kt\n正文：In March, the United States imposed a 25% tariff on aluminum... By June, tariffs doubled to 50% ad valorem for most countries"
       }
      ]
     },
     {
      "id": 132,
      "org": "美国地质调查局（USGS）",
      "title": "2024 Minerals Yearbook — Venezuela（Volume III, Area Reports: International）",
      "pub_date": "2026-08",
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-venezuela.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 4,
      "excerpts": [
       {
        "locator": "信源台账已核要点（southAmerica）",
        "quote": "封面 August 2026；PRODUCTION TABLE—VENEZUELA（单位 Metric tons, gross weight）：Aluminum, primary, metal, unalloyed 2020 20,000e、2021 20,000e、2022 8,400e、2023 8,000e、2024 8,000e（即 2024 为 0.8 万吨）\nFACILITIES TABLE—VENEZUELA：Alumina Bauxilum Refinery in Puerto Ordaz 脚注 1 产能 2,000,000 t；Metal 行 Alcasa Capacity 170,000 t（Facility name 带脚注 1）、Venalum Capacity 440,000 t（Facility name 为 do. 承接上行）；表末脚注 1 = Inactive\n正文 Aluminum and Bauxite and Alumina 段：In November 2024, Bauxilum alumina refinery became nonoperational following a breakdown on the company's Calciner 102... The incident halted production of metallurgical-grade alumina used by C.V.G. Venalum for aluminum production. By the end of 2024, there was no update on the future of the company"
       }
      ]
     },
     {
      "id": 137,
      "org": "Companhia Brasileira de Alumínio（CBA）",
      "title": "Apresentação Institucional（2026-03 机构演示，4T25 版）",
      "pub_date": "2026-03-19",
      "url": "https://api.mziq.com/mzfilemanager/v2/d/73a23c6c-b1fd-4abb-beba-056de474f2ec/6cb969cb-da91-5014-4a2d-03d9871e0943?origin=2",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 3,
      "excerpts": [
       {
        "locator": "信源台账已核要点（southAmerica）",
        "quote": "p.9 Negócio Alumínio：Salas Fornos 标 430ktpa (¹)；脚注 (1) 原文 O investimento é necessário para aumentar a capacidade 376 ktpa para 430 ktpa na Salas Fornos.（当前 376 ktpa → 投资后 430 ktpa，净增 54 ktpa）\np.26 Pipeline robusto de projetos：Restart da Sala Forno 1* — Adiciona 50ktpa de capacidade na produção de alumínio líquido；脚注 * Projeto a ser executado após a conclusão do Upgrade da Sala Pasta e da Purificação do Licor\np.25 历史项目：Restart de 78 fornos Sala Fornos 3 — Adiciona 30ktpa de capacidade，明确标 Concluído em 2022"
       }
      ]
     },
     {
      "id": 138,
      "org": "Companhia Brasileira de Alumínio（CBA）",
      "title": "3T26 RESULTADOS 官方业绩发布稿（Release de Resultados）",
      "pub_date": "2026-11-04",
      "url": "https://filemanager-cdn.mziq.com/published/73a23c6c-b1fd-4abb-beba-056de474f2ec/7f897cc8-15e4-4306-899d-ea63f20ba39d",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 3,
      "excerpts": [
       {
        "locator": "信源台账已核要点（southAmerica）",
        "quote": "p.2 日期 São Paulo, 04 de novembro de 2026；p.3 摘要：...produção de alumínio líquido de 94 mil toneladas e custo médio de produção de R$11.845/t\nCapital Market 段：截至 30/09/2026 CBAV3 收 R$11.23；按 2026-01-29 Material Fact 向 Chalco 与 Rio Tinto 出售 68.596% 股权（参考价 R$10.50/股），As of the date of this report, the transaction had not yet been completed.（葡萄牙语：Até a data de emissão desse relatório, a operação não havia sido concluída.）"
       }
      ]
     },
     {
      "id": 142,
      "org": "South32 Limited",
      "title": "Quarterly Report — September 2026（PDF）",
      "pub_date": "2026-10-19",
      "url": "https://www.south32.net/docs/default-source/exchange-releases/quarterly-report-september-2026-0x37edaf39755acccf.pdf?sfvrsn=67df574c_0",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 3,
      "excerpts": [
       {
        "locator": "信源台账已核要点（southAmerica）",
        "quote": "p.5 BRAZIL ALUMINIUM (40% SHARE, NON-OPERATED)：1Q27 Aluminium production 40 kt（1Q26 37 kt，+8%）；Brazil Aluminium saleable production increased by 8% (or 3kt) to 40kt in the September 2026 quarter, as the smelter ramped-up, with all pots in operation by the end of the quarter. FY27 production guidance remains unchanged at 140kt.\nProduction summary：Brazil Aluminium (non-operated) 4Q26 37 / 1Q27 40 / FY27e 140 kt\np.2 Corporate update：On 15 October 2026, South32 shareholders approved the sale of our aluminium value chain assets to Alcoa Corporation (the Transaction) at our Annual General Meeting. The Transaction is expected to complete in the June 2027 half year, subject to satisfaction or waiver of remaining conditions precedent."
       }
      ]
     },
     {
      "id": 53,
      "org": "Norsk Hydro ASA（公司官网年报）",
      "title": "Integrated Annual Report 2025（p.302 Production capacity: Hydro Aluminium Metal 附表）",
      "pub_date": "2026（2025 财年年报）",
      "url": "https://www.hydro.com/globalassets/06-investors/reports-and-presentations/annual-report/ar-2025/integrated-annual-report-2025.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（southAmerica）",
        "quote": "Production capacity Hydro Aluminium Metal 附表（PDF p.302）Albras Brazil 行：Electrolysis capacity 466 kmt (100% basis)、Casthouse 460 kmt；Primary aluminium production 448 kmt、Casthouse production 370 kmt\nHydro 持 Albras 51% 股份，产量与财务全额合并（fully consolidated）；长期可再生电力为其巴西运营基础"
       }
      ]
     },
     {
      "id": 131,
      "org": "美国地质调查局（USGS）",
      "title": "2024 Minerals Yearbook — Brazil（Volume III, Area Reports: International）",
      "pub_date": "2026-08",
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-brazil.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（southAmerica）",
        "quote": "封面 U.S. Geological Survey / August 2026；Suggested citation 注明 Minerals yearbook 2024, volume III（DOI 10.5066/P1KEQASH）\nPRODUCTION TABLE—BRAZIL（Metric tons, gross weight）：Aluminum, primary, metal 2020 685,100；2021 771,700；2022 810,900；2023 1,021,700；2024 1,100,000e\nFACILITIES TABLE—BRAZIL（Metal 行）：Albras Barcarena smelter 460,000e t；Alcoa-South32 JV Sao Luis (Alumar) smelter 447,000e t；CBA Alumínio City smelter 440,000e t"
       }
      ]
     },
     {
      "id": 133,
      "org": "Rio Tinto（SEC Form 6-K Exhibit 99.16）",
      "title": "Media Release: Rio Tinto strengthens its global low-carbon aluminium footprint through joint acquisition with Chalco of Votorantim's interest in CBA",
      "pub_date": "2026-01-30",
      "url": "https://www.sec.gov/Archives/edgar/data/863064/000086306426000008/ex16d30rtchalcovotorantim2.htm",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（southAmerica）",
        "quote": "Rio Tinto 与 Chalco 签署最终协议，通过 33% Rio Tinto / 67% Chalco 持有的合资公司收购 Votorantim 持有的 CBA 68.596% 控股权\n现金对价 R$10.50/股（较 20 日 VWAP R$8.67 溢价约 21.2%），对应 Votorantim 股权价值约 $902.6M（Rio Tinto 份额约 $297.8M）；交割后触发剩余股份强制要约（OPA）\nCBA 背景：1.6 GW 可再生发电资产组合（21 座水电厂及风电场）、铝业务 100% 可再生电力、Alumínio Complex 含 0.8 Mt 氧化铝精炼产能与约 0.4 Mt 铝冶炼产能"
       }
      ]
     },
     {
      "id": 134,
      "org": "Norsk Hydro ASA",
      "title": "官方新闻稿：Integrated Annual Report 2025: Increasing resilience to reach 2030 ambitions",
      "pub_date": "2026-02-13",
      "url": "https://www.hydro.com/en/global/media/news/2026/integrated-annual-report-2025-increasing-resilience-to-reach-2030-ambitions/",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（southAmerica）",
        "quote": "页面明确标注 Published: February 13, 2026；Annual Report 2025 官方发布入口"
       }
      ]
     },
     {
      "id": 136,
      "org": "Companhia Brasileira de Alumínio（CBA）",
      "title": "Material Fact（Fato Relevante）：控股股东 Votorantim 签署 SPA 出售 68.596% CBA 股权",
      "pub_date": "2026-01-29",
      "url": "https://api.mziq.com/mzfilemanager/v2/d/73a23c6c-b1fd-4abb-beba-056de474f2ec/36274b00-e274-7ec1-3525-f4424febc5f5?origin=2",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（southAmerica）",
        "quote": "São Paulo, 29 de janeiro de 2026：Votorantim 签署 SPA 向 Chalco 与 Rio Tinto 出售 446.606.615 股，占总股本与表决权的 68.596%\n交割先决条件：CADE、中国/德国/韩国/乌拉圭反垄断机构批准，以及 ANEEL、CCEE 等监管批准；交割后买方有义务进行 OPA 公开要约（拟同步寻求退市要约）"
       }
      ]
     },
     {
      "id": 140,
      "org": "South32 Limited",
      "title": "South32 Quarterly Report — June 2026（2026 年 6 月季度报告 PDF）",
      "pub_date": "2026-07-20",
      "url": "https://www.south32.net/docs/default-source/all-financial-results/quarterly-report---june-2026.pdf?sfvrsn=af822f49_3",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（southAmerica）",
        "quote": "p.7 BRAZIL ALUMINIUM (40% SHARE, NON-OPERATED)：Brazil Aluminium saleable production increased by 4% (or 6kt) to 144kt in FY26, exceeding revised guidance by 7%, as the smelter continued to ramp-up all three potlines.\np.12 Approved for release to the market ... 20 July 2026；1 July 2026 公告出售铝价值链资产（excluding Mozal Aluminium）隐含 EV 最高 US$5.6B"
       }
      ]
     },
     {
      "id": 141,
      "org": "South32 Limited",
      "title": "Quarterly Report June 2026 官方新闻发布页",
      "pub_date": "2026-07-20",
      "url": "https://www.south32.net/news-media/latest-news/quarterly-report-june-2026",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（southAmerica）",
        "quote": "发布日期 2026-07-20，提供 June 2026 Quarterly Report PDF 官方下载链接"
       }
      ]
     },
     {
      "id": 143,
      "org": "South32 Limited",
      "title": "Quarterly Report: September 2026 官方新闻发布页",
      "pub_date": "2026-10-19",
      "url": "https://www.south32.net/news-media/latest-news/quarterly-report-september-2026",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（southAmerica）",
        "quote": "On 15 October, South32 shareholders approved the sale of our aluminium value chain assets to Alcoa.\nThe transaction remains on track for completion in the June 2027 half year, subject to relevant regulatory approvals"
       }
      ]
     },
     {
      "id": 147,
      "org": "Corporación Venezolana de Guayana（CVG）",
      "title": "CVG 官方网站（改版维护状态留痕）",
      "pub_date": "2026-12-28 核读",
      "url": "https://www.cvg.com.ve/",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（southAmerica）",
        "quote": "页面显示 Nueva Versión en Construcción（新版建设中），未提供 Venalum / Alcasa 2025/2026 可核验的产能或产量公告链接"
       }
      ]
     }
    ]
   }
  },
  "africa": {
   "name": "非洲",
   "iaiCol": "Africa",
   "metricId": "os.supply.output.africa",
   "lead": "按 IAI「Africa」列覆盖的喀麦隆、埃及、加纳、莫桑比克、尼日利亚、南非六国整合原铝产能与产量。全部数值取自 IAI 官方 CSV、USGS（MCS 与 2024 矿产年鉴分国卷）、SEC 法定文件（Alcoa 10-Q）及 South32、Egyptalum、加纳 GIADEC 官方公告；2026 年非洲供给最大冲击为 Mozal 自 3 月 15 日起停产维护保养（莫桑比克 58.0 万吨/年设施产能全部退出当期产出）。本地不留大体积原件，全部可点原文链接核对（复核修订日 2026-12-28）。",
   "capChartNote": "注：柱长为各国 100% 设施/名义产能（万吨/年）。南非 72.0 与埃及 32.0 处正常运营；莫桑比克 58.0（Mozal）自 2026-03-15 起整厂停产维护保养；加纳 20.0 与喀麦隆 10.0 仍低负荷运行但官方未披露精确在产吨数，由图例中的「低负荷运行」统一色块表示（不硬拆在产吨数）；尼日利亚因 USGS 年鉴未列铝产能/产量且无一手精确锚点只列定性表行、不画柱。",
   "monthlyNote": "月份（2025 年各月 → 2026 年各月；来源：IAI 官方月度导出）",
   "kpis": [
    {
     "label": "IAI Africa 产量（2026 年 1—11 月）",
     "value": "107.8",
     "unit": "万吨",
     "sub": "同比 -27.1%（上年同期 147.8 万吨）；2025 全年 161.5 万吨；2026-11 单月 8.6 万吨，约为 1 月的 65.2%",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/"
    },
    {
     "label": "南非 Hillside 在产产能（100%）",
     "value": "72.0",
     "unit": "万吨/年",
     "sub": "South32 官网 solid metal capacity 720 kt/年；FY26 产量 71.7 万吨（717 kt），受电网限电影响仍接近满产",
     "url": "https://www.south32.net/what-we-do/our-locations/southern-africa"
    },
    {
     "label": "莫桑比克 Mozal（已停产维护保养）",
     "value": "58.0",
     "unit": "万吨/年",
     "sub": "USGS 年鉴设施 58.0（公司 AGM 备忘录同列约 580 kt 铭牌）；因 2026 年 3 月后电力未达成可负担续约于 3-15 停产",
     "url": "https://www.south32.net/docs/default-source/exchange-releases/mozal-aluminium-placed-on-care-and-maintenance-0x8ed442965ecaad1c.pdf?sfvrsn=2528f830_0"
    },
    {
     "label": "埃及 Egyptalum 产能 / 加纳 VALCO 设计产能",
     "value": "32.0 / 20.0",
     "unit": "万吨/年",
     "sub": "Egyptalum 官网 32.0 万吨/年（USGS 年鉴同值）；VALCO 设计 20.0，活跃槽由 2025 年 127 台降至 2026-08 约 90 台（GIADEC）",
     "url": "https://www.egyptalum.com.eg/"
    }
   ],
   "monthly": [
    {
     "period": "2025-01",
     "v": 13.5,
     "yoy": 6.3
    },
    {
     "period": "2025-02",
     "v": 12.3,
     "yoy": 0.8
    },
    {
     "period": "2025-03",
     "v": 13.6,
     "yoy": 6.2
    },
    {
     "period": "2025-04",
     "v": 13.4,
     "yoy": 7.2
    },
    {
     "period": "2025-05",
     "v": 13.9,
     "yoy": 6.1
    },
    {
     "period": "2025-06",
     "v": 13.4,
     "yoy": 3.9
    },
    {
     "period": "2025-07",
     "v": 13.5,
     "yoy": 1.5
    },
    {
     "period": "2025-08",
     "v": 13.9,
     "yoy": 0.7
    },
    {
     "period": "2025-09",
     "v": 13.4,
     "yoy": 0.0
    },
    {
     "period": "2025-10",
     "v": 13.6,
     "yoy": -0.7
    },
    {
     "period": "2025-11",
     "v": 13.3,
     "yoy": -0.7
    },
    {
     "period": "2025-12",
     "v": 13.7,
     "yoy": -0.7
    },
    {
     "period": "2026-01",
     "v": 13.2,
     "yoy": -2.2
    },
    {
     "period": "2026-02",
     "v": 11.6,
     "yoy": -5.7
    },
    {
     "period": "2026-03",
     "v": 11.2,
     "yoy": -17.6
    },
    {
     "period": "2026-04",
     "v": 9.0,
     "yoy": -32.8
    },
    {
     "period": "2026-05",
     "v": 9.3,
     "yoy": -33.1
    },
    {
     "period": "2026-06",
     "v": 9.2,
     "yoy": -31.3
    },
    {
     "period": "2026-07",
     "v": 9.3,
     "yoy": -31.1
    },
    {
     "period": "2026-08",
     "v": 9.1,
     "yoy": -34.5
    },
    {
     "period": "2026-09",
     "v": 8.6,
     "yoy": -35.8
    },
    {
     "period": "2026-10",
     "v": 8.7,
     "yoy": -36.0
    },
    {
     "period": "2026-11",
     "v": 8.6,
     "yoy": -35.3
    }
   ],
   "usgsCompare": [],
   "usgsNa": "USGS MCS 2026 未单列非洲国家；年鉴官方产量见下方口径框",
   "planBars": [],
   "planLegend": [],
   "progressBars": [
    {
     "label": "Hillside 产量/产能",
     "short": "Hillside FY26 产量÷铭牌产能",
     "v": 99.6,
     "period": "FY26（2025-07—2026-06）",
     "tag": "本库自算",
     "color": "#0d9488",
     "legend": "Hillside · FY26 717/720 kt 产量÷产能（本库自算）",
     "origin": "tool",
     "note": "South32 June 2026 季报 p.8/p.11：Hillside Aluminium（100% 厂级）FY26 可销售产量 717 kt、FY27 产量指引 720 kt（公司官网列 solid metal capacity 720 kt/年）；本库按 717÷720 = 99.6% 自算（South32 表内达成率四舍五入显示 100%）。季报注明尽管受限电（load-shedding）影响仍持续测试最大技术产能，非官方开工率调查。",
     "org": "South32（季报披露产量产能，比例为本库计算）",
     "url": "https://www.south32.net/docs/default-source/all-financial-results/quarterly-report---june-2026.pdf?sfvrsn=af822f49_3"
    },
    {
     "label": "Mozal 指引达成率",
     "short": "Mozal FY26 产量指引达成率（63.7% 权益）",
     "v": 103.0,
     "period": "FY26（截至 2026-03）",
     "tag": "官方披露",
     "color": "#0284c7",
     "legend": "Mozal · FY26 63.7% 权益产量指引达成率（官方 103%）",
     "note": "South32 June 2026 季报 p.1 官方披露：Mozal Aluminium（63.7% 股东权益口径）FY26 产量 248 kt，FY26e 指引 240 kt，达成率 103%；脚注 (b) 与 p.8 明确该指引对应截至 2026 年 3 月转入 care and maintenance 的期间。这是权益口径的「产量÷指引」达成率，不是开工率，也不代表 3 月后仍在生产。",
     "org": "South32 Limited（季报官方披露比例）",
     "url": "https://www.south32.net/docs/default-source/all-financial-results/quarterly-report---june-2026.pdf?sfvrsn=af822f49_3"
    },
    {
     "label": "VALCO 产量/产能",
     "short": "VALCO 2024 USGS 估计产量÷估计产能",
     "v": 7.0,
     "period": "2024（USGS 年鉴）",
     "tag": "本库自算",
     "color": "#d97706",
     "legend": "VALCO · 2024 产量÷产能（USGS e 值自算）",
     "origin": "tool",
     "note": "本库按 USGS 2024 加纳矿产年鉴同卷自算：2024 原铝产量 14,000e t（1.4 万吨，e 估计）÷ 设施表 VALCO 产能 200,000e t（20.0 万吨，e 估计）= 7.0%。另加纳国资公司 GIADEC 2026-08-21 公告披露活跃电解槽由 2025 年 127 台降至 2026-08 约 90 台（槽台数时点口径），与 2024 全年产量比值定义不同，仅并列说明 VALCO 长期低负荷。",
     "org": "USGS 加纳矿产年鉴（数值源自 USGS，比例为本库计算）",
     "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-ghana.pdf"
    }
   ],
   "texts": {
    "sec1Title": "现有产能 · 按国家整合",
    "sec1Lead": "非洲原铝产能集中在南非、莫桑比克、埃及、加纳、喀麦隆五国。按 100% 设施/名义产能整合：南非 72.0、埃及 32.0 正常运行；莫桑比克 58.0（Mozal）因 2026 年 3 月电力续约失败整厂转入维护保养（停产段）；加纳 20.0 与喀麦隆 10.0 仍在低负荷产出但官方未给精确在产吨数，不作硬拆分；尼日利亚保留官方数据缺口定性行不画柱。",
    "capChartTitle": "非洲主要产铝国现有原铝产能结构（万吨/年，100% 口径）",
    "capChartSub": "南非 72.0 + 埃及 32.0 正常在产｜莫桑比克 58.0 停产维护保养｜加纳 20.0 与喀麦隆 10.0 低负荷未精确拆分（各段含义见图例色块）",
    "sec2Lead": "左图为 IAI 官方 Africa 列 2025-01 至 2026-11 月度产量与同比（与库内 v_os_iai_monthly 同源）；右图为 USGS MCS 2026 同表国家年末产能与 2025e 产量对照（单列情况与口径见下方说明）。",
    "monthlyTitle": "IAI 非洲原铝月度产量与同比（2025-01—2026-11）",
    "monthlySub": "柱：月产量（万吨，左轴）；折线：当月同比（%，右轴）；最新 2026-11 为 8.6 万吨（同比 -35.3%）",
    "usgsTitle": "USGS MCS 2026 对照说明（MCS 未单列非洲国家）",
    "usgsSub": "USGS MCS 全球表只列约 12 个主要产铝国（无非洲国家），非洲全部进入全球余项 Other countries（全球口径非非洲合计），故本槽位不画误导性柱状图",
    "sec3Title": "产能规划与影响、运行比例与事件时间线",
    "sec3Lead": "非洲当前免费公开一手渠道中，尚无已核准动工且有官方净新增吨数的原铝扩建项目（Mozal 无官方复产时间表、VALCO 属恢复既有铭牌负荷），故左图不画假柱、指引与项目详情见下方核对表；右图并列三个不同口径的运行/达成比例（不可平均）。",
    "planTitle": "未来规划与复产项目（暂无官方净新增吨数可画柱）",
    "planSub": "无已核准净新增电解产能吨数的官方项目：VALCO 属既有 20.0 万吨设计产能的负荷恢复引资谈判，Mozal 为停产维护且恢复时间未定，详情见下方折叠表与影响表",
    "powerTitle": "运行与产量达成比例对照（口径不同）",
    "powerSub": "Hillside FY26 产量÷铭牌产能 99.6%｜Mozal FY26 产量指引达成率（63.7% 权益） 103%｜VALCO 2024 USGS 估计产量÷估计产能 7%（各条统计定义不同，不可平均）"
   },
   "boxTitles": {
    "capCaliber": "现有产能口径要点（国家设施产能、停产状态与官方缺口）",
    "outCaliber": "产量口径要点（IAI 自然年、公司财年权益与 USGS 年鉴对比）",
    "usgsCaliber": "为什么引用 USGS？为什么 MCS 未单列非洲？2025e 与年鉴 e 是什么？",
    "planCaliber": "规划图空态与未来产量指引口径要点",
    "powerCaliber": "运行比例定义差异与非洲电力成本/电力保障要点"
   },
   "capSegments": [
    {
     "k": "capRun",
     "color": "#0d9488",
     "label": "正常运营 / 在产设施产能"
    },
    {
     "k": "capIdle",
     "color": "#d97706",
     "label": "整厂停产维护保养产能（当前不产铝）"
    }
   ],
   "capUnsplitLabel": "低负荷运行（官方未披露精确在产吨数）",
   "capAxisNote": "原铝设施 / 名义产能（万吨/年，100% 口径；低负荷未精确拆分部分用图例中对应色块表示，尼日利亚无锚点不画柱）",
   "planAxisNote": "暂无可量化净新增吨数的已核准原铝扩建柱；项目状态与指引见折叠核对表及下方影响表",
   "progressAxisNote": "单位：%（产能利用比值、权益指引达成率定义与期间均不同，不可平均）",
   "capPolicyNoteText": "加总说明：数字列只填纯数字（单位万吨/年，负数为减少/停产方向、正数为新增方向），可直接复制到 Excel 求和。「已执行停产维护保养」「股权与控制权变更」「长期电力与产业现代化」物理含义互斥，底部只对每组非空数字给组内小计，无数值组显示「—」而不写 0，不提供跨组混合净合计。Mozal −58.0 为其 100% 设施产能因整厂停产维护退出当期供给的规模；历史早已停产的 Bayside 不填假设吨数（官方披露 2014 年已停炼）。SQL 复核：SELECT period_type, COUNT(value) AS n_val, SUM(value) AS sum_wt FROM datapoint WHERE metric_id='os.supply.region.capImpact' AND caliber LIKE '[reg:africa]%' GROUP BY period_type;",
   "capByCountry": true,
   "routeTitle": "可追溯方式说明（链接追溯模式）",
   "route": [
    "本地不保留大体积 PDF / HTML 原件；每条数据均附官方原始链接（IAI、USGS PDF、SEC EDGAR HTML、South32 官网 PDF/网页、Egyptalum、加纳 GIADEC 官网），点击即可在线打开核对。",
    "本区全部链接均为 tier=primary，且剔除了 Hy 初稿中带人工点击声明门且 slug 异常的 LSE 新闻页链接（统一换成 South32 官网季报 PDF、官网季报新闻页与 SEC 10-Q 直达链接）。券商、SMM/AlCircle 等媒体与咨询转引只作线索，不落可用数值。",
    "本地台账与原文摘录位置：data/raw/africa/source_register.json 与 verified_web_excerpts.md（小型文本），与 regions.js 本页引用的 URL 严格一一对应。",
    "复核修订重点：补画 Mozal 58.0 停产柱与加纳、喀麦隆低负荷产能柱（Hy 只画了南非、埃及两国）；补入 USGS 2024 矿产年鉴五国 2024 官方产量；把误放在实际产量表的 Hillside FY27 指引 72.0 移入计划产量表；更新 Alcoa–South32 交易状态为 2026-10-15 股东已批准；清理页面真显示的「IAI 欧洲可比/欧洲电价」标题与静态图例残留。"
   ],
   "planOutNote": "登记一条公司官方单厂产量指引供跟踪——South32 对 Hillside Aluminium（100% 厂级口径）的 FY2027（2026-07—2027-06）产量指引为 720 kt（72.0 万吨）。这是单厂财年产量展望而非非洲区域产量预测，且公司注明指引不假设限电影响（does not assume any load-shedding impact），不计入实际产量指标。",
   "capCaliber": [
    "IAI Africa 覆盖边界与六国差异：IAI 官网 Includes 表原文为「Cameroon, Egypt (12/1975-Present), Ghana, Mozambique (7/2000-Present), Nigeria (10/1997-Present), South Africa」——六国均在报告列内且不带 （未报告估计）标记。但 IAI 官方说明公司数据只按区域合计呈现、不单列国别产量，且免费序列不提供产能；因此分国产能与产量需靠 USGS 矿产年鉴和公司披露补位。",
    "南非 72.0 万吨/年（全部正常运营）：South32 官网 Southern Africa 页明确 Hillside Aluminium 由 South32 100% 拥有运营，「solid metal production capacity of 720kt per year」，并称其为南半球最大铝冶炼厂；South32 June 2026 季报确认 FY26 产量 717 kt（100% 口径）接近满产。Bayside 冶炼厂早已于 2014 年停止冶炼（South32 2026-09-10 AGM 交易说明备忘录 Annexure B 原文：Smelting operations at the Bayside smelter ceased in 2014；其下游铸造厂 Bayside casthouse 已于 2015 售予 Isizinda，由 Hillside 供液态铝），故南非当前电解产能只有 Hillside。交叉参考：USGS 2024 南非矿产年鉴设施表（p.24）列 Hillside smelter 产能 726,000 t（72.6 万吨），与公司官网当前 72.0 差 0.6 万吨（技术运行/口径差异），本图主柱采用公司当前 72.0，产量另列 USGS 2024 精确值 72.3。",
    "埃及 32.0 万吨/年（正常运营）：Egyptalum 官网载 Nag Hammadi 厂现有 12 个车间（wards）、共 552 台电解槽，年产 320 thousand tons（32.0 万吨，2010-04 完成预焙槽改造后达到 320,000 吨/年）；USGS 2024 埃及矿产年鉴设施表（p.8）列「Primary, metal」Egyptalum Smelter at Nag Hammadi 产能 320,000 t（不带 e 的设施值，HCMI 持股 92.04%）。注意同厂设施表另有一行「Secondary, metal」30,000 t（再生金属）以及 USGS 产量表中的 Aluminum, secondary 100,000e t，均属再生铝，绝不混入原铝。USGS 2024 原铝产量估计为 300,000e t（30.0 万吨，e 估计，约为 32.0 产能的 93.8%），计入正常运营段。",
    "莫桑比克 58.0 万吨/年（整厂停产维护保养，全部计入非正常运行段）：产能锚点为 USGS 2024 莫桑比克矿产年鉴设施表（p.7）Mozal smelter 580,000 t（58.0 万吨，不带 e），同时 South32 2026-09-10 AGM 交易说明备忘录「Mozal Aluminium Asset Summary」亦载「nameplate capacity of approximately 580kt per annum (100% basis)」，两源完全一致！状态证据：South32 官网 Southern Africa 页原文「Mozal Aluminium was placed on care and maintenance in March 2026... This means the smelter has been shut down and not currently producing aluminium」；South32 2026-03-16 公告确认 2026-03-15 起转入维护保养，因未能在 2026 年 3 月电力协议到期后获得充足且可负担的电力供应（2026-03-16 公告另给出一次性停产维护成本约 US$60M、后续每年维护保养费约 US$5M，均 100% 口径）。股权为 South32 63.7%、南非 IDC 32.4%、莫桑比克政府 3.9%（South32 公告与 AGM 备忘录一致，合计 100%；本柱按 100% 设施口径）。",
    "加纳 20.0 万吨/年与喀麦隆 10.0 万吨/年（仍产出但低负荷，在产吨数未精确拆分）：① 加纳 VALCO（加纳政府 100%）：加纳国资铝业公司 GIADEC 官方公告（2026-08-21）载 Tema 厂设计运行 200 多台电解槽、产能 200,000 tonnes per annum（20.0 万吨/年），活跃槽由 2025 年 127 台降至 2026-08 约 90 台（受设备老化、电力与供应链约束）；USGS 2024 加纳年鉴设施表亦列 VALCO 200,000e t（e 估计值），2024 产量估计仅 14,000e t。由于官方给的是槽台数而非在产产能吨数，本页不自行用槽比硬算在产吨数，而交由图例中的「低负荷运行（官方未披露精确在产吨数）」色块整体表示。② 喀麦隆 Alucam（Edéa）：USGS 2024 喀麦隆年鉴设施表（p.6）列 ALUCAM-Socatral Joint Venture 的 Smelter at Edea 产能 100,000 t（10.0 万吨，设施表商品名标 Aluminum, metal），产量表（p.5）列 Aluminum, primary, metal 2024 产量 28,600 t（报告值，非 e；2020–2023 为 47,500 / 36,500 / 45,700 / 47,200 t），说明产量较往年约 4.7 万吨明显下滑、负荷偏低，同样不硬拆在产吨数。两国的剩余未拆分部分由渲染器自动生成统一图例色块，图例与柱色一一对应。",
    "尼日利亚不画柱的官方数据缺口解释：USGS《2024 Minerals Yearbook: Nigeria》（2026-08 出版，7.5 页级短卷，产量表注数据收录截至 2026-03-19）通篇无铝冶炼条目——PRODUCTION TABLE 无 Aluminum, primary 行，FACILITIES TABLE 也无原铝产能行（已全文检索 aluminum/aluminium/ALSCON 核实为 0）。虽然 IAI Includes 文字清单含 Nigeria（10/1997–Present，说明 IAI 有企业向 IAI 报告并并入 Africa 合计），但 IAI 不单列尼日利亚产量，而媒体常引的 ALSCON 铭牌数字未能在当前可核的 USGS 年鉴或 SEC/政府一手文件中确认，故本页遵循纪律保留 Nigeria 定性表行（builtNum 为空）、不画柱也不填产量数。"
   ],
   "outCaliber": [
    "IAI 官方月度序列（Africa 列）由 SQL 规则视图直接供给：Africa 液态原铝，单位 kt ÷10 换算万吨。2025 全年 161.5 万吨（2024 全年 157.6 万吨，同比 +2.5%）；2026 年 1—11 月累计 107.8 万吨，上年同期 147.8 万吨，同比 -27.06%；2026-11 单月 8.6 万吨，当月同比 -35.30%。与海外总览页及库内 v_os_iai_* 视图同一序列。",
    "公司产量严格区分财年、权益与厂级口径：① Hillside 为 100% 厂级财年口径，FY26（2025-07—2026-06）可销售产量 71.7 万吨（717 kt，South32 June 2026 季报 p.8/p.11；FY25 为 718 kt）；② Mozal 表中 24.8 万吨（248 kt）是 South32 63.7% 股东权益口径且对应 FY26 截至 2026-03 停产的期间（FY25 同期 355 kt＝35.5 万吨，South32 季报 p.1 表头 South32 share 列示 248 vs FY25 355）——两者一个厂级、一个权益，绝不能直接相加后当作非洲总供给，也不与自然年 IAI 相加。USGS 2024 年鉴中 Mozal 100% 全国原铝产量为 51.18 万吨（见下条），可与 63.7% 权益口径对照理解。",
    "USGS 2024 矿产年鉴补齐五国 2024 官方产量（pkey 均为 2024、ptype 标年度(USGS年鉴)，只进本表一次、不进右图 usgsCompare 以免被误标为 2025e）：南非 72.3 万吨（723,000 t，报告值，正文确认 Hillside 2024 产 723,000 t vs 2023 716,000 t）、莫桑比克 51.18 万吨（511,800 t，报告值；2023 为 516,500 t）、埃及 30.0 万吨（300,000e t，e 估计；2023 为 320,000e）、加纳 1.4 万吨（14,000e t，e 估计；2023 为 42,000e）、喀麦隆 2.86 万吨（28,600 t，报告值）。五国相加 = 157.74 万吨，与 IAI Africa 2024 全年 157.6 万吨（1,576 kt）仅差 0.14 万吨（约 0.09%）——说明 USGS 五国已覆盖 IAI 非洲报告产量主体，细微差额来自估计值舍入与统计时点差异，交叉验证高度一致。",
    "2024 年基准与 2026 年现状的差异必须分开读：2024 年五国合计约 157.6—157.74 万吨时 Mozal 仍在生产（USGS 2024 莫桑比克产量 51.18 万吨/年，月均约 4.3 万吨）；而 2026 年 3 月 15 日 Mozal 停产后，IAI 非洲月产量从 2025 年/2026 年初的约 11.6—13.5 万吨平台跌到 8.6—9.3 万吨平台（11 月同比 −35.3%）。因此看当前有效供给应以 IAI 2026 月度序列（11.2→9.0 万吨断崖）为准，不能拿 2024 年总产量代表 2026 年产能状态。"
   ],
   "usgsCaliber": [
    "为什么引用 USGS（美国地质调查局）：USGS National Minerals Information Center 的 MCS 与 Minerals Yearbook 是美国政府免费公开的官方矿产统计。在非洲页，IAI 免费数据只有「Africa」一个区域月度合计，USGS 2024 矿产年鉴的分国卷（南非、莫桑比克、埃及、加纳、喀麦隆）提供了免费的官方分国原铝产量与设施产能，是本页补齐非洲分国锚点的核心来源。",
    "右图为什么留空并写说明，而不画柱状图：USGS《Mineral Commodity Summaries 2026》（2026-02-06 发布）全球冶炼产量与产能表只单列中国、印度、俄罗斯、加拿大、阿联酋、巴林、澳大利亚、挪威、美国、冰岛、马来西亚等约 12 个主要国家（按全球排名取舍），没有任何一个非洲国家单独列出，全部并入 Other countries。Other countries（2024 产量 6,680 kt、2025e 7,000 kt；年末产能 10,500 / 11,000 kt）是全世界未单列国家的总余项（含亚洲、中东其他国家、拉美、欧洲小国等），绝不能当成非洲合计画柱。因此右图位置用一行说明解释原因，并把 USGS 2024 矿产年鉴的五国官方产量放在下方口径框与核对表中展示。",
    "2025e 与年鉴 e 的含义：MCS 的「2025e」中 e = Estimated（估计值）——MCS 2026 于 2026 年 2 月出版，2025 年虽已结束，但全球企业最终年报与产能盘点尚未汇编完毕，USGS 先给官方估计值并在后续版本修订。同理矿产年鉴中带 e 的数字（埃及产量 300,000e t、加纳产量 14,000e t 与 VALCO 产能 200,000e t）都是 USGS 估计值，且 USGS 规定估计值按不超过三位有效数字舍入；不带 e 的（南非 723,000、莫桑比克 511,800、喀麦隆 28,600）则为报告值（表注 All data are reported unless otherwise noted）。",
    "矿产年鉴的出版时间与数据截止日：USGS《2024 Minerals Yearbook》Volume III 非洲各国卷封面统一标注 2026 年 8 月出版（Reston, Virginia: 2026），各卷表注「数据收录截至」日期不同（如埃及 2026-01-22、加纳 2026-01-15、莫桑比克 2026-03-04、南非 2026-04-27、喀麦隆 2025-08-25、尼日利亚 2026-03-19）。它们描述的是 2024 年产量与设施状况，因此本页明确标注为 2024 锚点，与 2026 年公司季报/月度 IAI 分开解读。"
   ],
   "planCaliber": [
    "为什么规划图左图画空态文字而不画柱：本页只画有一手官方依据、且吨数明确对应「未来净新增/未计入当前产能」的原铝产能项目。经核查，① Mozal 自 2026-03-15 起处于 care and maintenance（停产维护保养），South32 官方仅表示正在积极考虑剥离（divestment under active consideration），没有公布复产时间表或复产投资决议，不能把停产前的 58.0 万吨产能当成「未来规划复产产能」画柱加总；② 加纳 VALCO 官方引资目标是恢复既有 20.0 万吨设计铭牌的运行负荷（现代化改造而非新建超出 20.0 的铭牌产能），且截至 GIADEC 2026-08-21 公告仍处成立政府投资谈判组阶段、未签最终投资协议，属于既有产能的负荷恢复；③ Egyptalum 官网表达争取投资者现代化技改的意愿，但未披露经批准的新增电解吨数；Alucam 亦无官方新增原铝吨数公告。因此 `planBars` 保持为空，图下自动提示「规划项目见下方折叠核对表」，并在 `planCap` 以定性行（addNum 空、不产数值假柱）登记上述两项官方动态。",
    "Hillside FY27 产量指引为什么放在「计划产量」表而不是「现有产量」表：South32 对 Hillside Aluminium 的 FY2027 指引为 720 kt（72.0 万吨，South32 June 2026 季报 p.8：FY27 production guidance remains unchanged at 720kt），属于公司对未来财年的产量指引（forecast），不是已发生的实际产量。Hy 初稿把它与 IAI 2025 实际产量、Hillside FY26 实际产量同放在 `curOut` 中，会落入同一个 `output` 产量指标污染实际产量序列；本次移入 `planOut`（落库为 `qualitative` 计划产量/指引说明类），并注明其「不假设限电影响」的前提（季报脚注 7：Production guidance ... does not assume any load-shedding impact on production）。",
    "影响表分组加总规则：只有「已执行停产维护保养」组有精确官方对应产能吨数（Mozal 58.0 万吨/年，本行 capNum 记 −58，组小计 −58）；Alcoa 收购 South32 铝资产（含 Hillside）与 Mozal 处置考量属股权/控制权层面变化，原铝物理产能不因股东过户而增减，记在「股权与控制权变更」组并全部记「—」（组小计 —）；Hillside–Eskom 长期电力与加纳 VALCO 引资技改属电力保障与产业现代化背景，官方未公告净产能吨数变动，记「—」（组小计 —）。不提供跨组净合计（−58 与 0 相加等做法均无意义）。"
   ],
   "powerCaliber": [
    "右图三条比例不可横向排名或平均：① Hillside 99.6% 为本库自算的 FY2026 自然产出与名义产能比值（717÷720 kt，100% 厂级、财年 2025-07—2026-06，origin=tool）；② Mozal 103% 为 South32 官方直接披露的 FY26 63.7% 权益「实际产量÷产量指引」达成率（248÷240 kt，期间截至 2026-03 转保养，非开工率）；③ VALCO 7.0% 为本库按 USGS 2024 年鉴两个带 e 估计值自算的年度产量÷产能比（1.4÷20.0 万吨，自然年 2024，origin=tool）。三者一个是满产厂利用比值、一个是停产过渡年对低基线指引的达成率、一个是极低负荷估计比值，物理含义完全不同。",
    "南非电力合同与限电背景（South32 一手披露）：Hillside 用电来自 Eskom——South32 2021-07-23 公告确认经南非国家能源监管机构（NERSA）批准与 Eskom 签署长期供电协议，保障供电至 2031 年，电价为兰特（ZAR）计价、与南非生产者物价指数（PPI）联动，Eskom 保留为电网稳定进行限电（load-shedding）的灵活性；协议取代了此前部分与美元和 LME 铝价挂钩的合同。South32 2026 年报披露 2026-04-28 宣布推进与 Eskom 的新长期电力方案谈判，目标 2031 年起接续（须满足监管审批，谈判在 FY27 继续推进）。FY26 Hillside 尽管受限电影响仍产 717 kt（季报原文 testing its maximum technical capacity, despite the impact of load-shedding）；成本方面 South32 AGM 说明备忘录 Hillside Asset Summary 列 FY26A 运营单位成本 US$2,298/t（FY25A 为 US$2,507/t）。另 South32 正通过电解槽重衬推进 AP3XLE 节能技术（截至 FY26 末约 66% 电解槽完成改造，AGM 备忘录披露），属节能降耗非新增产能。",
    "莫桑比克电力失败是 2026 年停产根因：Mozal 历史上主要使用 Cahora Bassa 水电（经 Motraco/Eskom 电网供电，AGM 备忘录载历史耗电约 950 MW）。South32 2026 年报与 2026-03-16 公告确认：与莫桑比克政府、Eskom 等利益相关方历时六年谈判，仍未能获得 2026 年 3 月电力供应协议到期之后「充足且可负担」（sufficient and affordable）的电力供应，导致 2026-03-15 整厂转入维护保养。South32 2026-03-16 公告给的一次性维护保养支出约 US$60M、年维护费约 US$5M 是管理层初始预估口径；June 2026 季报另载 FY26 损益预计确认员工遣散与合同终止相关成本 US$33M 及原材料/在制品非现金存货核销 US$89M（属财报会计确认明细，与 60M 预估口径不同，不可混加或相互替代）。",
    "埃及、加纳与喀麦隆电力/原料约束（年鉴与官方公告）：USGS 2024 埃及矿产年鉴正文提到 2024 年极端热浪期间为保障居民用电，对化肥等工厂天然气供应曾暂时中断（能源系统紧张的旁证）；Egyptalum 官网自述厂址靠近阿斯旺高坝变电站（500 kV）。加纳 GIADEC 2026-08-21 公告明确将 VALCO 活跃槽下降归因于 aging equipment and power and supply chain constraints（设备老化、电力及供应链约束），并指出 2022 年 KPMG 技术与财务独立评估建议引入股权战略投资。喀麦隆 USGS 年鉴正文与产量表反映 2024 年 Alucam 产量回落至 2.86 万吨，未给电价明细，故不引二手电价。"
   ],
   "sourceGroups": [
    {
     "group": "官方统计：IAI 与 USGS（MCS 与 2024 矿产年鉴分国卷）",
     "items": [
      {
       "label": "IAI Primary Aluminium Production（Africa Includes 六国与官方 CSV）",
       "url": "https://international-aluminium.org/statistics/primary-aluminium-production/"
      },
      {
       "label": "USGS MCS 2026 铝分册（无非洲国家单列，Other countries 为全球余项）",
       "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
      },
      {
       "label": "USGS 2024 矿产年鉴·南非卷（产量 723,000 t、Hillside 设施 726k）",
       "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-south-africa.pdf"
      },
      {
       "label": "USGS 2024 矿产年鉴·莫桑比克卷（产量 511,800 t、Mozal 设施 580k）",
       "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-mozambique.pdf"
      },
      {
       "label": "USGS 2024 矿产年鉴·埃及卷（300,000e t、Primary 设施 320k）",
       "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-egypt.pdf"
      },
      {
       "label": "USGS 2024 矿产年鉴·加纳卷（14,000e t、VALCO 200,000e t）",
       "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-ghana.pdf"
      },
      {
       "label": "USGS 2024 矿产年鉴·喀麦隆卷（28,600 t、Edea 设施 100k）",
       "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-cameroon.pdf"
      },
      {
       "label": "USGS 2024 矿产年鉴·尼日利亚卷（无铝条目核实来源）",
       "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-nigeria.pdf"
      }
     ]
    },
    {
     "group": "South32 官方季报、公告与交易披露（替代 LSE 声明门链接）",
     "items": [
      {
       "label": "South32 Southern Africa 官网页（Hillside 720kt、Mozal 已停产不产铝）",
       "url": "https://www.south32.net/what-we-do/our-locations/southern-africa"
      },
      {
       "label": "South32 公告 PDF：Mozal placed on care and maintenance（2026-03-16，US$60M/US$5M）",
       "url": "https://www.south32.net/docs/default-source/exchange-releases/mozal-aluminium-placed-on-care-and-maintenance-0x8ed442965ecaad1c.pdf?sfvrsn=2528f830_0"
      },
      {
       "label": "South32 Quarterly Report June 2026 PDF（Hillside 717 kt、Mozal 权益 248 kt / 103%）",
       "url": "https://www.south32.net/docs/default-source/all-financial-results/quarterly-report---june-2026.pdf?sfvrsn=af822f49_3"
      },
      {
       "label": "South32 September 2026 季报新闻页（2026-10-19，确认股东批准与 2027 上半年交割）",
       "url": "https://www.south32.net/news-media/latest-news/quarterly-report-september-2026"
      },
      {
       "label": "South32 Annual Report 2026 PDF（Hillside–Eskom 2031 新方案谈判）",
       "url": "https://www.south32.net/docs/default-source/exchange-releases/2026-annual-report-0x26180fcdeb9a183c.pdf?sfvrsn=a7ba2fc0_0"
      },
      {
       "label": "South32 AGM 通知与交易说明备忘录（2026-09-10，Mozal 580kt、Hillside 成本与 Bayside 2014 停炼）",
       "url": "https://www.south32.net/docs/default-source/exchange-releases/notice-of-annual-general-meeting-0x54889bc4391ee278.pdf?sfvrsn=60108797_0"
      },
      {
       "label": "South32–Eskom Hillside 电力协议公告（2021-07-23，至 2031、ZAR PPI 计价）",
       "url": "https://www.south32.net/docs/default-source/exchange-releases/south32-finalises-energy-supply-agreement-for-hillside-0x3d6b83949c13d55a.pdf?sfvrsn=c7686bcb_0"
      },
      {
       "label": "South32 铝价值链出售说明页（Mozal 排除在外并考虑剥离）",
       "url": "https://www.south32.net/what-we-do/aluminium-value-chain-sale"
      }
     ]
    },
    {
     "group": "SEC 法定文件、Egyptalum 与加纳 GIADEC 官方一手渠道",
     "items": [
      {
       "label": "Alcoa 2026 Q3 Form 10-Q（10-15 股东批准、Hillside+Bayside 范围、2027H1 交割）",
       "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm"
      },
      {
       "label": "Egyptalum 官网（Nag Hammadi 12 车间 552 槽、32 万吨/年）",
       "url": "https://www.egyptalum.com.eg/"
      },
      {
       "label": "GIADEC 官方公告（2026-08-21，VALCO 设计 20 万吨、活跃槽 127→约 90 台）",
       "url": "https://giadec.com/government-inaugurates-negotiations-team-for-valco-modernisation/"
      }
     ]
    }
   ],
   "curCap": [
    {
     "country": "南非",
     "company": "Hillside Aluminium（South32 100% 拥有运营）",
     "operating": "正常运行：solid metal 产能 72.0 万吨/年；FY26（2025-07—2026-06）可销售产量 71.7 万吨，接近满产；FY27 产量指引 72.0 万吨",
     "built": "72.0",
     "builtNum": 72.0,
     "opNum": null,
     "capRun": 72.0,
     "capRestart": 0,
     "capIdle": 0.0,
     "status": "全部计入正常运营段。Bayside 冶炼厂 2014 年已停止冶炼（仅物业与下游历史铸造关系），不计入当前电解产能。限电影响当前产出但不改变名义产能状态。",
     "caliber": "South32 官网 Southern Africa 页：Hillside solid metal production capacity of 720kt per year（100% South32）。USGS 2024 南非矿产年鉴设施表 p.24 列 Hillside 726,000 t（差 0.6 万吨，口径差异并列参考），2024 产量表为 723,000 t（72.3 万吨）。",
     "asof": "2026-07—2026-12（South32 官网与季报）",
     "url": "https://www.south32.net/what-we-do/our-locations/southern-africa"
    },
    {
     "country": "埃及",
     "company": "Egyptalum（Egypt Aluminium Co.，Nag Hammadi 厂；HCMI 持股 92.04%）",
     "operating": "正常运营：12 个车间共 552 台预焙槽，年产 32.0 万吨；USGS 2024 原铝产量估计 30.0 万吨（300,000e t）",
     "built": "32.0",
     "builtNum": 32.0,
     "opNum": null,
     "capRun": 32.0,
     "capRestart": 0,
     "capIdle": 0.0,
     "status": "全部计入正常运营段。同厂 3.0 万吨 Secondary（再生金属）设施产能与 USGS 再生铝产量均不计入原铝柱。",
     "caliber": "Egyptalum 官网载 12 wards、552 cells、320 thousand tons annually（2010-04 改造后达 320,000 t/y）；USGS 2024 埃及矿产年鉴设施表 p.8 Primary, metal 320,000 t（非 e）。",
     "asof": "2024 年鉴设施口径 / 官网现行（2010-04 升级后）",
     "url": "https://www.egyptalum.com.eg/"
    },
    {
     "country": "莫桑比克",
     "company": "Mozal Aluminium（South32 63.7%、IDC 32.4%、莫桑比克政府 3.9%）",
     "operating": "自 2026-03-15 起整厂转入 care and maintenance（停产维护保养），当前不生产铝；此前 FY26（至 2026-03）South32 63.7% 权益产量 24.8 万吨，USGS 2024 全国产量 51.18 万吨",
     "built": "58.0",
     "builtNum": 58.0,
     "opNum": null,
     "capRun": 0.0,
     "capRestart": 0,
     "capIdle": 58.0,
     "status": "全部 58.0 计入停产维护保养段（非在产）。原因是 2026 年 3 月电力协议到期后未能锁定充足且可负担的电力；South32 正在考虑剥离，暂无官方复产时间表。",
     "caliber": "USGS 2024 莫桑比克矿产年鉴设施表 p.7 Mozal smelter 580,000 t（非 e）＝58.0 万吨；South32 2026-09-10 AGM 交易说明备忘录 Mozal Asset Summary 亦载 nameplate capacity approximately 580kt per annum (100% basis)。状态引 South32 官网（shut down and not currently producing aluminium）及 2026-03-16 公告。",
     "asof": "2026-03-15 停产维护（产能为 100% 设施口径）",
     "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-mozambique.pdf"
    },
    {
     "country": "加纳",
     "company": "VALCO（Volta Aluminium Co.，加纳政府 100%），Tema 厂",
     "operating": "低负荷运行：官方披露活跃电解槽 2025 年为 127 台、2026-08 降至约 90 台（设计运行 200 多台）；USGS 2024 原铝产量估计仅 1.4 万吨（14,000e t）",
     "built": "20.0",
     "builtNum": 20.0,
     "opNum": null,
     "capRun": 0.0,
     "capRestart": 0,
     "capIdle": 0.0,
     "status": "设计产能 20.0 计入柱长；因官方只披露槽台数、未给精确在产吨数，不自行按比例硬算在产值，未拆分部分由图例中的「低负荷运行」色块统一表示。",
     "caliber": "GIADEC（加纳国资铝业公司）2026-08-21 官方公告：designed to operate over 200 pots with a capacity of 200,000 tonnes per annum，active cells dropping from 127 in 2025 to about 90 as of August 2026。USGS 2024 加纳年鉴设施表为 200,000e t（e 估计）。",
     "asof": "2026-08（活跃槽时点）/ 20.0 设计产能",
     "url": "https://giadec.com/government-inaugurates-negotiations-team-for-valco-modernisation/"
    },
    {
     "country": "喀麦隆",
     "company": "Alucam Edéa 冶炼厂（ALUCAM-Socatral Joint Venture）",
     "operating": "有产出但显著低负荷：USGS 报告 2024 原铝产量 2.86 万吨（28,600 t，2020—2023 为 3.65—4.75 万吨区间），仅约为 10.0 设施产能的 28.6%",
     "built": "10.0",
     "builtNum": 10.0,
     "opNum": null,
     "capRun": 0.0,
     "capRestart": 0,
     "capIdle": 0.0,
     "status": "10.0 设施产能计入柱长；因 2026 年官方在产吨数未披露且处于非满负荷状态，未拆分部分与加纳一样交由图例「低负荷运行」色块表示（不在文字里指定颜色）。",
     "caliber": "USGS 2024 喀麦隆矿产年鉴设施表 p.6 Smelter at Edea Capacity 100,000 t（商品栏标 Aluminum, metal）；产量表 p.5 Aluminum, primary, metal 2024 为 28,600 t（报告值，数据收录至 2025-08-25）。",
     "asof": "2024 产量 / 设施表口径（USGS 2026-08 出版）",
     "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-cameroon.pdf"
    },
    {
     "country": "尼日利亚",
     "company": "ALSCON 等（缺乏可核一手精确锚点，仅作定性登记）",
     "operating": "IAI Includes 文字清单含 Nigeria（10/1997–Present），表明尼日利亚有企业纳入 IAI Africa 区域合计报告；但 IAI 不单列国别产量",
     "built": "—",
     "builtNum": null,
     "opNum": null,
     "capRun": 0,
     "capRestart": 0,
     "capIdle": 0,
     "status": "不画柱（builtNum 为空）：USGS 2024 尼日利亚矿产年鉴生产表与设施表均未列铝产能或原铝产量，官方公开一手精确吨数暂缺；媒体转引 ALSCON 产能不作一手值入图。",
     "caliber": "USGS 2024 Nigeria Minerals Yearbook（2026-08 出版，表注数据收录至 2026-03-19）全文检索无 Aluminum/Aluminium/ALSCON 条目。保留本行用于说明 IAI 覆盖文字与 USGS 年鉴条目之间的差异。",
     "asof": "USGS 2024 年鉴（2026-03-19 数据截止）",
     "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-nigeria.pdf"
    }
   ],
   "curOut": [
    {
     "metric": "非洲区域合计（IAI Africa）",
     "country": "非洲",
     "period": "2025",
     "pkey": "2025",
     "ptype": "年度(月加总)",
     "value": "161.5",
     "num": 161.5,
     "unit": "万吨",
     "caliber": "IAI Africa 列 2025 年 12 个月官方月度值加总（1,615 kt ÷10）＝161.5 万吨，同比 +2.5%；由 SQL 视图 v_os_iai_period 实时给出，与海外总览页同源。",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "_src": "v_os_iai_period"
    },
    {
     "metric": "非洲区域合计（IAI Africa）",
     "country": "非洲",
     "period": "2026 年 1—11 月",
     "pkey": "2026-01/2026-11",
     "ptype": "累计(月加总)",
     "value": "107.8",
     "num": 107.8,
     "unit": "万吨",
     "caliber": "IAI Africa 列 2026 年 1—11 月官方月度值累计（1,078 kt ÷10）＝107.8 万吨；上年同期 147.8 万吨，同比 -27.06%。与海外总览页 1—11 月区域列同一 SQL 序列。",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "_src": "v_os_iai_period"
    },
    {
     "metric": "非洲月度值（IAI Africa）",
     "country": "非洲",
     "period": "2026-11",
     "pkey": "2026-11",
     "ptype": "月度",
     "value": "8.6",
     "num": 8.6,
     "unit": "万吨",
     "caliber": "IAI Africa 列 2026-11 单月官方值（86 kt ÷10）＝8.6 万吨，当月同比 -35.3%；与月度柱线图最后一根柱同源。",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "_src": "v_os_iai_monthly"
    },
    {
     "metric": "Hillside 原铝可销售产量（South32 100% 厂级）",
     "country": "南非",
     "period": "FY2026（2025-07—2026-06）",
     "pkey": "FY2026",
     "ptype": "财年(100%厂级)",
     "value": "71.7",
     "num": 71.7,
     "unit": "万吨",
     "caliber": "South32 June 2026 Quarterly Report p.8/p.11：Hillside Aluminium（100% share）FY26 saleable production 717 kt（FY25 为 718 kt），尽管受限电影响仍测试最大技术产能。财年口径，不与 IAI 自然年相加。",
     "url": "https://www.south32.net/docs/default-source/all-financial-results/quarterly-report---june-2026.pdf?sfvrsn=af822f49_3"
    },
    {
     "metric": "Mozal 原铝可销售产量（South32 63.7% 权益）",
     "country": "莫桑比克",
     "period": "FY2026（截至 2026-03 停产）",
     "pkey": "FY2026-权益",
     "ptype": "财年(63.7%权益)",
     "value": "24.8",
     "num": 24.8,
     "unit": "万吨",
     "caliber": "South32 June 2026 Quarterly Report p.1/p.11：Mozal Aluminium (63.7% share) FY26 产量 248 kt（FY25 为 355 kt）。为 South32 股东权益口径（非 100% 厂级），且对应截至 2026-03 转保养的期间；不可与 Hillside 100% 厂级直接相加当国家或区域合计。",
     "url": "https://www.south32.net/docs/default-source/all-financial-results/quarterly-report---june-2026.pdf?sfvrsn=af822f49_3"
    },
    {
     "metric": "南非原铝产量（USGS 2024 矿产年鉴）",
     "country": "南非",
     "period": "2024（USGS 年鉴报告值）",
     "pkey": "2024",
     "ptype": "年度(USGS年鉴)",
     "value": "72.3",
     "num": 72.3,
     "unit": "万吨",
     "caliber": "USGS 2024 South Africa Minerals Yearbook 产量表 p.21：Aluminum, primary, metal 2024 = 723,000 t（报告值，不带 e；2023 为 716,000 t），正文确认来自 Hillside。数据收录至 2026-04-27。",
     "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-south-africa.pdf"
    },
    {
     "metric": "莫桑比克原铝产量（USGS 2024 矿产年鉴）",
     "country": "莫桑比克",
     "period": "2024（USGS 年鉴报告值）",
     "pkey": "2024",
     "ptype": "年度(USGS年鉴)",
     "value": "51.18",
     "num": 51.18,
     "unit": "万吨",
     "caliber": "USGS 2024 Mozambique Minerals Yearbook 产量表 p.6：Aluminum, primary, metal 2024 = 511,800 t（报告值，不带 e；2023 为 516,500 t），对应 Mozal 100% 口径的 2024 自然年产量。数据收录至 2026-03-04。",
     "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-mozambique.pdf"
    },
    {
     "metric": "埃及原铝产量（USGS 2024 矿产年鉴）",
     "country": "埃及",
     "period": "2024（USGS 年鉴估计值）",
     "pkey": "2024",
     "ptype": "年度(USGS年鉴)",
     "value": "30.0",
     "num": 30.0,
     "unit": "万吨",
     "caliber": "USGS 2024 Egypt Minerals Yearbook 产量表 p.7：Aluminum, primary, metal 2024 = 300,000e t（e=Estimated 估计值；2023 为 320,000e t）。表内另有 Aluminum, secondary 100,000e t 属再生铝不并入。数据收录至 2026-01-22。",
     "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-egypt.pdf"
    },
    {
     "metric": "加纳原铝产量（USGS 2024 矿产年鉴）",
     "country": "加纳",
     "period": "2024（USGS 年鉴估计值）",
     "pkey": "2024",
     "ptype": "年度(USGS年鉴)",
     "value": "1.4",
     "num": 1.4,
     "unit": "万吨",
     "caliber": "USGS 2024 Ghana Minerals Yearbook 产量表 p.5：Aluminum, primary, metal 2024 = 14,000e t（e 估计值；2020—2023 为 30,000e / 30,000e / 14,000e / 42,000e）。数据收录至 2026-01-15。",
     "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-ghana.pdf"
    },
    {
     "metric": "喀麦隆原铝产量（USGS 2024 矿产年鉴）",
     "country": "喀麦隆",
     "period": "2024（USGS 年鉴报告值）",
     "pkey": "2024",
     "ptype": "年度(USGS年鉴)",
     "value": "2.86",
     "num": 2.86,
     "unit": "万吨",
     "caliber": "USGS 2024 Cameroon Minerals Yearbook 产量表 p.5：Aluminum, primary, metal 2024 = 28,600 t（报告值，不带 e；2020—2023 为 47,500 / 36,500 / 45,700 / 47,200 t），2024 显著回落。数据收录至 2025-08-25。",
     "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-cameroon.pdf"
    }
   ],
   "planCap": [
    {
     "project": "加纳 VALCO 现代化与负荷恢复引资计划（既有铭牌恢复，非净新增）",
     "country": "加纳",
     "addition": "恢复既有 20.0 万吨/年设计产能的运行负荷（官方未给净新增铭牌吨数）",
     "addNum": null,
     "start": "2026-08-21 成立政府投资谈判组；尚未签署最终投资协议",
     "status": "早期引资谈判：政府明确不整体私有化，拟向战略伙伴让渡部分股权换取技改资本；目标是恢复既有设计产能负荷，不增加超出 20.0 的原铝铭牌",
     "caliber": "GIADEC 官方公告（2026-08-21）：政府谈判组负责与战略伙伴/投资者就 retooling, expansion and long-term sustainability 谈判最终条款（谈判文本用 expansion 一词，但未披露任何超出 20 万吨设计铭牌的产能吨数，故 addNum 留空）。",
     "url": "https://giadec.com/government-inaugurates-negotiations-team-for-valco-modernisation/"
    },
    {
     "project": "莫桑比克 Mozal 维护保养期间未来处置 / 恢复可能性（无官方复产计划）",
     "country": "莫桑比克",
     "addition": "无官方复产产能吨数或时间表（存量设施产能 58.0 万吨/年现处停产维护）",
     "addNum": null,
     "start": "2026-03-15 起 care and maintenance；恢复日期未公告",
     "status": "South32 官方披露 Mozal 被排除在出售给 Alcoa 的交易外，维持维护保养并正在积极考虑剥离（divestment under active consideration）；未签可负担电力协议前不计入复产规划数值",
     "caliber": "停产维护产能不等于已规划的复产新增产能；若未来股权出售或电力协议重启有正式公告，再凭一手文件填入。",
     "url": "https://www.south32.net/what-we-do/aluminium-value-chain-sale"
    }
   ],
   "planOut": [
    {
     "org": "South32（Hillside Aluminium 100% 指引）",
     "horizon": "FY2027（2026-07—2027-06）",
     "value": "72.0",
     "unit": "万吨",
     "assumption": "South32 June 2026 季报 p.8/p.11：FY27 production guidance remains unchanged at 720kt（72.0 万吨，100% 厂级口径）；季报脚注 7 明确该指引不假设限电影响（does not assume any load-shedding impact on production）。系单厂财年产销展望而非非洲区域预测，不计入实际产量指标。",
     "url": "https://www.south32.net/docs/default-source/all-financial-results/quarterly-report---june-2026.pdf?sfvrsn=af822f49_3"
    }
   ],
   "capPolicy": [
    {
     "date": "2026-03-15（公告 2026-03-16）",
     "group": "已执行停产维护保养（退出当期供给）",
     "item": "South32 Mozal Aluminium 因电力协议到期未续约整厂转入维护保养",
     "capNum": -58.0,
     "valueText": "-58",
     "condition": "负数=停产维护退出当期供给：South32 公告确认 2026-03-15 起 placed on care and maintenance，官网确认已停产不产铝。产能数值 58.0 万吨/年（100% 口径）由来源墙同组 USGS 莫桑比克年鉴设施表 580,000 t 与 South32 AGM 备忘录约 580kt 双重确认（本行链接为 South32 停产公告 PDF，公告正文给费用未写产能吨数）。费用口径：一次性维护保养支出约 US$60M、每年维护约 US$5M（100% basis）。",
     "org": "South32 Limited（官方公告；产能值交叉 USGS/AGM 备忘录）",
     "pkey": "2026-03-15",
     "url": "https://www.south32.net/docs/default-source/exchange-releases/mozal-aluminium-placed-on-care-and-maintenance-0x8ed442965ecaad1c.pdf?sfvrsn=2528f830_0"
    },
    {
     "date": "2026-10-15（预计 2027H1 交割）",
     "group": "股权与控制权变更（物理产能不变）",
     "item": "Alcoa 收购 South32 铝价值链资产（含 Hillside 100% 与 Bayside 闲置物业）获股东批准",
     "capNum": null,
     "valueText": "—",
     "condition": "股东变更不改变原铝物理产能，记「—」。最新状态（Hy 初稿「尚待股东批准」已过时）：2026-10-15 South32 股东批准交易；Alcoa Q3 10-Q 确认 S-4 已生效、预计 2027 年上半年（first half of 2027，即 South32 财年 June 2027 half year）交割，仍待监管等交割条件。对价 31 亿美元现金＋约 1,700 万股 Alcoa 股票（约定约 10 亿美元）＋最高 7.5 亿美元或有现金对价，31 亿现金自 2026-10-15 起计 5% 年化 ticking fee。范围含 Hillside 100% 与 idled Bayside smelter property（Bayside 2014 已停炼），不含 Mozal。",
     "org": "Alcoa / South32（SEC 10-Q 与 South32 季报新闻页）",
     "pkey": "2027H1",
     "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm"
    },
    {
     "date": "2026-10 起持续状态",
     "group": "股权与控制权变更（物理产能不变）",
     "item": "Mozal 排除在 Alcoa 交易之外，维持维护保养并考虑剥离",
     "capNum": null,
     "valueText": "—",
     "condition": "South32 官方交易页原文：Mozal Aluminium is excluded from the Transaction and remains on care and maintenance, with divestment under active consideration。处置路径尚未确定，无产能吨数变动，记「—」。",
     "org": "South32 Limited（官网交易说明页）",
     "url": "https://www.south32.net/what-we-do/aluminium-value-chain-sale"
    },
    {
     "date": "2026-04-28（2026 年报确认）",
     "group": "长期电力与产业现代化（未公告吨数变动）",
     "item": "Hillside–Eskom 新长期电力方案谈判推进（目标 2031 年接续）",
     "capNum": null,
     "valueText": "—",
     "condition": "电力保障安排非产能吨数增减，记「—」。Hillside 现行 Eskom 协议至 2031 年到期（ZAR 计价 PPI 联动、Eskom 保留限电权）；South32 2026 年报披露 2026-04-28 宣布推进与 Eskom 的新长期电力方案讨论，目标 2031 年起生效（须符合监管要求），FY27 继续谈判。Hillside 另有 AP3XLE 节能重衬改造（FY26 末约 66% 槽完成），不增加电解槽铭牌吨数。",
     "org": "South32 Limited（2026 年报与 2021 电力公告）",
     "pkey": "2031",
     "url": "https://www.south32.net/docs/default-source/exchange-releases/2026-annual-report-0x26180fcdeb9a183c.pdf?sfvrsn=a7ba2fc0_0"
    },
    {
     "date": "2026-08-21",
     "group": "长期电力与产业现代化（未公告吨数变动）",
     "item": "加纳国土资源部与 GIADEC 成立 VALCO 现代化投资谈判组（活跃槽降至约 90 台）",
     "capNum": null,
     "valueText": "—",
     "condition": "官方未公告净产能增减吨数，记「—」。GIADEC 公告披露 VALCO 活跃电解槽由 2025 年 127 台降至 2026-08 约 90 台（设备老化、电力与供应链约束）；政府引入战略伙伴注资技改以恢复既有 20.0 万吨设计产能负荷，承诺不整体私有化。属既有铭牌的负荷恢复谈判而非已核准净新增产能。",
     "org": "GIADEC（加纳综合铝业发展公司）/ 加纳国土资源部",
     "pkey": "2026-08-21",
     "url": "https://giadec.com/government-inaugurates-negotiations-team-for-valco-modernisation/"
    }
   ],
   "events": [
    {
     "date": "2026-10-15",
     "org": "South32 / Alcoa",
     "type": "并购审批里程碑",
     "tone": "policy",
     "title": "South32 股东大会批准向 Alcoa 出售铝价值链资产（含 Hillside，不含 Mozal）",
     "impact": "预计 2027 年上半年交割（待监管批准），Hillside 股权将易主",
     "url": "https://www.south32.net/news-media/latest-news/quarterly-report-september-2026"
    },
    {
     "date": "2026-08-21",
     "org": "GIADEC / 加纳国土资源部",
     "type": "产业谈判启动",
     "tone": "warn",
     "title": "加纳政府成立 VALCO 现代化投资谈判组；活跃电解槽由 2025 年 127 台降至约 90 台",
     "impact": "VALCO 低负荷运行加剧，拟引战略股权投资者技改恢复负荷",
     "url": "https://giadec.com/government-inaugurates-negotiations-team-for-valco-modernisation/"
    },
    {
     "date": "2026-08-27",
     "org": "South32",
     "type": "年报披露",
     "tone": "neutral",
     "title": "South32 2026 年报确认 Mozal 3 月停产维护、Hillside 年内运营与 Eskom 2031 接续电力谈判方向",
     "impact": "确认全年资产组合变动与长期电力路径",
     "url": "https://www.south32.net/docs/default-source/exchange-releases/2026-annual-report-0x26180fcdeb9a183c.pdf?sfvrsn=a7ba2fc0_0"
    },
    {
     "date": "2026-07-20",
     "org": "South32",
     "type": "季报披露",
     "tone": "good",
     "title": "South32 6 月季报：Hillside FY26 产 71.7 万吨接近满产、FY27 指引 72.0 万吨；Mozal 权益 24.8 万吨达成指引 103%",
     "impact": "Hillside 为非洲当前稳定供给支柱；Mozal 完成停产后尾段目标",
     "url": "https://www.south32.net/docs/default-source/all-financial-results/quarterly-report---june-2026.pdf?sfvrsn=af822f49_3"
    },
    {
     "date": "2026-04-28",
     "org": "South32",
     "type": "电力谈判",
     "tone": "policy",
     "title": "South32 宣布推进与 Eskom 的 Hillside 新长期电力方案讨论，目标 2031 年起",
     "impact": "关系 72 万吨/年冶炼厂 2031 年后电力成本与竞争力（产能吨数不变）",
     "url": "https://www.south32.net/docs/default-source/exchange-releases/2026-annual-report-0x26180fcdeb9a183c.pdf?sfvrsn=a7ba2fc0_0"
    },
    {
     "date": "2026-03-16",
     "org": "South32",
     "type": "停产维护保养",
     "tone": "warn",
     "title": "Mozal Aluminium 于 2026-03-15 正式转入 care and maintenance（2026 年 3 月后电力未达成可负担续约）",
     "impact": "58.0 万吨/年（100% 设施口径）退出当期铝供给，IAI 非洲月产量随之降约三成",
     "url": "https://www.south32.net/docs/default-source/exchange-releases/mozal-aluminium-placed-on-care-and-maintenance-0x8ed442965ecaad1c.pdf?sfvrsn=2528f830_0"
    },
    {
     "date": "2026-08",
     "org": "USGS",
     "type": "官方年鉴出版",
     "tone": "policy",
     "title": "USGS 发布《2024 Minerals Yearbook》非洲分国卷：补齐南非、莫桑比克、埃及、加纳、喀麦隆产量与设施锚点",
     "impact": "五国 2024 产量合计 157.74 万吨与 IAI 2024 的 157.6 万吨高度吻合；尼日利亚卷未列铝",
     "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-mozambique.pdf"
    },
    {
     "date": "2026-11",
     "org": "IAI",
     "type": "月度产量",
     "tone": "warn",
     "title": "IAI 非洲 2026 年 1—11 月原铝产量 107.8 万吨（同比 −27.06%），11 月单月 8.6 万吨（同比 −35.3%）",
     "impact": "Mozal 停产后非洲月度产量稳定在 8.6—9.3 万吨低位平台",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/"
    }
   ],
   "usgsOutYearLabel": "2025e",
   "usgsAxisNote": "USGS MCS 2026 同一表国家口径（e 为估计值、三位有效数字舍入）",
   "powerPrices": [],
   "capPolicyGroups": [
    {
     "group": "已执行停产维护保养（退出当期供给）",
     "subtotal": "-58",
     "sumValue": -58.0,
     "numericCount": 1,
     "rowCount": 1,
     "caption": "本组数值行加总（共 1 行带数字）"
    },
    {
     "group": "股权与控制权变更（物理产能不变）",
     "subtotal": "—",
     "sumValue": null,
     "numericCount": 0,
     "rowCount": 2,
     "caption": "本组数值行加总（共 0 行带数字）"
    },
    {
     "group": "长期电力与产业现代化（未公告吨数变动）",
     "subtotal": "—",
     "sumValue": null,
     "numericCount": 0,
     "rowCount": 2,
     "caption": "本组数值行加总（共 0 行带数字）"
    }
   ],
   "impactByKind": [
    {
     "tonnage_kind": "realized_delta",
     "row_count": 1,
     "sum_value": -58.0,
     "neg_sum": -58.0,
     "pos_sum": null
    }
   ],
   "v2": {
    "dataAsOf": "2026-11",
    "curYear": 2026,
    "upto": 11,
    "comparisonYear": "2025",
    "reviewDue": [
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_event:africa:7",
      "title": "IAI 非洲 2026 年 1—11 月原铝产量 107.8 万吨（同比 −27.06%），11 月单月 8.6 万吨（同比 −35.3%）",
      "due_date": "2026-11-30",
      "date_precision": "month",
      "days_delta": -29,
      "status": "active"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_event:africa:6",
      "title": "USGS 发布《2024 Minerals Yearbook》非洲分国卷：补齐南非、莫桑比克、埃及、加纳、喀麦隆产量与设施锚点",
      "due_date": "2026-08-31",
      "date_precision": "month",
      "days_delta": -120,
      "status": "active"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_event:africa:3",
      "title": "South32 6 月季报：Hillside FY26 产 71.7 万吨接近满产、FY27 指引 72.0 万吨；Mozal 权益 24.8 万吨达成指引 103%",
      "due_date": "2026-07-20",
      "date_precision": "day",
      "days_delta": -162,
      "status": "active"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_cappol:africa:0",
      "title": "South32 Mozal Aluminium 因电力协议到期未续约整厂转入维护保养",
      "due_date": "2026-03-15",
      "date_precision": "day",
      "days_delta": -289,
      "status": "active"
     }
    ],
    "reviewDueTotal": 4,
    "kpi": {
     "iai_url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "m_period": "2026-11",
     "m_val": 8.6,
     "m_yoy": -35.3,
     "ytd_label": "2026 年 1—11 月",
     "ytd_val": 107.8,
     "ytd_yoy": -27.1,
     "cap_n": 5,
     "cap_sum": 192.0,
     "cap_pmin": "2010-04",
     "cap_pmax": "2026-08",
     "usgs_cap_n": 0,
     "usgs_cap_sum": null,
     "same_cov_n": 0,
     "same_cov_cur": null,
     "same_cov_usgs": null,
     "same_cov_ratio": null,
     "reboot_idle": null,
     "perm_idle_exit": null,
     "ongoing_sum": null,
     "realized_sum": -58.0,
     "shock_sum": null
    },
    "countryCap": [
     {
      "country_code": "ZA",
      "name": "南非",
      "value": 72.0,
      "unit": "万吨/年",
      "period": "2026-07",
      "display_period": "2026-07—2026-12（South32 官网与季报）",
      "caliber": "[reg:africa] 建成/批复产能展示原文：72.0｜地区子页：非洲｜Hillside Aluminium（South32 100% 拥有运营）（南非）｜在产说明：正常运行：solid metal 产能 72.0 万吨/年；FY26（2025-07—2026-06）可销售产量 71.7 万吨，接近满产；FY27 产量指引 72.0 万吨｜状态：全部计入正常运营段。Bayside 冶炼厂 2014 年已停止冶炼（仅物业与下游历史铸造关系），不计入当前电解产能。限电影响当前产出但不改变名义产能状态。｜South32 官网 Southern Africa 页：Hillside solid metal production capacity of 720kt per year（100% South32）。USGS 2024 南非矿产年鉴设施表 p.24 列 Hillside 726,000 t（差 0.6 万吨，口径差异并列参考），2024 产量表为 723,000 t（72.3 万吨）。｜时点说明：2026-07—2026-12（South32 官网与季报）",
      "source_label": "Hillside Aluminium（South32 100% 拥有运营）",
      "seg_run": 72.0,
      "seg_restart": null,
      "seg_idle": null,
      "seg_sum": 72.0,
      "unsplit_residual": 0.0,
      "usgs_cap": null,
      "usgs_cap_period": null,
      "usgs_out": null,
      "url": "https://www.south32.net/what-we-do/our-locations/southern-africa",
      "assets": []
     },
     {
      "country_code": "MZ",
      "name": "莫桑比克",
      "value": 58.0,
      "unit": "万吨/年",
      "period": "2026-03-15",
      "display_period": "2026-03-15 停产维护（产能为 100% 设施口径）",
      "caliber": "[reg:africa] 建成/批复产能展示原文：58.0｜地区子页：非洲｜Mozal Aluminium（South32 63.7%、IDC 32.4%、莫桑比克政府 3.9%）（莫桑比克）｜在产说明：自 2026-03-15 起整厂转入 care and maintenance（停产维护保养），当前不生产铝；此前 FY26（至 2026-03）South32 63.7% 权益产量 24.8 万吨，USGS 2024 全国产量 51.18 万吨｜状态：全部 58.0 计入停产维护保养段（非在产）。原因是 2026 年 3 月电力协议到期后未能锁定充足且可负担的电力；South32 正在考虑剥离，暂无官方复产时间表。｜USGS 2024 莫桑比克矿产年鉴设施表 p.7 Mozal smelter 580,000 t（非 e）＝58.0 万吨；South32 2026-09-10 AGM 交易说明备忘录 Mozal Asset Summary 亦载 nameplate capacity approximately 580kt per annum (100% basis)。状态引 South32 官网（shut down and not currently producing aluminium）及 2026-03-16 公告。｜时点说明：2026-03-15 停产维护（产能为 100% 设施口径）",
      "source_label": "Mozal Aluminium（South32 63.7%、IDC 32.4%、莫桑比克政府 3.9%）",
      "seg_run": null,
      "seg_restart": null,
      "seg_idle": 58.0,
      "seg_sum": 58.0,
      "unsplit_residual": 0.0,
      "usgs_cap": null,
      "usgs_cap_period": null,
      "usgs_out": null,
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-mozambique.pdf",
      "assets": [
       {
        "code": "MZ_MOZAL",
        "name_zh": "Mozal 铝厂",
        "name_en": "Mozal Aluminium",
        "operator_label": "Mozal Aluminium",
        "power_type": "gas",
        "status": "curtailed",
        "brief_zh": "莫桑比克铝厂（South32 运营），3 月因电力协议到期未续约转入维护保养",
        "ref_cap": -58.0,
        "ref_period": "2026-03-15",
        "url": "https://www.south32.net/docs/default-source/exchange-releases/mozal-aluminium-placed-on-care-and-maintenance-0x8ed442965ecaad1c.pdf?sfvrsn=2528f830_0"
       }
      ]
     },
     {
      "country_code": "EG",
      "name": "埃及",
      "value": 32.0,
      "unit": "万吨/年",
      "period": "2010-04",
      "display_period": "2024 年鉴设施口径 / 官网现行（2010-04 升级后）",
      "caliber": "[reg:africa] 建成/批复产能展示原文：32.0｜地区子页：非洲｜Egyptalum（Egypt Aluminium Co.，Nag Hammadi 厂；HCMI 持股 92.04%）（埃及）｜在产说明：正常运营：12 个车间共 552 台预焙槽，年产 32.0 万吨；USGS 2024 原铝产量估计 30.0 万吨（300,000e t）｜状态：全部计入正常运营段。同厂 3.0 万吨 Secondary（再生金属）设施产能与 USGS 再生铝产量均不计入原铝柱。｜Egyptalum 官网载 12 wards、552 cells、320 thousand tons annually（2010-04 改造后达 320,000 t/y）；USGS 2024 埃及矿产年鉴设施表 p.8 Primary, metal 320,000 t（非 e）。｜时点说明：2024 年鉴设施口径 / 官网现行（2010-04 升级后）",
      "source_label": "Egyptalum（Egypt Aluminium Co.，Nag Hammadi 厂；HCMI 持股 92.04%）",
      "seg_run": 32.0,
      "seg_restart": null,
      "seg_idle": null,
      "seg_sum": 32.0,
      "unsplit_residual": 0.0,
      "usgs_cap": null,
      "usgs_cap_period": null,
      "usgs_out": null,
      "url": "https://www.egyptalum.com.eg/",
      "assets": []
     },
     {
      "country_code": "GH",
      "name": "加纳",
      "value": 20.0,
      "unit": "万吨/年",
      "period": "2026-08",
      "display_period": "2026-08（活跃槽时点）/ 20.0 设计产能",
      "caliber": "[reg:africa] 建成/批复产能展示原文：20.0｜地区子页：非洲｜VALCO（Volta Aluminium Co.，加纳政府 100%），Tema 厂（加纳）｜在产说明：低负荷运行：官方披露活跃电解槽 2025 年为 127 台、2026-08 降至约 90 台（设计运行 200 多台）；USGS 2024 原铝产量估计仅 1.4 万吨（14,000e t）｜状态：设计产能 20.0 计入柱长；因官方只披露槽台数、未给精确在产吨数，不自行按比例硬算在产值，未拆分部分由图例中的「低负荷运行」色块统一表示。｜GIADEC（加纳国资铝业公司）2026-08-21 官方公告：designed to operate over 200 pots with a capacity of 200,000 tonnes per annum，active cells dropping from 127 in 2025 to about 90 as of August 2026。USGS 2024 加纳年鉴设施表为 200,000e t（e 估计）。｜时点说明：2026-08（活跃槽时点）/ 20.0 设计产能",
      "source_label": "VALCO（Volta Aluminium Co.，加纳政府 100%），Tema 厂",
      "seg_run": null,
      "seg_restart": null,
      "seg_idle": null,
      "seg_sum": 0.0,
      "unsplit_residual": 20.0,
      "usgs_cap": null,
      "usgs_cap_period": null,
      "usgs_out": null,
      "url": "https://giadec.com/government-inaugurates-negotiations-team-for-valco-modernisation/",
      "assets": []
     },
     {
      "country_code": "CM",
      "name": "喀麦隆",
      "value": 10.0,
      "unit": "万吨/年",
      "period": "2026-08",
      "display_period": "2024 产量 / 设施表口径（USGS 2026-08 出版）",
      "caliber": "[reg:africa] 建成/批复产能展示原文：10.0｜地区子页：非洲｜Alucam Edéa 冶炼厂（ALUCAM-Socatral Joint Venture）（喀麦隆）｜在产说明：有产出但显著低负荷：USGS 报告 2024 原铝产量 2.86 万吨（28,600 t，2020—2023 为 3.65—4.75 万吨区间），仅约为 10.0 设施产能的 28.6%｜状态：10.0 设施产能计入柱长；因 2026 年官方在产吨数未披露且处于非满负荷状态，未拆分部分与加纳一样交由图例「低负荷运行」色块表示（不在文字里指定颜色）。｜USGS 2024 喀麦隆矿产年鉴设施表 p.6 Smelter at Edea Capacity 100,000 t（商品栏标 Aluminum, metal）；产量表 p.5 Aluminum, primary, metal 2024 为 28,600 t（报告值，数据收录至 2025-08-25）。｜时点说明：2024 产量 / 设施表口径（USGS 2026-08 出版）",
      "source_label": "Alucam Edéa 冶炼厂（ALUCAM-Socatral Joint Venture）",
      "seg_run": null,
      "seg_restart": null,
      "seg_idle": null,
      "seg_sum": 0.0,
      "unsplit_residual": 10.0,
      "usgs_cap": null,
      "usgs_cap_period": null,
      "usgs_out": null,
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-cameroon.pdf",
      "assets": []
     }
    ],
    "coveredCountryCount": 5,
    "usgsAnnual": [],
    "usgsMybExtra": [
     {
      "year_key": "2024",
      "country_code": "ZA",
      "name": "南非",
      "value": 72.3,
      "is_estimate": 0,
      "period": "2024",
      "scope_basis": "usgs_myb_reported",
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-south-africa.pdf",
      "comparison_year": "2024",
      "out_value": 72.3,
      "out_is_estimate": 0,
      "out_period": "2024"
     },
     {
      "year_key": "2024",
      "country_code": "MZ",
      "name": "莫桑比克",
      "value": 51.18,
      "is_estimate": 0,
      "period": "2024",
      "scope_basis": "usgs_myb_reported",
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-mozambique.pdf",
      "comparison_year": "2024",
      "out_value": 51.18,
      "out_is_estimate": 0,
      "out_period": "2024"
     },
     {
      "year_key": "2024",
      "country_code": "EG",
      "name": "埃及",
      "value": 30.0,
      "is_estimate": 1,
      "period": "2024",
      "scope_basis": "usgs_myb_est",
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-egypt.pdf",
      "comparison_year": "2024",
      "out_value": 30.0,
      "out_is_estimate": 1,
      "out_period": "2024"
     },
     {
      "year_key": "2024",
      "country_code": "CM",
      "name": "喀麦隆",
      "value": 2.86,
      "is_estimate": 0,
      "period": "2024",
      "scope_basis": "usgs_myb_reported",
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-cameroon.pdf",
      "comparison_year": "2024",
      "out_value": 2.86,
      "out_is_estimate": 0,
      "out_period": "2024"
     },
     {
      "year_key": "2024",
      "country_code": "GH",
      "name": "加纳",
      "value": 1.4,
      "is_estimate": 1,
      "period": "2024",
      "scope_basis": "usgs_myb_est",
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-ghana.pdf",
      "comparison_year": "2024",
      "out_value": 1.4,
      "out_is_estimate": 1,
      "out_period": "2024"
     }
    ],
    "usgsChartMode": "myb_supplement",
    "usgsChartRows": [
     {
      "year_key": "2024",
      "country_code": "ZA",
      "name": "南非",
      "value": 72.3,
      "is_estimate": 0,
      "period": "2024",
      "scope_basis": "usgs_myb_reported",
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-south-africa.pdf",
      "comparison_year": "2024",
      "out_value": 72.3,
      "out_is_estimate": 0,
      "out_period": "2024"
     },
     {
      "year_key": "2024",
      "country_code": "MZ",
      "name": "莫桑比克",
      "value": 51.18,
      "is_estimate": 0,
      "period": "2024",
      "scope_basis": "usgs_myb_reported",
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-mozambique.pdf",
      "comparison_year": "2024",
      "out_value": 51.18,
      "out_is_estimate": 0,
      "out_period": "2024"
     },
     {
      "year_key": "2024",
      "country_code": "EG",
      "name": "埃及",
      "value": 30.0,
      "is_estimate": 1,
      "period": "2024",
      "scope_basis": "usgs_myb_est",
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-egypt.pdf",
      "comparison_year": "2024",
      "out_value": 30.0,
      "out_is_estimate": 1,
      "out_period": "2024"
     },
     {
      "year_key": "2024",
      "country_code": "CM",
      "name": "喀麦隆",
      "value": 2.86,
      "is_estimate": 0,
      "period": "2024",
      "scope_basis": "usgs_myb_reported",
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-cameroon.pdf",
      "comparison_year": "2024",
      "out_value": 2.86,
      "out_is_estimate": 0,
      "out_period": "2024"
     },
     {
      "year_key": "2024",
      "country_code": "GH",
      "name": "加纳",
      "value": 1.4,
      "is_estimate": 1,
      "period": "2024",
      "scope_basis": "usgs_myb_est",
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-ghana.pdf",
      "comparison_year": "2024",
      "out_value": 1.4,
      "out_is_estimate": 1,
      "out_period": "2024"
     }
    ],
    "planCountry": [],
    "planItems": [],
    "inShellRefSum": null,
    "impactByKind": [
     {
      "tonnage_kind": "realized_delta",
      "label": "当期已兑现增减（子集）",
      "note": "已核子集小计（万吨/年），非全量净平衡",
      "row_count": 1,
      "sum_value": -58.0,
      "items": [
       {
        "id": 1570,
        "country_name": "莫桑比克",
        "value": -58.0,
        "unit": "万吨/年",
        "display_period": "2026-03-15（公告 2026-03-16）",
        "period": "2026-03-15",
        "item": "South32 Mozal Aluminium 因电力协议到期未续约整厂转入维护保养",
        "url": "https://www.south32.net/docs/default-source/exchange-releases/mozal-aluminium-placed-on-care-and-maintenance-0x8ed442965ecaad1c.pdf?sfvrsn=2528f830_0"
       }
      ]
     },
     {
      "tonnage_kind": "ongoing_nominal",
      "label": "进行中 / 在建名义规模",
      "note": "进行中名义规模，未全部兑现；不与已兑现混加",
      "row_count": 0,
      "sum_value": null,
      "items": []
     },
     {
      "tonnage_kind": "stock_base",
      "label": "存量闲置基数及闲置退出",
      "note": "存量基数或永久退出闲置，不是当期流量",
      "row_count": 0,
      "sum_value": null,
      "items": []
     },
     {
      "tonnage_kind": "snapshot_shock",
      "label": "时点冲击规模（单列跟踪）",
      "note": "时点冲击名义规模，跟踪恢复、不叠加进子集",
      "row_count": 0,
      "sum_value": null,
      "items": []
     },
     {
      "tonnage_kind": "in_shell",
      "label": "装机内爬坡与项目内置换",
      "note": "已含现有装机或项目内净置换，不外推为新增长",
      "row_count": 0,
      "sum_value": null,
      "items": []
     },
     {
      "tonnage_kind": "conditional_future",
      "label": "远期 / 条件性规划",
      "note": "远期条件性规划，未满足前提不计供给增量",
      "row_count": 0,
      "sum_value": null,
      "items": []
     }
    ],
    "lanes": [
     {
      "key": "policy_regulation",
      "label": "泳道 1 · 政策法规与关税",
      "items": []
     },
     {
      "key": "physical_supply",
      "label": "泳道 2 · 物理产能增减与项目",
      "items": [
       {
        "id": 104,
        "event_key": "SE_cappol:africa:0",
        "category": "physical_supply",
        "direction": "cut",
        "start_date": "2026-03-15",
        "end_date": "2026-03-15",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "MZ",
        "jurisdiction_scope": "country",
        "title": "South32 Mozal Aluminium 因电力协议到期未续约整厂转入维护保养",
        "url": "https://www.south32.net/docs/default-source/exchange-releases/mozal-aluminium-placed-on-care-and-maintenance-0x8ed442965ecaad1c.pdf?sfvrsn=2528f830_0",
        "org": "South32 Limited（ASX / LSE / JSE 市场公告）",
        "origin_name": null,
        "affected_name": "莫桑比克",
        "realized_sum": -58.0,
        "shock_sum": null
       },
       {
        "id": 112,
        "event_key": "SE_event:africa:3",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-07-20",
        "end_date": "2026-07-20",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "ZA",
        "jurisdiction_scope": "country",
        "title": "South32 6 月季报：Hillside FY26 产 71.7 万吨接近满产、FY27 指引 72.0 万吨；Mozal 权益 24.8 万吨达成指引 103%",
        "url": "https://www.south32.net/docs/default-source/all-financial-results/quarterly-report---june-2026.pdf?sfvrsn=af822f49_3",
        "org": "South32 Limited",
        "origin_name": null,
        "affected_name": "南非",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 115,
        "event_key": "SE_event:africa:6",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-08-01",
        "end_date": "2026-08-31",
        "date_precision": "month",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "ZA",
        "jurisdiction_scope": "country",
        "title": "USGS 发布《2024 Minerals Yearbook》非洲分国卷：补齐南非、莫桑比克、埃及、加纳、喀麦隆产量与设施锚点",
        "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-mozambique.pdf",
        "org": "美国地质调查局（USGS）",
        "origin_name": null,
        "affected_name": "南非",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 116,
        "event_key": "SE_event:africa:7",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-11-01",
        "end_date": "2026-11-30",
        "date_precision": "month",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "IAI 非洲 2026 年 1—11 月原铝产量 107.8 万吨（同比 −27.06%），11 月单月 8.6 万吨（同比 −35.3%）",
        "url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
        "org": "国际铝业协会（IAI）",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       }
      ]
     },
     {
      "key": "power_cost",
      "label": "泳道 3 · 电力与成本事件",
      "items": [
       {
        "id": 114,
        "event_key": "SE_event:africa:5",
        "category": "power_cost",
        "direction": "neutral",
        "start_date": "2026-03-16",
        "end_date": "2026-03-16",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "MZ",
        "jurisdiction_scope": "country",
        "title": "Mozal Aluminium 于 2026-03-15 正式转入 care and maintenance（2026 年 3 月后电力未达成可负担续约）",
        "url": "https://www.south32.net/docs/default-source/exchange-releases/mozal-aluminium-placed-on-care-and-maintenance-0x8ed442965ecaad1c.pdf?sfvrsn=2528f830_0",
        "org": "South32 Limited（ASX / LSE / JSE 市场公告）",
        "origin_name": null,
        "affected_name": "莫桑比克",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 113,
        "event_key": "SE_event:africa:4",
        "category": "power_cost",
        "direction": "neutral",
        "start_date": "2026-04-28",
        "end_date": "2026-04-28",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "ZA",
        "jurisdiction_scope": "country",
        "title": "South32 宣布推进与 Eskom 的 Hillside 新长期电力方案讨论，目标 2031 年起",
        "url": "https://www.south32.net/docs/default-source/exchange-releases/2026-annual-report-0x26180fcdeb9a183c.pdf?sfvrsn=a7ba2fc0_0",
        "org": "South32 Limited",
        "origin_name": null,
        "affected_name": "南非",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 108,
        "event_key": "SE_cappol:africa:4",
        "category": "power_cost",
        "direction": "neutral",
        "start_date": "2026-08-21",
        "end_date": "2026-08-21",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "GH",
        "jurisdiction_scope": "country",
        "title": "加纳国土资源部与 GIADEC 成立 VALCO 现代化投资谈判组（活跃槽降至约 90 台）",
        "url": "https://giadec.com/government-inaugurates-negotiations-team-for-valco-modernisation/",
        "org": "Ghana Integrated Aluminium Development Corporation（GIADEC，加纳国资铝业公司）",
        "origin_name": null,
        "affected_name": "加纳",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 111,
        "event_key": "SE_event:africa:2",
        "category": "power_cost",
        "direction": "neutral",
        "start_date": "2026-08-27",
        "end_date": "2026-08-27",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "ZA",
        "jurisdiction_scope": "country",
        "title": "South32 2026 年报确认 Mozal 3 月停产维护、Hillside 年内运营与 Eskom 2031 接续电力谈判方向",
        "url": "https://www.south32.net/docs/default-source/exchange-releases/2026-annual-report-0x26180fcdeb9a183c.pdf?sfvrsn=a7ba2fc0_0",
        "org": "South32 Limited",
        "origin_name": null,
        "affected_name": "南非",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 107,
        "event_key": "SE_cappol:africa:3",
        "category": "power_cost",
        "direction": "neutral",
        "start_date": "2031-01-01",
        "end_date": "2031-12-31",
        "date_precision": "year",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "ZA",
        "jurisdiction_scope": "country",
        "title": "Hillside–Eskom 新长期电力方案谈判推进（目标 2031 年接续）",
        "url": "https://www.south32.net/docs/default-source/exchange-releases/2026-annual-report-0x26180fcdeb9a183c.pdf?sfvrsn=a7ba2fc0_0",
        "org": "South32 Limited",
        "origin_name": null,
        "affected_name": "南非",
        "realized_sum": null,
        "shock_sum": null
       }
      ]
     }
    ],
    "ownershipItems": [
     {
      "id": 105,
      "start_date": "2027-01-01",
      "end_date": "2027-06-30",
      "date_precision": "quarter",
      "title": "Alcoa 收购 South32 铝价值链资产（含 Hillside 100% 与 Bayside 闲置物业）获股东批准",
      "origin_country_code": null,
      "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm"
     },
     {
      "id": 109,
      "start_date": "2026-10-15",
      "end_date": "2026-10-15",
      "date_precision": "day",
      "title": "South32 股东大会批准向 Alcoa 出售铝价值链资产（含 Hillside，不含 Mozal）",
      "origin_country_code": null,
      "url": "https://www.south32.net/news-media/latest-news/quarterly-report-september-2026"
     },
     {
      "id": 106,
      "start_date": "2026-10-01",
      "end_date": "2026-10-31",
      "date_precision": "month",
      "title": "Mozal 排除在 Alcoa 交易之外，维持维护保养并考虑剥离",
      "origin_country_code": null,
      "url": "https://www.south32.net/what-we-do/aluminium-value-chain-sale"
     },
     {
      "id": 110,
      "start_date": "2026-08-21",
      "end_date": "2026-08-21",
      "date_precision": "day",
      "title": "加纳政府成立 VALCO 现代化投资谈判组；活跃电解槽由 2025 年 127 台降至约 90 台",
      "origin_country_code": null,
      "url": "https://giadec.com/government-inaugurates-negotiations-team-for-valco-modernisation/"
     }
    ],
    "timelineSpan": {
     "min": "2026-03-15",
     "max": "2026-11-30"
    },
    "fullSpanMax": "2031-12-31",
    "powerPrices": [],
    "powerMix": [
     {
      "power_type": "gas",
      "n": 1
     }
    ],
    "sourceCards": [
     {
      "id": 140,
      "org": "South32 Limited",
      "title": "South32 Quarterly Report — June 2026（2026 年 6 月季度报告 PDF）",
      "pub_date": "2026-07-20",
      "url": "https://www.south32.net/docs/default-source/all-financial-results/quarterly-report---june-2026.pdf?sfvrsn=af822f49_3",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 6,
      "excerpts": [
       {
        "locator": "信源台账已核要点（africa）",
        "quote": "p.1 表：Hillside Aluminium (kt) 脚注7 — FY26 717 vs FY26e 指引 720（表内 % 为 100%，四舍五入）；Mozal Aluminium (kt) 脚注7 — FY26 248 vs FY26e 240，达成 103%；脚注 (b) 说明 Mozal 指引反映截至 2026 年 3 月转保养期间\np.8：Hillside saleable production was largely unchanged at 717kt in FY26, as the smelter continued to test its maximum technical capacity, despite the impact of load-shedding. FY27 production guidance remains unchanged at 720kt\np.11：Hillside (100% share) FY26 717 / FY25 718；Mozal (63.7% share) FY26 248 / FY25 355；脚注 7：Production guidance for Hillside ... and Mozal ... does not assume any load-shedding impact\np.2：Mozal 转保养相关 FY26 确认成本 US$33M（遣散与合同终止）与非现金存货核销 US$89M；H1 FY26 运营单位成本指引参考 US$2,295/t（p.4）"
       }
      ]
     },
     {
      "id": 161,
      "org": "Ghana Integrated Aluminium Development Corporation（GIADEC，加纳国资铝业公司）",
      "title": "Government Inaugurates Negotiations Team For VALCO Modernisation（GIADEC 官方公告）",
      "pub_date": "2026-08-21",
      "url": "https://giadec.com/government-inaugurates-negotiations-team-for-valco-modernisation/",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 4,
      "excerpts": [
       {
        "locator": "信源台账已核要点（africa）",
        "quote": "正文：active cells dropping from 127 in 2025 to about 90 as of August 2026 due to aging equipment and power and supply chain constraints\n谈判组由加纳国土资源部、GIADEC、财政部、总检察长办公室与 VALCO CEO 组成；2026-08-21 由部长揭牌启动\n背景：The Tema smelter was designed to operate more than 200 pots with a production capacity of 200,000 tonnes per annum；2008 年政府收购 100% 股权；政府承诺不整体私有化，拟让渡部分股权换取战略投资"
       }
      ]
     },
     {
      "id": 149,
      "org": "美国地质调查局（USGS）",
      "title": "2024 Minerals Yearbook — Mozambique（莫桑比克 2024 矿产年鉴）",
      "pub_date": "2026-08",
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-mozambique.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 3,
      "excerpts": [
       {
        "locator": "信源台账已核要点（africa）",
        "quote": "产量表 p.6：Aluminum, primary, metal 2020–2024 = 571,000 / 564,800 / 570,200 / 516,500 / 511,800 t（2024 报告值，表注数据收录至 2026-03-04）\n设施表 p.7：Metal — South32-Industrial Development-Mozambican Government Joint Venture — Mozal smelter（Beluluane, Maputo Province）Capacity 580,000 t（不带 e）"
       }
      ]
     },
     {
      "id": 156,
      "org": "South32 Limited",
      "title": "South32 Annual Report 2026（2026 年度报告 PDF）",
      "pub_date": "2026-08-27",
      "url": "https://www.south32.net/docs/default-source/exchange-releases/2026-annual-report-0x26180fcdeb9a183c.pdf?sfvrsn=a7ba2fc0_0",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 3,
      "excerpts": [
       {
        "locator": "信源台账已核要点（africa）",
        "quote": "Hillside 30 周年章节：On 28 April 2026, it was announced we were advancing discussions with Eskom on a new long-term electricity solution for Hillside Aluminium, targeted to commence in 2031 subject to compliance with all regulatory...（谈判将在 FY27 继续）\n铝资产出售章节：On 30 June 2026 / 1 July 2026 宣布与 Alcoa 约束性协议，隐含企业价值最高 US$5.6B，Mozal 被排除在外并维持 care and maintenance"
       }
      ]
     },
     {
      "id": 151,
      "org": "美国地质调查局（USGS）",
      "title": "2024 Minerals Yearbook — Ghana（加纳 2024 矿产年鉴）",
      "pub_date": "2026-08",
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-ghana.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（africa）",
        "quote": "产量表 p.5：Aluminum, primary, metal 2020–2024 = 30,000e / 30,000e / 14,000e / 42,000e / 14,000e t（均为 e 估计值，2024 为 1.4 万吨；表注数据至 2026-01-15）\n设施表 p.6：Metal — Volta Aluminum Co., Ltd. (VALCO)（Government of Ghana, 100%）— Aluminum smelter at Tema — 200,000e t（e 估计值）"
       }
      ]
     },
     {
      "id": 152,
      "org": "美国地质调查局（USGS）",
      "title": "2024 Minerals Yearbook — Cameroon（喀麦隆 2024 矿产年鉴）",
      "pub_date": "2026-08",
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-cameroon.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（africa）",
        "quote": "产量表 p.5：Aluminum, primary, metal 2020–2024 = 47,500 / 36,500 / 45,700 / 47,200 / 28,600 t（2024 为报告值非 e，28,600 t＝2.86 万吨；表注数据至 2025-08-25）\n设施表 p.6：Aluminum, metal — ALUCAM-Socatral Joint Venture（ALUCAM NA%、Socatral NA%）— Smelter at Edea（Littoral Region）— 100,000 t（非 e）"
       }
      ]
     },
     {
      "id": 155,
      "org": "South32 Limited（ASX / LSE / JSE 市场公告）",
      "title": "Mozal Aluminium Placed on Care and Maintenance（官方公告 PDF）",
      "pub_date": "2026-03-16",
      "url": "https://www.south32.net/docs/default-source/exchange-releases/mozal-aluminium-placed-on-care-and-maintenance-0x8ed442965ecaad1c.pdf?sfvrsn=2528f830_0",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（africa）",
        "quote": "确认 Mozal 于 15 March 2026 placed on care and maintenance\nCEO 引述：unable to secure sufficient and affordable power supply for Mozal beyond March 2026\n费用原文：one-off costs to place Mozal into care and maintenance ... approximately US$60M (100% basis). Ongoing annual care and maintenance costs are approximately US$5M (100% basis)\n股权原文：South32 holds 63.7% of Mozal, IDC holds 32.4%, Government of the Republic of Mozambique holds 3.9%（合计 100%）"
       }
      ]
     },
     {
      "id": 159,
      "org": "South32 Limited",
      "title": "Aluminium value chain sale 官方交易说明页",
      "pub_date": "官网现行（2026-12-28 核读）",
      "url": "https://www.south32.net/what-we-do/aluminium-value-chain-sale",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（africa）",
        "quote": "拟出售给 Alcoa 资产：Worsley Alumina (86%), Hillside Aluminium (100%), MRN bauxite mine (33%), Brazil Alumina refinery (36%), Brazil Aluminium smelter (40%)\n原文：Mozal Aluminium is excluded from the Transaction and remains on care and maintenance, with divestment under active consideration\n对价构成：US$3.1B upfront cash、~17.0M Alcoa 股份（US$1.0B）、约 US$750M 净债务/租赁承担、最高 US$750M 或有现金对价"
       }
      ]
     },
     {
      "id": 41,
      "org": "国际铝业协会（IAI）",
      "title": "Primary Aluminium Production（官方统计页 Includes 表与 CSV 导出）",
      "pub_date": "持续更新（本地 CSV 至 2026-11；Includes 页 2026-12-28 核读）",
      "url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（africa）",
        "quote": "Includes 原文：Africa = Cameroon, Egypt (12/1975-Present), Ghana, Mozambique (7/2000-Present), Nigeria (10/1997-Present), South Africa（六国均无 ** 未报告标记）\nCSV Africa 列重算：2024 全年 1,576 kt、2025 全年 1,615 kt、2025 1—11 月 1,478 kt、2026 1—11 月 1,078 kt（同比 −27.06%）；2026-11 86 kt vs 2025-11 133 kt（同比 −35.3%）\n2026 各月（kt）：1 月 132、2 月 116、3 月 112、4 月 90、5 月 93、6 月 92、7 月 93、8 月 91、9 月 86、10 月 87、11 月 86"
       }
      ]
     },
     {
      "id": 45,
      "org": "Alcoa Corporation（SEC EDGAR）",
      "title": "Alcoa Corporation Form 10-Q for quarterly period ended September 30, 2026（Note C AliGroup Acquisition）",
      "pub_date": "2026-10-29",
      "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（africa）",
        "quote": "On October 15, 2026, South32 shareholders approved the Transaction；Form S-4 declared effective；2026-09 完成 26 亿美元债券发行；ticking fee 5% per annum on $3,100 cash from 2026-10-15\n范围原文：AliGroup includes South32’s 86% interests in the Boddington bauxite mine and the Worsley alumina refinery... 100% interests in the Hillside aluminum smelter and idled Bayside smelter property in South Africa...（不含 Mozal）\n交割期原文：Closing is expected in the first half of 2027, subject to the satisfaction or waiver of closing conditions, including receipt of required regulatory approvals"
       }
      ]
     },
     {
      "id": 143,
      "org": "South32 Limited",
      "title": "Quarterly Report: September 2026 官方新闻发布页",
      "pub_date": "2026-10-19",
      "url": "https://www.south32.net/news-media/latest-news/quarterly-report-september-2026",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（africa）",
        "quote": "原文：On 15 October, South32 shareholders approved the sale of our aluminium value chain assets to Alcoa\n原文引 CEO Matt Daley：completion in the June 2027 half year, subject to relevant regulatory approvals；Hillside Aluminium continued to test nameplate"
       }
      ]
     },
     {
      "id": 148,
      "org": "美国地质调查局（USGS）",
      "title": "2024 Minerals Yearbook — South Africa（南非 2024 矿产年鉴）",
      "pub_date": "2026-08",
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-south-africa.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（africa）",
        "quote": "封面 August 2026；产量表 p.21 Aluminum, primary, metal 2020–2024 = 717,000 / 714,000 / 718,000 / 716,000 / 723,000 t（2024 报告值，表注数据收录至 2026-04-27）\n正文 Aluminum 段：Hillside smelter production 723,000 t in 2024 compared with 716,000 t in 2023\n设施表 p.24：Aluminum, metal — South32 Ltd. — Hillside smelter（Richards Bay）Capacity 726,000 t；未列 Bayside 冶炼行"
       }
      ]
     },
     {
      "id": 150,
      "org": "美国地质调查局（USGS）",
      "title": "2024 Minerals Yearbook — Egypt（埃及 2024 矿产年鉴）",
      "pub_date": "2026-08",
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-egypt.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（africa）",
        "quote": "产量表 p.7：Aluminum, primary, metal 2020–2024 = 260,000e / 260,000e / 280,000e / 320,000e / 300,000e t（2024 为 e 估计值；表注数据至 2026-01-22）；另有 Aluminum, secondary 100,000e t（再生铝）\n设施表 p.8：Primary, metal — Egyptalum（HCMI 92.04%、Private 7.96%）— Smelter at Nag Hammadi — 320,000 t（非 e）；另有单独一行 Secondary, metal 30,000 t"
       }
      ]
     },
     {
      "id": 153,
      "org": "美国地质调查局（USGS）",
      "title": "2024 Minerals Yearbook — Nigeria（尼日利亚 2024 矿产年鉴）",
      "pub_date": "2026-08",
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-nigeria.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（africa）",
        "quote": "封面 August 2026；p.6 表注数据收录截至 March 19, 2026\nPRODUCTION TABLE 与 FACILITIES TABLE 均无原铝产量或电解铝产能行，全文无 aluminum/aluminium/ALSCON 字样"
       }
      ]
     },
     {
      "id": 154,
      "org": "South32 Limited",
      "title": "Southern Africa 官方业务页（含 Hillside 与 Mozal 资产介绍）",
      "pub_date": "官网现行（2026-12-28 核读）",
      "url": "https://www.south32.net/what-we-do/our-locations/southern-africa",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（africa）",
        "quote": "Hillside Aluminium：100 per cent owned and operated by South32 with solid metal production capacity of 720kt per year（位于 Richards Bay，南半球最大铝厂）\nMozal Aluminium：South32 holds a 63.7 per cent share；placed on care and maintenance in March 2026 due to the inability to secure sufficient and competitively priced electricity. This means the smelter has been shut down and not currently producing aluminium"
       }
      ]
     },
     {
      "id": 160,
      "org": "Aluminium Company of Egypt（Egyptalum）",
      "title": "Egyptalum 官方网站首页（About / Chairman Message）",
      "pub_date": "官网现行（2026-12-28 核读）",
      "url": "https://www.egyptalum.com.eg/",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（africa）",
        "quote": "About 段：In April 2010, all production lines were rehabilitated and upgraded to pre-baked cells to reach 320,000 tons annually\nCEO 致辞段：Now it has become 12 wards with advanced technology and a total of 552 cells producing annually 320 thousand tons of raw and half forged aluminum"
       }
      ]
     }
    ]
   }
  },
  "oceania": {
   "name": "大洋洲",
   "iaiCol": "Oceania",
   "metricId": "os.supply.output.oceania",
   "lead": "按 IAI「Oceania」列覆盖的澳大利亚、新西兰两国整合原铝产能与产量。产能图只画两根国家整合柱：澳大利亚四大冶炼厂 100% 厂级铭牌加总 172.7 万吨/年（Tomago 59.0 + Boyne 58.4 + Portland 35.8 + Bell Bay 19.5，采用力拓 20-F 与美铝 10-K 精确法定值，USGS 2025e 年末产能对照 173.0）；新西兰 Tiwai Point 恢复后全厂约 36.0 万吨/年拆为当前在产约 33.0 + Line 4 闲置待重启约 3.0。全部数据取自 IAI、USGS、SEC 法定披露（20-F/6-K/10-K/10-Q）与公司官网公告，链接可点击追溯（复核修订日 2026-12-28）。",
   "capChartNote": "注：柱长为国家 100% 厂级产能口径（澳大利亚为四大厂 20-F / 10-K 铭牌加总；新西兰为力拓公告恢复后约 36.0 规模，其中 Line 4 对应约 3.0 万吨/年自 2020-04 闲置单列）。各段含义见图上色块图例，不要把不同口径数值相加。",
   "monthlyNote": "月份（2025 年各月 → 2026 年各月；来源：IAI 官方月度导出）",
   "kpis": [
    {
     "label": "IAI Oceania 产量（2026 年 1—11 月）",
     "value": "175.8",
     "unit": "万吨",
     "sub": "同比 +2.4%（上年同期 171.6 万吨）；2025 全年 187.8 万吨；2026-11 单月 16.0 万吨，约为 1 月的 97.6%",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/"
    },
    {
     "label": "澳大利亚四大厂铭牌加总（100%）",
     "value": "172.7",
     "unit": "万吨/年",
     "sub": "Tomago 59.0 + Boyne 58.4 + Portland 35.8 + Bell Bay 19.5（力拓 20-F 与美铝 10-K）；USGS 2025e 年末产能对照 173.0",
     "url": "https://www.sec.gov/Archives/edgar/data/863064/000162828026009531/rio-20251231.htm"
    },
    {
     "label": "新西兰 Tiwai Point 全厂规模",
     "value": "≈36.0",
     "unit": "万吨/年",
     "sub": "现有在产约 33.0 + Line 4 约 3.0（2020-04 起闲置）；Line 4 预计 2027-10 启动、2027-12 满产恢复至约 36.0",
     "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-signs-50mw-electricity-contract-to-support-line-4-restart-in-new-zealand"
    },
    {
     "label": "Portland Alcoa 权益未限产比例",
     "value": "93.9",
     "unit": "%",
     "sub": "2026-09-30 权益 Capacity 197 kt、Curtailed 12 kt（自算 (197−12)/197）；权益闲置已由 2025 年末 28 kt 持续压降",
     "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm"
    }
   ],
   "monthly": [
    {
     "period": "2025-01",
     "v": 15.7,
     "yoy": -1.9
    },
    {
     "period": "2025-02",
     "v": 14.3,
     "yoy": -2.7
    },
    {
     "period": "2025-03",
     "v": 15.8,
     "yoy": -1.9
    },
    {
     "period": "2025-04",
     "v": 15.4,
     "yoy": -1.3
    },
    {
     "period": "2025-05",
     "v": 15.7,
     "yoy": -3.1
    },
    {
     "period": "2025-06",
     "v": 15.4,
     "yoy": 0.0
    },
    {
     "period": "2025-07",
     "v": 15.8,
     "yoy": -2.5
    },
    {
     "period": "2025-08",
     "v": 16.0,
     "yoy": 3.2
    },
    {
     "period": "2025-09",
     "v": 15.6,
     "yoy": 6.8
    },
    {
     "period": "2025-10",
     "v": 16.3,
     "yoy": 6.5
    },
    {
     "period": "2025-11",
     "v": 15.6,
     "yoy": 4.0
    },
    {
     "period": "2025-12",
     "v": 16.2,
     "yoy": 3.2
    },
    {
     "period": "2026-01",
     "v": 16.4,
     "yoy": 4.5
    },
    {
     "period": "2026-02",
     "v": 14.4,
     "yoy": 0.7
    },
    {
     "period": "2026-03",
     "v": 15.9,
     "yoy": 0.6
    },
    {
     "period": "2026-04",
     "v": 15.6,
     "yoy": 1.3
    },
    {
     "period": "2026-05",
     "v": 16.1,
     "yoy": 2.5
    },
    {
     "period": "2026-06",
     "v": 15.9,
     "yoy": 3.2
    },
    {
     "period": "2026-07",
     "v": 16.6,
     "yoy": 5.1
    },
    {
     "period": "2026-08",
     "v": 16.4,
     "yoy": 2.5
    },
    {
     "period": "2026-09",
     "v": 16.1,
     "yoy": 3.2
    },
    {
     "period": "2026-10",
     "v": 16.4,
     "yoy": 0.6
    },
    {
     "period": "2026-11",
     "v": 16.0,
     "yoy": 2.6
    }
   ],
   "usgsCompare": [
    {
     "country": "澳大利亚",
     "out": 150.0,
     "cap": 173.0,
     "note": "USGS MCS 2026 同表：澳大利亚 2025e 产量 1,500 kt（150.0 万吨）、2025e 年末产能 1,730 kt（173.0 万吨/年）；2024 列产量 1,570 kt、年末产能 1,730 kt（USGS 2024 澳年鉴报告精确值为 1,575,895 t＝157.5895 万吨，MCS 的三位有效数字舍入为 1,570 kt）。新西兰未在 MCS 单列，进入全球余项 Other countries；与 IAI Oceania 2025 的 187.8 万吨（含澳新）口径不同。"
    }
   ],
   "planBars": [
    {
     "label": "Tiwai Line 4 重启",
     "v": 3,
     "kind": "ongoing",
     "tag": "2027-12满产",
     "note": "力拓 2026-11-17 公告：与 Contact Energy 签 3.5 年 50 MW 过渡电力协议（冬季月份降至 25 MW），重启自 2020-04 闲置的 Line 4；满产后预计增加约 30,000 tpy（3.0 万吨/年）铝产量、恢复全厂至约 360,000 tpa。预计 2027-10 启动、2027-12 满产；双方继续谈判至少二十年的长期 PPA。",
     "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-signs-50mw-electricity-contract-to-support-line-4-restart-in-new-zealand"
    }
   ],
   "planLegend": [
    {
     "color": "#0284c7",
     "label": "已签过渡电力协议 / 待重启投产"
    }
   ],
   "progressBars": [
    {
     "label": "Boyne 产量/铭牌",
     "short": "Boyne Island 2025 产量÷铭牌（100% 厂级）",
     "v": 86.3,
     "period": "2025（自然年）",
     "tag": "本库自算",
     "color": "#0d9488",
     "legend": "Boyne · 2025 产量÷铭牌（504/584 kt，本库自算）",
     "origin": "tool",
     "note": "本库按 Rio Tinto 2025 Form 20-F 同卷数据自算：2025 原铝产量表 Boyne Island Total（100% 厂级）504 kt ÷ 设施产能表 100% 铭牌 584,000 t/y（584 kt）= 86.3%（若用力拓 73.5% 权益产量 370 kt 则口径不同，本图统一用 100% 厂级）。力拓 Q3 报告亦指出 2026 年 Boyne 产量同比提高、运行稳定性改善。",
     "org": "Rio Tinto 20-F（数据源自年报，比例为本库计算）",
     "url": "https://www.sec.gov/Archives/edgar/data/863064/000162828026009531/rio-20251231.htm"
    },
    {
     "label": "Portland 权益未限产",
     "short": "Portland Alcoa 权益未限产比例（2026Q3 末）",
     "v": 93.9,
     "period": "2026-09-30",
     "tag": "本库自算",
     "color": "#0284c7",
     "legend": "Portland · Alcoa 权益未限产比例（2026Q3 末，本库自算）",
     "origin": "tool",
     "note": "本库按 Alcoa 2026 Q3 Form 10-Q 产能表自算：(197−12)÷197 = 93.9%（Alcoa 权益 Capacity 197 kmt、Curtailed 12 kmt）。权益闲置历史轨迹：2025-09-30 为 32 kt → 2025-12-31 为 28 kt（10-K）→ 2026-06-30 降至 13 kt → 2026-09-30 降至 12 kt；脚注 (2) 确认 2026Q2 完成 15 kmt 权益复产。是 Alcoa 权益口径而非全厂 358 kt 开工率，不折算全厂闲置吨数。",
     "org": "Alcoa Corporation（SEC 10-Q，比例为本库计算）",
     "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm"
    },
    {
     "label": "NZAS 产量/铭牌",
     "short": "NZAS Tiwai Point 2025 产量÷20-F 铭牌",
     "v": 97.5,
     "period": "2025（自然年）",
     "tag": "本库自算",
     "color": "#d97706",
     "legend": "NZAS · 2025 产量÷20-F 铭牌（315/323 kt，本库自算）",
     "origin": "tool",
     "note": "本库按 Rio Tinto 20-F 同卷自算：Tiwai Point 2025 Total（100% 厂级）产量 315 kt ÷ 20-F 设施表 Tiwai Point 铭牌 323 kt = 97.5%。注意分母 32.3 万吨为 20-F 设施表当前铭牌；若改用 2026-11 公告 Line 4 恢复后全厂约 36.0 万吨（360 kt）作分母，则比值为 315÷360 ≈ 87.5%（分母含闲置 Line 4）。2024 年产量为 29.0 万吨（受需求响应/负荷调整影响较低），2025 已回升。",
     "org": "Rio Tinto 20-F（数据源自年报，比例为本库计算）",
     "url": "https://www.sec.gov/Archives/edgar/data/863064/000162828026009531/rio-20251231.htm"
    }
   ],
   "texts": {
    "sec1Title": "现有产能 · 按国家整合",
    "sec1Lead": "大洋洲 IAI 报告列只含澳大利亚与新西兰。澳大利亚按四大原铝厂 100% 铭牌整合为一根国家柱（Tomago 59.0 + Boyne 58.4 + Portland 35.8 + Bell Bay 19.5 = 172.7 万吨/年，全部在运营）；新西兰 Tiwai Point 按力拓公告恢复后约 36.0 万吨/年规模拆为当前在产约 33.0 与 Line 4 闲置约 3.0（闲置段自 2020-04 持续至 2027 年末计划满产）。",
    "capChartTitle": "大洋洲分国原铝产能结构（万吨/年，100% 厂级口径）",
    "capChartSub": "澳大利亚 172.7（四大厂在产，USGS 2025e 对照 173.0）｜新西兰约 36.0（当前在产约 33.0 + Line 4 闲置约 3.0）；色段对应见图例",
    "sec2Lead": "左图为 IAI 官方 Oceania 列 2025-01 至 2026-11 月度产量与同比（与库内 v_os_iai_monthly 同源）；右图为 USGS MCS 2026 同表国家年末产能与 2025e 产量对照（单列情况与口径见下方说明）。",
    "monthlyTitle": "IAI 大洋洲原铝月度产量与同比（2025-01—2026-11）",
    "monthlySub": "柱：月产量（万吨，左轴）；折线：当月同比（%，右轴）；最新 2026-11 为 16.0 万吨（同比 +2.6%）",
    "usgsTitle": "外部官方锚点（USGS MCS 2026）：澳大利亚年末产能 vs 2025e 产量",
    "usgsSub": "USGS MCS 2026（2026-02-06 发布）：澳大利亚 2025e 年末产能 173.0 万吨 vs 2025e 产量 150.0 万吨；e = Estimated 估计值，原因见下方口径框",
    "sec3Title": "产能规划与影响、运行比例与事件时间线",
    "sec3Lead": "左图只画已签过渡电力协议、待 2027 年重启投产的 Tiwai Point Line 4（+3.0 万吨/年）；右图并列三条比例（两条 2025 产量/20-F 铭牌比值与一条 Alcoa 期末权益未限产比例，定义不同不可平均）。下方影响表区分复产增量与长期电力延寿。",
    "planTitle": "待重启规划项目（万吨/年产能）",
    "planSub": "本图列示 1 个规模项（3 万吨/年，单位口径见图内标签），颜色对应推进确定性见色块图例；未投产规划不计入在产供给",
    "powerTitle": "运行与未限产比例对照（口径不同）",
    "powerSub": "Boyne Island 2025 产量÷铭牌（100% 厂级） 86.3%｜Portland Alcoa 权益未限产比例（2026Q3 末） 93.9%｜NZAS Tiwai Point 2025 产量÷20-F 铭牌 97.5%（各条统计定义不同，不可平均）"
   },
   "boxTitles": {
    "capCaliber": "现有产能口径要点（国家整合、100% 厂级与权益隔离）",
    "outCaliber": "产量口径要点（自然年、100% 厂级与 USGS 口径并列防重复）",
    "usgsCaliber": "为什么用 USGS 数据？2025e 是什么？与 IAI 为何不相等？",
    "planCaliber": "Line 4 重启条件与规划图/影响表口径要点",
    "powerCaliber": "运行比例定义差异与澳新电力合同/互换协议要点"
   },
   "capSegments": [
    {
     "k": "capRun",
     "color": "#0d9488",
     "label": "当前在产 / 运营产能（100% 厂级）"
    },
    {
     "k": "capIdle",
     "color": "#d97706",
     "label": "闲置待重启产能（Line 4 对应规模）"
    }
   ],
   "capAxisNote": "原铝产能（万吨/年，100% 厂级口径）：澳大利亚为 20-F / 10-K 铭牌加总；新西兰为力拓公告恢复后约 36.0 的拆分（33.0 在产 + 3.0 闲置对应）",
   "usgsAxisNote": "USGS MCS 2026 同一表国家口径（e 为估计值、三位有效数字舍入）",
   "planAxisNote": "待重启规模（万吨/年）：已签过渡电力协议但预计 2027-12 才满产，不计入当前在产",
   "progressAxisNote": "单位：%（产量÷铭牌与期末权益未限产比例定义、时点不同，不可求均值）",
   "capPolicyNoteText": "加总说明：数字列只填纯数字（单位万吨/年），可直接复制到 Excel 求和。「复产 / 新增产能」「长期电力协议 / 延寿」「限电 / 闲置约束」性质互斥，底部只对每组非空数字给组内小计，无数值组显示「—」而不写 0，不提供跨组混合净合计。长期电力协议是保住既有产能（延寿）而非新增产能，Portland 权益内闲置与 Line 4 重启对应吨数要么属存量运行负荷、要么已在第一组计列，均不重复填入数值列。SQL 复核：SELECT period_type, COUNT(value) AS n_val, SUM(value) AS sum_wt FROM datapoint WHERE metric_id='os.supply.region.capImpact' AND caliber LIKE '[reg:oceania]%' GROUP BY period_type;",
   "capByCountry": true,
   "routeTitle": "可追溯方式说明（链接追溯模式）",
   "route": [
    "本地不保留大体积原始 PDF / HTML 副本；每条数据均附官方或公司原始网页/SEC HTML 链接（核对表、影响表、事件卡、来源墙与数据库 source.url 一致），点击即可在线核对。",
    "本区全部链接均为 tier=primary：IAI 官方统计、USGS MCS 与 Minerals Yearbook、SEC EDGAR 法定披露（Rio Tinto 20-F/6-K、Alcoa 10-K/10-Q）与力拓官网新闻稿/资产页。本地台账 data/raw/oceania/source_register.json 与 verified_web_excerpts.md 和页面引用 URL 严格一一对应。",
    "复核修订说明：本次在 Hy 初稿基础上逐项重核原文，发现并修正了 USGS 150 万吨产量重复落库、集团全球 338 万吨混入区域产量表、澳大利亚缺 Boyne 且按厂拆 4 行（非国家整合）、Portland 比例仍用 2025 年末旧闲置数（28 kt）、Bell Bay 电力协议 URL 404 失效、规划图两个空图例色块与全页多处「欧洲」标题/导语/aria-label 真显示的问题。"
   ],
   "planOutNote": "免费公开一手渠道暂缺「大洋洲区域未来原铝产量预测」序列；力拓集团 2026 原铝指引 3.25—3.45 Mt 为集团全球权益口径而非大洋洲口径，不混入本表。唯一可量化的未来产量增量节点是 Tiwai Point Line 4（满产后年产量增加约 3.0 万吨，2027-12 满产），已在上方计划产能表列示，不在本表重复造行。",
   "capCaliber": [
    "国家与厂级口径总原则：IAI 官网 Includes 表确认 Oceania = Australia, New Zealand（仅澳、新两国）。澳新冶炼厂普遍有股东合资结构（如 Boyne 力拓 73.5%、Tomago 力拓 51.55%、Portland Alcoa 55%），本图统一用 100% 厂级产能加总到国家，不使用股东权益份额加总（力拓 20-F 和 Alcoa 10-K/10-Q 的权益表若直接相加会漏掉合资伙伴份额或混入海外权益，造成错误）。",
    "澳大利亚 172.7 万吨/年 = 四大冶炼厂精确铭牌（100% 厂级）加总，且 Boyne 第二大厂不再缺失：① Tomago 59.0（Rio Tinto 20-F 设施表 590,000 t/y；力拓 Tomago 公告亦写 up to 590,000 t/y；股权 Rio Tinto 51.55%、Gove Aluminium Finance 36.05%、Norsk Hydro 12.4%，全厂只计一次）；② Boyne Island 58.4（Rio Tinto 20-F 设施表 584,000 t/y——因此 Boyne 不再只是 USGS 的 584,000e 估计值，而是有力拓法定 20-F 精确铭牌背书！股权 Rio Tinto 73.5%、YKK 9.5%、UACJ 9.29%、Southern Cross 7.71%，合计 100%；力拓 Boyne 官网资产页概括写 more than 500,000 t/y，USGS 澳年鉴设施表亦为 584,000e t，相互印证）；③ Portland 35.8（Alcoa 2025 10-K Nameplate Capacity 358 kt；USGS 澳年鉴亦列 358,000e t；Alcoa 合并权益 197 kt）；④ Bell Bay 19.5（Rio Tinto 20-F 设施表 195,000 t/y；力拓 Bell Bay 电力公告正文写 produces about 190,000 tonnes of aluminium a year 为约数，USGS 年鉴设施表列 185,000e t 偏低，本页统一采用 20-F 法定设施表精确值 19.5）。四厂相加 = 59.0+58.4+35.8+19.5 = 172.7 万吨/年，与 USGS MCS 2025e 年末产能 173.0 万吨/年仅差 0.3 万吨/年（0.17%）——高度吻合。Hy 初稿漏画 Boyne 柱、把澳大利亚拆成三行（Tomago/Portland/Bell Bay）重复国家标签，且 Bell Bay 用 ≈19.0，本次全部修正。",
    "澳大利亚柱的运行状态说明：四大厂目前全部在运营，故 172.7 全部计入在产运营段。需要注意 Portland 的权益内限产细节：Alcoa 2026 Q3 10-Q 显示截至 2026-09-30 Portland Alcoa 权益 Capacity 197 kt、Curtailed 12 kt（即 Alcoa 份额内尚有 1.2 万吨未投运，2026Q2 已完成 1.5 万吨权益复产）。由于 12 kt 是 Alcoa 权益份额口径，其他股东方是否按比例限产未披露，不能把 12 kt 直接当全厂 358 kt 的闲置吨数去切全厂柱色段，故全厂 35.8 保持在产段，Portland 权益未限产比例（93.9%）在右下比例图单独展示。",
    "新西兰约 36.0 万吨/年的拆分与多官方口径并列：① 主图锚点采用力拓 2026-11-17 Line 4 重启公告原文——「Once fully operational, the restart is expected to increase aluminium production by approximately 30,000 tonnes per year. This restores the smelter to its production capacity of approximately 360,000 tonnes per annum」（恢复后全厂生产产能约 36.0 万吨/年，Line 4 带来约 3.0 万吨/年产量增量），因此 `builtNum` 取 36.0，`capIdle` 取 Line 4 对应的 3.0，`capRun` 取现有在产对应值 36.0−3.0 = 33.0（两段相加严格等于 36.0，无灰色残差图例）。② 并列官方交叉值：Rio Tinto 20-F 设施表 Tiwai Point 列 323,000 t/y（32.3 万吨）（与 33.0 的约数差 0.7 万吨，因公告用 approximately 约数口径），USGS 2024 新西兰矿产年鉴设施表列 NZAS Tiwai Point 产能 350,000e t（35.0 万吨，e 估计）。因三者均为官方来源但精度/定义不同，本页如实并列不强行抹平。③ 股权与状态：力拓 20-F 确认 NZAS 当前 Rio Tinto 权益 100%、Tiwai Point 100% 产量；Line 4 自 2020 年 4 月起闲置（公告原文 Line 4 has been idle since April 2020），目前属已签过渡电力协议、待 2027 年重启状态，不是已投运产能。"
   ],
   "outCaliber": [
    "IAI 官方月度序列（Oceania 列）由 SQL 规则视图直接供给：Oceania 液态原铝，单位 kt ÷10 换算万吨。2025 全年 187.8 万吨（2024 全年 186.3 万吨，同比 +0.8%）；2026 年 1—11 月累计 175.8 万吨，上年同期 171.6 万吨，同比 +2.45%；2026-11 单月 16.0 万吨，当月同比 +2.60%。与海外总览页及库内 v_os_iai_* 视图同一序列。",
    "本表与库内防重复纪律（本次修正 Hy 两处污染）：① USGS 澳大利亚 2025e 产量 150.0 万吨只在右图 `usgsCompare` 落库一次（`pkey=2025e`），不再同时放进 `curOut`（Hy 初稿两边各放一次导致库内两条 150.0）；② 删除 Hy 放入 `curOut` 的「Rio Tinto 集团权益原铝产量（全球）338.0 万吨」——该数（3,380 kt，20-F 核实）是力拓全球权益口径（含加拿大、冰岛、巴西等海外权益），混入大洋洲 `output` 指标属于严重口径污染；本页不再把它放进任何产量行。③ 公司产量按国家主体整合：力拓澳三厂（Tomago+Boyne+Bell Bay）2025 合计 126.8 万吨只列一行（单厂数写进 caliber 不另立子行，防止 SQL SUM 翻倍），Portland 2025 产量未在 Alcoa 10-K 单列故不自行估算补齐；NZAS 单列新西兰 2025 产量 31.5 万吨（力拓 20-F 同表 Total 100% 口径，力拓全球权益表因 NZAS 100% 持股而相等）。",
    "2025 年公司 100% 厂级产量与产能利用率细节（全部出自 Rio Tinto 20-F 同一年报表，100% Total 列）：Tomago 2025 产量 57.4 万吨（574 kt，2024 为 587 kt）÷ 铭牌 59.0 = 97.3% 负荷水平（供参考，未单独画比例条）；Boyne Island 50.4 万吨（504 kt，2024 为 507 kt）÷ 铭牌 58.4 = 86.3%；Bell Bay 19.0 万吨（190 kt，2024 为 187 kt）÷ 20-F 铭牌 19.5 = 97.4%（Bell Bay 官网资产页另显示 189 kt 整数，公告约 190,000 t/y，差异为四舍五入/约数）。澳三厂相加 57.4+50.4+19.0 = 126.8 万吨（1,268 kt），加上未单列的 Portland 才是澳大利亚全国产量——这也解释了为什么 USGS 澳大利亚 2025e 产量 150.0 万吨与 IAI 澳新合计 187.8 万吨之间存在缺口（USGS 150.0 + NZAS 31.5 = 181.5 万吨，仍比 IAI 187.8 少 6.3 万吨，源于 USGS 估计舍入与 IAI 报告覆盖口径差异，不强行闭合）。",
    "2024 年与 2025 年分国官方锚点对照（USGS 矿产年鉴补位）：USGS 2024 澳大利亚矿产年鉴（p.10）原铝产量 1,575,895 t（157.5895 万吨，报告精确值，不带 e）（2020—2023 为 1,582,947 / 1,558,529 / 1,509,646 / 1,555,474 t；MCS 表 2024 列 1,570 kt 为三位有效数字舍入）。USGS 2024 新西兰矿产年鉴（p.4）原铝产量 290,000 t（29.0 万吨，报告值）（2020—2023 为 333,000 / 333,000 / 336,000 / 334,000 t），与力拓 20-F 同表 Tiwai Point 2024 Total 290 kt 完全一致！2024 新西兰产量明显低于往年，而 2025 年 NZAS 回升至 31.5 万吨（+2.5 万吨）——注意 2024（29.0）与 2025（31.5）年份不同，不可直接相减当长期缺口，恰好说明 2024 低基数在 2025 得到修复。"
   ],
   "usgsCaliber": [
    "为什么引用 USGS：USGS（美国地质调查局）National Minerals Information Center 的 MCS 与矿产年鉴是免费公开的政府官方矿产统计。IAI 免费序列只有澳新合并的 Oceania 月度产量，没有分国年末产能；USGS MCS 2026 单列了澳大利亚的年末产能与年度产量估计，因此作为澳大利亚的独立官方对照锚点放在右图。",
    "2025e 是什么、2025 已结束为何还标 e：MCS 2026 于 2026 年 2 月出版（Hy 台账写 2026-02-06 发布），表内 2025e 的 e = Estimated（估计值）——出版时点距 2025 年末仅一个月，各国最终产量与年末产能盘点尚未汇编完成，USGS 先给官方估计值并在后续修订。澳大利亚 2025e 产量 1,500 kt（150.0 万吨）与年末产能 1,730 kt（173.0 万吨/年）就是这一口径；USGS 估计数按不超过三位有效数字舍入（所以 2024 产量 1,575,895 t 在 MCS 表里显示为 1,570 kt）。",
    "为什么 USGS 150.0 万吨加 NZAS 31.5 万吨仍比 IAI 187.8 万吨少 6.3 万吨：① USGS 150.0 是 2025e 估计值（三位有效数字舍入，实际年鉴 2024 报告值已达 157.59 万吨，可见 USGS 对 2025 的估计偏保守或时点较早）；② IAI Oceania 含报告企业与 IAI 估计口径的澳新合计，且可能随成员补报修订；③ NZAS 31.5 是公司财年外自然年 100% 厂级口径。三者主体覆盖与估计方法不同，按纪律并列呈现、不强行对齐，也绝不拿 USGS Other countries（2025e 7,000 kt，全球余项）冒充新西兰或大洋洲数据。",
    "矿产年鉴的补位价值：USGS 2024 矿产年鉴澳大利亚卷与新西兰卷封面均为 2026 年 8 月出版（数据收录截止分别为 2026 年 1 月等，详见各表注）。年鉴给出 2024 年精确到吨的报告产量（澳 1,575,895 t、新 290,000 t）与设施表，弥补了 MCS 对新西兰不点名和新澳只有三位有效数字的局限；但年鉴设施表多数带 e（如澳四厂 358e/584e/185e/590e、新 350e），因此产能主柱优先采用公司 10-K/20-F 精确铭牌。"
   ],
   "planCaliber": [
    "规划图为什么只画一条蓝段且图例只有一项：大洋洲未来可量化的原铝供给增量中，唯一已签电力协议并给出官方投产时间表的现有冶炼厂项目是 Tiwai Point Line 4 重启（+3.0 万吨/年）——力拓 2026-11-17 公告确认 3.5 年 50 MW 过渡电力协议已签、预计 2027-10 启动、2027-12 满产，但它尚未投产，所以归入 `ongoing`（蓝段）。因此 `planLegend` 只列这一条蓝色图例项，消除 Hy 初稿只画一根蓝条却挂绿、蓝、橙三个图例造成的两个空图例色块。大洋洲区内目前没有已公告官方吨数的其他新建电解铝规划项目，不拿媒体传闻凑数。",
    "Line 4 重启的条件与电力细节（2026-11-17 公告原文核对）：与 Contact Energy 签订 3.5 年、50 MW 电力协议（bridging agreement 过渡协议），可动用 predominantly renewable energy；为保障新西兰冬季整体能源安全，协议结构规定冬季月份（winter months）供应量降至 25 MW；启动时点为 2027 年 10 月（October 2027）（此前需运行准备与调试），满产预计 2027 年 12 月（December 2027）；满产后增加约 30,000 tpy、使全厂恢复至约 360,000 tpa（约占力拓澳新冶炼产能 3%）。双方同时继续谈判可让 Line 4 运行「至少二十年」（the next two decades at least）的长期 PPA——长期 PPA 尚未签署，所以影响表只把已有协议支撑的 +3.0 计入「复产 / 新增产能」组小计（+3），长期 PPA 事项本身不额外加吨数。",
    "影响表为什么把长期电力协议记为「—」而不加吨数：Tomago、Boyne、Bell Bay 三份 2026 年政府—电力方—公司协议都是既有冶炼厂延寿与电力成本保障安排（分别保住现有 59.0、58.4、约 19.5 万吨产能避开 2028/2029/2026 年底合同到期断供风险），不改变铭牌吨数，因此归入「长期电力协议 / 延寿」组且 `capNum` 全空（组小计显示「—」而非 0），既不把已有 172.7 在产产能重复算成新增，也不虚报吨数。Portland 权益闲置从 28 kt 降至 12 kt 属存量运行负荷改善（且权益口径未换算全厂），放在「限电 / 闲置约束」组记「—」作文字跟踪。"
   ],
   "powerCaliber": [
    "右图三条比例定义不同：① Boyne 86.3% 与 ③ NZAS 97.5% 均为 2025 自然年「100% 厂级产量 ÷ 20-F 设施表 100% 铭牌」（分母分别为 584 kt、323 kt；NZAS 若换用恢复 Line 4 后约 360 kt 分母则为约 87.5%）；② Portland 93.9% 是 2026-09-30 期末 Alcoa 权益份额未限产比例（(197−12)÷197，替代 Hy 使用的 2025 年末旧数 85.8%），权益口径且为期末时点。三条均标 origin=tool（本库按官方披露数字计算），不可求均值或当同一物理指标排名。",
    "Portland 电价机制（Alcoa 10-K 原文，区别现货与金融互换）：Portland 从维多利亚州国家电力市场（NEM）现货市场购电，通过 fixed-for-floating swap（固定换浮动互换）合同管理电价敞口。原与 AGL Hydro Partnership、Origin、Alinta 合计 587 MW 的互换合同于 2026-06-30 到期；Alcoa 于 2023 年 8 月和 2024 年 9 月与 AGL Hydro Partnership 新签合计 587 MW 的九年固定换浮动互换合同，自 2026-07-01 起生效。注意这是金融价格互换对冲（underlying PPA 关系见 10-K），不是直接锁定全厂到户电价的直供电合同；10-K 亦注明相关互换用于管理长期 PPA 下的电价波动风险。Portland 全厂铭牌 35.8 万吨/年、Alcoa 权益 19.7 万吨（55%）。",
    "Tomago 电力与股权（2026-08 公告原文）：现 AGL 电力合同 2028-12-31 到期，新安排为 10 年期 PPA 至 2038 年（自现合同到期后接续），自 2033 年起电力 100% 来自可再生来源；Tomago 配套承诺在 2026—2038 年间进行 A$1.1 billion（实际值） 冶炼厂投资（其中 A$100M 用于脱碳倡议），并继续向新州电网提供大规模需求响应服务。力拓公告测算 2033 年 100% 可再生供电后每年可减少 Scope 1/2 排放 710 万吨。股权：Rio Tinto 51.55%、Gove Aluminium Finance 36.05%、Norsk Hydro 12.4%。",
    "Boyne 电力与可再生 PPA 组合（2026-03 公告与官网）：Boyne 现电力合同 2029 年到期；昆士兰政府与澳联邦政府达成为期 10 年至 2040 年合计 A$2 billion 的投资支持安排，确保 Boyne 在现合同到期后持续生产至至少 2040 年。力拓在昆士兰已签约可再生电力 超过 2.8 GW（另配超 600 MW 储能），按公告口径包括：Upper Calliope 光伏 1.1 GW、Bungaban 风电 1.1 GW、Smoky Creek & Guthrie’s Gap 光伏储能 540 MW / 2,160 MWh、Lightsource bp Lower Wonga 40% 份额 112 MWac / 约 3 小时（324 MWh）储能（另有 Boyne 官网列举口径）。Boyne 20-F 铭牌 58.4 万吨/年。",
    "Bell Bay 与 NZAS 电力保障：① Bell Bay（力拓 100%）：2026-09-30（美东）/10-01（澳本地）三方协议使 Hydro Tasmania 继续供电至 2031-12-31，澳联邦与塔州政府提供额外支持维持国际竞争力（原合同 2026-12-31 到期），属于延寿保障而非新增产能（注意 Hy 原引的力拓 Bell Bay 新闻 URL 少了连字符已 404 失效，本次已换成经实测 HTTP 200 的正确 URL）。② NZAS：Rio Tinto NZAS 官网确认 2024 年 5 月签署 20 年电力安排，由新西兰南岛多元化可再生电力组合支撑高纯度低碳铝生产（官网未列具体 MW 数，本页不引用未经本次核实的 572 MW 数值）；叠加 2026-11-17 Contact Energy 3.5 年 50 MW（冬季 25 MW）过渡协议支持 Line 4。大洋洲无免费统一口径的大工业含税电价统计序列，故右下画运行比例而非电价图。"
   ],
   "sourceGroups": [
    {
     "group": "官方统计：IAI 与 USGS（MCS 与 2024 矿产年鉴澳新卷）",
     "items": [
      {
       "label": "IAI Primary Aluminium Production（Oceania = 澳、新与官方 CSV）",
       "url": "https://international-aluminium.org/statistics/primary-aluminium-production/"
      },
      {
       "label": "USGS MCS 2026 铝分册（澳 2025e 1,500 / 1,730 kt）",
       "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
      },
      {
       "label": "USGS 2024 矿产年鉴·澳大利亚卷（2024 报告产量 1,575,895 t）",
       "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-australia.pdf"
      },
      {
       "label": "USGS 2024 矿产年鉴·新西兰卷（2024 报告产量 290,000 t）",
       "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-new-zealand.pdf"
      }
     ]
    },
    {
     "group": "SEC 法定披露（20-F / 6-K / 10-K / 10-Q）",
     "items": [
      {
       "label": "Rio Tinto 2025 Form 20-F（澳新分厂 100% 铭牌与 2025 产量）",
       "url": "https://www.sec.gov/Archives/edgar/data/863064/000162828026009531/rio-20251231.htm"
      },
      {
       "label": "Rio Tinto 2026 Q3 运营报告（SEC 6-K 附件：100% 分厂产量与官方日期索引）",
       "url": "https://www.sec.gov/Archives/edgar/data/863064/000086306426000041/ex1prodresults.htm"
      },
      {
       "label": "Alcoa 2025 Form 10-K（Portland 铭牌 358 / 权益 197 kt 与 587 MW 互换）",
       "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526077167/aa-20251231.htm"
      },
      {
       "label": "Alcoa 2026 Q3 Form 10-Q（Portland 权益闲置降至 12 kt、Q2 完成 15 kt 复产）",
       "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm"
      }
     ]
    },
    {
     "group": "力拓官方新闻稿与资产页（全部经 HTTP 200 核读）",
     "items": [
      {
       "label": "力拓公告：Tiwai Line 4 签 50 MW 过渡协议（2026-11-17）",
       "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-signs-50mw-electricity-contract-to-support-line-4-restart-in-new-zealand"
      },
      {
       "label": "力拓公告：Tomago 10 年 PPA 至 2038（2033 起 100% 可再生）",
       "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-welcomes-agreement-to-secure-long-term-future-of-tomago-aluminium"
      },
      {
       "label": "力拓公告：Bell Bay 供电至 2031-12-31（已修复 Hy 的 404 链接）",
       "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-tasmanian-government-and-commonwealth-government-secure-the-future-of-bell-bay-aluminium-until-2031"
      },
      {
       "label": "力拓公告：Boyne 两级政府 A$2bn 支持至 2040",
       "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-queensland-and-commonwealth-secure-long-term-future-for-boyne-aluminium-smelter-at-gladstone"
      },
      {
       "label": "力拓 Boyne 资产页（>50 万吨概数与 2.8GW 可再生组合）",
       "url": "https://www.riotinto.com/en/operations/anz/gladstone/boyne-smelters-ltd"
      },
      {
       "label": "力拓 NZAS 资产页（2024-05 签 20 年电力安排）",
       "url": "https://www.riotinto.com/en/operations/anz/nzas"
      }
     ]
    }
   ],
   "curCap": [
    {
     "country": "澳大利亚",
     "company": "四大冶炼厂 100% 厂级铭牌加总：Tomago 59.0 + Boyne 58.4 + Portland 35.8 + Bell Bay 19.5",
     "operating": "四厂全部在运营：2025 产量 Tomago 57.4、Boyne 50.4、Bell Bay 19.0 万吨（20-F 100% 口径），Portland 全厂在运但 Alcoa 权益内尚有 1.2 万吨限产（2026-09-30）",
     "built": "172.7",
     "builtNum": 172.7,
     "opNum": null,
     "capRun": 172.7,
     "capRestart": 0,
     "capIdle": 0.0,
     "status": "四厂全部计入当前在产运营段（USGS MCS 2025e 年末产能对照 173.0，差 0.3）。Portland 权益内 1.2 万吨限产属股东份额口径且未披露其他股东是否同比例限产，不在全厂柱硬切色段，由右下权益未限产比例展示。",
     "caliber": "Tomago 590,000、Boyne 584,000、Bell Bay 195,000 t/y 引 Rio Tinto 2025 Form 20-F 设施表（100% ownership basis）；Portland 358 kt 引 Alcoa 2025 10-K Nameplate Capacity。合计 59.0+58.4+35.8+19.5 = 172.7。Boyne 补入使澳第二大厂不再缺席；Bell Bay 采用 20-F 精确 19.5 而非新闻稿约数 19.0。",
     "asof": "2025 年末铭牌—2026Q3 运行状态",
     "url": "https://www.sec.gov/Archives/edgar/data/863064/000162828026009531/rio-20251231.htm"
    },
    {
     "country": "新西兰",
     "company": "Tiwai Point / NZAS（Rio Tinto 100%）：现有在产约 33.0 + Line 4 闲置约 3.0",
     "operating": "三线运行中（2025 产量 31.5 万吨、2026 年 1—9 月力拓 Q3 报告 Tiwai Point 100% 产量 249 kt）；Line 4 自 2020-04 闲置，已签过渡电力协议预计 2027-10 重启、2027-12 满产",
     "built": "36.0",
     "builtNum": 36.0,
     "opNum": null,
     "capRun": 33.0,
     "capRestart": 0,
     "capIdle": 3.0,
     "status": "柱长按力拓公告恢复后全厂约 36.0 规模列示，拆为当前在产对应约 33.0（=36.0−3.0）与 Line 4 闲置对应约 3.0，两段闭合无残差。33.0 与 3.0 均对应公告 approximately 约数口径。",
     "caliber": "Rio Tinto 2026-11-17 公告：restart ... increase aluminium production by approximately 30,000 tonnes per year；restores ... approximately 360,000 tonnes per annum。交叉口径：Rio Tinto 20-F 设施表 Tiwai Point 323,000 t/y（32.3 万吨）；USGS 2024 新西兰年鉴设施表 350,000e t（e 估计）。",
     "asof": "2026-11（Line 4 公告恢复后口径）",
     "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-signs-50mw-electricity-contract-to-support-line-4-restart-in-new-zealand"
    }
   ],
   "curOut": [
    {
     "metric": "大洋洲区域合计（IAI Oceania）",
     "country": "大洋洲",
     "period": "2025",
     "pkey": "2025",
     "ptype": "年度(月加总)",
     "value": "187.8",
     "num": 187.8,
     "unit": "万吨",
     "caliber": "IAI Oceania 列 2025 年 12 个月官方月度值加总（1,878 kt ÷10）＝187.8 万吨，同比 +0.8%；由 SQL 视图 v_os_iai_period 实时给出，与海外总览页同源。",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "_src": "v_os_iai_period"
    },
    {
     "metric": "大洋洲区域合计（IAI Oceania）",
     "country": "大洋洲",
     "period": "2026 年 1—11 月",
     "pkey": "2026-01/2026-11",
     "ptype": "累计(月加总)",
     "value": "175.8",
     "num": 175.8,
     "unit": "万吨",
     "caliber": "IAI Oceania 列 2026 年 1—11 月官方月度值累计（1,758 kt ÷10）＝175.8 万吨；上年同期 171.6 万吨，同比 +2.45%。与海外总览页 1—11 月区域列同一 SQL 序列。",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "_src": "v_os_iai_period"
    },
    {
     "metric": "大洋洲月度值（IAI Oceania）",
     "country": "大洋洲",
     "period": "2026-11",
     "pkey": "2026-11",
     "ptype": "月度",
     "value": "16.0",
     "num": 16.0,
     "unit": "万吨",
     "caliber": "IAI Oceania 列 2026-11 单月官方值（160 kt ÷10）＝16.0 万吨，当月同比 +2.6%；与月度柱线图最后一根柱同源。",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "_src": "v_os_iai_monthly"
    },
    {
     "metric": "力拓澳大利亚三厂原铝产量合计（Tomago＋Boyne＋Bell Bay）",
     "country": "澳大利亚",
     "period": "2025 自然年",
     "pkey": "2025",
     "ptype": "年度(公司披露)",
     "value": "126.8",
     "num": 126.8,
     "unit": "万吨",
     "caliber": "Rio Tinto 2025 Form 20-F 产量表（Total 100% basis，kt）：Tomago 574（57.4 万吨）＋Boyne Island 504（50.4 万吨）＋Bell Bay 190（19.0 万吨）＝1,268 kt（126.8 万吨，三厂官方披露值相加）。只列合计一行防子母重复；注意不含澳大利亚第四厂 Portland（Alcoa 10-K 未单列其产量），故不等于全澳总产量。",
     "url": "https://www.sec.gov/Archives/edgar/data/863064/000162828026009531/rio-20251231.htm"
    },
    {
     "metric": "NZAS Tiwai Point 原铝产量（100% 厂级）",
     "country": "新西兰",
     "period": "2025 自然年",
     "pkey": "2025",
     "ptype": "年度(公司披露)",
     "value": "31.5",
     "num": 31.5,
     "unit": "万吨",
     "caliber": "Rio Tinto 2025 Form 20-F 产量表 Tiwai Point（New Zealand）：2025 Production Total 315 kt（Rio Tinto 权益 100%），2024 为 290 kt（29.0 万吨，与 USGS 2024 新西兰年鉴报告值完全一致）。",
     "url": "https://www.sec.gov/Archives/edgar/data/863064/000162828026009531/rio-20251231.htm"
    },
    {
     "metric": "澳大利亚原铝产量（USGS 2024 矿产年鉴）",
     "country": "澳大利亚",
     "period": "2024（USGS 年鉴报告值）",
     "pkey": "2024",
     "ptype": "年度(USGS年鉴)",
     "value": "157.5895",
     "num": 157.5895,
     "unit": "万吨",
     "caliber": "USGS Minerals Yearbook 2024 Australia（2026-08 出版）p.10 Production Table：Aluminum, primary, metal 2024 为 1,575,895 t（不带 e 报告精确值，精确换算 157.5895 万吨；2020—2023 为 1,582,947 / 1,558,529 / 1,509,646 / 1,555,474 t）。MCS 2026 表内 2024 列 1,570 kt 为三位有效数字舍入。",
     "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-australia.pdf"
    },
    {
     "metric": "新西兰原铝产量（USGS 2024 矿产年鉴）",
     "country": "新西兰",
     "period": "2024（USGS 年鉴报告值）",
     "pkey": "2024",
     "ptype": "年度(USGS年鉴)",
     "value": "29.0",
     "num": 29.0,
     "unit": "万吨",
     "caliber": "USGS Minerals Yearbook 2024 New Zealand（2026-08 出版）p.4 Production Table：Aluminum, primary, metal 2024 为 290,000 t（不带 e 报告值＝29.0 万吨；2020—2023 为 333,000 / 333,000 / 336,000 / 334,000 t，表注数据至 2026-01-14）。与力拓 20-F 2024 Tiwai 290 kt 一致；与上方 NZAS 2025 的 31.5 万吨属不同年份。",
     "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-new-zealand.pdf"
    }
   ],
   "planCap": [
    {
     "project": "Tiwai Point Line 4 重启（新西兰）",
     "country": "新西兰",
     "addition": "+3.0 万吨/年（公告约数 approximately 30,000 tpy；全厂恢复至约 36.0 万吨/年）",
     "addNum": 3.0,
     "start": "2026-11-17 签 3.5 年 50 MW 过渡协议；预计 2027-10 启动、2027-12 满产",
     "status": "已签过渡电力协议、待重启投产（计入影响表「复产 / 新增产能」组 +3，未计入当前在产）",
     "caliber": "Rio Tinto 2026-11-17 公告：Line 4 自 2020-04 闲置；冬季月份供电降至 25 MW；双方继续谈判至少二十年长期 PPA（长期 PPA 尚未签署，不另加吨数）。",
     "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-signs-50mw-electricity-contract-to-support-line-4-restart-in-new-zealand"
    }
   ],
   "planOut": [],
   "capPolicy": [
    {
     "date": "2026-11-17",
     "group": "复产 / 新增产能（已签过渡电力协议）",
     "item": "Tiwai Point Line 4 重启：签 3.5 年 50 MW 电力协议（冬季降至 25 MW）",
     "capNum": 3.0,
     "valueText": "3",
     "condition": "正数=待投产复产规模：公告预计增加 aluminium production by approximately 30,000 tonnes per year（3.0 万吨/年），恢复全厂至约 360,000 tpa。预计 2027-10 启动、2027-12 满产；目前仅签过渡电力协议（冬季 25 MW），长期至少 20 年 PPA 仍在谈判，未投产前不计入当前在产。",
     "org": "Rio Tinto（官方新闻公告）",
     "pkey": "2027-12",
     "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-signs-50mw-electricity-contract-to-support-line-4-restart-in-new-zealand"
    },
    {
     "date": "2026-09-30 / 2026-10-01",
     "group": "长期电力协议 / 延寿（存量产能保障）",
     "item": "Bell Bay 供电由 Hydro Tasmania 续供至 2031-12-31（澳联邦与塔州政府额外支持）",
     "capNum": null,
     "valueText": "—",
     "condition": "延寿保障既有产能、不新增吨数，记「—」：原 Hydro Tasmania 合同 2026-12-31 到期，新协议延至 2031-12-31（公告注明 Bell Bay 年产约 190,000 吨铝，20-F 铭牌为 19.5 万吨）。本次已修复 Hy 原稿失效 404 的 URL，改用有效官方新闻稿链接（日期为美东 9-30 发稿 / 澳本地 10-01）。",
     "org": "Rio Tinto / Hydro Tasmania / 澳与塔州政府",
     "pkey": "2031",
     "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-tasmanian-government-and-commonwealth-government-secure-the-future-of-bell-bay-aluminium-until-2031"
    },
    {
     "date": "2026-08-12 / 2026-08-13",
     "group": "长期电力协议 / 延寿（存量产能保障）",
     "item": "Tomago 签 10 年 PPA 至 2038（2028 年底现合同到期后接续，2033 起 100% 可再生）",
     "capNum": null,
     "valueText": "—",
     "condition": "延寿保障 59.0 万吨/年铭牌（不新增），记「—」：10 年 PPA 自现 AGL 合同 2028-12-31 到期后起算至 2038；2033 起 100% 可再生供电；Tomago 配套 A$1.1bn 实际值投资（含 A$100M 脱碳）。日期为美东 8-12 发稿 / 澳本地 8-13（力拓 Q3 媒体索引列 13 August 2026）。",
     "org": "Rio Tinto / Tomago / 澳联邦与新州政府",
     "pkey": "2038",
     "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-welcomes-agreement-to-secure-long-term-future-of-tomago-aluminium"
    },
    {
     "date": "2026-03-24 / 2026-03-25",
     "group": "长期电力协议 / 延寿（存量产能保障）",
     "item": "Boyne：昆士兰与联邦政府 A$2bn 支持至 2040，现合同 2029 到期后续产至少至 2040",
     "capNum": null,
     "valueText": "—",
     "condition": "延寿保障 58.4 万吨/年铭牌（不新增），记「—」：两级政府 10 年合计投资 A$2 billion（至 2040），叠加力拓已签超 2.8 GW 可再生电力 PPA 组合（Upper Calliope 1.1 GW、Bungaban 1.1 GW 等），确保 2029 年现电力合同到期后续产至少至 2040。日期为美东 3-24 / 澳本地 3-25。",
     "org": "Rio Tinto / 昆士兰政府 / 澳联邦政府",
     "pkey": "2040",
     "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-queensland-and-commonwealth-secure-long-term-future-for-boyne-aluminium-smelter-at-gladstone"
    },
    {
     "date": "2026-09-30（10-29 季报披露）",
     "group": "限电 / 闲置约束（口径不同不加总）",
     "item": "Portland Alcoa 权益内闲置由 2025 年末 28 kt 降至 12 kt（Q2 完成 15 kt 复产）",
     "capNum": null,
     "valueText": "—",
     "condition": "记「—」不折算全厂吨数：Alcoa Q3 10-Q 确认 2026-09-30 Portland Alcoa 权益 Capacity 197 kt、Curtailed 12 kt（未限产比例 93.9%，已更新进右下图替代旧 85.8%）；历史 Curtailed 轨迹为 2025-09-30 32 kt → 2025 年末 28 kt → 2026-06-30 13 kt → 2026-09-30 12 kt。属 Alcoa 权益份额口径（非全厂 358 kt 口径），且部分已恢复部分仍闲置，不混入产能增减数字列。",
     "org": "Alcoa Corporation（SEC 10-Q）",
     "pkey": "2026-09-30",
     "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm"
    },
    {
     "date": "2024 年（2026-08 年鉴披露）",
     "group": "限电 / 闲置约束（口径不同不加总）",
     "item": "新西兰 Tiwai Point 2024 原铝产量降至 29.0 万吨（低于往年 33.3—33.6 万吨平台）",
     "capNum": null,
     "valueText": "—",
     "condition": "USGS 2024 新西兰年鉴报告 2024 产量 290,000 t（力拓 20-F 2024 Tiwai 亦列 290 kt），年鉴未给出统一的产能削减吨数；2025 年产量已回升至 31.5 万吨，属于年度负荷波动历史背景，不作当前产能减产数字加总。",
     "org": "USGS 2024 矿产年鉴新西兰卷 / Rio Tinto 20-F",
     "pkey": "2024",
     "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-new-zealand.pdf"
    }
   ],
   "events": [
    {
     "date": "2026-11-17",
     "org": "Rio Tinto",
     "type": "Line 4 重启协议",
     "tone": "good",
     "title": "力拓与 Contact Energy 签 3.5 年 50 MW 协议支持 Tiwai Line 4 重启（+3 万吨/年）",
     "impact": "2027-10 启动、2027-12 满产后恢复全厂约 36 万吨/年",
     "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-signs-50mw-electricity-contract-to-support-line-4-restart-in-new-zealand"
    },
    {
     "date": "2026-10-14",
     "org": "Rio Tinto（SEC 6-K）",
     "type": "季度运营报告",
     "tone": "good",
     "title": "力拓 Q3 运营报告：Pacific 冶炼电力重签进展顺利；Boyne Q3 产量同比增长",
     "impact": "Q3 100% 厂级产量：Boyne 130 kt、Tomago 147 kt、Bell Bay 48 kt、Tiwai 84 kt",
     "url": "https://www.sec.gov/Archives/edgar/data/863064/000086306426000041/ex1prodresults.htm"
    },
    {
     "date": "2026-10-01",
     "org": "Rio Tinto / 澳与塔州政府",
     "type": "长期电力延寿",
     "tone": "good",
     "title": "Bell Bay 与 Hydro Tasmania 电力供应协议延长至 2031 年底（美东 9-30 / 澳 10-1 公告）",
     "impact": "消除 2026 年底合同到期风险，保障约 19.5 万吨铭牌持续运营",
     "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-tasmanian-government-and-commonwealth-government-secure-the-future-of-bell-bay-aluminium-until-2031"
    },
    {
     "date": "2026-10-29",
     "org": "Alcoa（SEC 10-Q）",
     "type": "限产恢复进度",
     "tone": "good",
     "title": "Alcoa Q3 10-Q：Portland 权益闲置降至 12 kt（Q2 已完成 15 kt 复产）",
     "impact": "Portland Alcoa 权益未限产比例由 2025 年末 85.8% 升至 93.9%",
     "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm"
    },
    {
     "date": "2026-08-13",
     "org": "Rio Tinto / Tomago",
     "type": "长期电力延寿",
     "tone": "good",
     "title": "Tomago 达成为期 10 年至 2038 年的电力购买协议，2033 年起 100% 可再生电力",
     "impact": "锁定澳最大冶炼厂（铭牌 59.0 万吨）2028 年后的长期电力路径",
     "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-welcomes-agreement-to-secure-long-term-future-of-tomago-aluminium"
    },
    {
     "date": "2026-07-01",
     "org": "Alcoa（10-K 披露合同条款）",
     "type": "电价互换生效",
     "tone": "policy",
     "title": "Portland 与 AGL 新签的 587 MW 九年期固定换浮动互换合同自 7 月 1 日起生效",
     "impact": "接续 6-30 到期的旧互换组合，管理 NEM 现货电价波动敞口",
     "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526077167/aa-20251231.htm"
    },
    {
     "date": "2026-03-25",
     "org": "Rio Tinto / 昆士兰与联邦政府",
     "type": "长期电力延寿",
     "tone": "good",
     "title": "Boyne 获两级政府 A$20 亿支持框架（至 2040），2029 年合同到期后生产至少延至 2040",
     "impact": "保障澳大利亚第二大厂（58.4 万吨铭牌）长期电力可负担性",
     "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-queensland-and-commonwealth-secure-long-term-future-for-boyne-aluminium-smelter-at-gladstone"
    },
    {
     "date": "2026-08（年鉴出版）",
     "org": "USGS",
     "type": "官方年鉴锚点",
     "tone": "neutral",
     "title": "USGS 2024 矿产年鉴澳新卷给出 2024 报告产量：澳大利亚 157.59 万吨、新西兰 29.0 万吨",
     "impact": "提供比 MCS 三位有效数字更精确的分国 2024 产量锚点",
     "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-australia.pdf"
    },
    {
     "date": "2026-11",
     "org": "IAI",
     "type": "月度产量",
     "tone": "good",
     "title": "IAI 大洋洲 2026 年 1—11 月产量 175.8 万吨（同比 +2.45%），11 月 16.0 万吨（+2.56%）",
     "impact": "区域月度产量延续温和增长态势",
     "url": "https://international-aluminium.org/statistics/primary-aluminium-production/"
    }
   ],
   "usgsOutYearLabel": "2025e",
   "powerPrices": [],
   "capPolicyGroups": [
    {
     "group": "复产 / 新增产能（已签过渡电力协议）",
     "subtotal": "3",
     "sumValue": 3.0,
     "numericCount": 1,
     "rowCount": 1,
     "caption": "本组数值行加总（共 1 行带数字）"
    },
    {
     "group": "长期电力协议 / 延寿（存量产能保障）",
     "subtotal": "—",
     "sumValue": null,
     "numericCount": 0,
     "rowCount": 3,
     "caption": "本组数值行加总（共 0 行带数字）"
    },
    {
     "group": "限电 / 闲置约束（口径不同不加总）",
     "subtotal": "—",
     "sumValue": null,
     "numericCount": 0,
     "rowCount": 2,
     "caption": "本组数值行加总（共 0 行带数字）"
    }
   ],
   "impactByKind": [
    {
     "tonnage_kind": "ongoing_nominal",
     "row_count": 1,
     "sum_value": 3.0,
     "neg_sum": null,
     "pos_sum": 3.0
    }
   ],
   "v2": {
    "dataAsOf": "2026-11",
    "curYear": 2026,
    "upto": 11,
    "comparisonYear": "2025",
    "reviewDue": [
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_event:oceania:8",
      "title": "IAI 大洋洲 2026 年 1—11 月产量 175.8 万吨（同比 +2.45%），11 月 16.0 万吨（+2.56%）",
      "due_date": "2026-11-30",
      "date_precision": "month",
      "days_delta": -29,
      "status": "active"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_event:oceania:0",
      "title": "力拓与 Contact Energy 签 3.5 年 50 MW 协议支持 Tiwai Line 4 重启（+3 万吨/年）",
      "due_date": "2026-11-17",
      "date_precision": "day",
      "days_delta": -42,
      "status": "active"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_event:oceania:3",
      "title": "Alcoa Q3 10-Q：Portland 权益闲置降至 12 kt（Q2 已完成 15 kt 复产）",
      "due_date": "2026-10-29",
      "date_precision": "day",
      "days_delta": -61,
      "status": "active"
     },
     {
      "due_type": "overdue_event_window",
      "item_key": "SE_event:oceania:7",
      "title": "USGS 2024 矿产年鉴澳新卷给出 2024 报告产量：澳大利亚 157.59 万吨、新西兰 29.0 万吨",
      "due_date": "2026-08-31",
      "date_precision": "month",
      "days_delta": -120,
      "status": "active"
     }
    ],
    "reviewDueTotal": 4,
    "kpi": {
     "iai_url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
     "m_period": "2026-11",
     "m_val": 16.0,
     "m_yoy": 2.6,
     "ytd_label": "2026 年 1—11 月",
     "ytd_val": 175.8,
     "ytd_yoy": 2.4,
     "cap_n": 2,
     "cap_sum": 208.7,
     "cap_pmin": "2026-07",
     "cap_pmax": "2026-11",
     "usgs_cap_n": 1,
     "usgs_cap_sum": 173.0,
     "same_cov_n": 1,
     "same_cov_cur": 172.7,
     "same_cov_usgs": 173.0,
     "same_cov_ratio": 99.8,
     "reboot_idle": null,
     "perm_idle_exit": null,
     "ongoing_sum": 3.0,
     "realized_sum": null,
     "shock_sum": null
    },
    "countryCap": [
     {
      "country_code": "AU",
      "name": "澳大利亚",
      "value": 172.7,
      "unit": "万吨/年",
      "period": "2026-07",
      "display_period": "2025 年末铭牌—2026Q3 运行状态",
      "caliber": "[reg:oceania] 建成/批复产能展示原文：172.7｜地区子页：大洋洲｜四大冶炼厂 100% 厂级铭牌加总：Tomago 59.0 + Boyne 58.4 + Portland 35.8 + Bell Bay 19.5（澳大利亚）｜在产说明：四厂全部在运营：2025 产量 Tomago 57.4、Boyne 50.4、Bell Bay 19.0 万吨（20-F 100% 口径），Portland 全厂在运但 Alcoa 权益内尚有 1.2 万吨限产（2026-09-30）｜状态：四厂全部计入当前在产运营段（USGS MCS 2025e 年末产能对照 173.0，差 0.3）。Portland 权益内 1.2 万吨限产属股东份额口径且未披露其他股东是否同比例限产，不在全厂柱硬切色段，由右下权益未限产比例展示。｜Tomago 590,000、Boyne 584,000、Bell Bay 195,000 t/y 引 Rio Tinto 2025 Form 20-F 设施表（100% ownership basis）；Portland 358 kt 引 Alcoa 2025 10-K Nameplate Capacity。合计 59.0+58.4+35.8+19.5 = 172.7。Boyne 补入使澳第二大厂不再缺席；Bell Bay 采用 20-F 精确 19.5 而非新闻稿约数 19.0。｜时点说明：2025 年末铭牌—2026Q3 运行状态",
      "source_label": "四大冶炼厂 100% 厂级铭牌加总：Tomago 59.0 + Boyne 58.4 + Portland 35.8 + Bell Bay 19.5",
      "seg_run": 172.7,
      "seg_restart": null,
      "seg_idle": null,
      "seg_sum": 172.7,
      "unsplit_residual": 0.0,
      "usgs_cap": 173.0,
      "usgs_cap_period": "2025-12-31",
      "usgs_out": 150.0,
      "url": "https://www.sec.gov/Archives/edgar/data/863064/000162828026009531/rio-20251231.htm",
      "assets": []
     },
     {
      "country_code": "NZ",
      "name": "新西兰",
      "value": 36.0,
      "unit": "万吨/年",
      "period": "2026-11",
      "display_period": "2026-11（Line 4 公告恢复后口径）",
      "caliber": "[reg:oceania] 建成/批复产能展示原文：36.0｜地区子页：大洋洲｜Tiwai Point / NZAS（Rio Tinto 100%）：现有在产约 33.0 + Line 4 闲置约 3.0（新西兰）｜在产说明：三线运行中（2025 产量 31.5 万吨、2026 年 1—9 月力拓 Q3 报告 Tiwai Point 100% 产量 249 kt）；Line 4 自 2020-04 闲置，已签过渡电力协议预计 2027-10 重启、2027-12 满产｜状态：柱长按力拓公告恢复后全厂约 36.0 规模列示，拆为当前在产对应约 33.0（=36.0−3.0）与 Line 4 闲置对应约 3.0，两段闭合无残差。33.0 与 3.0 均对应公告 approximately 约数口径。｜Rio Tinto 2026-11-17 公告：restart ... increase aluminium production by approximately 30,000 tonnes per year；restores ... approximately 360,000 tonnes per annum。交叉口径：Rio Tinto 20-F 设施表 Tiwai Point 323,000 t/y（32.3 万吨）；USGS 2024 新西兰年鉴设施表 350,000e t（e 估计）。｜时点说明：2026-11（Line 4 公告恢复后口径）",
      "source_label": "Tiwai Point / NZAS（Rio Tinto 100%）：现有在产约 33.0 + Line 4 闲置约 3.0",
      "seg_run": 33.0,
      "seg_restart": null,
      "seg_idle": 3.0,
      "seg_sum": 36.0,
      "unsplit_residual": 0.0,
      "usgs_cap": null,
      "usgs_cap_period": null,
      "usgs_out": null,
      "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-signs-50mw-electricity-contract-to-support-line-4-restart-in-new-zealand",
      "assets": [
       {
        "code": "NZ_TIWAI",
        "name_zh": "Tiwai Point Line 4 重启",
        "name_en": "Tiwai Point Line 4",
        "operator_label": "Tiwai Point Line 4",
        "power_type": "hydro",
        "status": "planned",
        "brief_zh": "新西兰 Tiwai Point 第 4 条电解线过渡电力协议下的复产安排（目标 2027-12）",
        "ref_cap": 3.0,
        "ref_period": "2027-12",
        "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-signs-50mw-electricity-contract-to-support-line-4-restart-in-new-zealand"
       }
      ]
     }
    ],
    "coveredCountryCount": 2,
    "usgsAnnual": [
     {
      "comparison_year": "2025",
      "country_code": "AU",
      "name": "澳大利亚",
      "out_value": 150.0,
      "out_is_estimate": 1,
      "out_period": "2025",
      "cap_value": 173.0,
      "cap_period": "2025-12-31",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
     }
    ],
    "usgsMybExtra": [
     {
      "year_key": "2024",
      "country_code": "AU",
      "name": "澳大利亚",
      "value": 157.5895,
      "is_estimate": 0,
      "period": "2024",
      "scope_basis": "usgs_myb_reported",
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-australia.pdf",
      "comparison_year": "2024",
      "out_value": 157.5895,
      "out_is_estimate": 0,
      "out_period": "2024"
     },
     {
      "year_key": "2024",
      "country_code": "NZ",
      "name": "新西兰",
      "value": 29.0,
      "is_estimate": 0,
      "period": "2024",
      "scope_basis": "usgs_myb_reported",
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-new-zealand.pdf",
      "comparison_year": "2024",
      "out_value": 29.0,
      "out_is_estimate": 0,
      "out_period": "2024"
     }
    ],
    "usgsChartMode": "comparison",
    "usgsChartRows": [
     {
      "comparison_year": "2025",
      "country_code": "AU",
      "name": "澳大利亚",
      "out_value": 150.0,
      "out_is_estimate": 1,
      "out_period": "2025",
      "cap_value": 173.0,
      "cap_period": "2025-12-31",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf"
     }
    ],
    "planCountry": [
     {
      "country_code": "NZ",
      "name": "新西兰",
      "tonnage_kind": "ongoing_nominal",
      "n": 1,
      "sum_value": 3.0
     }
    ],
    "planItems": [
     {
      "id": 1593,
      "tonnage_kind": "ongoing_nominal",
      "value": 3.0,
      "unit": "万吨/年",
      "display_period": "2026-11-17",
      "period": "2027-12",
      "item": "Tiwai Point Line 4 重启：签 3.5 年 50 MW 电力协议（冬季降至 25 MW）",
      "country_name": "新西兰",
      "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-signs-50mw-electricity-contract-to-support-line-4-restart-in-new-zealand"
     }
    ],
    "inShellRefSum": null,
    "impactByKind": [
     {
      "tonnage_kind": "realized_delta",
      "label": "当期已兑现增减（子集）",
      "note": "已核子集小计（万吨/年），非全量净平衡",
      "row_count": 0,
      "sum_value": null,
      "items": []
     },
     {
      "tonnage_kind": "ongoing_nominal",
      "label": "进行中 / 在建名义规模",
      "note": "进行中名义规模，未全部兑现；不与已兑现混加",
      "row_count": 1,
      "sum_value": 3.0,
      "items": [
       {
        "id": 1593,
        "country_name": "新西兰",
        "value": 3.0,
        "unit": "万吨/年",
        "display_period": "2026-11-17",
        "period": "2027-12",
        "item": "Tiwai Point Line 4 重启：签 3.5 年 50 MW 电力协议（冬季降至 25 MW）",
        "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-signs-50mw-electricity-contract-to-support-line-4-restart-in-new-zealand"
       }
      ]
     },
     {
      "tonnage_kind": "stock_base",
      "label": "存量闲置基数及闲置退出",
      "note": "存量基数或永久退出闲置，不是当期流量",
      "row_count": 0,
      "sum_value": null,
      "items": []
     },
     {
      "tonnage_kind": "snapshot_shock",
      "label": "时点冲击规模（单列跟踪）",
      "note": "时点冲击名义规模，跟踪恢复、不叠加进子集",
      "row_count": 0,
      "sum_value": null,
      "items": []
     },
     {
      "tonnage_kind": "in_shell",
      "label": "装机内爬坡与项目内置换",
      "note": "已含现有装机或项目内净置换，不外推为新增长",
      "row_count": 0,
      "sum_value": null,
      "items": []
     },
     {
      "tonnage_kind": "conditional_future",
      "label": "远期 / 条件性规划",
      "note": "远期条件性规划，未满足前提不计供给增量",
      "row_count": 0,
      "sum_value": null,
      "items": []
     }
    ],
    "lanes": [
     {
      "key": "policy_regulation",
      "label": "泳道 1 · 政策法规与关税",
      "items": []
     },
     {
      "key": "physical_supply",
      "label": "泳道 2 · 物理产能增减与项目",
      "items": [
       {
        "id": 130,
        "event_key": "SE_event:oceania:7",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-08-01",
        "end_date": "2026-08-31",
        "date_precision": "month",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "AU",
        "jurisdiction_scope": "country",
        "title": "USGS 2024 矿产年鉴澳新卷给出 2024 报告产量：澳大利亚 157.59 万吨、新西兰 29.0 万吨",
        "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-australia.pdf",
        "org": "美国地质调查局（USGS）",
        "origin_name": null,
        "affected_name": "澳大利亚",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 126,
        "event_key": "SE_event:oceania:3",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-10-29",
        "end_date": "2026-10-29",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "AU",
        "jurisdiction_scope": "country",
        "title": "Alcoa Q3 10-Q：Portland 权益闲置降至 12 kt（Q2 已完成 15 kt 复产）",
        "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm",
        "org": "Alcoa Corporation（SEC EDGAR）",
        "origin_name": null,
        "affected_name": "澳大利亚",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 131,
        "event_key": "SE_event:oceania:8",
        "category": "physical_supply",
        "direction": "neutral",
        "start_date": "2026-11-01",
        "end_date": "2026-11-30",
        "date_precision": "month",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "IAI 大洋洲 2026 年 1—11 月产量 175.8 万吨（同比 +2.45%），11 月 16.0 万吨（+2.56%）",
        "url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
        "org": "国际铝业协会（IAI）",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 123,
        "event_key": "SE_event:oceania:0",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-11-17",
        "end_date": "2026-11-17",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "力拓与 Contact Energy 签 3.5 年 50 MW 协议支持 Tiwai Line 4 重启（+3 万吨/年）",
        "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-signs-50mw-electricity-contract-to-support-line-4-restart-in-new-zealand",
        "org": "Rio Tinto",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 117,
        "event_key": "SE_cappol:oceania:0",
        "category": "physical_supply",
        "direction": "restore",
        "start_date": "2026-11-17",
        "end_date": "2027-12-31",
        "date_precision": "month",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "NZ",
        "jurisdiction_scope": "country",
        "title": "Tiwai Point Line 4 重启：签 3.5 年 50 MW 电力协议（冬季降至 25 MW）",
        "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-signs-50mw-electricity-contract-to-support-line-4-restart-in-new-zealand",
        "org": "Rio Tinto",
        "origin_name": null,
        "affected_name": "新西兰",
        "realized_sum": null,
        "shock_sum": null
       }
      ]
     },
     {
      "key": "power_cost",
      "label": "泳道 3 · 电力与成本事件",
      "items": [
       {
        "id": 122,
        "event_key": "SE_cappol:oceania:5",
        "category": "power_cost",
        "direction": "neutral",
        "start_date": "2024-01-01",
        "end_date": "2024-12-31",
        "date_precision": "year",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "NZ",
        "jurisdiction_scope": "country",
        "title": "新西兰 Tiwai Point 2024 原铝产量降至 29.0 万吨（低于往年 33.3—33.6 万吨平台）",
        "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-new-zealand.pdf",
        "org": "美国地质调查局（USGS）",
        "origin_name": null,
        "affected_name": "新西兰",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 129,
        "event_key": "SE_event:oceania:6",
        "category": "power_cost",
        "direction": "neutral",
        "start_date": "2026-03-25",
        "end_date": "2026-03-25",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "AU",
        "jurisdiction_scope": "country",
        "title": "Boyne 获两级政府 A$20 亿支持框架（至 2040），2029 年合同到期后生产至少延至 2040",
        "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-queensland-and-commonwealth-secure-long-term-future-for-boyne-aluminium-smelter-at-gladstone",
        "org": "Rio Tinto",
        "origin_name": null,
        "affected_name": "澳大利亚",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 128,
        "event_key": "SE_event:oceania:5",
        "category": "power_cost",
        "direction": "neutral",
        "start_date": "2026-07-01",
        "end_date": "2026-07-01",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "AU",
        "jurisdiction_scope": "country",
        "title": "Portland 与 AGL 新签的 587 MW 九年期固定换浮动互换合同自 7 月 1 日起生效",
        "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526077167/aa-20251231.htm",
        "org": "Alcoa Corporation（SEC EDGAR）",
        "origin_name": null,
        "affected_name": "澳大利亚",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 127,
        "event_key": "SE_event:oceania:4",
        "category": "power_cost",
        "direction": "neutral",
        "start_date": "2026-08-13",
        "end_date": "2026-08-13",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "Tomago 达成为期 10 年至 2038 年的电力购买协议，2033 年起 100% 可再生电力",
        "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-welcomes-agreement-to-secure-long-term-future-of-tomago-aluminium",
        "org": "Rio Tinto",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 121,
        "event_key": "SE_cappol:oceania:4",
        "category": "power_cost",
        "direction": "neutral",
        "start_date": "2026-09-30",
        "end_date": "2026-09-30",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "AU",
        "jurisdiction_scope": "country",
        "title": "Portland Alcoa 权益内闲置由 2025 年末 28 kt 降至 12 kt（Q2 完成 15 kt 复产）",
        "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm",
        "org": "Alcoa Corporation（SEC EDGAR）",
        "origin_name": null,
        "affected_name": "澳大利亚",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 125,
        "event_key": "SE_event:oceania:2",
        "category": "power_cost",
        "direction": "neutral",
        "start_date": "2026-10-01",
        "end_date": "2026-10-01",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "Bell Bay 与 Hydro Tasmania 电力供应协议延长至 2031 年底（美东 9-30 / 澳 10-1 公告）",
        "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-tasmanian-government-and-commonwealth-government-secure-the-future-of-bell-bay-aluminium-until-2031",
        "org": "Rio Tinto",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 124,
        "event_key": "SE_event:oceania:1",
        "category": "power_cost",
        "direction": "neutral",
        "start_date": "2026-10-14",
        "end_date": "2026-10-14",
        "date_precision": "day",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "AU",
        "jurisdiction_scope": "country",
        "title": "力拓 Q3 运营报告：Pacific 冶炼电力重签进展顺利；Boyne Q3 产量同比增长",
        "url": "https://www.sec.gov/Archives/edgar/data/863064/000086306426000041/ex1prodresults.htm",
        "org": "Rio Tinto plc / Limited（SEC EDGAR Form 6-K Exhibit 99.1）",
        "origin_name": null,
        "affected_name": "澳大利亚",
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 118,
        "event_key": "SE_cappol:oceania:1",
        "category": "power_cost",
        "direction": "neutral",
        "start_date": "2031-01-01",
        "end_date": "2031-12-31",
        "date_precision": "year",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "Bell Bay 供电由 Hydro Tasmania 续供至 2031-12-31（澳联邦与塔州政府额外支持）",
        "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-tasmanian-government-and-commonwealth-government-secure-the-future-of-bell-bay-aluminium-until-2031",
        "org": "Rio Tinto",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 119,
        "event_key": "SE_cappol:oceania:2",
        "category": "power_cost",
        "direction": "neutral",
        "start_date": "2038-01-01",
        "end_date": "2038-12-31",
        "date_precision": "year",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": null,
        "jurisdiction_scope": "region",
        "title": "Tomago 签 10 年 PPA 至 2038（2028 年底现合同到期后接续，2033 起 100% 可再生）",
        "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-welcomes-agreement-to-secure-long-term-future-of-tomago-aluminium",
        "org": "Rio Tinto",
        "origin_name": null,
        "affected_name": null,
        "realized_sum": null,
        "shock_sum": null
       },
       {
        "id": 120,
        "event_key": "SE_cappol:oceania:3",
        "category": "power_cost",
        "direction": "neutral",
        "start_date": "2040-01-01",
        "end_date": "2040-12-31",
        "date_precision": "year",
        "status": "active",
        "origin_country_code": null,
        "affected_country_code": "AU",
        "jurisdiction_scope": "country",
        "title": "Boyne：昆士兰与联邦政府 A$2bn 支持至 2040，现合同 2029 到期后续产至少至 2040",
        "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-queensland-and-commonwealth-secure-long-term-future-for-boyne-aluminium-smelter-at-gladstone",
        "org": "Rio Tinto",
        "origin_name": null,
        "affected_name": "澳大利亚",
        "realized_sum": null,
        "shock_sum": null
       }
      ]
     }
    ],
    "ownershipItems": [],
    "timelineSpan": {
     "min": "2024-01-01",
     "max": "2026-11-30"
    },
    "fullSpanMax": "2040-12-31",
    "powerPrices": [],
    "powerMix": [
     {
      "power_type": "hydro",
      "n": 1
     }
    ],
    "sourceCards": [
     {
      "id": 118,
      "org": "Rio Tinto plc / Limited（SEC EDGAR）",
      "title": "Rio Tinto 2025 Form 20-F Annual Report（2025 年报）",
      "pub_date": "2026-02-19",
      "url": "https://www.sec.gov/Archives/edgar/data/863064/000162828026009531/rio-20251231.htm",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 5,
      "excerpts": [
       {
        "locator": "信源台账已核要点（oceania）",
        "quote": "设施表 Capacity (based on 100% ownership)：Bell Bay 195,000 t/y；Boyne Smelters (73.5%) 584,000 t/y；Tomago (51.6%) 590,000 t/y；Tiwai Point (New Zealand Aluminium Smelters) 323,000 t/y；Brisbane 相关子公司表确认 Boyne 有效集团持股 73.5%、Tomago 51.55%\n2025 原铝产量表 ALUMINIUM (primary) ('000 tonnes)（Total 100% / Rio Tinto share）：Bell Bay 190/190、Boyne Island 504/370、Tiwai Point 315/315、Tomago 574/296（2024 Total 分别为 187 / 507 / 290 / 587）\n力拓集团权益原铝产量合计 3,380 kt（2024 3,296 kt）为全球口径，已明确剔除出大洋洲产量表"
       }
      ]
     },
     {
      "id": 164,
      "org": "Rio Tinto",
      "title": "Rio Tinto signs 50MW electricity contract to support Line 4 restart in New Zealand",
      "pub_date": "2026-11-17",
      "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-signs-50mw-electricity-contract-to-support-line-4-restart-in-new-zealand",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 4,
      "excerpts": [
       {
        "locator": "信源台账已核要点（oceania）",
        "quote": "a three-and-a-half year, 50MW electricity agreement with Contact Energy to bring Line 4 back into operation\n原文：increase aluminium production by approximately 30,000 tonnes per year. This restores the smelter to its production capacity of approximately 360,000 tonnes per annum\nexpected to commence in October 2027 ... full production expected by December 2027；winter months supply reduced to 25MW；Line 4 has been idle since April 2020；谈判 next two decades at least 长期 PPA"
       }
      ]
     },
     {
      "id": 45,
      "org": "Alcoa Corporation（SEC EDGAR）",
      "title": "Alcoa Corporation Form 10-Q for quarterly period ended September 30, 2026（Note C AliGroup Acquisition）",
      "pub_date": "2026-10-29",
      "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 3,
      "excerpts": [
       {
        "locator": "信源台账已核要点（oceania）",
        "quote": "Portland (2) 行（列顺序 2026-09-30 / 2026-06-30 / 2025-09-30）：Capacity 197 / 197 / 197 kt，Curtailed 12 / 13 / 32 kt\n脚注 (1)：figures represent Alcoa Corporation’s share of the facility Nameplate Capacity based on its ownership interest\n脚注 (2) 原文：In the second quarter of 2026, the Company completed the restart of 15 kmt of previously curtailed capacity at the Portland smelter in Australia that began in the first quarter of 2026"
       }
      ]
     },
     {
      "id": 42,
      "org": "美国地质调查局（USGS）",
      "title": "Mineral Commodity Summaries 2026 — Aluminum（MCS 2026 铝分册）",
      "pub_date": "2026-02-06",
      "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（oceania）",
        "quote": "p.2 World Smelter Production and Capacity（列顺序 2024 产量 / 2025e 产量 / 2024 年末产能 / 2025e 年末产能，单位 kt）：Australia = 1,570 / 1,500 / 1,730 / 1,730\nNew Zealand 未单列，进入 Other countries（全球余项，2025e 7,000 kt 产量 / 11,000 kt 年末产能）"
       }
      ]
     },
     {
      "id": 162,
      "org": "美国地质调查局（USGS）",
      "title": "2024 Minerals Yearbook — Australia（澳大利亚 2024 矿产年鉴）",
      "pub_date": "2026-08",
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-australia.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（oceania）",
        "quote": "p.10 Production Table：Aluminum, primary, metal 2020–2024 = 1,582,947 / 1,558,529 / 1,509,646 / 1,555,474 / 1,575,895 t（2024 报告精确值，1,575,895 t＝157.5895 万吨，不带 e）\np.12 设施表 Metal 四厂：Portland 358,000e t、Boyne Island 584,000e t（股权 Rio Tinto 73.5% / YKK 9.5% / UACJ 9.29% / Southern Cross 7.71%）、Bell Bay 185,000e t、Tomago 590,000e t"
       }
      ]
     },
     {
      "id": 163,
      "org": "美国地质调查局（USGS）",
      "title": "2024 Minerals Yearbook — New Zealand（新西兰 2024 矿产年鉴）",
      "pub_date": "2026-08",
      "url": "https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-new-zealand.pdf",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（oceania）",
        "quote": "p.4 Production Table：Aluminum, primary, metal 2020–2024 = 333,000 / 333,000 / 336,000 / 334,000 / 290,000 t（2024 为 290,000 t 报告值，不带 e；表注数据至 2026-01-14）\np.5 设施表：Aluminum, metal — New Zealand Aluminium Smelters Ltd. (NZAS)（Rio Tinto Group...）— Tiwai Point smelter — 350,000e t"
       }
      ]
     },
     {
      "id": 165,
      "org": "Rio Tinto",
      "title": "Rio Tinto welcomes agreement to secure long-term future of Tomago Aluminium",
      "pub_date": "2026-08-12（美东发稿）/ 2026-08-13（澳本地，力拓 Q3 媒体索引列示）",
      "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-welcomes-agreement-to-secure-long-term-future-of-tomago-aluminium",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（oceania）",
        "quote": "10-year PPA through to 2038，begin following the 31 December 2028 expiry of the current electricity contract（现合同与 AGL 签订，12 月 2028 到期）；power supplied by 100 per cent renewable sources from 2033\nTomago 配套 A$1.1 billion (in real terms) 投资（含 A$100M 脱碳）；2033 年起 100% 可再生后年减 Scope 1/2 排放 7.1 Mt\n股权原文：Rio Tinto (51.55 per cent), Gove Aluminium Finance Ltd (36.05 per cent) and Norsk Hydro (12.4 per cent)；Additional information：producing up to 590,000 tonnes of aluminium a year"
       }
      ]
     },
     {
      "id": 166,
      "org": "Rio Tinto",
      "title": "Rio Tinto, Tasmanian Government and Commonwealth Government secure the future of Bell Bay Aluminium until 2031",
      "pub_date": "2026-09-30（美东发稿）/ 2026-10-01（澳本地）",
      "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-tasmanian-government-and-commonwealth-government-secure-the-future-of-bell-bay-aluminium-until-2031",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（oceania）",
        "quote": "Hydro Tasmania will continue supplying electricity to Bell Bay Aluminium until 31 December 2031；current power supply arrangement with Hydro Tasmania ends on 31 December 2026\nBell Bay 100% Rio Tinto，began operating in 1955；正文写 produces about 190,000 tonnes of aluminium a year（约数，精确铭牌以 20-F 195,000 t/y 为准）"
       }
      ]
     },
     {
      "id": 167,
      "org": "Rio Tinto",
      "title": "Rio Tinto, Queensland and Commonwealth secure long-term future for Boyne aluminium smelter at Gladstone",
      "pub_date": "2026-03-24（美东发稿）/ 2026-03-25（澳本地）",
      "url": "https://www.riotinto.com/en/news/releases/2026/rio-tinto-queensland-and-commonwealth-secure-long-term-future-for-boyne-aluminium-smelter-at-gladstone",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 2,
      "excerpts": [
       {
        "locator": "信源台账已核要点（oceania）",
        "quote": "Queensland and Commonwealth Governments will invest a combined A$2 billion over 10 years to 2040；continue aluminium production beyond the completion of its current power contract in 2029, through to at least 2040\nBoyne 股权 Rio Tinto 73.5%, YKK 9.5%, UACJ 9.29%, Southern Cross 7.71%\nPPA 明细（公告口径）：Upper Calliope 1.1 GW、Bungaban 1.1 GW、Smoky Creek & Guthrie’s Gap 540MW / 2160MWh、Lower Wonga 112MW / 324MWh，total more than 2.8GW 与 more than 600MW storage"
       }
      ]
     },
     {
      "id": 41,
      "org": "国际铝业协会（IAI）",
      "title": "Primary Aluminium Production（官方统计页 Includes 表与 CSV 导出）",
      "pub_date": "持续更新（本地 CSV 至 2026-11；Includes 页 2026-12-28 核读）",
      "url": "https://international-aluminium.org/statistics/primary-aluminium-production/",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（oceania）",
        "quote": "Includes 表：Oceania = Australia, New Zealand（仅两国）；液态原铝定义不含合金添加剂与再生铝\nCSV Oceania 列重算：2024 全年 1,863 kt、2025 全年 1,878 kt（同比 +0.81%）、2025 1—11 月 1,716 kt、2026 1—11 月 1,758 kt（同比 +2.45%）、2026-11 160 kt（2025-11 156 kt，同比 +2.56%）"
       }
      ]
     },
     {
      "id": 117,
      "org": "Alcoa Corporation（SEC EDGAR）",
      "title": "Form 10-K for fiscal year ended December 31, 2025",
      "pub_date": "2026-02-26",
      "url": "https://www.sec.gov/Archives/edgar/data/1675149/000119312526077167/aa-20251231.htm",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（oceania）",
        "quote": "产能表：Australia Portland Nameplate Capacity 358 kt、Alcoa Consolidated Capacity 197 kt\n截至 2025-12-31 Alcoa 闲置产能 196,000 mtpy 中含 Portland 28,000 mtpy\nPortland 电力段原文：purchases power from the National Electricity Market (NEM) variable spot market in Victoria... swaps ... combined 587 MW that expire on June 30, 2026；entered into nine-year fixed-for-floating swap contracts with AGL Hydro Partnership for a combined 587 MW effective July 1, 2026"
       }
      ]
     },
     {
      "id": 119,
      "org": "Rio Tinto plc / Limited（SEC EDGAR Form 6-K Exhibit 99.1）",
      "title": "Rio Tinto Third quarter operations review（2026 年第三季度运营报告）",
      "pub_date": "2026-10-14",
      "url": "https://www.sec.gov/Archives/edgar/data/863064/000086306426000041/ex1prodresults.htm",
      "tier": "primary",
      "last_checked_on": null,
      "dp_count": 1,
      "excerpts": [
       {
        "locator": "信源台账已核要点（oceania）",
        "quote": "正文：Boyne: production increased YoY, reflecting improved operating stability and higher output；Pacific smelter repowering arrangements are now well progressed, following the Tomago and Bell Bay power agreements in Q3\n100% 厂级产量表（列顺序 Q3 2025 / Q4 2025 / Q1 2026 / Q2 2026 / Q3 2026 / 9MTHS 2025 / 9MTHS 2026，kt）：Bell Bay 49, 48, 47, 47, 48, 142, 142；Boyne 127, 127, 124, 125, 130, 377, 379；Tomago 145, 148, 141, 143, 147, 426, 431；Tiwai Point 82, 83, 82, 83, 84, 232, 249\n媒体索引确认官方发布日期：13 August 2026 | Rio Tinto welcomes agreement to secure long-term future of Tomago Aluminium（墨尔本本地日期）"
       }
      ]
     }
    ]
   }
  }
 }
};
