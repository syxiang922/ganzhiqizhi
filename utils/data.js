// 知识库 - 气质文案库和MBTI联动库

const DAY_MASTER_DATA = {
  '甲': {
    name: '甲木',
    element: '木',
    tags: ['正直', '仁慈', '领导力', '上进', '正直', '独立'],
    personality: '甲木日主的人如同参天大树，性情正直仁慈，具有强烈的上进心和领导能力。他们做事有原则，待人真诚，喜欢帮助他人，具有很强的责任心和担当精神。',
    socialAdvice: '在社交中，甲木日主适合担任组织者或领导角色，能够凝聚团队力量。建议多倾听他人意见，发挥协调能力，同时注意避免过于固执。',
    advantages: '领导能力强、有责任心、正直仁慈、具有上进心、思维敏捷',
    suitableScenes: ['领导岗位', '项目管理', '创业发展', '团队协作']
  },
  '乙': {
    name: '乙木',
    element: '木',
    tags: ['温柔', '细腻', '包容', '适应力强', '有耐心', '善于变通'],
    personality: '乙木日主的人如同花草藤蔓，性情温柔细腻，具有很强的适应能力和包容心。他们善于察言观色，待人温和有礼，具有艺术气质和审美能力。',
    socialAdvice: '在社交中，乙木日主适合担任协调者或顾问角色，能够营造和谐氛围。建议发挥艺术天赋，增强自信，同时注意表达真实想法。',
    advantages: '温柔细腻、适应力强、有耐心、善于沟通、具有艺术气质',
    suitableScenes: ['创意设计', '客户服务', '咨询顾问', '艺术创作']
  },
  '丙': {
    name: '丙火',
    element: '火',
    tags: ['热情', '开朗', '阳光', '行动力强', '慷慨', '直接'],
    personality: '丙火日主的人如同太阳一般，性情热情开朗，充满活力和正能量。他们做事果断，行动力强，待人慷慨直爽，具有很强的影响力和感染力。',
    socialAdvice: '在社交中，丙火日主适合担任发言人或活动组织者，能够带动氛围。建议发挥热情优势，学会倾听和包容，同时注意控制急躁情绪。',
    advantages: '热情开朗、行动力强、有感染力、正能量、慷慨直爽',
    suitableScenes: ['销售公关', '市场营销', '活动策划', '公共关系']
  },
  '丁': {
    name: '丁火',
    element: '火',
    tags: ['内敛', '细腻', '专注', '有洞察力', '重感情', '善于思考'],
    personality: '丁火日主的人如同灯火一般，性情内敛细腻，专注认真。他们具有敏锐的洞察力，善于思考和分析，对人对事都投入深厚的感情。',
    socialAdvice: '在社交中，丁火日主适合担任分析师或顾问角色，能够提供独到见解。建议发挥洞察力优势，主动拓展社交圈，同时注意表达能力和行动力。',
    advantages: '内敛专注、洞察力强、善于思考、重感情、有内涵',
    suitableScenes: ['研究分析', '咨询顾问', '教育培训', '心理咨询']
  },
  '戊': {
    name: '戊土',
    element: '土',
    tags: ['稳重', '踏实', '诚信', '有担当', '宽容', '可靠'],
    personality: '戊土日主的人如同大地一般，性情稳重踏实，诚实守信。他们做事稳重有担当，待人宽容厚道，具有很强的责任感和可靠性。',
    socialAdvice: '在社交中，戊土日主适合担任管理者或协调者角色，能够稳定团队氛围。建议发挥稳重优势，增强灵活变通能力，同时注意表达方式的灵活性。',
    advantages: '稳重踏实、诚信可靠、有担当、宽容大度、务实能干',
    suitableScenes: ['行政管理', '财务管理', '人力资源', '建筑工程']
  },
  '己': {
    name: '己土',
    element: '土',
    tags: ['细腻', '务实', '谦逊', '有耐心', '善于整理', '忠诚'],
    personality: '己土日主的人如同田园一般，性情细腻务实，谦逊有礼。他们善于整理规划，做事有条理，待人忠诚可靠，具有很强的执行力。',
    socialAdvice: '在社交中，己土日主适合担任后勤支持或整理规划角色，能够提供稳定支持。建议发挥务实优势，勇于展示才能，同时注意拓展视野和格局。',
    advantages: '细腻务实、谦逊有礼、有耐心、善于整理、忠诚可靠',
    suitableScenes: ['后勤管理', '数据分析', '财务会计', '行政管理']
  },
  '庚': {
    name: '庚金',
    element: '金',
    tags: ['刚毅', '果断', '正义', '有魄力', '自律', '直接'],
    personality: '庚金日主的人如同金属一般，性情刚毅果断，正义感强。他们做事果断有魄力，待人直接爽快，具有很强的原则性和执行力。',
    socialAdvice: '在社交中，庚金日主适合担任改革者或执法者角色，能够推动进步。建议发挥果断优势，学会柔和处事，增强人际关系处理能力。',
    advantages: '刚毅果断、正义感强、有魄力、自律严格、执行力强',
    suitableScenes: ['司法执法', '企业管理', '金融投资', '技术开发']
  },
  '辛': {
    name: '辛金',
    element: '金',
    tags: ['细腻', '精致', '敏感', '有品味', '重细节', '善于反思'],
    personality: '辛金日主的人如同珠宝一般，性情细腻精致，敏感内省。他们追求完美，注重品质，具有很强的审美能力和反思精神。',
    socialAdvice: '在社交中，辛金日主适合担任设计师或品鉴师角色，能够提升品质感。建议发挥精细优势，增强抗压能力，同时注意表达自我价值。',
    advantages: '细腻精致、有品味、敏感内省、追求完美、反思能力强',
    suitableScenes: ['设计创意', '品鉴收藏', '质量管理', '教育培训']
  },
  '壬': {
    name: '壬水',
    element: '水',
    tags: ['智慧', '灵活', '豁达', '善于交际', '有远见', '包容'],
    personality: '壬水日主的人如同江河湖海，性情智慧灵活，豁达开朗。他们思维活跃，善于交际，具有远见卓识，能够包容接纳不同的人和事。',
    socialAdvice: '在社交中，壬水日主适合担任外交官或战略规划角色，能够拓展人脉。建议发挥智慧优势，增强专注力，同时注意脚踏实地。',
    advantages: '智慧灵活、豁达开朗、善于交际、有远见、包容大度',
    suitableScenes: ['外交商务', '战略规划', '教育培训', '媒体传播']
  },
  '癸': {
    name: '癸水',
    element: '水',
    tags: ['柔和', '内敛', '聪慧', '直觉强', '有耐心', '善于观察'],
    personality: '癸水日主的人如同雨露泉水，性情柔和内敛，聪慧敏锐。他们直觉敏锐，善于观察和思考，具有很强的学习能力和领悟力。',
    socialAdvice: '在社交中，癸水日主适合担任研究者或智囊角色，能够提供独到见解。建议发挥聪慧优势，主动表达想法，增强实践行动力。',
    advantages: '柔和内敛、聪慧敏锐、直觉强、有耐心、善于观察学习',
    suitableScenes: ['学术研究', '技术开发', '教育培训', '咨询服务']
  }
};

const MBTI_DATA = {
  'INTJ': {
    name: '建筑师',
    traits: ['独立思考', '战略眼光', '追求完美', '理性分析'],
    personality: 'INTJ型人格是真正的思考者，他们理性、独立、有战略眼光，善于分析问题和制定长远计划。'
  },
  'INTP': {
    name: '逻辑学家',
    traits: ['逻辑性强', '好奇心重', '善于分析', '追求真理'],
    personality: 'INTP型人格是思想的探险家，他们好奇心强，善于逻辑分析，追求知识和真理。'
  },
  'ENTJ': {
    name: '指挥官',
    traits: ['领导力强', '果断决策', '战略思维', '自信满满'],
    personality: 'ENTJ型人格是天生的领导者，他们自信果断，善于制定战略和领导团队前进。'
  },
  'ENTP': {
    name: '辩论家',
    traits: ['机智聪明', '善于辩论', '创新思维', '善于交际'],
    personality: 'ENTP型人格是创意的源泉，他们思维敏捷，善于辩论和创新，喜欢挑战传统。'
  },
  'INFJ': {
    name: '提倡者',
    traits: ['理想主义', '富有同情心', '洞察力强', '坚持原则'],
    personality: 'INFJ型人格是理想的守护者，他们富有理想和同情心，洞察人心，坚持自己的价值观。'
  },
  'INFP': {
    name: '调停者',
    traits: ['理想主义', '善良敏感', '善于倾听', '富有创造力'],
    personality: 'INFP型人格是心灵的艺术家，他们善良敏感，富有理想和创造力，善于调和矛盾。'
  },
  'ENFJ': {
    name: '主人公',
    traits: ['魅力四射', '富有感染力', '善于沟通', '关心他人'],
    personality: 'ENFJ型人格是天生的激励者，他们富有魅力和感染力，善于引导和激励他人。'
  },
  'ENFP': {
    name: '竞选者',
    traits: ['热情洋溢', '富有想象力', '善于社交', '积极乐观'],
    personality: 'ENFP型人格是热情的梦想家，他们积极乐观，富有想象力和创造力，善于社交。'
  },
  'ISTJ': {
    name: '物流师',
    traits: ['责任心强', '务实可靠', '注重细节', '有条理'],
    personality: 'ISTJ型人格是可靠的执行者，他们责任心强，务实可靠，做事有条理和系统。'
  },
  'ISFJ': {
    name: '守卫者',
    traits: ['忠诚可靠', '温暖体贴', '注重细节', '默默奉献'],
    personality: 'ISFJ型人格是温柔的守护者，他们忠诚可靠，温暖体贴，默默为他人付出。'
  },
  'ESTJ': {
    name: '总经理',
    traits: ['执行力强', '善于管理', '务实可靠', '组织能力强'],
    personality: 'ESTJ型人格是高效的管理者，他们执行力强，善于组织和管理，注重实际效果。'
  },
  'ESFJ': {
    name: '执政官',
    traits: ['热情友好', '善于交际', '乐于助人', '注重和谐'],
    personality: 'ESFJ型人格是社交的润滑剂，他们热情友好，善于交际，乐于助人，注重和谐。'
  },
  'ISTP': {
    name: '鉴赏家',
    traits: ['逻辑性强', '动手能力强', '善于分析', '冷静理性'],
    personality: 'ISTP型人格是实践的艺术家，他们逻辑性强，动手能力强，善于分析和解决实际问题。'
  },
  'ISFP': {
    name: '探险家',
    traits: ['艺术气质', '敏感细腻', '善于发现美', '随和灵活'],
    personality: 'ISFP型人格是美的发现者，他们敏感细腻，具有艺术气质，善于发现生活中的美好。'
  },
  'ESTP': {
    name: '企业家',
    traits: ['大胆创新', '善于社交', '行动力强', '务实灵活'],
    personality: 'ESTP型人格是行动的冒险家，他们大胆创新，善于社交，行动力强，适应变化。'
  },
  'ESFP': {
    name: '表演者',
    traits: ['活泼开朗', '善于表演', '富有感染力', '享受当下'],
    personality: 'ESFP型人格是舞台的明星，他们活泼开朗，富有感染力，享受当下的每一刻。'
  }
};

const MBTI_WUXING_MATCH = {
  'INTJ': { dayMaster: '甲', match: 85, advice: '理性与木性的结合，适合战略性思维和长期规划。' },
  'INTP': { dayMaster: '癸', match: 88, advice: '逻辑思维与水性的智慧相融，适合深度研究和分析。' },
  'ENTJ': { dayMaster: '庚', match: 90, advice: '领导力与金性的刚毅相得益彰，适合果断决策。' },
  'ENTP': { dayMaster: '丙', match: 85, advice: '创新思维与火性的热情结合，适合开拓新领域。' },
  'INFJ': { dayMaster: '乙', match: 88, advice: '理想主义与木性的柔和相配，适合心灵引导。' },
  'INFP': { dayMaster: '丁', match: 85, advice: '内敛气质与火性的细腻相融，适合文学创作。' },
  'ENFJ': { dayMaster: '甲', match: 90, advice: '领袖气质与木性的生发之力结合，适合激励他人。' },
  'ENFP': { dayMaster: '丙', match: 88, advice: '热情洋溢与火性的光明相配，适合创意表达。' },
  'ISTJ': { dayMaster: '戊', match: 90, advice: '务实可靠与土性的稳重相融，适合执行落地。' },
  'ISFJ': { dayMaster: '己', match: 88, advice: '温柔守护与土性的厚德相配，适合后勤支持。' },
  'ESTJ': { dayMaster: '庚', match: 85, advice: '管理能力与金性的果断结合，适合组织协调。' },
  'ESFJ': { dayMaster: '乙', match: 82, advice: '社交能力与木性的生长相融，适合人际沟通。' },
  'ISTP': { dayMaster: '壬', match: 85, advice: '动手能力与水性的灵动相配，适合技术实践。' },
  'ISFP': { dayMaster: '丁', match: 88, advice: '艺术气质与火性的细腻相融，适合审美创作。' },
  'ESTP': { dayMaster: '庚', match: 88, advice: '行动力与金性的刚毅相配，适合商业开拓。' },
  'ESFP': { dayMaster: '丙', match: 85, advice: '表演天赋与火性的张扬相融，适合舞台展示。' }
};

const MBTI_GROWTH_ADVICE = {
  'INTJ': ['发挥战略思维优势', '学会欣赏他人贡献', '注意情感表达', '培养耐心'],
  'INTP': ['增强实践行动力', '关注人际关系', '设定具体目标', '接受不完美'],
  'ENTJ': ['倾听他人意见', '注意方式方法', '培养同理心', '学会放松'],
  'ENTP': ['提高专注力', '增强执行力', '学会坚持', '注意细节'],
  'INFJ': ['增强自信表达', '设立界限', '接纳不同观点', '平衡理想与现实'],
  'INFP': ['增强行动力', '面对现实挑战', '表达真实需求', '学会说不'],
  'ENFJ': ['关注自身需求', '学会独处', '接受负面反馈', '避免过度付出'],
  'ENFP': ['提高执行力', '学会专注', '面对困难时坚持', '注意承诺'],
  'ISTJ': ['灵活变通', '接受变化', '表达情感', '欣赏创新'],
  'ISFJ': ['表达自身需求', '设立界限', '接纳不完美', '培养自信'],
  'ESTJ': ['注意他人感受', '接纳不同意见', '学会柔性沟通', '允许犯错'],
  'ESFJ': ['关注自身需求', '学会说不', '接纳负面反馈', '培养独立性'],
  'ISTP': ['加强人际交往', '表达情感', '设定长远目标', '提高耐心'],
  'ISFP': ['增强自信', '面对挑战', '表达想法', '设立目标'],
  'ESTP': ['提高专注力', '考虑长远', '学会反思', '控制冲动'],
  'ESFP': ['提高专注力', '学会规划', '面对批评', '培养耐心']
};

function getDayMasterInfo(dayMaster) {
  return DAY_MASTER_DATA[dayMaster] || DAY_MASTER_DATA['甲'];
}

function getMBTIInfo(mbti) {
  return MBTI_DATA[mbti] || MBTI_DATA['INTJ'];
}

function getMBTIWuxingMatch(mbti, dayMaster) {
  const mbtiMatch = MBTI_WUXING_MATCH[mbti];
  if (!mbtiMatch) return { match: 75, advice: '独特的组合，值得深入探索。' };
  
  let advice = mbtiMatch.advice;
  if (mbtiMatch.dayMaster !== dayMaster) {
    advice += '不同气质的碰撞可能带来意想不到的火花。';
  } else {
    advice += '相同气质的叠加会让特质更加突出。';
  }
  
  return {
    match: mbtiMatch.match + Math.floor(Math.random() * 10),
    advice: advice,
    baseMatch: mbtiMatch.match
  };
}

function getMBTIGrowthAdvice(mbti) {
  return MBTI_GROWTH_ADVICE[mbti] || ['持续学习', '保持开放', '平衡发展'];
}

function generateReport(userData, ganzhiData) {
  const dayMasterInfo = getDayMasterInfo(ganzhiData.dayMaster);
  const mbtiInfo = getMBTIInfo(userData.mbti);
  const matchInfo = getMBTIWuxingMatch(userData.mbti, ganzhiData.dayMaster);
  const growthAdvice = getMBTIGrowthAdvice(userData.mbti);
  
  return {
    userInfo: {
      name: userData.name || '匿名用户',
      gender: userData.gender,
      birthday: `${userData.year}年${userData.month}月${userData.day}日`,
      mbti: userData.mbti
    },
    ganzhiInfo: {
      lunarDate: ganzhiData.lunarStr,
      yearZhu: ganzhiData.yearZhu,
      monthZhu: ganzhiData.monthZhu,
      dayZhu: ganzhiData.dayZhu,
      wuxing: ganzhiData.wuxing,
      dayMaster: ganzhiData.dayMaster,
      dayMasterName: dayMasterInfo.name
    },
    temperamentInfo: {
      tags: dayMasterInfo.tags,
      personality: dayMasterInfo.personality,
      socialAdvice: dayMasterInfo.socialAdvice,
      advantages: dayMasterInfo.advantages,
      suitableScenes: dayMasterInfo.suitableScenes
    },
    mbtiInfo: {
      name: mbtiInfo.name,
      traits: mbtiInfo.traits,
      personality: mbtiInfo.personality
    },
    combinationInfo: {
      matchScore: Math.min(matchInfo.match, 98),
      advice: matchInfo.advice,
      growthAdvice: growthAdvice
    },
    generateTime: new Date().toISOString()
  };
}

function getMBTIList() {
  return Object.keys(MBTI_DATA).map(key => ({
    value: key,
    label: `${key} - ${MBTI_DATA[key].name}`
  }));
}

module.exports = {
  getDayMasterInfo,
  getMBTIInfo,
  getMBTIWuxingMatch,
  getMBTIGrowthAdvice,
  generateReport,
  getMBTIList,
  DAY_MASTER_DATA,
  MBTI_DATA
};
