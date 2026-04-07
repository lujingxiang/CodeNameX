import { createApp } from 'vue'
import App from './App.vue'
import axios from "axios";
import naive from 'naive-ui'



axios.defaults.baseURL = 'http://localhost:5000';

// createApp(App).mount('#app')
const app = createApp(App)

app.config.warnHandler = (msg, instance, trace) => {
  if (msg.includes('Missing ref owner context')) {
    // 屏蔽这个警告
    return
  }
  // 其他警告仍然输出
  console.warn(`[Vue warn]: ${msg}\nTrace: ${trace}`)
}

// ✅ 挂载
app.use(naive)
app.mount('#app')