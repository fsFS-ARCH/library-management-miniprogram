<template>
  <div class="dashboard">
    <el-row :gutter="20" class="stat-cards">
      <el-col :span="6">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-content">
            <div class="stat-info">
              <div class="stat-label">注册用户</div>
              <div class="stat-value">{{ overview.total_users || 0 }}</div>
            </div>
            <el-icon :size="48" color="#409eff"><User /></el-icon>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-content">
            <div class="stat-info">
              <div class="stat-label">馆藏图书</div>
              <div class="stat-value">{{ overview.total_books || 0 }}</div>
            </div>
            <el-icon :size="48" color="#67c23a"><Notebook /></el-icon>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-content">
            <div class="stat-info">
              <div class="stat-label">今日借阅</div>
              <div class="stat-value">{{ overview.today_borrow || 0 }}</div>
            </div>
            <el-icon :size="48" color="#e6a23c"><Switch /></el-icon>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-content">
            <div class="stat-info">
              <div class="stat-label">逾期未还</div>
              <div class="stat-value">{{ overview.overdue_count || 0 }}</div>
            </div>
            <el-icon :size="48" color="#f56c6c"><Warning /></el-icon>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top: 20px">
      <el-col :span="16">
        <el-card>
          <template #header>
            <span>借阅统计</span>
          </template>
          <div class="mini-stats">
            <div class="mini-stat">
              <div class="mini-label">本月借阅</div>
              <div class="mini-value">{{ overview.month_borrow || 0 }}</div>
            </div>
            <div class="mini-stat">
              <div class="mini-label">在借中</div>
              <div class="mini-value blue">{{ overview.active_borrow || 0 }}</div>
            </div>
            <div class="mini-stat">
              <div class="mini-label">今日归还</div>
              <div class="mini-value green">{{ overview.today_return || 0 }}</div>
            </div>
            <div class="mini-stat">
              <div class="mini-label">逾期罚款</div>
              <div class="mini-value red">¥{{ overview.total_overdue_fee || 0 }}</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="8">
        <el-card>
          <template #header>
            <span>待办事项</span>
          </template>
          <div class="todo-list">
            <div class="todo-item" @click="$router.push('/borrow')">
              <el-badge :value="pendingBorrows" :hidden="pendingBorrows === 0">
                <span>待审批借阅</span>
              </el-badge>
              <el-icon><ArrowRight /></el-icon>
            </div>
            <div class="todo-item" @click="$router.push('/reservation')">
              <el-badge :value="pendingReservations" :hidden="pendingReservations === 0">
                <span>待处理预约</span>
              </el-badge>
              <el-icon><ArrowRight /></el-icon>
            </div>
            <div class="todo-item" @click="$router.push('/overdue')">
              <el-badge :value="overview.overdue_count || 0" :hidden="!overview.overdue_count">
                <span>逾期未还</span>
              </el-badge>
              <el-icon><ArrowRight /></el-icon>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-card style="margin-top: 20px">
      <template #header>
        <span>热门图书排行（近30天）</span>
      </template>
      <el-table :data="bookRanking" stripe>
        <el-table-column type="index" label="排名" width="80" />
        <el-table-column prop="title" label="书名" />
        <el-table-column prop="author" label="作者" />
        <el-table-column prop="borrow_count" label="借阅次数" width="120" />
      </el-table>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { StatsAPI, BorrowAPI } from '../utils/api'

const overview = ref({})
const pendingBorrows = ref(0)
const pendingReservations = ref(0)
const bookRanking = ref([])

async function loadData() {
  try {
    const [overviewRes, pendingRes, reservationRes, rankingRes] = await Promise.all([
      StatsAPI.overview(),
      BorrowAPI.getPending(),
      BorrowAPI.getReservationPending(),
      StatsAPI.bookRanking(30),
    ])
    overview.value = overviewRes.data || {}
    pendingBorrows.value = pendingRes.data?.total || 0
    pendingReservations.value = reservationRes.data?.total || 0
    bookRanking.value = rankingRes.data || []
  } catch {}
}

onMounted(loadData)
</script>

<style scoped>
.stat-card {
  cursor: pointer;
  transition: transform 0.2s;
}
.stat-card:hover {
  transform: translateY(-4px);
}
.stat-content {
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.stat-label {
  font-size: 14px;
  color: #909399;
  margin-bottom: 8px;
}
.stat-value {
  font-size: 28px;
  font-weight: bold;
  color: #303133;
}
.mini-stats {
  display: flex;
  justify-content: space-around;
  text-align: center;
  padding: 10px 0;
}
.mini-label {
  font-size: 13px;
  color: #909399;
  margin-bottom: 8px;
}
.mini-value {
  font-size: 24px;
  font-weight: bold;
  color: #303133;
}
.mini-value.blue { color: #409eff; }
.mini-value.green { color: #67c23a; }
.mini-value.red { color: #f56c6c; }
.todo-list {
  display: flex;
  flex-direction: column;
  gap: 4px;
}
.todo-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 12px 8px;
  cursor: pointer;
  border-radius: 6px;
  transition: background 0.2s;
}
.todo-item:hover {
  background: #f5f7fa;
}
</style>
