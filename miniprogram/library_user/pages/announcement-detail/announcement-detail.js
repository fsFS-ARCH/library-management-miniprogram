const { AnnouncementAPI } = require('../../utils/api.js');
Page({
  data: { announcement: null },
  onLoad(e) {
    if (!e.id) { wx.navigateBack(); return; }
    AnnouncementAPI.getDetail(e.id).then(res => {
      this.setData({ announcement: res.data });
    }).catch(() => {});
  }
});
