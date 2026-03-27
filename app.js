// app.js - 干支气质图鉴全局逻辑

App({
  globalData: {
    userInfo: null,
    systemInfo: null,
    bannerAdId: 'your-banner-ad-unit-id',
    rewardedAdId: 'your-rewarded-ad-unit-id'
  },

  onLaunch() {
    this.updateSystemInfo();
    this.checkUpdate();
  },

  updateSystemInfo() {
    const systemInfo = wx.getSystemInfoSync();
    this.globalData.systemInfo = systemInfo;
  },

  checkUpdate() {
    if (wx.canIUse('getUpdateManager')) {
      const updateManager = wx.getUpdateManager();
      
      updateManager.onCheckForUpdate((res) => {
        if (res.hasUpdate) {
          console.log('有新版本需要更新');
        }
      });

      updateManager.onUpdateReady(() => {
        wx.showModal({
          title: '更新提示',
          content: '新版本已准备好，是否重启应用？',
          success: (res) => {
            if (res.confirm) {
              updateManager.applyUpdate();
            }
          }
        });
      });

      updateManager.onUpdateFailed(() => {
        wx.showModal({
          title: '更新失败',
          content: '新版本下载失败，请检查网络后重试',
          showCancel: false
        });
      });
    }
  }
});
