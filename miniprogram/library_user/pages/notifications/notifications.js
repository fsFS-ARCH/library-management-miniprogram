const { NotificationAPI } = require('../../utils/api.js');
Page({
  data: { notifications: [], page: 1 },
  onLoad() { this.loadNotifications(); },
  onShow() { this.loadNotifications(); },
  async loadNotifications() {
    try {
      const res = await NotificationAPI.getList({ page_size: 50 });
      this.setData({ notifications: res.data?.list || [] });
    } catch (err) {}
  },
  async handleRead(e) {
    const { id } = e.currentTarget.dataset;
    try {
      await NotificationAPI.markRead(id);
      this.loadNotifications();
    } catch (err) {}
  },
  async handleMarkAll() {
    try {
      await NotificationAPI.markAllRead();
      this.loadNotifications();
    } catch (err) {}
  }
});
