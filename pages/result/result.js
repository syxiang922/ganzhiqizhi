const { convertSolarToGanzhi } = require('../../utils/lunar.js');
const { generateReport } = require('../../utils/data.js');
const { generateYunQiReport, getCurrentYearYunQi } = require('../../utils/yunqi.js');

Page({
  data: {
    report: null
  },

  onLoad(options) {
    try {
      if (!options.data) return;
      const userData = JSON.parse(decodeURIComponent(options.data));
      const ganzhiData = convertSolarToGanzhi(userData.year, userData.month, userData.day);
      const report = generateReport(userData, ganzhiData);
      const yunQiReport = generateYunQiReport(ganzhiData.yearZhu, ganzhiData.dayMaster);
      report.yunQiReport = yunQiReport || { baseInfo: { wuYun: '未知', liuQi: '未知' } };

      const currentYear = new Date().getFullYear();
      const yangSheng = getCurrentYearYunQi(currentYear);
      report.yangSheng = yangSheng;

      const wx = ganzhiData.wuxing || { mu: 1, huo: 1, tu: 1, jin: 0, shui: 0 };
      report.ganzhiInfo.wuxing = wx;
      const total = (wx.mu + wx.huo + wx.tu + wx.jin + wx.shui) || 3;
      report.wuxingPercent = {
        mu: Math.round(wx.mu / total * 100),
        huo: Math.round(wx.huo / total * 100),
        tu: Math.round(wx.tu / total * 100),
        jin: Math.round(wx.jin / total * 100),
        shui: Math.round(wx.shui / total * 100)
      };
      
      console.log('wuxingPercent:', report.wuxingPercent);
      console.log('ganzhiInfo.wuxing:', report.ganzhiInfo.wuxing);
      this.setData({ report });
      this.saveToHistory(report);
    } catch (e) {
      console.error('result onLoad error:', e);
    }
  },

  goBack() {
    wx.navigateBack();
  },

  shareReport() {
    wx.showShareMenu({
      withShareTicket: true,
      menus: ['shareAppMessage', 'shareTimeline']
    });
  },

  onShareAppMessage() {
    const report = this.data.report;
    return {
      title: `我是${report.ganzhiInfo.dayMasterName}，快来测试你的干支气质！`,
      path: '/pages/index/index',
      imageUrl: '/images/share-bg.png'
    };
  },

  onShareTimeline() {
    const report = this.data.report;
    return {
      title: `我是${report.ganzhiInfo.dayMasterName}，快来测试你的干支气质！`,
      query: '',
      imageUrl: '/images/share-bg.png'
    };
  },

  saveToHistory(report) {
    if (!report) {
      report = this.data.report;
    }

    const history = wx.getStorageSync('reportHistory') || [];
    const birthday = report.userInfo.birthday;
    const mbti = report.userInfo.mbti;
    const existingIdx = history.findIndex(item => 
      item.report.userInfo.birthday === birthday && item.report.userInfo.mbti === mbti
    );

    const historyItem = {
      id: existingIdx >= 0 ? history[existingIdx].id : Date.now(),
      report: report,
      saveTime: new Date().toISOString()
    };

    if (existingIdx >= 0) {
      history.splice(existingIdx, 1);
    }
    history.unshift(historyItem);
    
    if (history.length > 50) {
      history.pop();
    }

    wx.setStorageSync('reportHistory', history);
  }
});
