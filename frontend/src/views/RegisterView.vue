<template>
  <main class="registration">
    <h1>Регистрация</h1>

    <p v-if="success" role="status">Аккаунт создан. Теперь можно войти.</p>

    <form v-else class="registration-form" @submit.prevent="handleRegister">
      <label>
        Логин
        <input v-model.trim="username" autocomplete="username" required />
      </label>

      <label>
        Электронная почта
        <input v-model.trim="email" type="email" autocomplete="email" required />
      </label>

      <label>
        Пароль
        <input v-model="password" type="password" autocomplete="new-password" required />
      </label>

      <button type="submit" :disabled="submitting">
        {{ submitting ? 'Создаём аккаунт…' : 'Зарегистрироваться' }}
      </button>

      <p v-if="error" class="registration-error" role="alert">{{ error }}</p>
    </form>

    <p class="login-link">
      <span v-if="!success">Уже есть аккаунт? </span>
      <router-link to="/login">Войти</router-link>
    </p>
  </main>
</template>

<script setup>
import { ref } from 'vue'
import { useAuthStore } from '../stores/auth'

const authStore = useAuthStore()
const username = ref('')
const email = ref('')
const password = ref('')
const submitting = ref(false)
const success = ref(false)
const error = ref('')

const handleRegister = async () => {
  if (submitting.value) return

  error.value = ''
  submitting.value = true

  try {
    await authStore.register({
      username: username.value,
      email: email.value,
      password: password.value
    })
    password.value = ''
    success.value = true
  } catch (err) {
    const response = err.response
    if (response?.data?.detail === 'Email already registered') {
      error.value = 'Аккаунт с такой почтой уже существует.'
    } else if (response?.status === 422) {
      error.value = 'Проверьте данные и попробуйте снова.'
    } else {
      error.value = 'Не удалось зарегистрироваться. Попробуйте ещё раз.'
    }
  } finally {
    submitting.value = false
  }
}
</script>

<style scoped>
.registration {
  max-width: 400px;
  margin: 0 auto;
  padding: 40px;
}

h1 {
  margin-bottom: 24px;
}

.registration-form {
  display: grid;
  gap: 16px;
}

input {
  display: block;
  width: 100%;
  margin-top: 4px;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 6px;
}

button {
  padding: 10px;
  background-color: #2474a8;
  color: white;
  border-radius: 6px;
  cursor: pointer;
}

button:disabled {
  opacity: 0.65;
  cursor: wait;
}

.login-link {
  margin-top: 16px;
  text-align: center;
}

a {
  color: #2474a8;
}

.registration-error {
  color: #b3261e;
}
</style>
