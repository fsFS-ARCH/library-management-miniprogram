<template>
  <div>
    <el-card>
      <template #header>
        <div class="card-header">
          <span>图书管理</span>
          <div class="header-actions">
            <el-input
              v-model="searchKeyword"
              placeholder="搜索书名/作者/ISBN"
              clearable
              style="width: 260px; margin-right: 12px"
              @keyup.enter="handleSearch"
            >
              <template #prefix><el-icon><Search /></el-icon></template>
            </el-input>
            <el-button type="primary" @click="$router.push('/books/add')">
              <el-icon><Plus /></el-icon> 添加图书
            </el-button>
            <el-button @click="showImportDialog = true">批量导入</el-button>
            <el-button @click="handleImportSample">导入示例数据</el-button>
          </div>
        </div>
      </template>

      <el-table :data="books" stripe v-loading="loading">
        <el-table-column prop="id" label="ID" width="70" />
        <el-table-column label="封面" width="80">
          <template #default="{ row }">
            <el-image
              v-if="row.cover_url"
              :src="row.cover_url"
              style="width: 50px; height: 70px"
              fit="cover"
            >
              <template #error>
                <div class="no-cover">📚</div>
              </template>
            </el-image>
            <div v-else class="no-cover">📚</div>
          </template>
        </el-table-column>
        <el-table-column prop="title" label="书名" min-width="160" show-overflow-tooltip />
        <el-table-column prop="author" label="作者" width="120" show-overflow-tooltip />
        <el-table-column prop="category_name" label="分类" width="100" />
        <el-table-column prop="isbn" label="ISBN" width="140" />
        <el-table-column label="库存" width="100">
          <template #default="{ row }">
            {{ row.available_count }}/{{ row.total_count }}
          </template>
        </el-table-column>
        <el-table-column label="状态" width="80">
          <template #default="{ row }">
            <el-tag :type="row.status === 1 ? 'success' : 'info'" size="small">
              {{ row.status === 1 ? '上架' : '下架' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="180" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link size="small" @click="$router.push(`/books/edit/${row.id}`)">
              编辑
            </el-button>
            <el-popconfirm title="确定删除此图书？" @confirm="handleDelete(row.id)">
              <template #reference>
                <el-button type="danger" link size="small">删除</el-button>
              </template>
            </el-popconfirm>
          </template>
        </el-table-column>
      </el-table>

      <div class="pagination">
        <el-pagination
          v-model:current-page="page"
          v-model:page-size="pageSize"
          :total="total"
          :page-sizes="[10, 20, 50]"
          layout="total, sizes, prev, pager, next"
          @size-change="loadBooks"
          @current-change="loadBooks"
        />
      </div>
    </el-card>

    <el-dialog v-model="showImportDialog" title="批量导入图书" width="500px">
      <el-input
        v-model="importJson"
        type="textarea"
        :rows="10"
        placeholder='请输入JSON数组，如：[{"title":"书名","author":"作者","isbn":"xxx",...}]'
      />
      <template #footer>
        <el-button @click="showImportDialog = false">取消</el-button>
        <el-button type="primary" :loading="importLoading" @click="handleBatchImport">导入</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { BookAPI } from '../utils/api'
import { ElMessage, ElMessageBox } from 'element-plus'

const books = ref([])
const loading = ref(false)
const page = ref(1)
const pageSize = ref(20)
const total = ref(0)
const searchKeyword = ref('')
const showImportDialog = ref(false)
const importJson = ref('')
const importLoading = ref(false)

async function loadBooks() {
  loading.value = true
  try {
    const res = await BookAPI.getList({ page: page.value, page_size: pageSize.value })
    books.value = res.data?.list || []
    total.value = res.data?.total || 0
  } catch {
  } finally {
    loading.value = false
  }
}

async function handleSearch() {
  if (!searchKeyword.value.trim()) {
    loadBooks()
    return
  }
  loading.value = true
  try {
    const res = await BookAPI.getList({
      page: 1,
      page_size: 50,
      keyword: searchKeyword.value,
    })
    books.value = res.data?.list || []
    total.value = res.data?.total || 0
  } catch {
  } finally {
    loading.value = false
  }
}

async function handleDelete(id) {
  try {
    await BookAPI.remove(id)
    ElMessage.success('删除成功')
    loadBooks()
  } catch {}
}

async function handleBatchImport() {
  try {
    const booksData = JSON.parse(importJson.value)
    importLoading.value = true
    const res = await BookAPI.batchImport({ books: booksData })
    ElMessage.success(res.msg)
    showImportDialog.value = false
    importJson.value = ''
    loadBooks()
  } catch (e) {
    ElMessage.error('JSON格式错误，请检查输入')
  } finally {
    importLoading.value = false
  }
}

async function handleImportSample() {
  try {
    await ElMessageBox.confirm('将导入示例图书和分类数据，是否继续？', '导入示例数据')
    const res = await BookAPI.importSample()
    ElMessage.success(res.msg)
    loadBooks()
  } catch {}
}

onMounted(loadBooks)
</script>

<style scoped>
.card-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.header-actions {
  display: flex;
  align-items: center;
}
.no-cover {
  width: 50px;
  height: 70px;
  background: #f5f7fa;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
  border-radius: 4px;
}
.pagination {
  display: flex;
  justify-content: flex-end;
  margin-top: 16px;
}
</style>
