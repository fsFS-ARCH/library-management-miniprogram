const { BorrowAPI } = require('../../utils/api.js');

Page({
  data: {
    activeTab: 'borrowing',
    borrowingList: [],
    returnedList: [],
    overdueList: [],
    page: 1
  },

  onLoad() {
    this.loadAllRecords();
  },

  onShow() {
    this.loadAllRecords();
  },

  onTabChange(e) {
    const tab = e.currentTarget.dataset.tab;
    this.setData({ activeTab: tab });
  },

  loadAllRecords() {
    BorrowAPI.getRecords({ page_size: 100 }).then(res => {
      const list = res.data?.list || [];
      const borrowing = [];
      const returned = [];
      const overdue = [];
      const now = new Date();
      now.setHours(0, 0, 0, 0);

      list.forEach(r => {
        if (r.status === 'approved') {
          const dueDate = new Date(r.due_date);
          dueDate.setHours(0, 0, 0, 0);
          const daysLeft = Math.ceil((dueDate - now) / (1000 * 60 * 60 * 24));
          r.daysLeft = daysLeft;
          if (daysLeft < 0) {
            r.overdue_days = Math.abs(daysLeft);
            overdue.push(r);
          } else {
            borrowing.push(r);
          }
        } else if (r.status === 'returned') {
          returned.push(r);
        }
      });

      this.setData({ borrowingList: borrowing, returnedList: returned, overdueList: overdue });
    }).catch(err => {});
  },

  async handleRenew(e) {
    const { id } = e.currentTarget.dataset;
    try {
      const res = await BorrowAPI.renew(id);
      if (res.code === 200) {
        wx.showToast({ title: '续借成功', icon: 'success' });
        this.loadAllRecords();
      }
    } catch (err) {}
  },

  async handleReturn(e) {
    const { id } = e.currentTarget.dataset;
    wx.showModal({
      title: '确认归还',
      content: '确定要归还这本书吗？',
      success: async (res) => {
        if (res.confirm) {
          try {
            const result = await BorrowAPI.returnBook(id);
            if (result.code === 200) {
              wx.showToast({ title: '归还成功', icon: 'success' });
              this.loadAllRecords();
            }
          } catch (err) {}
        }
      }
    });
  },

  goToBookDetail(e) {
    const { id } = e.currentTarget.dataset;
    wx.navigateTo({ url: `/pages/book-detail/book-detail?id=${id}` });
  }
});
