<template>
  <div>
    <el-card>
      <template #header>
        <span>{{ isEdit ? '编辑图书' : '添加图书' }}</span>
      </template>
      <el-form ref="formRef" :model="form" :rules="rules" label-width="100px" style="max-width: 700px">
        <el-form-item label="书名" prop="title">
          <el-input v-model="form.title" placeholder="请输入书名" />
        </el-form-item>
        <el-form-item label="作者" prop="author">
          <el-input v-model="form.author" placeholder="请输入作者" />
        </el-form-item>
        <el-form-item label="ISBN" prop="isbn">
          <el-input v-model="form.isbn" placeholder="请输入ISBN" />
        </el-form-item>
        <el-form-item label="出版社">
          <el-input v-model="form.publisher" placeholder="请输入出版社" />
        </el-form-item>
        <el-form-item label="出版日期">
          <el-date-picker v-model="form.publish_date" type="date" value-format="YYYY-MM-DD" placeholder="选择日期" />
        </el-form-item>
        <el-form-item label="分类" prop="category">
          <el-select v-model="form.category" placeholder="请选择分类" style="width: 100%">
            <el-option v-for="cat in categories" :key="cat.id" :label="cat.name" :value="cat.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="封面URL">
          <el-input v-model="form.cover_url" placeholder="请输入封面图片URL" />
          <el-image
            v-if="form.cover_url"
            :src="form.cover_url"
            style="width: 100px; height: 140px; margin-top: 8px; border-radius: 4px"
            fit="cover"
          >
            <template #error>
              <div style="width: 100px; height: 140px; background: #f5f7fa; display: flex; align-items: center; justify-content: center; font-size: 32px; border-radius: 4px">📚</div>
            </template>
          </el-image>
        </el-form-item>
        <el-form-item label="简介">
          <el-input v-model="form.description" type="textarea" :rows="4" placeholder="请输入图书简介" />
        </el-form-item>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="馆藏总数" prop="total_count">
              <el-input-number v-model="form.total_count" :min="1" style="width: 100%" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="可借数量" prop="available_count">
              <el-input-number v-model="form.available_count" :min="0" style="width: 100%" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="价格">
              <el-input-number v-model="form.price" :min="0" :precision="2" style="width: 100%" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="馆藏位置">
              <el-input v-model="form.location" placeholder="如：A区-1排-001" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="8">
            <el-form-item label="状态">
              <el-select v-model="form.status" style="width: 100%">
                <el-option :value="1" label="上架" />
                <el-option :value="0" label="下架" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="8">
            <el-form-item label="热门">
              <el-switch v-model="form.is_hot" />
            </el-form-item>
          </el-col>
          <el-col :span="8">
            <el-form-item label="新书">
              <el-switch v-model="form.is_new" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item>
          <el-button type="primary" :loading="saving" @click="handleSubmit">
            {{ isEdit ? '保存修改' : '添加图书' }}
          </el-button>
          <el-button @click="$router.back()">取消</el-button>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { BookAPI } from '../utils/api'
import { ElMessage } from 'element-plus'

const route = useRoute()
const router = useRouter()
const formRef = ref(null)
const saving = ref(false)
const categories = ref([])

const isEdit = computed(() => !!route.params.id)

const form = reactive({
  title: '',
  author: '',
  isbn: '',
  publisher: '',
  publish_date: '',
  category: null,
  cover_url: '',
  description: '',
  total_count: 1,
  available_count: 1,
  price: 0,
  location: '',
  status: 1,
  is_hot: false,
  is_new: false,
})

const rules = {
  title: [{ required: true, message: '请输入书名', trigger: 'blur' }],
  author: [{ required: true, message: '请输入作者', trigger: 'blur' }],
  category: [{ required: true, message: '请选择分类', trigger: 'change' }],
}

async function loadCategories() {
  try {
    const res = await BookAPI.getCategories()
    categories.value = res.data || []
  } catch {}
}

async function loadBook() {
  if (!isEdit.value) return
  try {
    const res = await BookAPI.getDetail(route.params.id)
    const book = res.data
    Object.assign(form, {
      title: book.title,
      author: book.author,
      isbn: book.isbn || '',
      publisher: book.publisher || '',
      publish_date: book.publish_date || '',
      category: book.category,
      cover_url: book.cover_url || '',
      description: book.description || '',
      total_count: book.total_count,
      available_count: book.available_count,
      price: parseFloat(book.price) || 0,
      location: book.location || '',
      status: book.status,
      is_hot: book.is_hot,
      is_new: book.is_new,
    })
  } catch {
    ElMessage.error('图书不存在')
    router.back()
  }
}

async function handleSubmit() {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return
  saving.value = true
  try {
    if (isEdit.value) {
      await BookAPI.update(route.params.id, form)
      ElMessage.success('修改成功')
    } else {
      await BookAPI.create(form)
      ElMessage.success('添加成功')
    }
    router.push('/books')
  } catch {
  } finally {
    saving.value = false
  }
}

onMounted(() => {
  loadCategories()
  loadBook()
})
</script>
