const HISTORY_KEY = 'codenamex-history'

// 读取历史记录
function getHistory(){
  const raw = localStorage.getItem(HISTORY_KEY)
  return raw ? JSON.parse(raw) : []
}

// 添加一条记录
function addHistory(result) {
  let history = getHistory()

  // 去重（如果已存在）
  history = history.filter(item => item !== result)

  // 添加到最前面
  history.unshift(result)

  // 限制最大长度
  history = history.slice(0, 30)

  // 存入 localStorage
  localStorage.setItem(HISTORY_KEY, JSON.stringify(history))
  window.dispatchEvent(new Event('codenamex-history-changed'))
}

// 清空记录
function clearHistory() {
  localStorage.removeItem(HISTORY_KEY)
  window.dispatchEvent(new Event('codenamex-history-changed'))
}

export { getHistory, addHistory, clearHistory }