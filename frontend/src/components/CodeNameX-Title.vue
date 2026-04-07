<!-- components/TitleHeader.vue -->
<template>
  <h1 class="title"><span style="text-shadow: 0 7px 15px #ff8e3c;">CodeName</span>&nbsp;&nbsp;<span class="X-title">X</span></h1>
</template>

<script setup>
</script>

<style scoped>
.title {
  margin-top: 80px;
  margin-bottom: 35px;
  font-size: 7rem;
  color: #272343;
  text-align: center;
  user-select: none;

  transition: color 0.5s ease;
}
.X-title {
  background: linear-gradient(to right, #d9376e, #ff8e3c);
  -webkit-background-clip: text;
  color: transparent;
}
</style>
