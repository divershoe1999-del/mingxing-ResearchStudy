/* =====================================================================
   行业和公司 · 公司单一数据源（骨架模板）
   纪律说明：
   1. 目前所有数值字段为 null，网页渲染为「待录入」—— 骨架阶段绝不填占位假数。
   2. 录入时只填一手披露值（年报/半年报、公司公告、募集说明书、工信部置换公示），
      每条非空数值对应的明细表行必须带 source / url；汇总卡片数值须有对应明细支撑。
   3. 券商测算的成本/盈利不可填入「公司披露」栏，只能放留痕备注或 usable=0 来源。
   4. 新增公司：往 COMPANIES 数组末尾加一个同结构对象即可，无需改 company.html。
   ===================================================================== */
window.COMPANY_TEMPLATE_NOTE = {
  unitCap: '万吨（年化）',
  unitOutput: '万吨',
  caliber: '集团口径 vs 上市公司并表口径必须分开；权益产能 ≠ 运行产能',
  costRule: '公司披露的吨铝成本与第三方测算的吨铝成本分开存放',
  coverageRule: '样本公司运行产能加总 ÷ Wind 全国 ALD 在产产能 = 样本覆盖率；未覆盖部分单列「其他企业」，不把样本份额当全国份额'
};

window.COMPANIES = [
  { key:'hongqiao', name:'中国宏桥', code:'1378.HK',
    runCap:null, equityCap:null, builtCap:null, output:null, outputPeriod:null,
    aluminaSelfRate:null, powerType:null, costTotal:null, costBasis:'',
    profile:{ controller:null, groupNote:null, bauxiteOverseas:null, capacityShare:null },
    bases:[], outputs:[], cost:{}, finance:[], projects:[], sources:[] },
  { key:'chalco', name:'中国铝业', code:'601600.SH',
    runCap:null, equityCap:null, builtCap:null, output:null, outputPeriod:null,
    aluminaSelfRate:null, powerType:null, costTotal:null, costBasis:'',
    profile:{ controller:null, groupNote:null, bauxiteOverseas:null, capacityShare:null },
    bases:[], outputs:[], cost:{}, finance:[], projects:[], sources:[] },
  { key:'yunlv', name:'云铝股份', code:'000807.SZ',
    runCap:null, equityCap:null, builtCap:null, output:null, outputPeriod:null,
    aluminaSelfRate:null, powerType:null, costTotal:null, costBasis:'',
    profile:{ controller:null, groupNote:null, bauxiteOverseas:null, capacityShare:null },
    bases:[], outputs:[], cost:{}, finance:[], projects:[], sources:[] },
  { key:'shenhuo', name:'神火股份', code:'000933.SZ',
    runCap:null, equityCap:null, builtCap:null, output:null, outputPeriod:null,
    aluminaSelfRate:null, powerType:null, costTotal:null, costBasis:'',
    profile:{ controller:null, groupNote:null, bauxiteOverseas:null, capacityShare:null },
    bases:[], outputs:[], cost:{}, finance:[], projects:[], sources:[] },
  { key:'tianshan', name:'天山铝业', code:'002532.SZ',
    runCap:null, equityCap:null, builtCap:null, output:null, outputPeriod:null,
    aluminaSelfRate:null, powerType:null, costTotal:null, costBasis:'',
    profile:{ controller:null, groupNote:null, bauxiteOverseas:null, capacityShare:null },
    bases:[], outputs:[], cost:{}, finance:[], projects:[], sources:[] },
  { key:'nanshan', name:'南山铝业', code:'600219.SH',
    runCap:null, equityCap:null, builtCap:null, output:null, outputPeriod:null,
    aluminaSelfRate:null, powerType:null, costTotal:null, costBasis:'',
    profile:{ controller:null, groupNote:null, bauxiteOverseas:null, capacityShare:null },
    bases:[], outputs:[], cost:{}, finance:[], projects:[], sources:[] },
  { key:'diantou', name:'电投能源', code:'002128.SZ',
    runCap:null, equityCap:null, builtCap:null, output:null, outputPeriod:null,
    aluminaSelfRate:null, powerType:null, costTotal:null, costBasis:'',
    profile:{ controller:null, groupNote:null, bauxiteOverseas:null, capacityShare:null },
    bases:[], outputs:[], cost:{}, finance:[], projects:[], sources:[] },
  { key:'zhongfu', name:'中孚实业', code:'600595.SH',
    runCap:null, equityCap:null, builtCap:null, output:null, outputPeriod:null,
    aluminaSelfRate:null, powerType:null, costTotal:null, costBasis:'',
    profile:{ controller:null, groupNote:null, bauxiteOverseas:null, capacityShare:null },
    bases:[], outputs:[], cost:{}, finance:[], projects:[], sources:[] }
];
