<template>
  <div class="farm-detail">
    <h2>농장 상세 정보</h2>
    <div v-if="farm">
      <p><strong>농장명:</strong> {{ farm.farm_name }}</p>
      <p><strong>위치:</strong> {{ farm.location }}</p>
      <p><strong>면적:</strong> {{ farm.area }} ha</p>
      <p><strong>주요 작물:</strong> {{ farm.main_crops.join(', ') }}</p>
    </div>
    <div v-else>
      <p>농장 정보를 불러오는 중...</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'
import { useRoute } from 'vue-router'

const route = useRoute()
const farm = ref(null)

const fetchFarm = async () => {
  try {
    const res = await axios.get(`http://localhost:8000/api/farms/${route.params.id}`)
    farm.value = res.data
  } catch (e) {
    console.error('농장 조회 실패', e)
  }
}

onMounted(() => {
  fetchFarm()
})
</script>

<style scoped>
.farm-detail {
  padding: 1rem;
}
</style>
