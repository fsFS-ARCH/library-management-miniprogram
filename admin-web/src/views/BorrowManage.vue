<template>
  <div>
    <el-card>
      <template #header>
        <div class="card-header">
          <span>借阅管理</span>
          <div class="header-actions">
            <el-radio-group v-model="activeTab" @change="loadData">
              <el-radio-button value="pending">待审批</el-radio-button>
              <el-radio-button value="approved">借阅中</el-radio-button>
              <el-radio-button value="returned">已归还</el-radio-button>
              <el-radio-button value="rejected">已拒绝</el-radio-button>
            </el-radio-group>
          </div>
        </div>
      </template>
      <el-table :data="records" stripe v-loading="loading">
        <el-table-column prop="id" label="ID" width="70" />
        <el-table-column prop="user_name" label="借阅人" width="100" />
        <el-table-column label="图书" min-width="160">
          <template #default="{ row }">
            <div>{{ row.book_title || '-' }}</div>
            <div style="font-size: 12px; color: #909399">{{ row.book_author }}</div>
          </template>
        </el-table-column>
        <el-table-column prop="borrow_date" label="借阅日期" width="110" />
        <el-table-column prop="due_date" label="应还日期" width="110" />
        <el-table-column prop="return_date" label="归还日期" width="110" />
        <el-table-column label="状态" width="90">
          <template #default="{ row }">
            <el-tag :type="statusTagType(row.status)" size="small">{{ statusLabel(row.status) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="renew_count" label="续借" width="70" />
        <el-table-column label="逾期费" width="90">
          <template #default="{ row }">
            <span v-if="row.overdue_fee > 0" style="color: #f56c6c">¥{{ row.overdue_fee }}</span>
            <span v-else>-</span>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <template v-if="row.status === 'pending'">
              <el-button type="success" link size="small" @click="handleApprove(row.id)">通过</el-button>
              <el-button type="danger" link size="small" @click="handleReject(row.id)">拒绝</el-button>
            </template>
            <template v-if="row.status === 'approved' || row.status === 'overdue'">
              <el-button type="primary" link size="small" @click="handleReturn(row.id)">办理归还</el-button>
            </template>
          </template>
        </el-table-column>
      </el-table>
      <div class="pagination">
        <el-pagination
          v-model:current-page="page"
          v-model:page-size="pageSize"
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
import { ElMessage, ElMessageBox } from 'element-plus'

const records = ref([])
const loading = ref(false)
const activeTab = ref('pending')
const page = ref(1)
const pageSize = ref(20)
const total = ref(0)

function statusLabel(s) {
  return { pending: '待审批', approved: '借阅中', returned: '已归还', rejected: '已拒绝', overdue: '已逾期' }[s] || s
}
function statusTagType(s) {
  return { pending: 'warning', approved: '', returned: 'success', rejected: 'info', overdue: 'danger' }[s] || ''
}

async function loadData() {
  loading.value = true
  try {
    const res = await BorrowAPI.getRecords({ status: activeTab.value, page: page.value, page_size: pageSize.value })
    records.value = res.data?.list || []
    total.value = res.data?.total || 0
  } catch {} finally {
    loading.value = false
  }
}

async function handleApprove(id) {
  try {
    await BorrowAPI.approve(id)
    ElMessage.success('审批通过')
    loadData()
  } catch {}
}

async function handleReject(id) {
  try {
    const { value } = await ElMessageBox.prompt('请输入拒绝原因（可选）', '拒绝借阅', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      inputPlaceholder: '拒绝原因',
    })
    await BorrowAPI.reject(id, value || '')
    ElMessage.success('已拒绝')
    loadData()
  } catch {}
}

async function handleReturn(id) {
  try {
    await ElMessageBox.confirm('确定办理归还？', '办理归还')
    await BorrowAPI.processReturn(id)
    ElMessage.success('归还成功')
    loadData()
  } catch {}
}

onMounted(loadData)
</script>

<style scoped>
.card-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.pagination {
  display: flex;
  justify-content: flex-end;
  margin-top: 16px;
}
</style>
