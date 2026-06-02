<template>
  <div>
    <el-card>
      <template #header>
        <div style="display: flex; align-items: center; justify-content: space-between;">
          <span>预约管理</span>
          <el-select v-model="statusFilter" placeholder="全部状态" clearable style="width: 140px;" @change="onFilterChange">
            <el-option label="待处理" value="pending" />
            <el-option label="可取" value="ready" />
            <el-option label="已过期" value="expired" />
            <el-option label="已取消" value="cancelled" />
            <el-option label="已完成" value="completed" />
          </el-select>
        </div>
      </template>
      <el-table :data="reservations" stripe v-loading="loading">
        <el-table-column prop="id" label="ID" width="70" />
        <el-table-column label="预约人" width="100">
          <template #default="{ row }">{{ row.user_name || '-' }}</template>
        </el-table-column>
        <el-table-column label="图书" min-width="160">
          <template #default="{ row }">
            <div>{{ row.book?.title || '-' }}</div>
          </template>
        </el-table-column>
        <el-table-column prop="reserve_date" label="预约日期" width="110" />
        <el-table-column prop="expire_date" label="过期日期" width="110" />
        <el-table-column label="状态" width="90">
          <template #default="{ row }">
            <el-tag :type="resStatusType(row.status)" size="small">{{ resStatusLabel(row.status) }}</el-tag>
          </template>
        </el-table-column>
      </el-table>
      <div class="pagination">
        <el-pagination
          v-model:current-page="page"
          :total="total"
          layout="total, prev, pager, next"
          @current-change="loadData"
        />
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { BorrowAPI } from '../utils/api'

const reservations = ref([])
const loading = ref(false)
const page = ref(1)
const total = ref(0)
const statusFilter = ref('')

function resStatusLabel(s) {
  return { pending: '待处理', ready: '可取', expired: '已过期', cancelled: '已取消', completed: '已完成' }[s] || s
}
function resStatusType(s) {
  return { pending: 'warning', ready: '', expired: 'info', cancelled: 'info', completed: 'success' }[s] || ''
}

function onFilterChange() {
  page.value = 1
  loadData()
}

async function loadData() {
  loading.value = true
  try {
    const params = { page: page.value, page_size: 20 }
    if (statusFilter.value) {
      params.status = statusFilter.value
    }
    const res = await BorrowAPI.getAdminReservations(params)
    reservations.value = res.data?.list || []
    total.value = res.data?.total || 0
  } catch {} finally {
    loading.value = false
  }
}

onMounted(loadData)
</script>

<style scoped>
.pagination { display: flex; justify-content: flex-end; margin-top: 16px; }
</style>
