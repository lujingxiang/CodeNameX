<template>
   <n-message-provider>
  <div class="container">
        <div class="content">
       <n-input ref="searchInputRef"
        v-model:value="searchText"
        :placeholder="inputPlaceholder"
        size="large"
        class="input"
        round
        :class="{ 'is-hovered': isHovering }"
        @focus="handleFocus"
        @blur="handleBlur"
        @keyup.enter="handleSearch"
      >
        <template #suffix>
          <n-icon @click="handleSearch" class="search-icon" size="20">
            <Search />
          </n-icon>
        </template>
      </n-input>

      <!--   tip提示   -->
      <p class="tip-text">
        <span class="tip-label">tips：</span>
        <span
      class="tip-content"
      :style="{ opacity: contentOpacity }"
    >
      {{ currentTip }}
    </span>
      </p>

      <!-- 弹窗区域 -->
         <transition name="fade">
        <div v-if="showPopup" class="popup-table">
          <div class="table-row header">
            <div class="table-cell">变量命名法</div>
            <div class="table-cell">变量名</div>
          </div>
          <div class="table-row" v-for="(name, index) in namingStyles" :key="index">
            <div class="table-cell" @click="handleCollect(formattedTexts[index], $event)">{{ name }}</div>
            <div class="table-cell-variable" @click="handleCopy(formattedTexts[index], $event)">{{ formattedTexts[index] }}</div>
          </div>
        </div>
      </transition>

     <!-- 复制成功提示框 -->
    <div
      v-if="showTooltip"
      :style="{ top: tooltipPosition.y + 'px', left: tooltipPosition.x + 'px' }"
      class="tooltip"
    >
      {{ tooltipText }}
    </div>
    </div>
  </div>
   </n-message-provider>

</template>

<script setup>
import { ref,onMounted,onUnmounted  } from 'vue'
import { NInput, NIcon } from 'naive-ui' // 明确导入所需组件
import {NMessageProvider} from "naive-ui";
import { Search } from '@vicons/ionicons5'
import axios from "axios";
import {  addHistory } from '@/util/userHistory.js'

const tips = [
  "欢迎使用本网站🙂",
  "Ctrl定位搜索框📍",
  "Enter进行搜索🔍"
]

const tooltipText  = ref('')
const copy_tips = "Copied!😃"
const collect_tips = "Collect!😃"
// 轮播Tips
const currentTip = ref(tips[0])
let index = 0
const contentOpacity = ref(1)

const searchText = ref('')
const popupText = ref('')     // 专门用来存弹窗显示的内容
const showPopup = ref(false)  // 控制弹窗显示/隐藏
const inputPlaceholder = ref('请输入内容...') // 绑定placeholder文本
const isHovering = ref(false) // 控制hover状态
const formattedTexts = ref([]);  // 注意是 ref([])
const searchInputRef = ref(null);

//复制弹窗
const showTooltip = ref(false);
const tooltipPosition = ref({ x: 0, y: 0 });


const namingStyles = [
  '小驼峰',
  '大驼峰',
  '下划线',
  '全大写蛇形',
  '短横线连接',
  '匈牙利命名法',
  '标题风格'
]

// 搜索框显示函数
const handleSearch = async () => {
  if (searchText.value.trim() !== '') {
    popupText.value = searchText.value; // 更新弹窗内容
    formattedTexts.value = []; // 清空已有结果
    showPopup.value = true;    // 显示弹窗
  }
   try {
    axios.post('http://192.168.2.16:5000/api/translate', {
      text: searchText.value
    }).then((response) =>{
      console.log(response.data.variable_formats);

    // 按顺序保存
    const formats = response.data.variable_formats;
    formattedTexts.value = [
      formats.camelCase,
      formats.PascalCase,
      formats.snake_case,
      formats.SCREAMING_SNAKE_CASE,
      formats['kebab-case'],
      formats.HungarianNotation,
      formats['Train-Case'],
    ];
    }).catch(error => {
    console.error(error);
  });
  }
  catch (error) {
    console.error('翻译失败', error)
  }
}

// 输入框聚焦事件
const handleFocus = () => {
  inputPlaceholder.value = ' ' // 聚焦时清空placeholder
}

// 失焦
const handleBlur = () => {
  if (searchText.value.trim() === '') {
    inputPlaceholder.value = '请输入内容...' // 失焦且内容为空时恢复placeholder
  }
    isHovering.value = false; // 清除悬浮状态
}

//点击复制函数
// const handleCopy = (text, event) => {
//   // 判断是否有事件对象
//   if (!event) return;

//   // 复制到剪贴板
//   navigator.clipboard.writeText(text).then(() => {
//     // 获取页面滚动位置
//     const scrollTop = window.pageYOffset || document.documentElement.scrollTop;
//     const scrollLeft = window.pageXOffset || document.documentElement.scrollLeft;

//     // 更新提示框位置 - 使用相对于页面的绝对位置
//     tooltipPosition.value = {
//       x: event.clientX + scrollLeft + 10,
//       y: event.clientY + scrollTop - 30
//     };

//     // 显示提示框
//     showTooltip.value = true;
//     // 更新提示框文本
//     tooltipText.value = copy_tips
//     // 定时隐藏
//     setTimeout(() => {
//       showTooltip.value = false;
//     }, 1500); // 显示1.5秒
//   });
// };
// 修改后的点击复制函数
const handleCopy = (text, event) => {
  if (!event) return;

  // 封装一个通用的复制逻辑
  const executeCopy = (textToCopy) => {
    // 优先使用现代 API
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(textToCopy);
    } else {
      // 兼容性方案：创建隐藏输入框
      return new Promise((resolve, reject) => {
        const textArea = document.createElement("textarea");
        textArea.value = textToCopy;
        // 使其不可见
        textArea.style.position = "fixed";
        textArea.style.left = "-9999px";
        textArea.style.top = "0";
        document.body.appendChild(textArea);
        textArea.focus();
        textArea.select();
        try {
          const successful = document.execCommand('copy');
          document.body.removeChild(textArea);
          successful ? resolve() : reject();
        } catch (err) {
          document.body.removeChild(textArea);
          reject(err);
        }
      });
    }
  };

  executeCopy(text).then(() => {
    const scrollTop = window.pageYOffset || document.documentElement.scrollTop;
    const scrollLeft = window.pageXOffset || document.documentElement.scrollLeft;

    tooltipPosition.value = {
      x: event.clientX + scrollLeft + 10,
      y: event.clientY + scrollTop - 30
    };

    showTooltip.value = true;
    tooltipText.value = copy_tips;
    
    setTimeout(() => {
      showTooltip.value = false;
    }, 1500);
  }).catch(err => {
    console.error('无法复制内容: ', err);
  });
};

//点击收藏
const handleCollect = (text,event) => {
  // 判断是否有事件对象
  if (!event) return;

  addHistory(text)

  // 获取页面滚动位置
  const scrollTop = window.pageYOffset || document.documentElement.scrollTop;
  const scrollLeft = window.pageXOffset || document.documentElement.scrollLeft;

  // 更新提示框位置 - 使用相对于页面的绝对位置
  tooltipPosition.value = {
    x: event.clientX + scrollLeft + 10,
    y: event.clientY + scrollTop - 30
  };

  // 显示提示框
  showTooltip.value = true;
  // 更新提示框文本
  tooltipText.value = collect_tips
  // 定时隐藏
  setTimeout(() => {
    showTooltip.value = false;
  }, 1500); // 显示1.5秒
}

// Tips变换函数
onMounted(() => {
  //Ctrl定位输入框功能
  // 1. 定义按键处理函数
  const handleGlobalKeyDown = (event) => {
    // 判断是否按下了 Ctrl 键（不区分左右 Ctrl）
    if (event.key === 'Control') {
      // 防止某些浏览器的默认行为
      event.preventDefault(); 
      
      // searchInputRef 是你已经在 n-input 上绑定的 ref
      // Naive UI 的组件实例需要通过 .focus() 激活
      if (searchInputRef.value) {
        searchInputRef.value.focus();
      }
    }
  }

  // 2. 绑定到 window 全局
  window.addEventListener('keydown', handleGlobalKeyDown);

  // 3. (重要) 组件卸载时移除监听器，防止内存泄漏
  onUnmounted(() => {
    window.removeEventListener('keydown', handleGlobalKeyDown);
  });
  setInterval(() => {
    // 先淡出
    contentOpacity.value = 0

    // 淡出后切换内容再淡入
    setTimeout(() => {
      index = (index + 1) % tips.length
      currentTip.value = tips[index]
      contentOpacity.value = 1
    }, 700) // 与 transition 时间一致
  }, 4000)
})

</script>



<style scoped>
.container {
  display: flex;
  justify-content: center;
  align-items: baseline;;
  height: 100%;

}
.input {
  margin-top: 30px;
  width: 650px;
  height: 55px;
  border-radius: 30px; /* 椭圆形输入框 */
}

.input :deep(.n-input__input-el) {
  line-height: 1.6;
  padding-top: 18px;
  padding-bottom: 6px;
}

:deep(.n-input) {
  border-color: #ccc; /* 默认边框颜色 */
  box-shadow: none; /* 默认无阴影 */
}

:deep(.n-input:hover .n-input__state-border) {
  border-color: #d9376e; /* 浅灰色 */
}
:deep(.n-input.n-input--focus .n-input__state-border) {
  border-color: #d9376e;
  box-shadow: 0 1px 10px rgba(255, 142, 60, 0.5); /* 深一点的阴影 */
}
:deep(.n-input__input-el) {
  font-size: 18px;      /* 设置输入字体大小，比如18px */
  font-family: "Lato", "Roboto", "Helvetica Neue", Helvetica, Arial, sans-serif; /* 设置字体，比如Lato */
  color: #333;          /* 设置字体颜色，比如深灰色 */
}
:deep(.n-input.is-hovered .n-input__state-border) {
  border-color: #d9376e; /* 悬浮时边框颜色 */
}

/* 给图标加个鼠标指针效果 */
.search-icon {
  cursor: pointer;
}

/* 新增：弹窗表格样式 */
.popup-table {
  width: 650px;
  margin-top: 30px;
  background: #fffffe;
  border-radius: 30px;
  overflow: hidden;
  box-shadow: 0 2px 8px rgba(0,0,0,0.2);
  margin-bottom: 30px;

   /* 弹窗淡入动画 */
  opacity: 0;
  animation: fadeIn 0.5s ease forwards;
}

/* 定义动画 */
@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.table-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 14px 20px;
  border-bottom: 1px #e0e0e0; /* 行的分隔线 */
}

.table-row:last-child {
  border-bottom: none; /* 最后一行不要底线 */
}

.table-cell {
  flex: 1;
  font-size: 16px;
  color: #333;
  cursor: pointer; /* 鼠标悬停变成手型 */
}

.table-cell-variable{
  flex: 1;
  font-size: 16px;
  font-family: 'Poppins', sans-serif;
  color: #ff8e3c;
  text-decoration: underline;
  cursor: pointer; /* 鼠标悬停变成手型 */
}


/* 表头单独加粗 */
.header .table-cell {
  font-weight: bold;
  color: #555;
}

.tip-text {
  margin-top: 10px;
  margin-left: -449px; /* 和输入框左边对齐 */
  color: #aaa;       /* 浅灰色文字 */
  font-size: 14px;
  user-select: none;
  font-family: 'Poppins', sans-serif;
}

.tip-label {
  display: inline-block;
  min-width: 10px; /* 或者根据字体实际宽度设置 */
  font-weight: bold;
}

.tip-content {
  display: inline-block;
  min-width: 140px; /* 保证内容区域有足够空间，避免抖动 */
  transition: opacity 0.7s ease;
}

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600&display=swap');
.tooltip {
  position: absolute;
  padding: 5px 10px;
  background-color: #ff8e3c;
  color: #0d0d0d;
  border-radius: 5px;
  font-size: 15px;
  font-family: 'Poppins', sans-serif; /* 使用Poppins字体 */
  animation: fade-in 0.5s;
  z-index: 9999;
}
@keyframes fade-in {
  from { opacity: 0; }
  to { opacity: 1; }
}


</style>