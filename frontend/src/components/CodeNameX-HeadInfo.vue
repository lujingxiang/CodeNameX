<template>
  <n-flex style="margin-top: 1.5%">

     <n-space class="HeadInfo" style="margin-top: 0px">
     <!--请作者喝咖啡-->
      <a @click="showPaymentModal = true" style="color: #d9376e; cursor: pointer">
        请作者喝咖啡☕
      </a>
       <!--主题变换-->
      <n-switch
        v-model:value="active"
        size="large"
        @click="ChangeTheme"
        :rail-style="() => ({
        backgroundColor: active ? '#272343' : '#fffffe' ,
        border: '2px solid #ff8e3c', // 固定为红色边框
        boxShadow: '0 0 10px #d9376e'
        })"
    >
       <template #icon>
      {{ active ? '🌚' : '🌞' }}
    </template>
    </n-switch>
<!--       收藏-->
       <n-dropdown trigger="hover" :options="options" @select="handleSelect" >
        <n-button @mouseenter="onHover" class="Collect" :style="{ color: 'var(--collect-text)' }">收藏（点击=Copy）⭐</n-button>
      </n-dropdown>

    </n-space>

    <!-- 收款码弹窗 -->
    <n-modal
      v-model:show="showPaymentModal"
      preset="card"
      style="width: 520px;"
      title=""
      :mask-closable="true"
      class="payment-modal-wrapper"
    >
      <div class="payment-modal">
        <!-- 顶部装饰 -->
        <div class="modal-decoration">
          <div class="decoration-circle"></div>
          <div class="decoration-circle"></div>
          <div class="decoration-circle"></div>
        </div>

        <!-- 头部内容 -->
        <div class="payment-header">
          <div class="coffee-icon">☕</div>
          <h2>请作者喝咖啡</h2>
          <p>感谢您的支持！您的每一份心意都是我继续创作的动力 💖</p>
        </div>

        <!-- 支付方式 -->
        <div class="payment-codes">
          <div class="payment-item wechat">
            <div class="payment-header-icon">
              <span class="icon">💚</span>
              <h4>微信支付</h4>
            </div>
            <div class="qr-code">
              <div class="qr-placeholder">
                <div class="qr-inner">
                  <span>🏷️</span>
                  <p>微信收款码</p>
                </div>
              </div>
              <!-- <img src="/path/to/wechat-qr.png" alt="微信收款码" /> -->
            </div>
            <p class="payment-tip">长按识别二维码</p>
          </div>

          <div class="payment-divider">
            <span>或</span>
          </div>

          <div class="payment-item alipay">
            <div class="payment-header-icon">
              <span class="icon">💙</span>
              <h4>支付宝</h4>
            </div>
            <div class="qr-code">
              <div class="qr-placeholder">
                <div class="qr-inner">
                  <span>🏷️</span>
                  <p>支付宝收款码</p>
                </div>
              </div>
              <!-- <img src="/path/to/alipay-qr.png" alt="支付宝收款码" /> -->
            </div>
            <p class="payment-tip">长按识别二维码</p>
          </div>
        </div>

        <!-- 底部内容 -->
        <div class="payment-footer">
          <div class="thank-message">
            <span class="heart">💝</span>
            <span>扫码支持作者，让创作更有动力</span>
          </div>
          <n-button
            @click="showPaymentModal = false"
            type="primary"
            class="close-btn"
            size="large"
            round
          >
            我知道了
          </n-button>
        </div>
      </div>
    </n-modal>
  </n-flex>

</template>

<script setup>
import { ref } from 'vue'
import { NSpace, NSwitch, NModal, NButton } from 'naive-ui'
import {  getHistory } from '@/util/userHistory.js'


console.log(getHistory())

const isDark = ref(false)
const active = ref(false)
const showPaymentModal = ref(false)

// 切换主题
function ChangeTheme() {
  const app = document.getElementById('app')
  const title = document.querySelector('.title') // 找到 .title 元素
  const footer = document.querySelector('.footer')
  const popup_table = document.querySelector('.popup-table')

  if (!app || !title) return

  if (isDark.value) {
    app.style.backgroundColor = '#fffffe' // 原来的颜色
    document.body.style.backgroundColor =  '#fffffe'
    title.style.color = '#272343'
    if (footer) {
      footer.style.color = '#2a2a2a'
      footer.style.backgroundColor = '#fffffe'
    }
    if (popup_table) {
      popup_table.style.boxShadow = '0 2px 8px rgba(0,0,0,0.2)'
    }
    // 收藏下拉菜单跟随亮色主题，收藏按钮文字取反为暗色
    document.documentElement.style.setProperty('--dropdown-bg', '#fffffe')
    document.documentElement.style.setProperty('--dropdown-bg2', '#f0eef8')
    document.documentElement.style.setProperty('--dropdown-text', '#272343')
    document.documentElement.style.setProperty('--collect-text', '#272343')
  } else {
    app.style.backgroundColor = '#272343' // 暗色
    document.body.style.backgroundColor =  '#272343'
    title.style.color = '#fffffe'
    if (footer) {
      footer.style.color = '#fffffe'
      footer.style.backgroundColor = '#272343'
    }
    if (popup_table) {
      popup_table.style.boxShadow = '0 2px 8px rgba(255,255,255,1.2)'
    }
    // 收藏下拉菜单跟随暗色主题，收藏按钮文字取反为亮色
    document.documentElement.style.setProperty('--dropdown-bg', '#272343')
    document.documentElement.style.setProperty('--dropdown-bg2', '#1a1730')
    document.documentElement.style.setProperty('--dropdown-text', '#fffffe')
    document.documentElement.style.setProperty('--collect-text', '#fffffe')
  }
  isDark.value = !isDark.value

}

const options = ref([])

// 兼容性复制到剪贴板
function copyToClipboard(text) {
  if (navigator.clipboard && window.isSecureContext) {
    return navigator.clipboard.writeText(text)
  } else {
    return new Promise((resolve, reject) => {
      const textArea = document.createElement('textarea')
      textArea.value = text
      textArea.style.position = 'fixed'
      textArea.style.left = '-9999px'
      textArea.style.top = '0'
      document.body.appendChild(textArea)
      textArea.focus()
      textArea.select()
      try {
        const successful = document.execCommand('copy')
        document.body.removeChild(textArea)
        successful ? resolve() : reject()
      } catch (err) {
        document.body.removeChild(textArea)
        reject(err)
      }
    })
  }
}

function handleSelect(key) {
  copyToClipboard(key).catch(err => console.error('复制失败:', err))
}

function UpdateFavoriteRecord() {
  const history = getHistory()
  options.value = history.map(item => ({
    label: item,
    key: item
  }))
}

function onHover() {
  UpdateFavoriteRecord()
}
</script>


<!-- 全局样式：覆盖 n-dropdown teleport 到 body 的弹层 -->
<style>
/* 默认亮色主题初始值 */
:root {
  --dropdown-bg: #fffffe;
  --dropdown-bg2: #f0eef8;
  --dropdown-text: #272343;
  --collect-text: #272343;
}

.n-dropdown-menu {
  background: linear-gradient(135deg, var(--dropdown-bg) 0%, var(--dropdown-bg2) 100%) !important;
  border: 1px solid #ff8e3c !important;
  border-radius: 12px !important;
  box-shadow: 0 0 18px rgba(217, 55, 110, 0.45), 0 8px 24px rgba(0, 0, 0, 0.2) !important;
  overflow: hidden !important;
  padding: 6px !important;
  min-width: 160px !important;
}

.n-dropdown-option-body {
  color: var(--dropdown-text) !important;
  font-size: 13px !important;
  border-radius: 8px !important;
}

.n-dropdown-option-body:hover,
.n-dropdown-option--pending .n-dropdown-option-body {
  background: linear-gradient(90deg, rgba(255,142,60,0.25), rgba(217,55,110,0.25)) !important;
  color: #ff8e3c !important;
}

.n-dropdown-divider {
  background-color: rgba(255, 142, 60, 0.3) !important;
}
</style>

<style scoped>
.HeadInfo{
  gap: 8px 28px !important;
  margin-top: 1%;
  margin-left: 1%;
  justify-content: space-between;
  align-items: center;
  width: 98%;
}

:deep(.n-button) {
  border: none !important;
  background: transparent !important;
}

:deep(.n-button:hover) {
  background: transparent !important;
  color: inherit !important;
}

.Collect{
  border: 2px solid #ff8e3c !important;
  border-radius: 30px !important;
  background: transparent !important;
  box-shadow: 0 0 10px #d9376e !important;
}

.Collect:hover {
  background: transparent !important;
  color: inherit !important;
  border-color: #ff8e3c !important;
  box-shadow: 0 0 10px #d9376e !important;
}

/* 弹窗样式美化 */
:deep(.payment-modal-wrapper .n-card) {
  border-radius: 24px !important;
  overflow: hidden;
  background: linear-gradient(135deg, #fff 0%, #f8fafc 100%);
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1), 0 8px 16px rgba(0, 0, 0, 0.06) !important;
  border: 1px solid rgba(255, 255, 255, 0.2);
}

:deep(.payment-modal-wrapper .n-card-header) {
  display: none;
}

.payment-modal {
  padding: 20px;
  text-align: center;
  position: relative;
  overflow: hidden;
}

/* 顶部装饰 */
.modal-decoration {
  position: absolute;
  top: -50px;
  right: -50px;
  display: flex;
  gap: 20px;
  opacity: 0.1;
}

.decoration-circle {
  width: 100px;
  height: 100px;
  border-radius: 50%;
  background: linear-gradient(45deg, #ff8e3c, #d9376e);
  animation: float 3s ease-in-out infinite alternate;
}

.decoration-circle:nth-child(2) {
  animation-delay: 1s;
}

.decoration-circle:nth-child(3) {
  animation-delay: 2s;
}

@keyframes float {
  0% { transform: translateY(0px) rotate(0deg); }
  100% { transform: translateY(-20px) rotate(10deg); }
}

/* 头部样式 */
.payment-header {
  margin-bottom: 32px;
  position: relative;
  z-index: 1;
}

.coffee-icon {
  font-size: 48px;
  margin-bottom: 16px;
  animation: bounce 2s infinite;
}

@keyframes bounce {
  0%, 20%, 53%, 80%, 100% { transform: translateY(0); }
  40%, 43% { transform: translateY(-8px); }
  70% { transform: translateY(-4px); }
}

.payment-header h2 {
  margin: 0 0 12px 0;
  font-size: 28px;
  font-weight: 700;
  background: linear-gradient(135deg, #d9376e, #ff8e3c);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.payment-header p {
  margin: 0;
  font-size: 16px;
  color: #64748b;
  line-height: 1.6;
}

/* 支付方式容器 */
.payment-codes {
  display: flex;
  gap: 24px;
  align-items: center;
  justify-content: center;
  margin-bottom: 32px;
}

/* 支付项目 */
.payment-item {
  flex: 1;
  max-width: 180px;
  padding: 24px 16px;
  background: #fff;
  border-radius: 20px;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.08);
  border: 2px solid transparent;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  position: relative;
  overflow: hidden;
}

.payment-item::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 4px;
  background: linear-gradient(90deg, #ff8e3c, #d9376e);
  transform: scaleX(0);
  transition: transform 0.3s ease;
}

.payment-item:hover {
  transform: translateY(-4px);
  box-shadow: 0 16px 48px rgba(0, 0, 0, 0.12);
  border-color: rgba(255, 142, 60, 0.3);
}

.payment-item:hover::before {
  transform: scaleX(1);
}

.payment-item.wechat:hover {
  border-color: rgba(34, 193, 195, 0.3);
}

.payment-item.alipay:hover {
  border-color: rgba(24, 144, 255, 0.3);
}

/* 支付方式头部 */
.payment-header-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  margin-bottom: 16px;
}

.payment-header-icon .icon {
  font-size: 20px;
}

.payment-header-icon h4 {
  margin: 0;
  font-size: 16px;
  font-weight: 600;
  color: #1e293b;
}

/* 二维码样式 */
.qr-code {
  margin: 16px 0;
  display: flex;
  justify-content: center;
}

.qr-placeholder {
  width: 120px;
  height: 120px;
  background: linear-gradient(135deg, #f1f5f9 0%, #e2e8f0 100%);
  border-radius: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 2px dashed #cbd5e1;
  transition: all 0.3s ease;
}

.qr-placeholder:hover {
  border-color: #ff8e3c;
  background: linear-gradient(135deg, #fef7ed 0%, #fed7aa 100%);
}

.qr-inner {
  text-align: center;
}

.qr-inner span {
  font-size: 32px;
  display: block;
  margin-bottom: 8px;
}

.qr-inner p {
  margin: 0;
  font-size: 12px;
  color: #64748b;
}

/* 如果有真实图片时的样式 */
.qr-code img {
  width: 120px;
  height: 120px;
  border-radius: 16px;
  border: 2px solid #e2e8f0;
  transition: all 0.3s ease;
}

.qr-code img:hover {
  border-color: #ff8e3c;
  transform: scale(1.05);
}

/* 支付提示 */
.payment-tip {
  margin: 12px 0 0 0;
  font-size: 12px;
  color: #94a3b8;
  font-weight: 500;
}

/* 分隔符 */
.payment-divider {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 40px;
  height: 40px;
  background: linear-gradient(135deg, #ff8e3c, #d9376e);
  color: white;
  border-radius: 50%;
  font-size: 14px;
  font-weight: 600;
  box-shadow: 0 4px 16px rgba(255, 142, 60, 0.3);
  flex-shrink: 0;
}

/* 底部样式 */
.payment-footer {
  border-top: 1px solid #f1f5f9;
  padding-top: 24px;
  text-align: center;
}

.thank-message {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  margin-bottom: 20px;
  font-size: 14px;
  color: #64748b;
}

.thank-message .heart {
  font-size: 18px;
  animation: heartbeat 1.5s infinite;
}

@keyframes heartbeat {
  0%, 50%, 100% { transform: scale(1); }
  25%, 75% { transform: scale(1.1); }
}

/* 关闭按钮 */
.close-btn {
  background: linear-gradient(135deg, #ff8e3c, #d9376e) !important;
  border: none !important;
  padding: 12px 32px !important;
  font-weight: 600 !important;
  font-size: 16px !important;
  transition: all 0.3s ease !important;
  box-shadow: 0 4px 16px rgba(255, 142, 60, 0.3) !important;
}

:deep(.close-btn:hover) {
  transform: translateY(-2px) !important;
  box-shadow: 0 8px 24px rgba(255, 142, 60, 0.4) !important;
}

:deep(.close-btn:active) {
  transform: translateY(0) !important;
}

/* 响应式设计 */
@media (max-width: 480px) {
  .payment-codes {
    flex-direction: column;
    gap: 16px;
  }

  .payment-divider {
    transform: rotate(90deg);
  }

  .payment-item {
    max-width: 100%;
  }

  :deep(.payment-modal-wrapper .n-card) {
    margin: 16px;
    width: calc(100vw - 32px) !important;
  }
}
</style>