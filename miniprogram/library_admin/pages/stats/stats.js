const { StatsAPI } = require('../../utils/api.js');
Page({
  data: { overview: {}, borrowRanking: [], bookRanking: [], overdue: [], category: [] },
  onLoad() { this.loadData(); },
  async loadData() {
    try {
      const [overview, borrowRanking, bookRanking, overdue, category] = await Promise.all([
        StatsAPI.overview(), StatsAPI.borrowRanking(), StatsAPI.bookRanking(30), StatsAPI.overdue(), StatsAPI.category()
      ]);
      this.setData({
        overview: overview.data || {},
        borrowRanking: borrowRanking.data || [],
        bookRanking: bookRanking.data || [],
        overdue: overdue.data || [],
        category: category.data || []
      });
    } catch (err) {}
  }
});
