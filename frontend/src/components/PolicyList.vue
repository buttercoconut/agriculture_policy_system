<template>
  <div class="policy-list">
    <h2>정책 목록</h2>
    <ul>
      <li v-for="policy in policies" :key="policy.policy_id" @click="selectPolicy(policy)" class="policy-item">
        <strong>{{ policy.policy_name }}</strong> ({{ formatDate(policy.start_date) }} ~ {{ formatDate(policy.end_date) }})
      </li>
    </ul>
    <div v-if="selectedPolicy" class="policy-detail">
      <h3>{{ selectedPolicy.policy_name }}</h3>
      <p>{{ selectedPolicy.description }}</p>
      <h4>대상 농장</h4>
      <ul>
        <li v-for="farm in selectedPolicy.target_farms" :key="farm.farm_id">
          {{ farm.farm_name }} ({{ farm.location }})
        </li>
      </ul>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const policies = ref([])
const selectedPolicy = ref(null)

const fetchPolicies = async () => {
  try {
    const res = await axios.get('http://localhost:8000/api/policies')
    policies.value = res.data
  } catch (e) {
    console.error('정책 조회 실패', e)
  }
}

const selectPolicy = (policy) => {
  selectedPolicy.value = policy
}

const formatDate = (dateStr) => {
  const d = new Date(dateStr)
  return d.toLocaleDateString('ko-KR')
}

onMounted(() => {
  fetchPolicies()
})
</script>

<style scoped>
.policy-list {
  padding: 1rem;
}
.policy-item {
  cursor: pointer;
  margin: 0.5rem 0;
}
.policy-item:hover {
  background: #f0f0f0;
}
.policy-detail {
  margin-top: 1rem;
  padding: 1rem;
  border: 1px solid #ddd;
}
</style>
