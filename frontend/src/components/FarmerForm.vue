<template>
  <div class="farmer-form">
    <h2>농부 등록</h2>
    <form @submit.prevent="submitForm">
      <div>
        <label>이름:</label>
        <input v-model="form.name" required />
      </div>
      <div>
        <label>연락처:</label>
        <input v-model="form.phone" required />
      </div>
      <div>
        <label>농장 ID:</label>
        <input v-model="form.farm_id" required />
      </div>
      <button type="submit">등록</button>
    </form>
    <p v-if="message" :class="{ success: success, error: !success }">{{ message }}</p>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'

const form = ref({ name: '', phone: '', farm_id: '' })
const message = ref('')
const success = ref(false)

const submitForm = async () => {
  try {
    await axios.post('http://localhost:8000/api/farmers', form.value)
    message.value = '농부 등록 성공!'
    success.value = true
    form.value = { name: '', phone: '', farm_id: '' }
  } catch (e) {
    message.value = '등록 실패: ' + (e.response?.data?.detail || e.message)
    success.value = false
  }
}
</script>

<style scoped>
.farmer-form {
  padding: 1rem;
}
.farmer-form form div {
  margin-bottom: 0.5rem;
}
.farmer-form .success {
  color: green;
}
.farmer-form .error {
  color: red;
}
</style>
