<template>
  <div>
    <el-card>
      <template #header>
        <div class="card-header">
          <span>逾期管理</span>
          <el-button @click="showFeeDialog = true">逾期费设置</el-button>
        </div>
      </template>
      <el-table :data="records" stripe v-loading="loading">
        <el-table-column prop="id" label="ID" width="70" />
        <el-table-column prop="user_name" label="借阅人" width="100" />
        <el-table-column label="图书" min-width="160">
          <template #default="{ row }">
            <div>{{ row.book?.title || '-' }}</div>
          </template>
        </el-table-column>
        <el-table-column prop="borrow_date" label="借阅日期" width="110" />
        <el-table-column prop="due_date" label="应还日期" width="110" />
        <el-table-column label="逾期天数" width="90">
          <template #default="{ row }">
            <span style="color: #f56c6c; font-weight: bold">{{ row.overdue_days || '-' }}</span>
          </template>
        </el-table-column>
        <el-table-column label="逾期费" width="90">
          <template #default="{ row }">
            <span style="color: #f56c6c">¥{{ row.overdue_fee || 0 }}</span>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="120" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link size="small" @click="handleReturn(row.id)">办理归还</el-button>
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

    <el-dialog v-model="showFeeDialog" title="逾期费设置" width="400px">
      <el-form label-width="100px">
        <el-form-item label="每日逾期费">
          <el-input-number v-model="feePerDay" :min="0" :precision="2" :step="0.1" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showFeeDialog = false">取消</el-button>
        <el-button type="primary" @click="handleSetFee">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { BorrowAPI, StatsAPI } from '../utils/api'
import { ElMessage, ElMessageBox } from 'element-plus'

const records = ref([])
const loading = ref(false)
const page = ref(1)
const total = ref(0)
const showFeeDialog = ref(false)
const feePerDay = ref(0.1)

async function loadData() {
  loading.value = true
  try {
    const res = await BorrowAPI.getOverdue({ page: page.value, page_size: 20 })
    records.value = res.data?.list || []
    total.value = res.data?.total || 0
  } catch {} finally {
    loading.value = false
  }
}

async function handleReturn(id) {
  try {
    await ElMessageBox.confirm('确定办理归还？', '办理归还')
    await BorrowAPI.processReturn(id)
    ElMessage.success('归还成功')
    loadData()
  } catch {}
}

async function handleSetFee() {
  try {
    await BorrowAPI.setFee({ fee_per_day: feePerDay.value })
    ElMessage.success('设置成功')
    showFeeDialog.value = false
  } catch {}
}

onMounted(loadData)
</script>

<style scoped>
.card-header { display: flex; align-items: center; justify-content: space-between; }
.pagination { display: flex; justify-content: flex-end; margin-top: 16px; }
</style>
