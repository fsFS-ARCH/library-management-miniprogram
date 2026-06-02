const { LossAPI, BorrowAPI } = require('../../utils/api.js');

Page({
  data: {
    type: 'loss',
    selectedBorrowId: '',
    selectedBookTitle: '',
    description: '',
    myList: [],
    borrowingList: [],
    showBorrowPicker: false
  },

  onLoad() {
    this.loadMyReports();
    this.loadBorrowingList();
  },

  loadBorrowingList() {
    BorrowAPI.getRecords({ status: 'approved', page_size: 100 }).then(res => {
      const list = res.data?.list || [];
      this.setData({ borrowingList: list });
    }).catch(() => {});
  },

  onTypeChange(e) { this.setData({ type: e.detail.value }); },
  onDescInput(e) { this.setData({ description: e.detail.value }); },

  onBorrowPickerChange(e) {
    const idx = e.detail.value;
    const item = this.data.borrowingList[idx];
    if (item) {
      this.setData({
        selectedBorrowId: item.id,
        selectedBookTitle: item.book_title || item.book?.title || ''
      });
    }
  },

  async handleSubmit() {
    const { type, selectedBorrowId, description } = this.data;
    if (!selectedBorrowId) { wx.showToast({ title: '请选择借阅记录', icon: 'none' }); return; }
    if (!description) { wx.showToast({ title: '请描述丢损情况', icon: 'none' }); return; }
    try {
      const borrow = this.data.borrowingList.find(b => b.id === selectedBorrowId);
      const res = await LossAPI.report({
        book_id: borrow.book?.id || borrow.book_id,
        borrow_id: selectedBorrowId,
        type: type,
        description: description
      });
      if (res.code === 200) {
        wx.showToast({ title: '提交成功', icon: 'success' });
        this.setData({ selectedBorrowId: '', selectedBookTitle: '', description: '' });
        this.loadMyReports();
      }
    } catch (err) {}
  },

  loadMyReports() {
    LossAPI.getMyList().then(res => {
      this.setData({ myList: res.data?.list || [] });
    }).catch(() => {});
  }
});
