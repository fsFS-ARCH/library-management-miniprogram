<template>
  <div>
    <el-row :gutter="20">
      <el-col :span="12">
        <el-card>
          <template #header><span>借阅排行（用户）</span></template>
          <el-table :data="borrowRanking" stripe size="small">
            <el-table-column type="index" label="排名" width="60" />
            <el-table-column prop="user__real_name" label="姓名" />
            <el-table-column prop="user__student_id" label="学号/工号" />
            <el-table-column prop="count" label="借阅次数" width="100" />
          </el-table>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card>
          <template #header><span>图书借阅排行</span></template>
          <el-table :data="bookRanking" stripe size="small">
            <el-table-column type="index" label="排名" width="60" />
            <el-table-column prop="title" label="书名" />
            <el-table-column prop="author" label="作者" width="120" />
            <el-table-column prop="borrow_count" label="借阅次数" width="100" />
          </el-table>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top: 20px">
      <el-col :span="12">
        <el-card>
          <template #header><span>分类统计</span></template>
          <div ref="categoryChartRef" style="height: 350px"></div>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card>
          <template #header><span>逾期列表</span></template>
          <el-table :data="overdueList" stripe size="small" max-height="350">
            <el-table-column prop="user_name" label="借阅人" width="80" />
            <el-table-column prop="book_title" label="图书" show-overflow-tooltip />
            <el-table-column prop="overdue_days" label="逾期天数" width="80">
              <template #default="{ row }">
                <span style="color: #f56c6c">{{ row.overdue_days }}</span>
              </template>
            </el-table-column>
            <el-table-column prop="overdue_fee" label="罚款" width="80">
              <template #default="{ row }">¥{{ row.overdue_fee }}</template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, onMounted, onBeforeUnmount, nextTick } from 'vue'
import { StatsAPI } from '../utils/api'
import * as echarts from 'echarts'

const borrowRanking = ref([])
const bookRanking = ref([])
const overdueList = ref([])
const categoryData = ref([])
const categoryChartRef = ref(null)
let chartInstance = null

async function loadData() {
  try {
    const [borrowRes, bookRes, overdueRes, categoryRes] = await Promise.all([
      StatsAPI.borrowRanking(),
      StatsAPI.bookRanking(30),
      StatsAPI.overdue(),
      StatsAPI.category(),
    ])
    borrowRanking.value = borrowRes.data || []
    bookRanking.value = bookRes.data || []
    overdueList.value = overdueRes.data || []
    categoryData.value = categoryRes.data || []

    await nextTick()
    renderCategoryChart()
  } catch {}
}

function renderCategoryChart() {
  if (!categoryChartRef.value || categoryData.value.length === 0) return
  chartInstance = echarts.init(categoryChartRef.value)
  chartInstance.setOption({
    tooltip: { trigger: 'item', formatter: '{b}: {c}本 ({d}%)' },
    legend: { bottom: 0 },
    series: [
      {
        type: 'pie',
        radius: ['40%', '70%'],
        avoidLabelOverlap: false,
        itemStyle: { borderRadius: 6, borderColor: '#fff', borderWidth: 2 },
        label: { show: true, formatter: '{b}\n{c}本' },
        data: categoryData.value.map((c) => ({ name: c.name, value: c.book_count })),
      },
    ],
  })
}

onMounted(loadData)
onBeforeUnmount(() => {
  chartInstance?.dispose()
})
</script>
