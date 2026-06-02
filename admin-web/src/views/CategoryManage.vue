<template>
  <div>
    <el-card>
      <template #header>
        <div class="card-header">
          <span>分类管理</span>
          <el-button type="primary" @click="openDialog()">
            <el-icon><Plus /></el-icon> 添加分类
          </el-button>
        </div>
      </template>
      <el-table :data="categories" row-key="id" v-loading="loading" default-expand-all>
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="name" label="分类名称" />
        <el-table-column prop="sort" label="排序" width="100" />
        <el-table-column label="子分类数" width="100">
          <template #default="{ row }">{{ row.children?.length || 0 }}</template>
        </el-table-column>
        <el-table-column label="操作" width="200">
          <template #default="{ row }">
            <el-button type="primary" link size="small" @click="openDialog(row)">编辑</el-button>
            <el-button type="primary" link size="small" @click="openDialog(null, row.id)">添加子分类</el-button>
            <el-popconfirm title="确定删除此分类？" @confirm="handleDelete(row.id)">
              <template #reference>
                <el-button type="danger" link size="small">删除</el-button>
              </template>
            </el-popconfirm>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="dialogVisible" :title="editingId ? '编辑分类' : '添加分类'" width="450px">
      <el-form ref="formRef" :model="form" :rules="rules" label-width="80px">
        <el-form-item label="名称" prop="name">
          <el-input v-model="form.name" placeholder="请输入分类名称" />
        </el-form-item>
        <el-form-item label="父分类">
          <el-select v-model="form.parent" clearable placeholder="无（顶级分类）" style="width: 100%">
            <el-option v-for="cat in topCategories" :key="cat.id" :label="cat.name" :value="cat.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="排序">
          <el-input-number v-model="form.sort" :min="0" />
        </el-form-item>
        <el-form-item label="图标">
          <el-input v-model="form.icon" placeholder="图标URL（可选）" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" :loading="saving" @click="handleSubmit">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { BookAPI } from '../utils/api'
import { ElMessage } from 'element-plus'

const categories = ref([])
const loading = ref(false)
const dialogVisible = ref(false)
const editingId = ref(null)
const saving = ref(false)
const formRef = ref(null)

const form = reactive({ name: '', parent: null, sort: 0, icon: '' })
const rules = { name: [{ required: true, message: '请输入分类名称', trigger: 'blur' }] }
const topCategories = computed(() => categories.value.filter((c) => !c.parent))

function openDialog(row, parentId) {
  editingId.value = row?.id || null
  if (row) {
    Object.assign(form, { name: row.name, parent: row.parent, sort: row.sort, icon: row.icon || '' })
  } else {
    Object.assign(form, { name: '', parent: parentId || null, sort: 0, icon: '' })
  }
  dialogVisible.value = true
}

async function loadCategories() {
  loading.value = true
  try {
    const res = await BookAPI.getCategories()
    categories.value = res.data || []
  } catch {} finally {
    loading.value = false
  }
}

async function handleSubmit() {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return
  saving.value = true
  try {
    if (editingId.value) {
      await BookAPI.updateCategory(editingId.value, form)
      ElMessage.success('修改成功')
    } else {
      await BookAPI.createCategory(form)
      ElMessage.success('添加成功')
    }
    dialogVisible.value = false
    loadCategories()
  } catch {} finally {
    saving.value = false
  }
}

async function handleDelete(id) {
  try {
    await BookAPI.removeCategory(id)
    ElMessage.success('删除成功')
    loadCategories()
  } catch {}
}

onMounted(loadCategories)
</script>

<style scoped>
.card-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
}
</style>
