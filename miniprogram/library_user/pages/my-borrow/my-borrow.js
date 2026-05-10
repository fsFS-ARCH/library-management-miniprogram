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
    this.loadRecords();
  },

  onShow() {
    this.loadRecords();
  },

  onTabChange(e) {
    const tab = e.currentTarget.dataset.tab;
    this.setData({ activeTab: tab });
  },

  loadRecords() {
    BorrowAPI.getRecords({ status: this.data.activeTab, page_size: 50 }).then(res => {
      const list = res.data?.list || [];
      if (this.data.activeTab === 'borrowing') {
        this.setData({ borrowingList: list.filter(r => r.status === 'approved') });
      } else if (this.data.activeTab === 'returned') {
        this.setData({ returnedList: list.filter(r => r.status === 'returned') });
      } else if (this.data.activeTab === 'overdue') {
        this.setData({ overdueList: list.filter(r => r.status === 'overdue' || (r.status === 'approved' && new Date(r.due_date) < new Date())) });
      }
    }).catch(err => {});
  },

  async handleRenew(e) {
    const { id } = e.currentTarget.dataset;
    try {
      const res = await BorrowAPI.renew(id);
      if (res.code === 200) {
        wx.showToast({ title: '续借成功', icon: 'success' });
        this.loadRecords();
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
              this.loadRecords();
            }
          } catch (err) {}
        }
      }
    });
  },

  getDaysLeft(dueDate) {
    const due = new Date(dueDate);
    const now = new Date();
    const diff = due - now;
    return Math.ceil(diff / (1000 * 60 * 60 * 24));
  },

  goToBookDetail(e) {
    const { id } = e.currentTarget.dataset;
    wx.navigateTo({ url: `/pages/book-detail/book-detail?id=${id}` });
  }
});
