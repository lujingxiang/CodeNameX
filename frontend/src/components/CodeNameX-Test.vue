<template>
  <div style="padding: 20px;">
    <n-select
  v-model:value="vertical_value"
  :options="options1"
  @click = "console.log(options1)"
  :teleport-disabled="true"
  placeholder="请选择"
/>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import { NSelect } from 'naive-ui';

const vertical_value = ref("");
const options1 = ref([
  { label: "选项1", value: "value1" },
  { label: "选项2", value: "value2" },
  { label: "选项3", value: "value3" },
]);
</script>

<style scoped>
::v-deep(.n-select-menu) {
  z-index: 9999 !important;
}
</style>