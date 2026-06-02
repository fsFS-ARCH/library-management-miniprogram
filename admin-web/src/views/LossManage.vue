<template>
  <div>
    <el-card>
      <template #header>
        <div class="card-header">
          <span>丢损管理</span>
          <el-select v-model="statusFilter" placeholder="筛选状态" clearable style="width: 140px" @change="loadData">
            <el-option label="待处理" value="pending" />
            <el-option label="已确认" value="approved" />
            <el-option label="已拒绝" value="rejected" />
            <el-option label="已赔偿" value="paid" />
          </el-select>
        </div>
      </template>
      <el-table :data="reports" stripe v-loading="loading">
        <el-table-column prop="id" label="ID" width="70" />
        <el-table-column label="报修人" width="100">
          <template #default="{ row }">{{ row.user_name || '-' }}</template>
        </el-table-column>
        <el-table-column label="图书" min-width="140">
          <template #default="{ row }">{{ row.book?.title || '-' }}</template>
        </el-table-column>
        <el-table-column label="类型" width="80">
          <template #default="{ row }">
            <el-tag :type="row.type === 'loss' ? 'danger' : 'warning'" size="small">
              {{ row.type === 'loss' ? '丢失' : '损坏' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="description" label="说明" min-width="160" show-overflow-tooltip />
        <el-table-column label="赔偿金额" width="100">
          <template #default="{ row }">¥{{ row.compensation_fee || 0 }}</template>
        </el-table-column>
        <el-table-column label="状态" width="90">
          <template #default="{ row }">
            <el-tag :type="lossStatusType(row.status)" size="small">{{ lossStatusLabel(row.status) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="160" fixed="right">
          <template #default="{ row }">
            <template v-if="row.status === 'pending'">
              <el-button type="success" link size="small" @click="handleAction(row.id, 'approved')">确认</el-button>
              <el-button type="danger" link size="small" @click="handleAction(row.id, 'rejected')">拒绝</el-button>
            </template>
            <template v-if="row.status === 'approved'">
              <el-button type="primary" link size="small" @click="handlePaid(row.id)">已赔偿</el-button>
            </template>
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
import { LossAPI } from '../utils/api'
import { ElMessage, ElMessageBox } from 'element-plus'

const reports = ref([])
const loading = ref(false)
const statusFilter = ref('')
const page = ref(1)
const total = ref(0)

function lossStatusLabel(s) {
  return { pending: '待处理', approved: '已确认', rejected: '已拒绝', paid: '已赔偿' }[s] || s
}
function lossStatusType(s) {
  return { pending: 'warning', approved: '', rejected: 'info', paid: 'success' }[s] || ''
}

async function loadData() {
  loading.value = true
  try {
    const params = { page: page.value, page_size: 20 }
    if (statusFilter.value) params.status = statusFilter.value
    const res = await LossAPI.getList(params)
    reports.value = res.data?.list || []
    total.value = res.data?.total || 0
  } catch {} finally {
    loading.value = false
  }
}

async function handleAction(id, status) {
  try {
    const data = { status }
    if (status === 'approved') {
      const { value } = await ElMessageBox.prompt('请输入赔偿金额', '确认丢损', { inputPattern: /^\d+(\.\d+)?$/, inputErrorMessage: '请输入有效金额' })
      data.compensation_fee = parseFloat(value)
    }
    await LossAPI.handle(id, data)
    ElMessage.success('处理成功')
    loadData()
  } catch {}
}

async function handlePaid(id) {
  try {
    await ElMessageBox.confirm('确认已赔偿？', '确认')
    await LossAPI.handle(id, { status: 'paid' })
    ElMessage.success('已标记为已赔偿')
    loadData()
  } catch {}
}

onMounted(loadData)
</script>

<style scoped>
.card-header { display: flex; align-items: center; justify-content: space-between; }
.pagination { display: flex; justify-content: flex-end; margin-top: 16px; }
</style>
