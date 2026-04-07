<template>


<!--  头部信息组件-->
  <CodeNameXHeadInfo />
<!--  标题组件-->
    <CodeNameXTitle />
<!--搜索框-->
    <n-message-provider>
      <CodeNameXSearch />
    </n-message-provider>

<!--  底部信息-->
  <footer class="footer">
    <p>中文转为清晰易用的English变量名✌</p>
    <p>累计访问量：<strong style="color: #ff8e3c">{{ visitCount }}次</strong>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;©2026 CodeName<strong style="color: #ff8e3c">X</strong> (小陆同学)版权所有</p>
  </footer>
</template>

<script>
import CodeNameXSearch from './components/CodeNameX-Search.vue'
import CodeNameXTitle from "@/components/CodeNameX-Title.vue";
import CodeNameXHeadInfo from "@/components/CodeNameX-HeadInfo.vue";

import {NMessageProvider} from "naive-ui";
import { ref, onMounted } from 'vue'
import axios from 'axios'
import {clearHistory} from "@/util/userHistory";

export default {
  name: 'App',
  components: {

    CodeNameXHeadInfo,
    NMessageProvider,
    CodeNameXTitle,
    CodeNameXSearch,

  },
  setup() {
    const visitCount = ref(0)

    onMounted(() => {
      // 注意这里不要用 async/await 直接写在 onMounted 的参数上
      // 应该在函数内部用 async 函数来处理
      const fetchVisitCount = async () => {
        try {
          await axios.post('http://192.168.2.16:5000/api/visit-count')
          const res = await axios.get('http://192.168.2.16:5000/api/visit-count')
          visitCount.value = res.data.count
        } catch (error) {
          console.error('访问统计失败', error)
        }
      }

      fetchVisitCount()
      clearHistory()
    })

    return {
      visitCount
    }
  }
}
</script>

<style>
html, body, #app {
  margin: 0;
  padding: 0;
  min-height: 100vh;
  background-color: #fffffe;
}

#app {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
  font-family: Avenir, Helvetica, Arial, sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  text-align: center;
  color: #2c3e50;
  background-color: #fffffe;
  transition: background-color 0.5s ease;
}

body {
  margin: 0;
  padding: 0;
}

.footer {
  background-color: transparent !important;
  text-align: center;
  font-size: 12px;
  color: #2a2a2a;
  line-height: 0.7;
  margin-top: auto;
  padding: 0 0;
  user-select: none;
  transition: background-color 0.5s ease, color 0.5s ease;
}
</style>

