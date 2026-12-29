/* =====================================================================
   海外模块数据 · 单一数据源（由 scripts/fetch_iai.py 从 IAI 官方导出接口自动生成）
   纪律：IAI 官方原始月度序列（区域列）为 primary；年度与同比/增减为本库按官方列的透明算术加总并注明。
   复现：python 数据库/scripts/fetch_iai.py（--offline 可从本地原始 CSV 重建）
   ===================================================================== */

window.OS_DATA = {
  "tier": "primary",
  "unit": "万吨",
  "caliber": "原铝（primary aluminium）：电解槽液态铝产出称重，不含合金添加剂与再生铝。海外 = IAI 非中国各区域列之和 + Estimated Unreported to IAI 列（IAI 内部自洽口径，等价于 IAI 全球合计 − IAI 中国估计）",
  "source": {
    "org": "国际铝业协会（IAI）",
    "title": "Primary Aluminium Production · 官方月度统计（全量导出）",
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
    "chinaDiffNote": "IAI 中国列是 IAI 估计值（参考 ALD、安泰科、CNIA、CRU 等）。2025 年 IAI 中国估计月加总为 4,421.9 万吨，比统计局月度库 4,501.6 万吨低 79.7 万吨。因此「海外」必须用 IAI 非中国列加总（等价于 IAI 全球 − IAI 中国），不能直接拿 IAI 全球减统计局产量"
  },
  "monthly": {
    "metric": "海外原铝月度产量（含 IAI 未报告估计）",
    "tier": "primary",
    "unit": "万吨",
    "years": {
      "2024": {
        "total": 2961.3,
        "totalYoy": 1.9,
        "complete": true,
        "upto": 12,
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
        "complete": true,
        "upto": 12,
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
        "complete": false,
        "upto": 11,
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
    "title": "2026 年减产冲击：GCC 与非洲月度产量（实线=2026，虚线=2025 同期）",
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
        "y26": 49.9,
        "y25": 52.7
      },
      {
        "y26": 46.9,
        "y25": 47.3
      },
      {
        "y26": 46.5,
        "y25": 52.3
      },
      {
        "y26": 27.4,
        "y25": 50.5
      },
      {
        "y26": 28.1,
        "y25": 52.2
      },
      {
        "y26": 27.6,
        "y25": 50.7
      },
      {
        "y26": 30.5,
        "y25": 52.3
      },
      {
        "y26": 31.8,
        "y25": 52.1
      },
      {
        "y26": 32.5,
        "y25": 50.6
      },
      {
        "y26": 35.2,
        "y25": 52.3
      },
      {
        "y26": 36.8,
        "y25": 50.8
      }
    ],
    "africa": [
      {
        "y26": 13.2,
        "y25": 13.5
      },
      {
        "y26": 11.6,
        "y25": 12.3
      },
      {
        "y26": 11.2,
        "y25": 13.6
      },
      {
        "y26": 9.0,
        "y25": 13.4
      },
      {
        "y26": 9.3,
        "y25": 13.9
      },
      {
        "y26": 9.2,
        "y25": 13.4
      },
      {
        "y26": 9.3,
        "y25": 13.5
      },
      {
        "y26": 9.1,
        "y25": 13.9
      },
      {
        "y26": 8.6,
        "y25": 13.4
      },
      {
        "y26": 8.7,
        "y25": 13.6
      },
      {
        "y26": 8.6,
        "y25": 13.3
      }
    ],
    "events": [
      {
        "x": "3月",
        "label": "3/15 Mozal 停产维护",
        "sub": "对应非洲产量下移"
      },
      {
        "x": "4月",
        "label": "3/28 Al Taweelah 停产",
        "sub": "GCC 4 月起全面体现"
      }
    ],
    "reading": [
      "海外整体（含未报告估计）：2026 年 1—11 月合计 2567.8 万吨，按同口径较上年同期 -5.8%（本库按 IAI 月值计算）。",
      "GCC（海湾六国）月度产量：2026 年 1 月 49.9 万吨 → 4 月骤降至 27.4 万吨（−45.1%），之后缓慢爬坡，11 月恢复至 36.8 万吨，仍只相当于 1 月的约 73.7%。",
      "非洲月度产量：2026 年 1 月 13.2 万吨 → 4 月降至 9.0 万吨，此后稳定在 8.6—9.3 万吨低位（Mozal 停产后未恢复）。"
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
        "metricId": null,
        "ytd26": 358.2,
        "ytd25": 360.5,
        "delta": -2.3,
        "pct": -0.6
      },
      {
        "key": "southAmerica",
        "name": "南美洲",
        "metricId": null,
        "ytd26": 142.2,
        "ytd25": 141.8,
        "delta": 0.4,
        "pct": 0.3
      },
      {
        "key": "oceania",
        "name": "大洋洲",
        "metricId": null,
        "ytd26": 175.8,
        "ytd25": 171.6,
        "delta": 4.2,
        "pct": 2.4
      },
      {
        "key": "unrep",
        "name": "IAI 未报告产量估计（单列）",
        "metricId": null,
        "ytd26": 252.0,
        "ytd25": 252.0,
        "delta": 0.0,
        "pct": 0.0
      }
    ],
    "sumDelta": -159.0,
    "checkDelta": -159.0,
    "note": "各列增减量之和 = -159.0 万吨，与海外合计增减 -159.0 万吨完全闭合（差值为整数 kt 舍入）。减产几乎全部集中在 GCC 与非洲两列，其余区域合计小幅增长。"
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
  "monthlyLong": [
    {
      "period": "2019-01",
      "ovr": 234.4,
      "ovrEx": 219.4,
      "gcc": 46.1,
      "africa": 14.0,
      "asiaExCn": 37.3,
      "europe": 65.1,
      "northAmerica": 32.6,
      "southAmerica": 8.2,
      "oceania": 16.1,
      "unrep": 15.0,
      "cnIai": 307.6,
      "world": 542.0
    },
    {
      "period": "2019-02",
      "ovr": 213.5,
      "ovrEx": 200.1,
      "gcc": 41.6,
      "africa": 12.7,
      "asiaExCn": 34.5,
      "europe": 58.8,
      "northAmerica": 29.6,
      "southAmerica": 8.2,
      "oceania": 14.7,
      "unrep": 13.4,
      "cnIai": 277.6,
      "world": 491.1
    },
    {
      "period": "2019-03",
      "ovr": 235.7,
      "ovrEx": 220.7,
      "gcc": 46.4,
      "africa": 14.4,
      "asiaExCn": 37.8,
      "europe": 64.5,
      "northAmerica": 32.5,
      "southAmerica": 8.9,
      "oceania": 16.2,
      "unrep": 15.0,
      "cnIai": 303.8,
      "world": 539.5
    },
    {
      "period": "2019-04",
      "ovr": 227.6,
      "ovrEx": 213.2,
      "gcc": 45.2,
      "africa": 13.5,
      "asiaExCn": 36.3,
      "europe": 62.5,
      "northAmerica": 31.8,
      "southAmerica": 8.1,
      "oceania": 15.8,
      "unrep": 14.4,
      "cnIai": 295.8,
      "world": 523.4
    },
    {
      "period": "2019-05",
      "ovr": 235.5,
      "ovrEx": 220.5,
      "gcc": 46.7,
      "africa": 14.2,
      "asiaExCn": 37.4,
      "europe": 64.6,
      "northAmerica": 32.6,
      "southAmerica": 8.6,
      "oceania": 16.4,
      "unrep": 15.0,
      "cnIai": 305.5,
      "world": 541.0
    },
    {
      "period": "2019-06",
      "ovr": 228.2,
      "ovrEx": 213.8,
      "gcc": 45.8,
      "africa": 13.5,
      "asiaExCn": 36.0,
      "europe": 62.7,
      "northAmerica": 31.4,
      "southAmerica": 8.5,
      "oceania": 15.9,
      "unrep": 14.4,
      "cnIai": 297.3,
      "world": 525.5
    },
    {
      "period": "2019-07",
      "ovr": 235.8,
      "ovrEx": 220.8,
      "gcc": 48.0,
      "africa": 13.7,
      "asiaExCn": 37.2,
      "europe": 64.2,
      "northAmerica": 32.2,
      "southAmerica": 9.3,
      "oceania": 16.2,
      "unrep": 15.0,
      "cnIai": 306.0,
      "world": 541.8
    },
    {
      "period": "2019-08",
      "ovr": 238.0,
      "ovrEx": 223.0,
      "gcc": 49.4,
      "africa": 13.9,
      "asiaExCn": 37.4,
      "europe": 64.2,
      "northAmerica": 32.1,
      "southAmerica": 9.5,
      "oceania": 16.5,
      "unrep": 15.0,
      "cnIai": 297.4,
      "world": 535.4
    },
    {
      "period": "2019-09",
      "ovr": 229.9,
      "ovrEx": 215.5,
      "gcc": 47.8,
      "africa": 13.4,
      "asiaExCn": 36.1,
      "europe": 62.0,
      "northAmerica": 31.0,
      "southAmerica": 9.4,
      "oceania": 15.8,
      "unrep": 14.4,
      "cnIai": 291.7,
      "world": 521.6
    },
    {
      "period": "2019-10",
      "ovr": 237.4,
      "ovrEx": 222.4,
      "gcc": 49.5,
      "africa": 13.8,
      "asiaExCn": 37.0,
      "europe": 64.2,
      "northAmerica": 31.6,
      "southAmerica": 10.1,
      "oceania": 16.2,
      "unrep": 15.0,
      "cnIai": 297.6,
      "world": 535.0
    },
    {
      "period": "2019-11",
      "ovr": 230.7,
      "ovrEx": 216.3,
      "gcc": 48.3,
      "africa": 13.3,
      "asiaExCn": 35.7,
      "europe": 62.7,
      "northAmerica": 31.1,
      "southAmerica": 9.5,
      "oceania": 15.7,
      "unrep": 14.4,
      "cnIai": 294.8,
      "world": 525.5
    },
    {
      "period": "2019-12",
      "ovr": 239.5,
      "ovrEx": 224.5,
      "gcc": 50.6,
      "africa": 13.9,
      "asiaExCn": 36.8,
      "europe": 65.1,
      "northAmerica": 32.4,
      "southAmerica": 9.6,
      "oceania": 16.1,
      "unrep": 15.0,
      "cnIai": 304.4,
      "world": 543.9
    },
    {
      "period": "2020-01",
      "ovr": 238.7,
      "ovrEx": 221.5,
      "gcc": 49.8,
      "africa": 13.6,
      "asiaExCn": 35.3,
      "europe": 64.0,
      "northAmerica": 33.0,
      "southAmerica": 9.8,
      "oceania": 16.0,
      "unrep": 17.2,
      "cnIai": 308.7,
      "world": 547.4
    },
    {
      "period": "2020-02",
      "ovr": 224.6,
      "ovrEx": 208.5,
      "gcc": 47.3,
      "africa": 12.7,
      "asiaExCn": 33.6,
      "europe": 59.4,
      "northAmerica": 31.4,
      "southAmerica": 9.0,
      "oceania": 15.1,
      "unrep": 16.1,
      "cnIai": 290.0,
      "world": 514.6
    },
    {
      "period": "2020-03",
      "ovr": 239.1,
      "ovrEx": 221.9,
      "gcc": 49.9,
      "africa": 13.9,
      "asiaExCn": 34.7,
      "europe": 64.1,
      "northAmerica": 34.2,
      "southAmerica": 9.1,
      "oceania": 16.0,
      "unrep": 17.2,
      "cnIai": 306.5,
      "world": 545.6
    },
    {
      "period": "2020-04",
      "ovr": 229.1,
      "ovrEx": 212.5,
      "gcc": 48.1,
      "africa": 13.3,
      "asiaExCn": 33.3,
      "europe": 61.9,
      "northAmerica": 33.3,
      "southAmerica": 7.1,
      "oceania": 15.5,
      "unrep": 16.6,
      "cnIai": 299.3,
      "world": 528.4
    },
    {
      "period": "2020-05",
      "ovr": 236.4,
      "ovrEx": 219.2,
      "gcc": 49.5,
      "africa": 13.9,
      "asiaExCn": 34.2,
      "europe": 63.5,
      "northAmerica": 34.6,
      "southAmerica": 7.3,
      "oceania": 16.2,
      "unrep": 17.2,
      "cnIai": 306.8,
      "world": 543.2
    },
    {
      "period": "2020-06",
      "ovr": 228.2,
      "ovrEx": 211.6,
      "gcc": 47.4,
      "africa": 13.0,
      "asiaExCn": 33.7,
      "europe": 61.4,
      "northAmerica": 33.0,
      "southAmerica": 7.3,
      "oceania": 15.8,
      "unrep": 16.6,
      "cnIai": 302.8,
      "world": 531.0
    },
    {
      "period": "2020-07",
      "ovr": 234.4,
      "ovrEx": 217.2,
      "gcc": 49.0,
      "africa": 13.5,
      "asiaExCn": 34.3,
      "europe": 63.0,
      "northAmerica": 33.3,
      "southAmerica": 7.8,
      "oceania": 16.3,
      "unrep": 17.2,
      "cnIai": 312.1,
      "world": 546.5
    },
    {
      "period": "2020-08",
      "ovr": 234.6,
      "ovrEx": 217.4,
      "gcc": 48.4,
      "africa": 13.5,
      "asiaExCn": 34.9,
      "europe": 62.9,
      "northAmerica": 33.1,
      "southAmerica": 8.4,
      "oceania": 16.2,
      "unrep": 17.2,
      "cnIai": 317.9,
      "world": 552.5
    },
    {
      "period": "2020-09",
      "ovr": 227.3,
      "ovrEx": 210.7,
      "gcc": 46.9,
      "africa": 13.1,
      "asiaExCn": 34.1,
      "europe": 60.8,
      "northAmerica": 31.7,
      "southAmerica": 8.3,
      "oceania": 15.8,
      "unrep": 16.6,
      "cnIai": 313.9,
      "world": 541.2
    },
    {
      "period": "2020-10",
      "ovr": 236.7,
      "ovrEx": 219.5,
      "gcc": 49.4,
      "africa": 13.6,
      "asiaExCn": 35.0,
      "europe": 63.1,
      "northAmerica": 33.4,
      "southAmerica": 8.7,
      "oceania": 16.3,
      "unrep": 17.2,
      "cnIai": 325.0,
      "world": 561.7
    },
    {
      "period": "2020-11",
      "ovr": 230.1,
      "ovrEx": 213.5,
      "gcc": 47.9,
      "africa": 12.9,
      "asiaExCn": 34.4,
      "europe": 61.2,
      "northAmerica": 32.8,
      "southAmerica": 8.6,
      "oceania": 15.7,
      "unrep": 16.6,
      "cnIai": 320.7,
      "world": 550.8
    },
    {
      "period": "2020-12",
      "ovr": 239.6,
      "ovrEx": 222.4,
      "gcc": 49.7,
      "africa": 13.5,
      "asiaExCn": 36.5,
      "europe": 63.4,
      "northAmerica": 33.8,
      "southAmerica": 9.2,
      "oceania": 16.3,
      "unrep": 17.2,
      "cnIai": 330.0,
      "world": 569.6
    },
    {
      "period": "2021-01",
      "ovr": 239.5,
      "ovrEx": 223.5,
      "gcc": 49.2,
      "africa": 13.3,
      "asiaExCn": 37.6,
      "europe": 63.8,
      "northAmerica": 34.0,
      "southAmerica": 9.5,
      "oceania": 16.1,
      "unrep": 16.0,
      "cnIai": 336.3,
      "world": 575.8
    },
    {
      "period": "2021-02",
      "ovr": 217.3,
      "ovrEx": 203.1,
      "gcc": 45.3,
      "africa": 12.1,
      "asiaExCn": 33.9,
      "europe": 57.8,
      "northAmerica": 30.8,
      "southAmerica": 8.6,
      "oceania": 14.6,
      "unrep": 14.2,
      "cnIai": 304.8,
      "world": 522.1
    },
    {
      "period": "2021-03",
      "ovr": 240.4,
      "ovrEx": 224.4,
      "gcc": 49.6,
      "africa": 13.1,
      "asiaExCn": 37.8,
      "europe": 64.1,
      "northAmerica": 33.8,
      "southAmerica": 9.8,
      "oceania": 16.2,
      "unrep": 16.0,
      "cnIai": 336.4,
      "world": 576.8
    },
    {
      "period": "2021-04",
      "ovr": 232.9,
      "ovrEx": 217.5,
      "gcc": 47.7,
      "africa": 13.0,
      "asiaExCn": 36.6,
      "europe": 62.2,
      "northAmerica": 32.7,
      "southAmerica": 9.5,
      "oceania": 15.8,
      "unrep": 15.4,
      "cnIai": 325.7,
      "world": 558.6
    },
    {
      "period": "2021-05",
      "ovr": 241.3,
      "ovrEx": 225.3,
      "gcc": 49.7,
      "africa": 13.6,
      "asiaExCn": 37.9,
      "europe": 64.3,
      "northAmerica": 33.9,
      "southAmerica": 9.9,
      "oceania": 16.0,
      "unrep": 16.0,
      "cnIai": 335.5,
      "world": 576.8
    },
    {
      "period": "2021-06",
      "ovr": 231.5,
      "ovrEx": 216.1,
      "gcc": 47.4,
      "africa": 13.0,
      "asiaExCn": 37.0,
      "europe": 61.0,
      "northAmerica": 32.8,
      "southAmerica": 9.6,
      "oceania": 15.3,
      "unrep": 15.4,
      "cnIai": 321.5,
      "world": 553.0
    },
    {
      "period": "2021-07",
      "ovr": 239.1,
      "ovrEx": 223.1,
      "gcc": 49.3,
      "africa": 13.5,
      "asiaExCn": 38.4,
      "europe": 62.9,
      "northAmerica": 33.3,
      "southAmerica": 9.8,
      "oceania": 15.9,
      "unrep": 16.0,
      "cnIai": 332.7,
      "world": 571.8
    },
    {
      "period": "2021-08",
      "ovr": 238.6,
      "ovrEx": 222.6,
      "gcc": 50.1,
      "africa": 13.6,
      "asiaExCn": 38.5,
      "europe": 62.9,
      "northAmerica": 31.5,
      "southAmerica": 10.1,
      "oceania": 15.9,
      "unrep": 16.0,
      "cnIai": 328.9,
      "world": 567.5
    },
    {
      "period": "2021-09",
      "ovr": 231.7,
      "ovrEx": 216.3,
      "gcc": 49.2,
      "africa": 13.2,
      "asiaExCn": 37.2,
      "europe": 61.1,
      "northAmerica": 30.4,
      "southAmerica": 9.6,
      "oceania": 15.6,
      "unrep": 15.4,
      "cnIai": 315.1,
      "world": 546.8
    },
    {
      "period": "2021-10",
      "ovr": 240.3,
      "ovrEx": 224.3,
      "gcc": 51.0,
      "africa": 13.7,
      "asiaExCn": 38.7,
      "europe": 63.1,
      "northAmerica": 31.8,
      "southAmerica": 10.0,
      "oceania": 16.0,
      "unrep": 16.0,
      "cnIai": 327.0,
      "world": 567.3
    },
    {
      "period": "2021-11",
      "ovr": 231.7,
      "ovrEx": 216.3,
      "gcc": 49.2,
      "africa": 13.1,
      "asiaExCn": 37.3,
      "europe": 60.7,
      "northAmerica": 30.8,
      "southAmerica": 9.8,
      "oceania": 15.4,
      "unrep": 15.4,
      "cnIai": 308.9,
      "world": 540.6
    },
    {
      "period": "2021-12",
      "ovr": 241.2,
      "ovrEx": 225.2,
      "gcc": 51.2,
      "africa": 13.8,
      "asiaExCn": 39.0,
      "europe": 62.9,
      "northAmerica": 32.2,
      "southAmerica": 10.1,
      "oceania": 16.0,
      "unrep": 16.0,
      "cnIai": 310.9,
      "world": 552.1
    },
    {
      "period": "2022-01",
      "ovr": 244.5,
      "ovrEx": 223.6,
      "gcc": 51.4,
      "africa": 13.7,
      "asiaExCn": 39.2,
      "europe": 61.1,
      "northAmerica": 32.1,
      "southAmerica": 10.2,
      "oceania": 15.9,
      "unrep": 20.9,
      "cnIai": 325.2,
      "world": 569.7
    },
    {
      "period": "2022-02",
      "ovr": 220.1,
      "ovrEx": 201.3,
      "gcc": 46.4,
      "africa": 12.3,
      "asiaExCn": 35.5,
      "europe": 54.4,
      "northAmerica": 29.1,
      "southAmerica": 9.1,
      "oceania": 14.5,
      "unrep": 18.8,
      "cnIai": 298.0,
      "world": 518.1
    },
    {
      "period": "2022-03",
      "ovr": 243.5,
      "ovrEx": 222.6,
      "gcc": 51.7,
      "africa": 13.7,
      "asiaExCn": 39.0,
      "europe": 60.3,
      "northAmerica": 32.5,
      "southAmerica": 9.5,
      "oceania": 15.9,
      "unrep": 20.9,
      "cnIai": 335.8,
      "world": 579.3
    },
    {
      "period": "2022-04",
      "ovr": 234.3,
      "ovrEx": 214.2,
      "gcc": 50.0,
      "africa": 13.1,
      "asiaExCn": 37.7,
      "europe": 57.7,
      "northAmerica": 31.5,
      "southAmerica": 9.4,
      "oceania": 14.8,
      "unrep": 20.1,
      "cnIai": 331.3,
      "world": 565.6
    },
    {
      "period": "2022-05",
      "ovr": 242.3,
      "ovrEx": 221.4,
      "gcc": 51.6,
      "africa": 13.9,
      "asiaExCn": 38.7,
      "europe": 59.5,
      "northAmerica": 32.5,
      "southAmerica": 10.1,
      "oceania": 15.1,
      "unrep": 20.9,
      "cnIai": 344.4,
      "world": 586.7
    },
    {
      "period": "2022-06",
      "ovr": 235.0,
      "ovrEx": 214.9,
      "gcc": 49.8,
      "africa": 13.5,
      "asiaExCn": 37.2,
      "europe": 58.1,
      "northAmerica": 31.2,
      "southAmerica": 10.3,
      "oceania": 14.8,
      "unrep": 20.1,
      "cnIai": 334.8,
      "world": 569.8
    },
    {
      "period": "2022-07",
      "ovr": 241.9,
      "ovrEx": 221.0,
      "gcc": 51.8,
      "africa": 13.8,
      "asiaExCn": 38.2,
      "europe": 60.2,
      "northAmerica": 30.6,
      "southAmerica": 11.1,
      "oceania": 15.3,
      "unrep": 20.9,
      "cnIai": 351.9,
      "world": 593.8
    },
    {
      "period": "2022-08",
      "ovr": 242.9,
      "ovrEx": 222.0,
      "gcc": 51.4,
      "africa": 14.0,
      "asiaExCn": 39.1,
      "europe": 60.0,
      "northAmerica": 30.5,
      "southAmerica": 11.6,
      "oceania": 15.4,
      "unrep": 20.9,
      "cnIai": 352.1,
      "world": 595.0
    },
    {
      "period": "2022-09",
      "ovr": 235.3,
      "ovrEx": 215.2,
      "gcc": 50.1,
      "africa": 13.5,
      "asiaExCn": 38.0,
      "europe": 56.9,
      "northAmerica": 30.1,
      "southAmerica": 11.5,
      "oceania": 15.1,
      "unrep": 20.1,
      "cnIai": 336.3,
      "world": 571.6
    },
    {
      "period": "2022-10",
      "ovr": 242.6,
      "ovrEx": 221.7,
      "gcc": 51.1,
      "africa": 13.9,
      "asiaExCn": 39.4,
      "europe": 58.0,
      "northAmerica": 31.3,
      "southAmerica": 12.0,
      "oceania": 16.0,
      "unrep": 20.9,
      "cnIai": 346.0,
      "world": 588.6
    },
    {
      "period": "2022-11",
      "ovr": 234.5,
      "ovrEx": 214.4,
      "gcc": 50.0,
      "africa": 12.6,
      "asiaExCn": 38.0,
      "europe": 55.7,
      "northAmerica": 30.8,
      "southAmerica": 11.8,
      "oceania": 15.5,
      "unrep": 20.1,
      "cnIai": 339.2,
      "world": 573.7
    },
    {
      "period": "2022-12",
      "ovr": 243.9,
      "ovrEx": 223.0,
      "gcc": 52.1,
      "africa": 14.0,
      "asiaExCn": 39.1,
      "europe": 57.5,
      "northAmerica": 32.1,
      "southAmerica": 12.2,
      "oceania": 16.0,
      "unrep": 20.9,
      "cnIai": 348.0,
      "world": 591.9
    },
    {
      "period": "2023-01",
      "ovr": 244.7,
      "ovrEx": 222.7,
      "gcc": 52.5,
      "africa": 13.8,
      "asiaExCn": 38.5,
      "europe": 57.4,
      "northAmerica": 32.1,
      "southAmerica": 12.3,
      "oceania": 16.1,
      "unrep": 22.0,
      "cnIai": 346.4,
      "world": 591.1
    },
    {
      "period": "2023-02",
      "ovr": 222.4,
      "ovrEx": 202.6,
      "gcc": 48.1,
      "africa": 12.3,
      "asiaExCn": 35.6,
      "europe": 51.9,
      "northAmerica": 29.2,
      "southAmerica": 11.1,
      "oceania": 14.4,
      "unrep": 19.8,
      "cnIai": 312.0,
      "world": 534.4
    },
    {
      "period": "2023-03",
      "ovr": 245.2,
      "ovrEx": 223.2,
      "gcc": 52.6,
      "africa": 13.1,
      "asiaExCn": 39.6,
      "europe": 57.3,
      "northAmerica": 32.6,
      "southAmerica": 12.2,
      "oceania": 15.8,
      "unrep": 22.0,
      "cnIai": 342.4,
      "world": 587.6
    },
    {
      "period": "2023-04",
      "ovr": 237.9,
      "ovrEx": 216.6,
      "gcc": 51.1,
      "africa": 12.9,
      "asiaExCn": 38.2,
      "europe": 55.3,
      "northAmerica": 32.0,
      "southAmerica": 11.8,
      "oceania": 15.3,
      "unrep": 21.3,
      "cnIai": 334.2,
      "world": 572.1
    },
    {
      "period": "2023-05",
      "ovr": 246.1,
      "ovrEx": 224.1,
      "gcc": 52.9,
      "africa": 13.6,
      "asiaExCn": 39.6,
      "europe": 56.9,
      "northAmerica": 32.9,
      "southAmerica": 12.2,
      "oceania": 16.0,
      "unrep": 22.0,
      "cnIai": 348.0,
      "world": 594.1
    },
    {
      "period": "2023-06",
      "ovr": 238.2,
      "ovrEx": 216.9,
      "gcc": 51.0,
      "africa": 13.1,
      "asiaExCn": 38.3,
      "europe": 55.0,
      "northAmerica": 32.1,
      "southAmerica": 12.1,
      "oceania": 15.3,
      "unrep": 21.3,
      "cnIai": 338.7,
      "world": 576.9
    },
    {
      "period": "2023-07",
      "ovr": 245.8,
      "ovrEx": 223.8,
      "gcc": 52.7,
      "africa": 13.6,
      "asiaExCn": 39.5,
      "europe": 56.7,
      "northAmerica": 33.0,
      "southAmerica": 12.4,
      "oceania": 15.9,
      "unrep": 22.0,
      "cnIai": 360.1,
      "world": 605.9
    },
    {
      "period": "2023-08",
      "ovr": 246.4,
      "ovrEx": 224.4,
      "gcc": 52.8,
      "africa": 13.5,
      "asiaExCn": 39.6,
      "europe": 56.8,
      "northAmerica": 33.2,
      "southAmerica": 12.5,
      "oceania": 16.0,
      "unrep": 22.0,
      "cnIai": 364.2,
      "world": 610.6
    },
    {
      "period": "2023-09",
      "ovr": 239.4,
      "ovrEx": 218.1,
      "gcc": 51.1,
      "africa": 13.3,
      "asiaExCn": 38.6,
      "europe": 55.0,
      "northAmerica": 32.2,
      "southAmerica": 12.4,
      "oceania": 15.5,
      "unrep": 21.3,
      "cnIai": 353.6,
      "world": 593.0
    },
    {
      "period": "2023-10",
      "ovr": 248.8,
      "ovrEx": 226.8,
      "gcc": 52.9,
      "africa": 13.7,
      "asiaExCn": 40.3,
      "europe": 57.4,
      "northAmerica": 33.6,
      "southAmerica": 12.7,
      "oceania": 16.2,
      "unrep": 22.0,
      "cnIai": 365.5,
      "world": 614.3
    },
    {
      "period": "2023-11",
      "ovr": 241.3,
      "ovrEx": 220.0,
      "gcc": 51.0,
      "africa": 13.3,
      "asiaExCn": 39.2,
      "europe": 55.6,
      "northAmerica": 32.9,
      "southAmerica": 12.3,
      "oceania": 15.7,
      "unrep": 21.3,
      "cnIai": 345.0,
      "world": 586.3
    },
    {
      "period": "2023-12",
      "ovr": 248.8,
      "ovrEx": 226.8,
      "gcc": 53.0,
      "africa": 13.2,
      "asiaExCn": 40.3,
      "europe": 57.6,
      "northAmerica": 33.9,
      "southAmerica": 12.6,
      "oceania": 16.2,
      "unrep": 22.0,
      "cnIai": 356.5,
      "world": 605.3
    },
    {
      "period": "2024-01",
      "ovr": 249.3,
      "ovrEx": 228.0,
      "gcc": 54.1,
      "africa": 12.7,
      "asiaExCn": 40.8,
      "europe": 57.8,
      "northAmerica": 33.9,
      "southAmerica": 12.7,
      "oceania": 16.0,
      "unrep": 21.3,
      "cnIai": 360.5,
      "world": 609.8
    },
    {
      "period": "2024-02",
      "ovr": 233.7,
      "ovrEx": 213.6,
      "gcc": 50.7,
      "africa": 12.2,
      "asiaExCn": 38.2,
      "europe": 54.0,
      "northAmerica": 31.8,
      "southAmerica": 12.0,
      "oceania": 14.7,
      "unrep": 20.1,
      "cnIai": 337.1,
      "world": 570.8
    },
    {
      "period": "2024-03",
      "ovr": 249.5,
      "ovrEx": 228.2,
      "gcc": 53.7,
      "africa": 12.8,
      "asiaExCn": 41.0,
      "europe": 57.8,
      "northAmerica": 34.1,
      "southAmerica": 12.7,
      "oceania": 16.1,
      "unrep": 21.3,
      "cnIai": 360.6,
      "world": 610.1
    },
    {
      "period": "2024-04",
      "ovr": 241.4,
      "ovrEx": 220.8,
      "gcc": 51.9,
      "africa": 12.5,
      "asiaExCn": 39.3,
      "europe": 56.1,
      "northAmerica": 33.1,
      "southAmerica": 12.3,
      "oceania": 15.6,
      "unrep": 20.6,
      "cnIai": 349.9,
      "world": 591.3
    },
    {
      "period": "2024-05",
      "ovr": 249.9,
      "ovrEx": 228.6,
      "gcc": 53.5,
      "africa": 13.1,
      "asiaExCn": 40.7,
      "europe": 58.4,
      "northAmerica": 33.8,
      "southAmerica": 12.9,
      "oceania": 16.2,
      "unrep": 21.3,
      "cnIai": 365.2,
      "world": 615.1
    },
    {
      "period": "2024-06",
      "ovr": 242.4,
      "ovrEx": 221.8,
      "gcc": 51.7,
      "africa": 12.9,
      "asiaExCn": 39.4,
      "europe": 57.4,
      "northAmerica": 32.5,
      "southAmerica": 12.5,
      "oceania": 15.4,
      "unrep": 20.6,
      "cnIai": 356.5,
      "world": 598.9
    },
    {
      "period": "2024-07",
      "ovr": 250.7,
      "ovrEx": 229.4,
      "gcc": 53.3,
      "africa": 13.3,
      "asiaExCn": 40.7,
      "europe": 59.5,
      "northAmerica": 33.4,
      "southAmerica": 13.0,
      "oceania": 16.2,
      "unrep": 21.3,
      "cnIai": 371.0,
      "world": 621.7
    },
    {
      "period": "2024-08",
      "ovr": 250.7,
      "ovrEx": 229.4,
      "gcc": 53.5,
      "africa": 13.8,
      "asiaExCn": 40.6,
      "europe": 59.7,
      "northAmerica": 33.3,
      "southAmerica": 13.0,
      "oceania": 15.5,
      "unrep": 21.3,
      "cnIai": 371.5,
      "world": 622.2
    },
    {
      "period": "2024-09",
      "ovr": 242.8,
      "ovrEx": 222.2,
      "gcc": 51.9,
      "africa": 13.4,
      "asiaExCn": 39.2,
      "europe": 58.3,
      "northAmerica": 32.4,
      "southAmerica": 12.4,
      "oceania": 14.6,
      "unrep": 20.6,
      "cnIai": 360.0,
      "world": 602.8
    },
    {
      "period": "2024-10",
      "ovr": 252.5,
      "ovrEx": 231.2,
      "gcc": 54.1,
      "africa": 13.7,
      "asiaExCn": 40.7,
      "europe": 60.9,
      "northAmerica": 33.5,
      "southAmerica": 13.0,
      "oceania": 15.3,
      "unrep": 21.3,
      "cnIai": 373.3,
      "world": 625.8
    },
    {
      "period": "2024-11",
      "ovr": 245.2,
      "ovrEx": 224.6,
      "gcc": 52.2,
      "africa": 13.4,
      "asiaExCn": 39.7,
      "europe": 59.0,
      "northAmerica": 32.7,
      "southAmerica": 12.6,
      "oceania": 15.0,
      "unrep": 20.6,
      "cnIai": 360.6,
      "world": 605.8
    },
    {
      "period": "2024-12",
      "ovr": 253.2,
      "ovrEx": 231.9,
      "gcc": 54.0,
      "africa": 13.8,
      "asiaExCn": 40.9,
      "europe": 60.7,
      "northAmerica": 33.8,
      "southAmerica": 13.0,
      "oceania": 15.7,
      "unrep": 21.3,
      "cnIai": 373.4,
      "world": 626.6
    },
    {
      "period": "2025-01",
      "ovr": 252.9,
      "ovrEx": 229.5,
      "gcc": 52.7,
      "africa": 13.5,
      "asiaExCn": 41.1,
      "europe": 59.7,
      "northAmerica": 33.7,
      "southAmerica": 13.1,
      "oceania": 15.7,
      "unrep": 23.4,
      "cnIai": 373.0,
      "world": 625.9
    },
    {
      "period": "2025-02",
      "ovr": 228.5,
      "ovrEx": 207.3,
      "gcc": 47.3,
      "africa": 12.3,
      "asiaExCn": 37.4,
      "europe": 53.7,
      "northAmerica": 30.4,
      "southAmerica": 11.9,
      "oceania": 14.3,
      "unrep": 21.2,
      "cnIai": 336.6,
      "world": 565.1
    },
    {
      "period": "2025-03",
      "ovr": 252.8,
      "ovrEx": 229.4,
      "gcc": 52.3,
      "africa": 13.6,
      "asiaExCn": 41.5,
      "europe": 59.4,
      "northAmerica": 33.7,
      "southAmerica": 13.1,
      "oceania": 15.8,
      "unrep": 23.4,
      "cnIai": 373.4,
      "world": 626.2
    },
    {
      "period": "2025-04",
      "ovr": 244.6,
      "ovrEx": 222.0,
      "gcc": 50.5,
      "africa": 13.4,
      "asiaExCn": 39.8,
      "europe": 57.8,
      "northAmerica": 32.6,
      "southAmerica": 12.5,
      "oceania": 15.4,
      "unrep": 22.6,
      "cnIai": 362.4,
      "world": 607.0
    },
    {
      "period": "2025-05",
      "ovr": 252.7,
      "ovrEx": 229.3,
      "gcc": 52.2,
      "africa": 13.9,
      "asiaExCn": 41.1,
      "europe": 59.6,
      "northAmerica": 33.8,
      "southAmerica": 13.0,
      "oceania": 15.7,
      "unrep": 23.4,
      "cnIai": 375.1,
      "world": 627.8
    },
    {
      "period": "2025-06",
      "ovr": 244.4,
      "ovrEx": 221.8,
      "gcc": 50.7,
      "africa": 13.4,
      "asiaExCn": 39.8,
      "europe": 57.5,
      "northAmerica": 32.3,
      "southAmerica": 12.7,
      "oceania": 15.4,
      "unrep": 22.6,
      "cnIai": 364.5,
      "world": 608.9
    },
    {
      "period": "2025-07",
      "ovr": 252.3,
      "ovrEx": 228.9,
      "gcc": 52.3,
      "africa": 13.5,
      "asiaExCn": 41.1,
      "europe": 59.8,
      "northAmerica": 33.0,
      "southAmerica": 13.4,
      "oceania": 15.8,
      "unrep": 23.4,
      "cnIai": 376.4,
      "world": 628.7
    },
    {
      "period": "2025-08",
      "ovr": 253.2,
      "ovrEx": 229.8,
      "gcc": 52.1,
      "africa": 13.9,
      "asiaExCn": 41.2,
      "europe": 60.0,
      "northAmerica": 33.4,
      "southAmerica": 13.2,
      "oceania": 16.0,
      "unrep": 23.4,
      "cnIai": 376.4,
      "world": 629.6
    },
    {
      "period": "2025-09",
      "ovr": 245.4,
      "ovrEx": 222.8,
      "gcc": 50.6,
      "africa": 13.4,
      "asiaExCn": 40.0,
      "europe": 58.4,
      "northAmerica": 32.0,
      "southAmerica": 12.8,
      "oceania": 15.6,
      "unrep": 22.6,
      "cnIai": 364.6,
      "world": 610.0
    },
    {
      "period": "2025-10",
      "ovr": 254.4,
      "ovrEx": 231.0,
      "gcc": 52.3,
      "africa": 13.6,
      "asiaExCn": 41.5,
      "europe": 60.6,
      "northAmerica": 33.4,
      "southAmerica": 13.3,
      "oceania": 16.3,
      "unrep": 23.4,
      "cnIai": 376.9,
      "world": 631.3
    },
    {
      "period": "2025-11",
      "ovr": 245.6,
      "ovrEx": 223.0,
      "gcc": 50.8,
      "africa": 13.3,
      "asiaExCn": 39.9,
      "europe": 58.4,
      "northAmerica": 32.2,
      "southAmerica": 12.8,
      "oceania": 15.6,
      "unrep": 22.6,
      "cnIai": 365.1,
      "world": 610.7
    },
    {
      "period": "2025-12",
      "ovr": 254.5,
      "ovrEx": 231.1,
      "gcc": 52.1,
      "africa": 13.7,
      "asiaExCn": 41.5,
      "europe": 61.0,
      "northAmerica": 33.3,
      "southAmerica": 13.3,
      "oceania": 16.2,
      "unrep": 23.4,
      "cnIai": 377.5,
      "world": 632.0
    },
    {
      "period": "2026-01",
      "ovr": 252.4,
      "ovrEx": 229.0,
      "gcc": 49.9,
      "africa": 13.2,
      "asiaExCn": 41.7,
      "europe": 61.4,
      "northAmerica": 33.6,
      "southAmerica": 12.8,
      "oceania": 16.4,
      "unrep": 23.4,
      "cnIai": 380.2,
      "world": 632.6
    },
    {
      "period": "2026-02",
      "ovr": 229.9,
      "ovrEx": 208.7,
      "gcc": 46.9,
      "africa": 11.6,
      "asiaExCn": 37.9,
      "europe": 55.9,
      "northAmerica": 30.2,
      "southAmerica": 11.8,
      "oceania": 14.4,
      "unrep": 21.2,
      "cnIai": 344.3,
      "world": 574.2
    },
    {
      "period": "2026-03",
      "ovr": 247.8,
      "ovrEx": 224.4,
      "gcc": 46.5,
      "africa": 11.2,
      "asiaExCn": 42.1,
      "europe": 62.2,
      "northAmerica": 33.3,
      "southAmerica": 13.2,
      "oceania": 15.9,
      "unrep": 23.4,
      "cnIai": 383.3,
      "world": 631.1
    },
    {
      "period": "2026-04",
      "ovr": 220.6,
      "ovrEx": 198.0,
      "gcc": 27.4,
      "africa": 9.0,
      "asiaExCn": 40.7,
      "europe": 60.4,
      "northAmerica": 32.2,
      "southAmerica": 12.7,
      "oceania": 15.6,
      "unrep": 22.6,
      "cnIai": 371.5,
      "world": 592.1
    },
    {
      "period": "2026-05",
      "ovr": 228.7,
      "ovrEx": 205.3,
      "gcc": 28.1,
      "africa": 9.3,
      "asiaExCn": 42.1,
      "europe": 63.0,
      "northAmerica": 33.5,
      "southAmerica": 13.2,
      "oceania": 16.1,
      "unrep": 23.4,
      "cnIai": 383.5,
      "world": 612.2
    },
    {
      "period": "2026-06",
      "ovr": 223.3,
      "ovrEx": 200.7,
      "gcc": 27.6,
      "africa": 9.2,
      "asiaExCn": 40.9,
      "europe": 61.9,
      "northAmerica": 32.4,
      "southAmerica": 12.8,
      "oceania": 15.9,
      "unrep": 22.6,
      "cnIai": 372.7,
      "world": 596.0
    },
    {
      "period": "2026-07",
      "ovr": 232.6,
      "ovrEx": 209.2,
      "gcc": 30.5,
      "africa": 9.3,
      "asiaExCn": 42.2,
      "europe": 64.3,
      "northAmerica": 33.0,
      "southAmerica": 13.3,
      "oceania": 16.6,
      "unrep": 23.4,
      "cnIai": 387.0,
      "world": 619.6
    },
    {
      "period": "2026-08",
      "ovr": 233.4,
      "ovrEx": 210.0,
      "gcc": 31.8,
      "africa": 9.1,
      "asiaExCn": 42.2,
      "europe": 64.3,
      "northAmerica": 32.9,
      "southAmerica": 13.3,
      "oceania": 16.4,
      "unrep": 23.4,
      "cnIai": 387.4,
      "world": 620.8
    },
    {
      "period": "2026-09",
      "ovr": 227.9,
      "ovrEx": 205.3,
      "gcc": 32.5,
      "africa": 8.6,
      "asiaExCn": 41.0,
      "europe": 62.4,
      "northAmerica": 31.8,
      "southAmerica": 12.9,
      "oceania": 16.1,
      "unrep": 22.6,
      "cnIai": 375.1,
      "world": 603.0
    },
    {
      "period": "2026-10",
      "ovr": 237.7,
      "ovrEx": 214.3,
      "gcc": 35.2,
      "africa": 8.7,
      "asiaExCn": 43.0,
      "europe": 64.7,
      "northAmerica": 33.0,
      "southAmerica": 13.3,
      "oceania": 16.4,
      "unrep": 23.4,
      "cnIai": 387.6,
      "world": 625.3
    },
    {
      "period": "2026-11",
      "ovr": 233.5,
      "ovrEx": 210.9,
      "gcc": 36.8,
      "africa": 8.6,
      "asiaExCn": 41.7,
      "europe": 62.6,
      "northAmerica": 32.3,
      "southAmerica": 12.9,
      "oceania": 16.0,
      "unrep": 22.6,
      "cnIai": 375.7,
      "world": 609.2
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
  "resumeSeries": [
    {
      "period": "2026-08-12",
      "value": 18,
      "label": "227 / 1,262 台",
      "url": "https://media.ega.ae/ega-delivers-resilient-h1-2026-performance-maintaining-operational-and-supply-chain-continuity-amid-regional-disruption/"
    },
    {
      "period": "2026-10-21",
      "value": 50,
      "label": "631 / 1,262 台",
      "url": "https://media.ega.ae/ega-reaches-50-completion-of-al-taweelah-smelter-restart/"
    },
    {
      "period": "2026-11-12",
      "value": 61,
      "label": "766 / 1,262 台",
      "url": "https://media.ega.ae/ega-lifts-margin-to-30-per-cent-with-al-taweelah-restoration-on-track-and-global-growth-gathering-pace/"
    },
    {
      "period": "2026-12-01",
      "value": 75,
      "label": "987 / 1,262 台",
      "url": "https://media.ega.ae/egas-al-taweelah-smelter-restoration-reaches-75-per-cent-with--potline-1-first-to-be-fully-restarted/"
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
  ]
};
