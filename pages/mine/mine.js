Page({
  data: {
    historyList: []
  },

  onShow() {
    this.loadHistory();
  },

  loadHistory() {
    const history = wx.getStorageSync('reportHistory') || [];
    this.setData({ historyList: history });
  },

  goBack() {
    wx.navigateBack();
  },

  viewReport(e) {
    const index = e.currentTarget.dataset.index;
    const item = this.data.historyList[index];
    const report = item.report;
    
    const parts = report.userInfo.birthday.match(/(\d+)年(\d+)月(\d+)日/);
    const year = parseInt(parts[1]);
    const month = parseInt(parts[2]);
    const day = parseInt(parts[3]);
    
    wx.navigateTo({
      url: `/pages/result/result?data=${encodeURIComponent(JSON.stringify({
        name: report.userInfo.name,
        gender: report.userInfo.gender,
        year: year,
        month: month,
        day: day,
        mbti: report.userInfo.mbti
      }))}`
    });
  },

  clearHistory() {
    wx.showModal({
      title: '清空历史',
      content: '确定要清空所有历史记录吗？此操作不可恢复。',
      confirmColor: '#D4AF37',
      success: (res) => {
        if (res.confirm) {
          wx.removeStorageSync('reportHistory');
          this.setData({ historyList: [] });
          wx.showToast({
            title: '已清空',
            icon: 'success'
          });
        }
      }
    });
  },

  goToCreate() {
    wx.switchTab({
      url: '/pages/index/index'
    });
  },

  goToPrivacy() {
    wx.showModal({
      title: '隐私政策',
      content: '干支气质图鉴高度重视用户隐私保护。\n\n1. 数据收集：我们仅收集您主动输入的姓名、出生日期和MBTI类型信息。\n\n2. 数据使用：所有信息仅用于生成气质报告，不会用于任何其他目的。\n\n3. 数据存储：数据存储在您的本地设备中，我们不会上传或存储您的个人信息。\n\n4. 数据共享：我们不会与任何第三方共享您的个人信息。\n\n5. 用户权利：您可以随时清空历史记录，行使数据删除权。\n\n如有任何问题，请联系我们。',
      showCancel: false,
      confirmText: '我知道了'
    });
  },

  goToAbout() {
    wx.showModal({
      title: '关于我们',
      content: '干支气质图鉴是一款国学文化科普与性格分析工具。\n\n产品特色：\n• 基于传统干支文化\n• 结合现代MBTI性格理论\n• 纯前端本地化处理\n• 100%合规无违规\n\n目标：帮助用户通过传统文化了解自己的性格特点，提供社交相处建议和个人成长方向。\n\n声明：本产品仅供文化科普和娱乐参考，不涉及任何迷信或预测内容。',
      showCancel: false,
      confirmText: '我了解了'
    });
  },

  formatTime(isoTime) {
    const date = new Date(isoTime);
    const year = date.getFullYear();
    const month = (date.getMonth() + 1).toString().padStart(2, '0');
    const day = date.getDate().toString().padStart(2, '0');
    const hour = date.getHours().toString().padStart(2, '0');
    const minute = date.getMinutes().toString().padStart(2, '0');
    return `${year}-${month}-${day} ${hour}:${minute}`;
  }
});
