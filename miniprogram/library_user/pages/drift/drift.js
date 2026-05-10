const { DriftAPI, DonationAPI } = require('../../utils/api.js');
Page({
  data: { activeTab: 'drift', driftList: [], donationList: [], myDonations: [], myClaims: [] },
  onLoad() { this.loadDriftList(); this.loadMyData(); },
  onTabChange(e) { this.setData({ activeTab: e.currentTarget.dataset.tab }); },
  loadDriftList() { DriftAPI.getList({ page_size: 50 }).then(res => { this.setData({ driftList: res.data?.list || [] }); }).catch(() => {}); },
  loadMyData() {
    Promise.all([DriftAPI.getMyDonations(), DriftAPI.getMyClaims(), DonationAPI.getMyList()]).then(([d, c, dn]) => {
      this.setData({ myDonations: d.data || [], myClaims: c.data || [], donationList: dn.data || [] });
    }).catch(() => {});
  },
  async handleClaim(e) {
    const { id } = e.currentTarget.dataset;
    try { await DriftAPI.claim(id); wx.showToast({ title: '领取成功', icon: 'success' }); this.loadDriftList(); } catch (err) {}
  },
  goToDonate() {
    wx.navigateTo({ url: '/pages/drift-donate/drift-donate' });
  }
});
