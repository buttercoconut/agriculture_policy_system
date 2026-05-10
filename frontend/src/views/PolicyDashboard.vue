<template>
  <div class="policy-dashboard">
    <h1>정책 대시보드</h1>
    <PolicyList />
  </div>
</template>

<script setup>
import PolicyList from '@/components/PolicyList.vue'
</script>

<style scoped>
.policy-dashboard {
  padding: 1rem;
}
</style>
