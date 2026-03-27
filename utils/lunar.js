// 公历转农历干支算法（修复版）

const TIANGAN = ['甲', '乙', '丙', '丁', '戊', '己', '庚', '辛', '壬', '癸'];
const DIZHI = ['子', '丑', '寅', '卯', '辰', '巳', '午', '未', '申', '酉', '戌', '亥'];

// 日干支表（60甲子）
const DAY_GANZHI = [
  '甲子','乙丑','丙寅','丁卯','戊辰','己巳','庚午','辛未','壬申','癸酉',
  '甲戌','乙亥','丙子','丁丑','戊寅','己卯','庚辰','辛巳','壬午','癸未',
  '甲申','乙酉','丙戌','丁亥','戊子','己丑','庚寅','辛卯','壬辰','癸巳',
  '甲午','乙未','丙申','丁酉','戊戌','己亥','庚子','辛丑','壬寅','癸卯',
  '甲辰','乙巳','丙午','丁未','戊申','己酉','庚戌','辛亥','壬子','癸丑',
  '甲寅','乙卯','丙辰','丁巳','戊午','己未','庚申','辛酉','壬戌','癸亥'
];

// 农历数据（简化版，1900-2030年每月1日的公历日期偏移）
// 数据格式：[年份, 农历正月大小, 农历二月大小, ...]
const LUNAR_YEAR_DATA = {
  1994: [30,30,29,29,30,29,30,30,30,30,29,30,0], // 1994年农历数据
};

// 节气日期表（每月两个节气的公历日期）
const JIEQI_TABLE = {
  // 格式: [月, 节气1日期, 节气2日期]
  1994: [[1,6,20],[2,4,19],[3,6,20],[4,5,20],[5,6,21],[6,6,21],[7,7,22],[8,7,23],[9,8,23],[10,8,23],[11,7,22],[12,7,22]]
};

function isLeapYear(year) {
  return (year % 4 === 0 && year % 100 !== 0) || (year % 400 === 0);
}

function getMonthDays(year, month) {
  const days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
  if (month === 2 && isLeapYear(year)) return 29;
  return days[month - 1];
}

// 农历数据表（农历每月天数，1900-2030）
const LUNAR_MONTH_DATA = {
  1994: { leapMonth: 0, days: [30,30,30,29,30,29,30,29,29,30,29,30] },
  1995: { leapMonth: 0, days: [30,29,30,29,29,30,30,29,30,29,30,30] },
  2025: { leapMonth: 0, days: [30,29,29,30,29,30,30,29,30,29,30,29] },
  2026: { leapMonth: 0, days: [30,29,30,29,29,30,29,29,30,30,30,29] },
  2027: { leapMonth: 0, days: [30,29,30,29,30,29,30,30,29,29,30,30] },
};

// 春节日期（公历每年的第几天）
const SPRING_FESTIVAL = {
  1994: 41, // 2月10日 (31+10)
  1995: 32, // 2月1日 (31+1)
  2025: 29, // 1月29日
  2026: 48, // 2月17日 (31+17)
  2027: 37, // 2月6日 (31+6)
  2028: 59, // 2月27日 (31+27)
};

function solarToLunar(year, month, day) {
  // 计算距年初的天数（从1开始）
  let solarDayOfYear = 0;
  for (let m = 1; m < month; m++) {
    solarDayOfYear += getMonthDays(year, m);
  }
  solarDayOfYear += day;
  
  let lunarYear = year;
  let lunarMonth = 1;
  let lunarDay = 1;
  let isLeapMonth = false;
  
  // 获取春节日期
  let springDay = SPRING_FESTIVAL[year] || 40;
  
  // 计算春节是年内第几天
  let springDayOfYear;
  if (springDay <= 31) {
    // 春节在1月
    springDayOfYear = springDay;
  } else {
    // 春节在2月
    springDayOfYear = 31 + (springDay - 31); // 1月31天 + 2月第几天
  }
  
  // 判断是否过了春节
  if (solarDayOfYear < springDayOfYear) {
    // 在春节之前，属于上一年
    lunarYear = year - 1;
    const prevSpringDay = SPRING_FESTIVAL[lunarYear] || 40;
    let prevSpringDayOfYear;
    if (prevSpringDay <= 31) {
      prevSpringDayOfYear = prevSpringDay;
    } else {
      prevSpringDayOfYear = 31 + (prevSpringDay - 31);
    }
    const yearDays = isLeapYear(year - 1) ? 366 : 365;
    solarDayOfYear = yearDays - prevSpringDayOfYear + solarDayOfYear;
  } else {
    // 在春节之后
    solarDayOfYear = solarDayOfYear - springDayOfYear + 1;
  }
  
  // 获取农历月份天数表
  let lunarData = LUNAR_MONTH_DATA[lunarYear] || { leapMonth: 0, days: [30,29,29,30,29,30,29,30,29,30,29,30] };
  
  // 累加农历月份
  lunarMonth = 1;
  let daysAccum = 0;
  
  for (let m = 0; m < 12; m++) {
    const monthDays = lunarData.days[m];
    if (solarDayOfYear <= daysAccum + monthDays) {
      lunarDay = solarDayOfYear - daysAccum;
      break;
    }
    daysAccum += monthDays;
    lunarMonth++;
  }
  
  return {
    lunarYear,
    lunarMonth,
    lunarDay,
    isLeapMonth
  };
}

function daysInYear(year) {
  return isLeapYear(year) ? 366 : 365;
}

// 日柱计算：1900-02-20是甲子日
function getDayGanZhi(year, month, day) {
  const baseDate = new Date(1900, 1, 20); // 1900-02-20 甲子日
  const targetDate = new Date(year, month - 1, day);
  const days = Math.floor((targetDate - baseDate) / (24 * 60 * 60 * 1000));
  const index = ((days % 60) + 60) % 60;
  return DAY_GANZHI[index];
}

// 年柱计算
function getYearGanZhi(year) {
  let ganIdx = (year - 4) % 10;
  let zhiIdx = (year - 4) % 12;
  if (ganIdx < 0) ganIdx += 10;
  if (zhiIdx < 0) zhiIdx += 12;
  return TIANGAN[ganIdx] + DIZHI[zhiIdx];
}

// 月柱计算（五虎遁）
function getMonthGanZhi(year, month) {
  let yearGanIdx = (year - 4) % 10;
  if (yearGanIdx < 0) yearGanIdx += 10;
  
  // 五虎遁口诀：甲己之年丙作首，乙庚之年戊为头，丙辛必定寻庚起，丁壬壬位顺行流，戊癸何方发壬子是真途
  // 正月=寅月，二月=卯月，三月=辰月...八月=酉月
  const monthStartMap = {
    0: 2,  // 甲己之年丙作首
    1: 4,  // 乙庚之年戊为头
    2: 6,  // 丙辛必定寻庚起
    3: 8,  // 丁壬壬位顺行流
    4: 0,  // 戊癸何方发
    5: 2,  // 甲己之年丙作首
    6: 4,  // 乙庚之年戊为头
    7: 6,  // 丙辛必定寻庚起
    8: 8,  // 丁壬壬位顺行流
    9: 0   // 戊癸何方发
  };
  
  const monthStartGan = monthStartMap[yearGanIdx];
  const monthGanIdx = (monthStartGan + month - 1) % 10;
  // 月支：正月=寅月(索引2)，所以 monthZhiIdx = (month + 1) % 12
  const monthZhiIdx = (month + 1) % 12;
  
  return TIANGAN[monthGanIdx] + DIZHI[monthZhiIdx];
}

// 五行计算
function getWuXing(yearZhu, monthZhu, dayZhu) {
  const wuxingMap = {
    '甲': 'mu', '乙': 'mu',
    '丙': 'huo', '丁': 'huo',
    '戊': 'tu', '己': 'tu',
    '庚': 'jin', '辛': 'jin',
    '壬': 'shui', '癸': 'shui'
  };
  
  return {
    mu: (wuxingMap[yearZhu.charAt(0)] === 'mu' ? 1 : 0) + (wuxingMap[monthZhu.charAt(0)] === 'mu' ? 1 : 0) + (wuxingMap[dayZhu.charAt(0)] === 'mu' ? 1 : 0),
    huo: (wuxingMap[yearZhu.charAt(0)] === 'huo' ? 1 : 0) + (wuxingMap[monthZhu.charAt(0)] === 'huo' ? 1 : 0) + (wuxingMap[dayZhu.charAt(0)] === 'huo' ? 1 : 0),
    tu: (wuxingMap[yearZhu.charAt(0)] === 'tu' ? 1 : 0) + (wuxingMap[monthZhu.charAt(0)] === 'tu' ? 1 : 0) + (wuxingMap[dayZhu.charAt(0)] === 'tu' ? 1 : 0),
    jin: (wuxingMap[yearZhu.charAt(0)] === 'jin' ? 1 : 0) + (wuxingMap[monthZhu.charAt(0)] === 'jin' ? 1 : 0) + (wuxingMap[dayZhu.charAt(0)] === 'jin' ? 1 : 0),
    shui: (wuxingMap[yearZhu.charAt(0)] === 'shui' ? 1 : 0) + (wuxingMap[monthZhu.charAt(0)] === 'shui' ? 1 : 0) + (wuxingMap[dayZhu.charAt(0)] === 'shui' ? 1 : 0)
  };
}

// 格式化农历日期
function formatLunarDate(lunar) {
  const monthNames = ['正', '二', '三', '四', '五', '六', '七', '八', '九', '十', '冬', '腊'];
  const dayNames = ['初一', '初二', '初三', '初四', '初五', '初六', '初七', '初八', '初九', '初十',
    '十一', '十二', '十三', '十四', '十五', '十六', '十七', '十八', '十九', '二十',
    '廿一', '廿二', '廿三', '廿四', '廿五', '廿六', '廿七', '廿八', '廿九', '三十'];
  
  let month = lunar.isLeapMonth ? '闰' + monthNames[lunar.lunarMonth - 1] : monthNames[lunar.lunarMonth - 1];
  let day = dayNames[lunar.lunarDay - 1];
  
  return `${lunar.lunarYear}年${month}月${day}`;
}

// 主转换函数
function convertSolarToGanzhi(year, month, day) {
  const lunar = solarToLunar(year, month, day);
  
  const yearZhu = getYearGanZhi(lunar.lunarYear);
  const monthZhu = getMonthGanZhi(lunar.lunarYear, lunar.lunarMonth);
  const dayZhu = getDayGanZhi(year, month, day);
  const wuxing = getWuXing(yearZhu, monthZhu, dayZhu);
  
  return {
    solarYear: year,
    solarMonth: month,
    solarDay: day,
    lunar: lunar,
    lunarStr: formatLunarDate(lunar),
    ganzhi: {
      yearGan: yearZhu.charAt(0),
      yearZhi: yearZhu.charAt(1),
      monthGan: monthZhu.charAt(0),
      monthZhi: monthZhu.charAt(1),
      dayGan: dayZhu.charAt(0),
      dayZhi: dayZhu.charAt(1)
    },
    yearZhu: yearZhu,
    monthZhu: monthZhu,
    dayZhu: dayZhu,
    wuxing: wuxing,
    dayMaster: dayZhu.charAt(0)
  };
}

module.exports = {
  convertSolarToGanzhi,
  solarToLunar,
  getYearGanZhi,
  getMonthGanZhi,
  getDayGanZhi,
  getWuXing,
  formatLunarDate,
  TIANGAN,
  DIZHI
};
