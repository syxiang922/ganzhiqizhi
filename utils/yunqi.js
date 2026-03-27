// 五运六气知识库

const YUNQI_DATA = {
  baseTheory: {
    corePosition: "五运六气是中医「天人相应」理论，源于《黄帝内经》，探讨木，火、土，金、水五运（天地之气的周期性变化）与风，寒、暑、湿、燥，火六气（自然界六种气候）的规律，以及其对人体体质的影响，仅作养生参考，非医疗诊断工具。",
    wuYun: {
      desc: "五运核心以天干合化理论为依据，每10年一个周期，基于生日年份的天干确定，无命理含义，仅为理论对应（甲己配土运、乙庚配金运、丙辛配水运、丁壬配木运、戊癸配火运），五阳干年为太过，五阴干年为不及，核心影响体质倾向而非疾病预测",
      list: [
        { name: "木运", gan: "丁、壬年", link: "对应甲木、乙木气质，偏生机，肝气相关，丁壬合化木运" },
        { name: "火运", gan: "戊、癸年", link: "对应丙火、丁火气质，偏温热，心气相关，戊癸合化火运" },
        { name: "土运", gan: "甲、己年", link: "对应戊土、己土气质，偏温润、脾气相关，甲己合化土运" },
        { name: "金运", gan: "乙、庚年", link: "对应庚金、辛金气质，偏清燥，肺气相关，乙庚合化金运" },
        { name: "水运", gan: "丙、辛年", link: "对应壬水、癸水气质，偏寒凉，肾气相关，丙辛合化水运" }
      ]
    },
    liuQi: {
      desc: "六气分司天、在泉，每6年一个周期，核心基于生日年份的干支组合确定，而非单纯年份，核心对应气候与体质倾向，无疾病预测",
      list: [
        { name: "少阴君火", feature: "司天/在泉，气质偏热，易出现上焦热象倾向（口干，心烦）" },
        { name: "阳明燥金", feature: "司天/在泉，气质偏燥，易出现肺系敏感倾向（鼻干、咳嗽）" },
        { name: "太阳寒水", feature: "司天/在泉，气质偏寒，易出现寒凉不适倾向（怕冷、乏力）" },
        { name: "太阴湿土", feature: "司天/在泉，气质偏湿，易出现脾胃不适倾向（腹胀、困重）" },
        { name: "少阳相火", feature: "司天/在泉，气质偏热，易出现心烦、燥热倾向" },
        { name: "厥阴风木", feature: "司天/在泉，气质偏风，易出现肝气不舒倾向（烦躁，胸闷）" }
      ]
    }
  },

  jiaZiYunQi: {
    desc: "核心以生日年份的干支（天干+地支）为判断依据，而非单纯年份，小程序可直接提取年份干支，无需用户手动选择，覆盖所有60甲子干支年份，贴合中医五运六气核心推演逻辑",
    list: [
      { ganZhi: "甲子", wuYun: "土运（甲己合化土运）", liuQi: "太阴湿土司天+太阳寒水在泉" },
      { ganZhi: "乙丑", wuYun: "金运（乙庚合化金运）", liuQi: "太阴湿土司天+太阳寒水在泉" },
      { ganZhi: "丙寅", wuYun: "水运（丙辛合化水运）", liuQi: "少阳相火司天+厥阴风木在泉" },
      { ganZhi: "丁卯", wuYun: "木运（丁壬合化木运）", liuQi: "少阳相火司天+厥阴风木在泉" },
      { ganZhi: "戊辰", wuYun: "火运（戊癸合化火运）", liuQi: "少阳相火司天+厥阴风木在泉" },
      { ganZhi: "己巳", wuYun: "土运（甲己合化土运）", liuQi: "少阳相火司天+厥阴风木在泉" },
      { ganZhi: "庚午", wuYun: "金运（乙庚合化金运）", liuQi: "少阴君火司天+阳明燥金在泉" },
      { ganZhi: "辛未", wuYun: "水运（丙辛合化水运）", liuQi: "少阴君火司天+阳明燥金在泉" },
      { ganZhi: "壬申", wuYun: "木运（丁壬合化木运）", liuQi: "阳明燥金司天+少阴君火在泉" },
      { ganZhi: "癸酉", wuYun: "火运（戊癸合化火运）", liuQi: "阳明燥金司天+少阴君火在泉" },
      { ganZhi: "甲戌", wuYun: "土运（甲己合化土运）", liuQi: "阳明燥金司天+少阴君火在泉" },
      { ganZhi: "乙亥", wuYun: "金运（乙庚合化金运）", liuQi: "太阳寒水司天+太阴湿土在泉" },
      { ganZhi: "丙子", wuYun: "水运（丙辛合化水运）", liuQi: "太阳寒水司天+太阴湿土在泉" },
      { ganZhi: "丁丑", wuYun: "木运（丁壬合化木运）", liuQi: "太阳寒水司天+太阴湿土在泉" },
      { ganZhi: "戊寅", wuYun: "火运（戊癸合化火运）", liuQi: "厥阴风木司天+少阳相火在泉" },
      { ganZhi: "己卯", wuYun: "土运（甲己合化土运）", liuQi: "厥阴风木司天+少阳相火在泉" },
      { ganZhi: "庚辰", wuYun: "金运（乙庚合化金运）", liuQi: "厥阴风木司天+少阳相火在泉" },
      { ganZhi: "辛巳", wuYun: "水运（丙辛合化水运）", liuQi: "厥阴风木司天+少阳相火在泉" },
      { ganZhi: "壬午", wuYun: "木运（丁壬合化木运）", liuQi: "太阴湿土司天+太阳寒水在泉" },
      { ganZhi: "癸未", wuYun: "火运（戊癸合化火运）", liuQi: "太阴湿土司天+太阳寒水在泉" },
      { ganZhi: "甲申", wuYun: "土运（甲己合化土运）", liuQi: "太阴湿土司天+太阳寒水在泉" },
      { ganZhi: "乙酉", wuYun: "金运（乙庚合化金运）", liuQi: "阳明燥金司天+少阴君火在泉" },
      { ganZhi: "丙戌", wuYun: "水运（丙辛合化水运）", liuQi: "阳明燥金司天+少阴君火在泉" },
      { ganZhi: "丁亥", wuYun: "木运（丁壬合化木运）", liuQi: "太阳寒水司天+太阴湿土在泉" },
      { ganZhi: "戊子", wuYun: "火运（戊癸合化火运）", liuQi: "太阳寒水司天+太阴湿土在泉" },
      { ganZhi: "己丑", wuYun: "土运（甲己合化土运）", liuQi: "太阳寒水司天+太阴湿土在泉" },
      { ganZhi: "庚寅", wuYun: "金运（乙庚合化金运）", liuQi: "厥阴风木司天+少阳相火在泉" },
      { ganZhi: "辛卯", wuYun: "水运（丙辛合化水运）", liuQi: "厥阴风木司天+少阳相火在泉" },
      { ganZhi: "壬辰", wuYun: "木运（丁壬合化木运）", liuQi: "厥阴风木司天+少阳相火在泉" },
      { ganZhi: "癸巳", wuYun: "火运（戊癸合化火运）", liuQi: "厥阴风木司天+少阳相火在泉" },
      { ganZhi: "甲午", wuYun: "土运（甲己合化土运）", liuQi: "少阴君火司天+阳明燥金在泉" },
      { ganZhi: "乙未", wuYun: "金运（乙庚合化金运）", liuQi: "少阴君火司天+阳明燥金在泉" },
      { ganZhi: "丙申", wuYun: "水运（丙辛合化水运）", liuQi: "阳明燥金司天+少阴君火在泉" },
      { ganZhi: "丁酉", wuYun: "木运（丁壬合化木运）", liuQi: "阳明燥金司天+少阴君火在泉" },
      { ganZhi: "戊戌", wuYun: "火运（戊癸合化火运）", liuQi: "阳明燥金司天+少阴君火在泉" },
      { ganZhi: "己亥", wuYun: "土运（甲己合化土运）", liuQi: "太阳寒水司天+太阴湿土在泉" },
      { ganZhi: "庚子", wuYun: "金运（乙庚合化金运）", liuQi: "太阳寒水司天+太阴湿土在泉" },
      { ganZhi: "辛丑", wuYun: "水运（丙辛合化水运）", liuQi: "太阳寒水司天+太阴湿土在泉" },
      { ganZhi: "壬寅", wuYun: "木运（丁壬合化木运）", liuQi: "厥阴风木司天+少阳相火在泉" },
      { ganZhi: "癸卯", wuYun: "火运（戊癸合化火运）", liuQi: "厥阴风木司天+少阳相火在泉" },
      { ganZhi: "甲辰", wuYun: "土运（甲己合化土运）", liuQi: "厥阴风木司天+少阳相火在泉" },
      { ganZhi: "乙巳", wuYun: "金运（乙庚合化金运）", liuQi: "厥阴风木司天+少阳相火在泉" },
      { ganZhi: "丙午", wuYun: "水运（丙辛合化水运）", liuQi: "少阴君火司天+阳明燥金在泉" },
      { ganZhi: "丁未", wuYun: "木运（丁壬合化木运）", liuQi: "少阴君火司天+阳明燥金在泉" },
      { ganZhi: "戊申", wuYun: "火运（戊癸合化火运）", liuQi: "阳明燥金司天+少阴君火在泉" },
      { ganZhi: "己酉", wuYun: "土运（甲己合化土运）", liuQi: "阳明燥金司天+少阴君火在泉" },
      { ganZhi: "庚戌", wuYun: "金运（乙庚合化金运）", liuQi: "太阳寒水司天+太阴湿土在泉" },
      { ganZhi: "辛亥", wuYun: "水运（丙辛合化水运）", liuQi: "太阳寒水司天+太阴湿土在泉" },
      { ganZhi: "壬子", wuYun: "木运（丁壬合化木运）", liuQi: "太阴湿土司天+太阳寒水在泉" },
      { ganZhi: "癸丑", wuYun: "火运（戊癸合化火运）", liuQi: "太阴湿土司天+太阳寒水在泉" },
      { ganZhi: "甲寅", wuYun: "土运（甲己合化土运）", liuQi: "厥阴风木司天+少阳相火在泉" },
      { ganZhi: "乙卯", wuYun: "金运（乙庚合化金运）", liuQi: "厥阴风木司天+少阳相火在泉" },
      { ganZhi: "丙辰", wuYun: "水运（丙辛合化水运）", liuQi: "少阳相火司天+厥阴风木在泉" },
      { ganZhi: "丁巳", wuYun: "木运（丁壬合化木运）", liuQi: "少阳相火司天+厥阴风木在泉" },
      { ganZhi: "戊午", wuYun: "火运（戊癸合化火运）", liuQi: "太阴湿土司天+太阳寒水在泉" },
      { ganZhi: "己未", wuYun: "土运（甲己合化土运）", liuQi: "太阴湿土司天+太阳寒水在泉" },
      { ganZhi: "庚申", wuYun: "金运（乙庚合化金运）", liuQi: "阳明燥金司天+少阴君火在泉" },
      { ganZhi: "辛酉", wuYun: "水运（丙辛合化水运）", liuQi: "阳明燥金司天+少阴君火在泉" },
      { ganZhi: "壬戌", wuYun: "木运（丁壬合化木运）", liuQi: "阳明燥金司天+少阴君火在泉" },
      { ganZhi: "癸亥", wuYun: "火运（戊癸合化火运）", liuQi: "太阳寒水司天+太阴湿土在泉" }
    ]
  },

  yunQiCombination: {
    desc: "每个组合包含气运解读、养生建议，天干气质联动，无疾病预测、无绝对化表述，结尾含迷你免责提示",
    list: [
      {
        name: "少阴君火司天 + 阳明燥金在泉",
        correspondGanZhi: "丙午、丁未、庚申、辛酉年",
        yunQiInterpret: `出生于少阴君火司天、阳明燥金在泉之年，体质易呈现"火偏盛、燥偏盛"的倾向。火气偏盛易出现上焦热象（如口干、心烦）；燥气当令，肺系敏感，可能出现鼻干、轻微咳嗽。`,
        healthAdvice: ["饮食清淡润燥，可食用银耳、百合、梨、莲藕", "起居避免熬夜，保持室内湿度", "情志保持平和，避免急躁"],
        ganZhiLink: "适配丙火、丁火、庚金、辛金气质人群。",
        disclaimer: "以上为中医五运六气理论的体质倾向解读，仅为养生参考，不替代专业医疗建议。"
      },
      {
        name: "厥阴风木司天 + 少阳相火在泉",
        correspondGanZhi: "甲辰、乙巳、甲寅、乙卯年",
        yunQiInterpret: `出生于厥阴风木司天、少阳相火在泉之年，体质易呈现"风偏盛、火偏盛"的倾向。风气偏盛易出现肝气不舒（如烦躁、胸闷）；火气偏盛易出现燥热、睡眠不安。`,
        healthAdvice: ["饮食疏肝清热，可食用芹菜、茼蒿、菊花、决明子", "起居规律作息，避免熬夜", "情志多放松，听舒缓音乐"],
        ganZhiLink: "适配甲木、乙木、丙火、丁火气质人群。",
        disclaimer: "以上为中医五运六气理论的体质倾向解读，仅为养生参考，不替代专业医疗建议。"
      },
      {
        name: "阳明燥金司天 + 少阴君火在泉",
        correspondGanZhi: "戊申、己酉、庚申、辛酉年",
        yunQiInterpret: `出生于阳明燥金司天、少阴君火在泉之年，体质易呈现"燥偏盛、火偏盛"的倾向。燥气偏盛易出现肺系敏感、皮肤干燥、口干；火气偏盛易出现心烦、咽喉不适。`,
        healthAdvice: ["饮食滋润清热，可食用百合、银耳、莲子、绿豆", "起居注意保湿，多喝水", "情志保持平和，避免过度思虑"],
        ganZhiLink: "适配庚金、辛金、丙火、丁火气质人群。",
        disclaimer: "以上为中医五运六气理论的体质倾向解读，仅为养生参考，不替代专业医疗建议。"
      },
      {
        name: "太阳寒水司天 + 太阴湿土在泉",
        correspondGanZhi: "庚戌、辛亥年",
        yunQiInterpret: `出生于太阳寒水司天、太阴湿土在泉之年，体质易呈现"寒偏盛、湿偏盛"的倾向。寒气偏盛易出现怕冷、手脚冰凉；湿气偏盛易出现脾胃不适、腹胀、身体困重。`,
        healthAdvice: ["饮食温热健脾祛湿，可食用生姜、红枣、山药、薏米", "起居注意保暖，适当运动", "情志保持积极，多晒太阳"],
        ganZhiLink: "适配壬水、癸水、戊土、己土气质人群。",
        disclaimer: "以上为中医五运六气理论的体质倾向解读，仅为养生参考，不替代专业医疗建议。"
      },
      {
        name: "太阴湿土司天 + 太阳寒水在泉",
        correspondGanZhi: "壬子、癸丑、戊午、己未年",
        yunQiInterpret: `出生于太阴湿土司天、太阳寒水在泉之年，体质易呈现"湿偏盛、寒偏盛"的倾向。湿气偏盛易出现脾胃困重、腹胀；寒气偏盛易出现怕冷、腰膝酸软。`,
        healthAdvice: ["饮食温热健脾祛湿，可食用薏米、山药、南瓜、生姜", "起居避免久坐潮湿环境，适当运动", "情志保持舒畅，避免思虑过多"],
        ganZhiLink: "适配戊土、己土、壬水、癸水气质人群。",
        disclaimer: "以上为中医五运六气理论的体质倾向解读，仅为养生参考，不替代专业医疗建议。"
      },
      {
        name: "少阳相火司天 + 厥阴风木在泉",
        correspondGanZhi: "丙辰、丁巳年",
        yunQiInterpret: `出生于少阳相火司天、厥阴风木在泉之年，体质易呈现"火偏盛、风偏盛"的倾向。火气偏盛易出现燥热、心烦、口苦；风气偏盛易出现肝气不舒、情绪急躁。`,
        healthAdvice: ["饮食清热疏肝，可食用菊花、决明子、芹菜、绿豆", "起居避免熬夜，保证睡眠", "情志多放松，冥想、慢走调节情绪"],
        ganZhiLink: "适配丙火、丁火、甲木、乙木气质人群。",
        disclaimer: "以上为中医五运六气理论的体质倾向解读，仅为养生参考，不替代专业医疗建议。"
      }
    ]
  },

  ganZhiLinkTable: {
    desc: "衔接十天干气质知识库，结合十干合化理论，用于干支与五运六气的联动解读",
    list: [
      { ganZhi: "甲木、乙木", wuYun: "甲己合化土运、丁壬合化木运", adaptYunQi: "厥阴风木司天/在泉", healthFocus: "疏肝理气，避免情绪内耗" },
      { ganZhi: "丙火、丁火", wuYun: "丙辛合化水运、丁壬合化木运", adaptYunQi: "少阴君火、少阳相火司天/在泉", healthFocus: "清热降火，保持情绪平和" },
      { ganZhi: "戊土、己土", wuYun: "甲己合化土运、戊癸合化火运", adaptYunQi: "太阴湿土司天/在泉", healthFocus: "健脾祛湿，规律饮食" },
      { ganZhi: "庚金、辛金", wuYun: "乙庚合化金运、丙辛合化水运", adaptYunQi: "阳明燥金司天/在泉", healthFocus: "润肺润燥，多喝水" },
      { ganZhi: "壬水、癸水", wuYun: "丁壬合化木运、戊癸合化火运", adaptYunQi: "太阳寒水司天/在泉", healthFocus: "保暖散寒，适当温补" }
    ]
  },

  disclaimer: {
    header: "以上为中医五运六气理论的体质倾向解读，仅为养生参考，不代表必然出现不适，更不能替代专业医疗诊断。身体不适请及时就医。",
    mini: "提示：以上为体质倾向解读，仅为养生参考，不替代专业医疗建议。",
    total: "1. 生日信息仅用于五运六气体质解读，严格保密，仅作即时分析，不存储、不用于其他商业目的；2. 本小程序所有五运六气内容均为中医养生科普，无疾病预测、无命理解读；3. 个体体质受多种因素影响，养生建议请结合自身实际调整。"
  }
};

const DIZHI = ['子', '丑', '寅', '卯', '辰', '巳', '午', '未', '申', '酉', '戌', '亥'];

const JIEQI_TABLE = [
  { name: '小寒', month: 1, day: 5, approx: '每年1月5-7日' },
  { name: '大寒', month: 1, day: 20, approx: '每年1月20-21日' },
  { name: '立春', month: 2, day: 3, approx: '每年2月3-5日' },
  { name: '雨水', month: 2, day: 18, approx: '每年2月18-20日' },
  { name: '惊蛰', month: 3, day: 5, approx: '每年3月5-7日' },
  { name: '春分', month: 3, day: 20, approx: '每年3月20-22日' },
  { name: '清明', month: 4, day: 4, approx: '每年4月4-6日' },
  { name: '谷雨', month: 4, day: 19, approx: '每年4月19-21日' },
  { name: '立夏', month: 5, day: 5, approx: '每年5月5-7日' },
  { name: '小满', month: 5, day: 20, approx: '每年5月20-22日' },
  { name: '芒种', month: 6, day: 5, approx: '每年6月5-7日' },
  { name: '夏至', month: 6, day: 21, approx: '每年6月21-22日' },
  { name: '小暑', month: 7, day: 6, approx: '每年7月6-8日' },
  { name: '大暑', month: 7, day: 22, approx: '每年7月22-24日' },
  { name: '立秋', month: 8, day: 7, approx: '每年8月7-9日' },
  { name: '处暑', month: 8, day: 22, approx: '每年8月22-24日' },
  { name: '白露', month: 9, day: 7, approx: '每年9月7-9日' },
  { name: '秋分', month: 9, day: 22, approx: '每年9月22-24日' },
  { name: '寒露', month: 10, day: 8, approx: '每年10月8-9日' },
  { name: '霜降', month: 10, day: 23, approx: '每年10月23-24日' },
  { name: '立冬', month: 11, day: 7, approx: '每年11月7-8日' },
  { name: '小雪', month: 11, day: 22, approx: '每年11月22-23日' },
  { name: '大雪', month: 12, day: 7, approx: '每年12月6-8日' },
  { name: '冬至', month: 12, day: 21, approx: '每年12月21-23日' }
];

const YEARLY_YANG_SHENG = {
  '少阴君火司天+阳明燥金在泉': {
    desc: '气候偏热偏燥',
    tips: ['饮食清淡润燥，可食用银耳、百合、梨、莲藕', '起居避免熬夜，保持室内湿度', '情志保持平和，避免急躁']
  },
  '厥阴风木司天+少阳相火在泉': {
    desc: '气候偏风偏热',
    tips: ['饮食疏肝清热，可食用芹菜、茼蒿、菊花、决明子', '起居规律作息，避免熬夜', '情志多放松，听舒缓音乐']
  },
  '阳明燥金司天+少阴君火在泉': {
    desc: '气候偏燥偏热',
    tips: ['饮食滋润清热，可食用百合、银耳、莲子、绿豆', '起居注意保湿，多喝水', '情志保持平和，避免过度思虑']
  },
  '太阳寒水司天+太阴湿土在泉': {
    desc: '气候偏寒偏湿',
    tips: ['饮食温热健脾祛湿，可食用生姜、红枣、山药、薏米', '起居注意保暖，适当运动', '情志保持积极，多晒太阳']
  },
  '太阴湿土司天+太阳寒水在泉': {
    desc: '气候偏湿偏寒',
    tips: ['饮食温热健脾祛湿，可食用薏米、山药、南瓜、生姜', '起居避免久坐潮湿环境，适当运动', '情志保持舒畅，避免思虑过多']
  },
  '少阳相火司天+厥阴风木在泉': {
    desc: '气候偏热偏风',
    tips: ['饮食清热疏肝，可食用菊花、决明子、芹菜、绿豆', '起居避免熬夜，保证睡眠', '情志多放松，冥想、慢走调节情绪']
  }
};

function getTodayJieqi(year, month, day) {
  let current = null;
  let next = null;
  for (let i = 0; i < JIEQI_TABLE.length; i++) {
    const jq = JIEQI_TABLE[i];
    const jqDate = new Date(year, jq.month - 1, jq.day);
    const today = new Date(year, month - 1, day);
    if (jqDate <= today) {
      current = jq;
      next = JIEQI_TABLE[(i + 1) % JIEQI_TABLE.length];
    }
  }
  if (!current) {
    current = JIEQI_TABLE[JIEQI_TABLE.length - 1];
    next = JIEQI_TABLE[0];
  }
  return { current, next };
}

function getCurrentYearYunQi(year) {
  const TIANGAN = ['甲', '乙', '丙', '丁', '戊', '己', '庚', '辛', '壬', '癸'];
  let ganIdx = (year - 4) % 10;
  let zhiIdx = (year - 4) % 12;
  if (ganIdx < 0) ganIdx += 10;
  if (zhiIdx < 0) zhiIdx += 12;
  const yearZhu = TIANGAN[ganIdx] + DIZHI[zhiIdx];
  const yunQiInfo = getYunQiByGanZhi(yearZhu);
  if (!yunQiInfo) return null;
  const yangSheng = YEARLY_YANG_SHENG[yunQiInfo.liuQi] || { desc: '注意调养', tips: ['规律作息', '饮食均衡', '适度运动'] };
  const today = new Date();
  const jieqi = getTodayJieqi(year, today.getMonth() + 1, today.getDate());
  return {
    yearZhu,
    wuYun: yunQiInfo.wuYun,
    liuQi: yunQiInfo.liuQi,
    desc: yangSheng.desc,
    tips: yangSheng.tips,
    jieqi: jieqi.current.name,
    nextJieqi: jieqi.next.name,
    disclaimer: YUNQI_DATA.disclaimer.mini
  };
}

function getTodayInfo() {
  const now = new Date();
  const year = now.getFullYear();
  const month = now.getMonth() + 1;
  const day = now.getDate();
  const jieqi = getTodayJieqi(year, month, day);
  const yunQi = getCurrentYearYunQi(year);
  return {
    solarDate: `${year}年${month}月${day}日`,
    yearZhu: yunQi ? yunQi.yearZhu : '',
    wuYun: yunQi ? yunQi.wuYun : '',
    liuQi: yunQi ? yunQi.liuQi : '',
    jieqi: jieqi.current.name,
    nextJieqi: jieqi.next.name,
    desc: yunQi ? yunQi.desc : '',
    tips: yunQi ? yunQi.tips : [],
    disclaimer: '以上为传统中医文化知识分享，仅供养生参考，不构成医疗建议'
  };
}

function getYunQiByGanZhi(yearZhu) {
  const item = YUNQI_DATA.jiaZiYunQi.list.find(i => i.ganZhi === yearZhu);
  return item || null;
}

function getYunQiCombination(liuQi) {
  const item = YUNQI_DATA.yunQiCombination.list.find(i => i.name.includes(liuQi));
  return item || null;
}

function getGanZhiLink(dayMaster) {
  const map = {
    '甲': '甲木、乙木',
    '乙': '甲木、乙木',
    '丙': '丙火、丁火',
    '丁': '丙火、丁火',
    '戊': '戊土、己土',
    '己': '戊土、己土',
    '庚': '庚金、辛金',
    '辛': '庚金、辛金',
    '壬': '壬水、癸水',
    '癸': '壬水、癸水'
  };
  const key = map[dayMaster] || '';
  return YUNQI_DATA.ganZhiLinkTable.list.find(i => i.ganZhi.includes(dayMaster)) || null;
}

function generateYunQiReport(yearZhu, dayMaster) {
  const yunQiInfo = getYunQiByGanZhi(yearZhu);
  if (!yunQiInfo) return null;

  const liuQiKey = yunQiInfo.liuQi.split('+')[0].trim();
  const combination = getYunQiCombination(liuQiKey);
  const ganZhiLink = getGanZhiLink(dayMaster);

  return {
    baseInfo: {
      wuYun: yunQiInfo.wuYun,
      liuQi: yunQiInfo.liuQi
    },
    combination: combination,
    ganZhiLink: ganZhiLink,
    disclaimer: YUNQI_DATA.disclaimer
  };
}

module.exports = {
  YUNQI_DATA,
  getYunQiByGanZhi,
  getYunQiCombination,
  getGanZhiLink,
  generateYunQiReport,
  getCurrentYearYunQi,
  getTodayInfo,
  getTodayJieqi
};
