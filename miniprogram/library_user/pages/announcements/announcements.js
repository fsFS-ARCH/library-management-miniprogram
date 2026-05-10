const { AnnouncementAPI } = require('../../utils/api.js');
Page({
  data: { announcements: [], page: 1 },
  onLoad() {
    AnnouncementAPI.getList({ page_size: 50 }).then(res => {
      this.setData({ announcements: res.data?.list || [] });
    }).catch(() => {});
  },
  goToDetail(e) {
    const { id } = e.currentTarget.dataset;
    wx.navigateTo({ url: `/pages/announcement-detail/announcement-detail?id=${id}` });
  }
});
