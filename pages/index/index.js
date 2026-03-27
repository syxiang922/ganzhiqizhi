const { getMBTIList } = require('../../utils/data.js');
const { getTodayInfo, getTodayJieqi } = require('../../utils/yunqi.js');
const { solarToLunar, formatLunarDate } = require('../../utils/lunar.js');

Page({
  data: {
    name: '',
    gender: '',
    birthday: '',
    mbti: '',
    mbtiList: [],
    canGenerate: false,
    todayInfo: null
  },

  onLoad() {
    const mbtiList = getMBTIList();
    const today = new Date();
    const y = today.getFullYear();
    const m = today.getMonth() + 1;
    const d = today.getDate();
    const lunar = solarToLunar(y, m, d);
    const lunarStr = formatLunarDate(lunar);
    const todayInfo = getTodayInfo();
    todayInfo.lunarStr = lunarStr;
    this.setData({ mbtiList, todayInfo });
  },

  onNameInput(e) {
    this.setData({ name: e.detail.value });
    this.checkCanGenerate();
  },

  onGenderSelect(e) {
    const gender = e.currentTarget.dataset.gender;
    this.setData({ gender });
    this.checkCanGenerate();
  },

  onBirthdayChange(e) {
    this.setData({ birthday: e.detail.value });
    this.checkCanGenerate();
  },

  onMBTIChange(e) {
    const index = e.detail.value;
    const mbti = this.data.mbtiList[index].value;
    this.setData({ mbti });
    this.checkCanGenerate();
  },

  checkCanGenerate() {
    const { gender, birthday, mbti } = this.data;
    const canGenerate = gender && birthday && mbti;
    this.setData({ canGenerate });
  },

  generateReport() {
    if (!this.data.canGenerate) {
      wx.showToast({
        title: '请完善信息',
        icon: 'none'
      });
      return;
    }

    const { name, gender, birthday, mbti } = this.data;
    const [year, month, day] = birthday.split('-').map(Number);

    const reportData = {
      name,
      gender,
      year,
      month,
      day,
      mbti
    };

    wx.navigateTo({
      url: `/pages/result/result?data=${encodeURIComponent(JSON.stringify(reportData))}`
    });
  },

  showPrivacy() {
    wx.showModal({
      title: '隐私说明',
      content: '我们非常重视您的隐私保护。您输入的姓名、出生日期等信息仅用于生成气质报告，不会被收集、存储或用于任何其他目的。所有数据处理均在您的设备本地完成。',
      showCancel: false,
      confirmText: '我知道了'
    });
  },

  goToHistory() {
    wx.navigateTo({
      url: '/pages/mine/mine'
    });
  },

  showMBTIHint() {
    wx.showModal({
      title: 'MBTI简介',
      content: 'MBTI（迈尔斯-布里格斯类型指标）是一种性格测试工具，通过4个维度分析个人的性格类型，共16种类型。它可以帮助您更好地了解自己的性格特点和行为方式。\n\n提示：您可以在网络上搜索"MBTI测试"来了解自己的MBTI类型。',
      showCancel: false,
      confirmText: '我了解了'
    });
  }
});
