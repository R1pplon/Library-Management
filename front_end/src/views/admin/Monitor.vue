<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'
import { ElMessage } from 'element-plus'
import { getSystemMonitor } from '@/services/modules/admin'
import * as echarts from 'echarts'
import type { SystemMonitor } from '@/services/types'

const monitorData = ref<SystemMonitor | null>(null)
const cpuChartRef = ref<HTMLElement>()
const memoryChartRef = ref<HTMLElement>()
const cpuChartInstance = ref<any>()
const memoryChartInstance = ref<any>()
const timer = ref<any>()

const initCharts = () => {
  if (cpuChartRef.value) {
    cpuChartInstance.value = echarts.init(cpuChartRef.value)
    cpuChartInstance.value.setOption({
      title: { text: 'CPU使用率' },
      tooltip: { formatter: '{b}: {c}%' },
      series: [{
        type: 'gauge',
        min: 0,
        max: 100,
        detail: { formatter: '{value}%' },
        data: [{ value: 0 }]
      }]
    })
  }

  if (memoryChartRef.value) {
    memoryChartInstance.value = echarts.init(memoryChartRef.value)
    memoryChartInstance.value.setOption({
      title: { text: '内存使用率' },
      tooltip: { formatter: '{b}: {c}%' },
      series: [{
        type: 'gauge',
        min: 0,
        max: 100,
        detail: { formatter: '{value}%' },
        data: [{ value: 0 }]
      }]
    })
  }
}

const updateCharts = () => {
  if (cpuChartInstance.value && monitorData.value) {
    cpuChartInstance.value.setOption({
      series: [{ data: [{ value: monitorData.value.cpu.percent }] }]
    })
  }
  if (memoryChartInstance.value && monitorData.value) {
    memoryChartInstance.value.setOption({
      series: [{ data: [{ value: monitorData.value.memory.percent }] }]
    })
  }
}

const loadMonitorData = async () => {
  try {
    monitorData.value = await getSystemMonitor()
    updateCharts()
  } catch (error) {
    console.error('获取监控数据失败:', error)
  }
}

onMounted(() => {
  initCharts()
  loadMonitorData()
  // 每5秒刷新一次
  timer.value = setInterval(loadMonitorData, 5000)
})

onUnmounted(() => {
  if (timer.value) {
    clearInterval(timer.value)
  }
  if (cpuChartInstance.value) {
    cpuChartInstance.value.dispose()
  }
  if (memoryChartInstance.value) {
    memoryChartInstance.value.dispose()
  }
})
</script>

<template>
  <div class="monitor-page">
    <el-row :gutter="20">
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>CPU监控</span>
          </template>
          <div ref="cpuChartRef" style="height: 300px"></div>
          <div v-if="monitorData" class="monitor-info">
            <p>核心数: {{ monitorData.cpu.count }}</p>
            <p>使用率: {{ monitorData.cpu.percent }}%</p>
          </div>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>内存监控</span>
          </template>
          <div ref="memoryChartRef" style="height: 300px"></div>
          <div v-if="monitorData" class="monitor-info">
            <p>总计: {{ (monitorData.memory.total / 1024).toFixed(2) }} GB</p>
            <p>已用: {{ (monitorData.memory.used / 1024).toFixed(2) }} GB</p>
            <p>使用率: {{ monitorData.memory.percent }}%</p>
          </div>
        </el-card>
      </el-col>
    </el-row>
    <el-row :gutter="20" style="margin-top: 20px">
      <el-col :span="24">
        <el-card>
          <template #header>
            <span>磁盘监控</span>
          </template>
          <el-table :data="monitorData?.disk || []">
            <el-table-column prop="device" label="设备" />
            <el-table-column label="总计">
              <template #default="{ row }">{{ (row.total / 1024).toFixed(2) }} GB</template>
            </el-table-column>
            <el-table-column label="已用">
              <template #default="{ row }">{{ (row.used / 1024).toFixed(2) }} GB</template>
            </el-table-column>
            <el-table-column label="使用率">
              <template #default="{ row }">
                <el-progress :percentage="row.percent" :color="row.percent > 80 ? '#f56c6c' : '#67c23a'" />
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<style scoped>
.monitor-page {
  padding: 10px;
}

.monitor-info {
  margin-top: 20px;
  padding: 10px;
  background: #f5f7fa;
  border-radius: 4px;
}

.monitor-info p {
  margin: 5px 0;
  color: #606266;
}
</style>
