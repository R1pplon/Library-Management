<script setup lang="ts">
import { onMounted, onUnmounted, ref, nextTick } from 'vue'
import { ElMessage } from 'element-plus'
import * as echarts from 'echarts'
import { getDashboardStats } from '@/services/modules/admin'
import type { DashboardStats } from '@/services/types'

// 为每个图表创建独立的ref
const publisherChartRef = ref<HTMLElement | null>(null)
const statusChartRef = ref<HTMLElement | null>(null)
const categoryChartRef = ref<HTMLElement | null>(null)
const borrowChartRef = ref<HTMLElement | null>(null)
const scoreChartRef = ref<HTMLElement | null>(null)

// 存储图表实例
const chartInstances: echarts.ECharts[] = []

const initCharts = async () => {
  try {
    const stats = await getDashboardStats()
    
    // 等待DOM更新完成
    await nextTick()

    // 检查DOM元素是否存在
    if (!publisherChartRef.value) {
      throw new Error('出版社统计图表容器未找到')
    }
    
    // 出版社统计
    const publisherChart = echarts.init(publisherChartRef.value)
    chartInstances.push(publisherChart)
    publisherChart.setOption({
      title: { text: '出版社图书数量' },
      tooltip: { trigger: 'axis' },
      xAxis: {
        type: 'category',
        data: stats.publisher_stats.map(s => s.name),
        axisLabel: {
          interval: 0, // 强制显示所有标签
          rotate: 30  // 标签旋转30度，防止重叠
        }
      },
      yAxis: { type: 'value' },
      series: [{
        data: stats.publisher_stats.map(s => s.count),
        type: 'bar',
        itemStyle: { color: '#409eff' }
      }]
    })

    // 图书状态
    if (!statusChartRef.value) {
      throw new Error('图书状态图表容器未找到')
    }
    const statusChart = echarts.init(statusChartRef.value)
    chartInstances.push(statusChart)
    statusChart.setOption({
      title: { text: '图书状态比例' },
      tooltip: { trigger: 'item' },
      legend: { orient: 'vertical', left: 'left' },
      series: [{
        type: 'pie',
        radius: '60%',
        data: stats.book_status_pie,
        emphasis: {
          itemStyle: {
            shadowBlur: 10,
            shadowOffsetX: 0,
            shadowColor: 'rgba(0, 0, 0, 0.5)'
          }
        }
      }]
    })

    // 分类统计
    if (!categoryChartRef.value) {
      throw new Error('分类统计图表容器未找到')
    }
    const categoryChart = echarts.init(categoryChartRef.value)
    chartInstances.push(categoryChart)
    categoryChart.setOption({
      title: { text: '各分类图书数量' },
      tooltip: { trigger: 'axis' },
      xAxis: {
        type: 'category',
        data: stats.category_stats.map(s => s.name),
        axisLabel: {
          interval: 0,
          rotate: 30
        }
      },
      yAxis: { type: 'value' },
      series: [{
        data: stats.category_stats.map(s => s.count),
        type: 'bar',
        itemStyle: { color: '#67c23a' }
      }]
    })

    // 借阅Top10
    if (!borrowChartRef.value) {
      throw new Error('借阅Top10图表容器未找到')
    }
    const borrowChart = echarts.init(borrowChartRef.value)
    chartInstances.push(borrowChart)
    borrowChart.setOption({
      title: { text: '借阅Top10' },
      tooltip: { trigger: 'axis' },
      xAxis: {
        type: 'category',
        data: stats.borrow_top10.map(s => s.title),
        axisLabel: {
          interval: 0,
          rotate: 30
        }
      },
      yAxis: { type: 'value' },
      series: [{
        data: stats.borrow_top10.map(s => s.count),
        type: 'bar',
        itemStyle: { color: '#e6a23c' }
      }]
    })

    // 评分Top10
    if (!scoreChartRef.value) {
      throw new Error('评分Top10图表容器未找到')
    }
    const scoreChart = echarts.init(scoreChartRef.value)
    chartInstances.push(scoreChart)
    scoreChart.setOption({
      title: { text: '评分Top10' },
      tooltip: { trigger: 'axis' },
      xAxis: {
        type: 'category',
        data: stats.score_top10.map(s => s.title),
        axisLabel: {
          interval: 0,
          rotate: 30
        }
      },
      yAxis: { 
        type: 'value', 
        min: 0, 
        max: 10,
        axisLabel: {
          formatter: '{value} 分'
        }
      },
      series: [{
        data: stats.score_top10.map(s => s.score),
        type: 'bar',
        itemStyle: { color: '#f56c6c' },
        label: {
          show: true,
          position: 'top',
          formatter: '{c} 分'
        }
      }]
    })

    // 窗口大小改变时重绘
    const handleResize = () => {
      chartInstances.forEach(chart => {
        chart.resize()
      })
    }
    
    window.addEventListener('resize', handleResize)
    
    // 组件卸载时清理
    onUnmounted(() => {
      window.removeEventListener('resize', handleResize)
      chartInstances.forEach(chart => {
        chart.dispose()
      })
    })
  } catch (error) {
    console.error('图表初始化失败:', error)
    ElMessage.error('获取统计数据失败: ' + (error as Error).message)
  }
}

onMounted(() => {
  // 使用nextTick确保DOM已挂载
  nextTick(() => {
    initCharts()
  })
})
</script>

<template>
  <div class="dashboard">
    <el-row :gutter="20">
      <el-col :span="12">
        <el-card>
          <div ref="publisherChartRef" style="height: 400px"></div>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card>
          <div ref="statusChartRef" style="height: 400px"></div>
        </el-card>
      </el-col>
    </el-row>
    <el-row :gutter="20" style="margin-top: 20px">
      <el-col :span="8">
        <el-card>
          <div ref="categoryChartRef" style="height: 350px"></div>
        </el-card>
      </el-col>
      <el-col :span="8">
        <el-card>
          <div ref="borrowChartRef" style="height: 350px"></div>
        </el-card>
      </el-col>
      <el-col :span="8">
        <el-card>
          <div ref="scoreChartRef" style="height: 350px"></div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>