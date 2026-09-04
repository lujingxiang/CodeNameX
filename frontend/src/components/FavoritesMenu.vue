<template>
  <n-popover v-model:show="open" trigger="click" placement="bottom-start" :show-arrow="false" raw style="background: transparent; box-shadow: none" @update:show="refresh">
    <template #trigger>
      <button ref="trigger" type="button" class="header-action favorites-trigger" :class="{ 'is-open': open }" :aria-expanded="open" aria-controls="favorites-panel" @mouseenter="refresh" @keydown.esc="close">
        <StarOutline class="star-icon" aria-hidden="true" />
        <span>收藏</span>
        <span class="favorites-count">{{ items.length }}</span>
        <ChevronDownOutline class="chevron" aria-hidden="true" />
      </button>
    </template>
    <section id="favorites-panel" class="favorites-panel" aria-label="收藏的变量名" @keydown.esc.stop="close">
      <header class="favorites-header">
        <div><strong>我的收藏</strong><p>常用变量名，随取随用</p></div>
        <span class="total">{{ items.length }} / 30</span>
      </header>
      <ul v-if="items.length" class="favorites-list">
        <li v-for="item in items" :key="item">
          <button type="button" class="favorite-row" :class="{ copied: copied === item }" :aria-label="`复制 ${item}`" @click="copy(item)">
            <code>{{ item }}</code>
            <span class="copy-action"><component :is="copied === item ? CheckmarkOutline : CopyOutline" aria-hidden="true" /><span>{{ copied === item ? '已复制' : '复制' }}</span></span>
          </button>
        </li>
      </ul>
      <div v-else class="favorites-empty">
        <StarOutline aria-hidden="true" />
        <strong>还没有收藏</strong>
        <p>翻译后，点击结果左侧的命名法<br>即可收藏对应变量名</p>
      </div>
      <footer class="favorites-footer" role="status" aria-live="polite">{{ feedback || '点击变量名复制 · 最多保留 30 条' }}</footer>
    </section>
  </n-popover>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import { NPopover } from 'naive-ui'
import { StarOutline, ChevronDownOutline, CopyOutline, CheckmarkOutline } from '@vicons/ionicons5'
import { getHistory } from '@/util/userHistory'

const open = ref(false)
const trigger = ref(null)
const items = ref([])
const copied = ref('')
const feedback = ref('')
let feedbackTimer

function refresh() { items.value = getHistory() }
function close() { open.value = false; trigger.value?.focus() }

async function copy(text) {
  clearTimeout(feedbackTimer)
  try {
    if (navigator.clipboard && window.isSecureContext) {
      await navigator.clipboard.writeText(text)
    } else {
      const previousFocus = document.activeElement
      const input = document.createElement('textarea')
      input.value = text
      input.style.cssText = 'position:fixed;left:-9999px;top:0'
      document.body.appendChild(input)
      try {
        input.select()
        if (!document.execCommand('copy')) throw new Error('Copy failed')
      } finally {
        input.remove()
        previousFocus?.focus()
      }
    }
    copied.value = text
    feedback.value = '已复制到剪贴板'
  } catch {
    copied.value = ''
    feedback.value = '复制失败，请重试'
  }
  feedbackTimer = setTimeout(() => { copied.value = ''; feedback.value = '' }, 2000)
}

onMounted(() => {
  refresh()
  window.addEventListener('codenamex-history-changed', refresh)
  window.addEventListener('storage', refresh)
})
onUnmounted(() => {
  clearTimeout(feedbackTimer)
  window.removeEventListener('codenamex-history-changed', refresh)
  window.removeEventListener('storage', refresh)
})
</script>

<style scoped>
.favorites-trigger, .favorites-panel {
  --favorite-accent: #ba571b;
  --favorite-tint: #fff3e8;
  --favorite-border: #edddd0;
  --favorite-muted: #777080;
  color: var(--dropdown-text, #272343);
  font-family: inherit;
}
.favorites-trigger svg { width: 16px; height: 16px; }
.star-icon { color: var(--favorite-accent); }
.favorites-count { min-width: 19px; padding: 1px 4px; box-sizing: border-box; border-radius: 5px; background: var(--favorite-tint); color: var(--favorite-accent); font: 11px/18px monospace; }
.chevron { color: var(--favorite-muted); transition: transform 160ms; }
.is-open .chevron { transform: rotate(180deg); }
.favorites-panel { width: min(340px, calc(100vw - 24px)); border: 1px solid var(--favorite-border); border-radius: 16px; background: var(--dropdown-bg, #fffffe); box-shadow: 0 16px 48px #2723431a, 0 3px 10px #27234308; overflow: hidden; text-align: left; }
.favorites-header { display: flex; align-items: center; justify-content: space-between; gap: 16px; padding: 20px 20px 16px; }
.favorites-header strong { font-size: 15px; font-weight: 600; }
.favorites-header p { margin: 5px 0 0; color: var(--favorite-muted); font-size: 12px; }
.total { color: var(--favorite-muted); font: 11px monospace; white-space: nowrap; }
.favorites-list { list-style: none; margin: 0; padding: 0 8px 8px; max-height: min(320px, 50vh); overflow-y: auto; scrollbar-width: thin; }
.favorite-row { width: 100%; display: flex; align-items: center; justify-content: space-between; gap: 14px; padding: 13px 12px; border: 0; border-radius: 9px; background: transparent; color: inherit; text-align: left; cursor: pointer; transition: background 140ms; }
.favorite-row:hover, .favorite-row.copied { background: var(--favorite-tint); }
.favorite-row code { font-family: Consolas, 'SFMono-Regular', monospace; font-size: 13px; line-height: 1.6; overflow-wrap: anywhere; min-width: 0; }
.copy-action { display: flex; align-items: center; gap: 5px; color: var(--favorite-muted); flex-shrink: 0; font-size: 11px; }
.copy-action svg { width: 14px; height: 14px; }
.favorite-row:hover .copy-action, .copied .copy-action { color: var(--favorite-accent); }
.favorites-footer { min-height: 18px; padding: 12px 20px; border-top: 1px solid var(--favorite-border); color: var(--favorite-muted); font-size: 11px; line-height: 18px; }
.favorites-empty { padding: 24px 20px 32px; display: flex; flex-direction: column; align-items: center; text-align: center; }
.favorites-empty svg { width: 28px; height: 28px; padding: 12px; margin-bottom: 14px; border-radius: 16px; background: var(--favorite-tint); color: var(--favorite-accent); }
.favorites-empty strong { font-size: 14px; font-weight: 500; }
.favorites-empty p { color: var(--favorite-muted); margin: 8px 0 0; font-size: 12px; line-height: 1.9; }
button:focus-visible { outline: 2px solid #ff8e3c; outline-offset: -2px; }
:global(html[data-theme='dark'] .favorites-trigger), :global(html[data-theme='dark'] .favorites-panel) { --favorite-accent: #ffad73; --favorite-tint: #3b3042; --favorite-border: #514459; --favorite-muted: #bbb3c8; }
@media (prefers-reduced-motion: reduce) { .favorites-trigger, .chevron, .favorite-row { transition: none; } }
</style>
