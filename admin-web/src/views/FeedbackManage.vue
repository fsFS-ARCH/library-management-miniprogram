<template>
  <div>
    <el-card>
      <template #header>
        <div class="card-header">
          <span>反馈管理</span>
          <el-select v-model="statusFilter" placeholder="筛选状态" clearable style="width: 140px" @change="loadData">
            <el-option label="待回复" value="pending" />
            <el-option label="已回复" value="replied" />
            <el-option label="已关闭" value="closed" />
          </el-select>
        </div>
      </template>
      <el-table :data="feedbacks" stripe v-loading="loading">
        <el-table-column prop="id" label="ID" width="70" />
        <el-table-column label="反馈人" width="100">
          <template #default="{ row }">{{ row.user_name || '-' }}</template>
        </el-table-column>
        <el-table-column prop="type" label="类型" width="100" />
        <el-table-column prop="content" label="内容" min-width="200" show-overflow-tooltip />
        <el-table-column label="状态" width="90">
          <template #default="{ row }">
            <el-tag :type="row.status === 'pending' ? 'warning' : row.status === 'replied' ? 'success' : 'info'" size="small">
              {{ { pending: '待回复', replied: '已回复', closed: '已关闭' }[row.status] }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="reply" label="回复" min-width="160" show-overflow-tooltip />
        <el-table-column label="操作" width="100" fixed="right">
          <template #default="{ row }">
            <el-button v-if="row.status === 'pending'" type="primary" link size="small" @click="handleReply(row)">
              回复
            </el-button>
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
import { FeedbackAPI } from '../utils/api'
import { ElMessage, ElMessageBox } from 'element-plus'

const feedbacks = ref([])
const loading = ref(false)
const statusFilter = ref('')
const page = ref(1)
const total = ref(0)

async function loadData() {
  loading.value = true
  try {
    const params = { page: page.value, page_size: 20 }
    if (statusFilter.value) params.status = statusFilter.value
    const res = await FeedbackAPI.getList(params)
    feedbacks.value = res.data?.list || []
    total.value = res.data?.total || 0
  } catch {} finally {
    loading.value = false
  }
}

async function handleReply(row) {
  try {
    const { value } = await ElMessageBox.prompt('请输入回复内容', '回复反馈', {
      inputPlaceholder: '回复内容',
      inputValidator: (v) => (v && v.trim() ? true : '回复内容不能为空'),
    })
    await FeedbackAPI.reply(row.id, value)
    ElMessage.success('回复成功')
    loadData()
  } catch {}
}

onMounted(loadData)
</script>

<style scoped>
.card-header { display: flex; align-items: center; justify-content: space-between; }
.pagination { display: flex; justify-content: flex-end; margin-top: 16px; }
</style>
