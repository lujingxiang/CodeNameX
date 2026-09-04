# CodeNameX

**把中文想法，变成清晰易用的英文变量名。**

CodeNameX 是一个基于 **Vue 3 + Flask** 的变量命名工具。输入中文描述，即可获得英文翻译及七种命名格式，支持点击复制、收藏常用名称和亮暗主题切换。

[界面与功能](#界面与功能) · [本地启动](#本地启动) · [技术栈](#技术栈) · [项目结构](#项目结构) · [接口说明](#接口说明)

## 界面与功能

### 首页：从一句中文开始

输入需要命名的内容，例如“用户列表”，按 **Enter** 或点击搜索图标开始翻译。按 **Ctrl** 可以快速定位输入框；左上角提供作者支持、主题切换与收藏入口。

![CodeNameX 首界面：顶部工具按钮、品牌标题和中文输入框](figure/index.png)

### 翻译结果：一次生成七种命名格式

翻译完成后，结果以“命名法 / 变量名”两列展示。**点击右侧变量名复制，点击左侧命名法收藏对应结果。**

![翻译结果界面：将用户列表转换为多种英文变量命名格式](figure/translated_result.png)

以英文翻译 `user list` 为例：

| 命名格式 | 生成示例 |
| --- | --- |
| 小驼峰 · camelCase | `userList` |
| 大驼峰 · PascalCase | `UserList` |
| 下划线 · snake_case | `user_list` |
| 全大写蛇形 · SCREAMING_SNAKE_CASE | `USER_LIST` |
| 短横线连接 · kebab-case | `user-list` |
| 匈牙利命名法 · HungarianNotation | `strUserList` |
| 标题风格 · Train-Case | `User-List` |

> 当前匈牙利命名法固定使用 `str` 前缀。生成结果是命名参考，使用时仍需根据编程语言和项目规范调整，例如 JavaScript、Python 的变量名不能直接使用短横线。

### 收藏列表：常用名称，随取随用

点击左上角“收藏”展开列表，再点击条目即可复制。收藏数量实时显示，复制成功后提供状态反馈；支持 **Esc** 关闭面板。

![收藏列表：展示已收藏的变量名、收藏数量和复制入口](figure/Collect_list.png)

- 最多保留 **30 条**记录，最新收藏排在最前。
- 重复收藏同一名称会移到列表顶部，不会重复添加。
- 空列表会显示操作指引。
- 当前使用浏览器 `localStorage` 存储，但应用在页面初始化时会清空记录，因此**刷新或重新打开页面后收藏会清空**，尚不支持长期保存或跨设备同步。

### 暗色主题：切换阅读氛围

点击左上角“亮色 / 暗色”按钮，即可切换页面背景与标题颜色；顶部工具按钮和收藏面板同步切换配色。

![暗色主题：深色背景下的变量翻译结果界面](figure/dark_theme.png)

页面底部还显示累计访问次数。计数由后端 JSON 文件保存，每次页面加载会请求增加一次，并非独立访客数。

## 本地启动

项目采用前后端分离架构，**需要两个终端分别运行**。以下命令均从项目根目录开始执行。

### 环境准备

- 安装 Node.js 与 npm，用于安装依赖及运行 Vue CLI。
- 安装 Python 3 与 pip，用于运行 Flask 后端。
- 保持网络连接，后端需要访问外部翻译服务。

当前翻译与访问统计流程不需要单独启动 MySQL、Redis 等数据库服务。

### 终端一：启动后端

```powershell
cd backend

# 首次运行时安装依赖；已安装可跳过
python -m pip install flask flask-cors requests

# 启动 Flask 开发服务
python run.py
```

后端地址：**http://localhost:5000**。

请在 `backend` 目录下启动，访问计数文件 `visit_count.json` 按当前工作目录读写。若使用虚拟环境，请先激活已有环境，再执行安装和启动命令。

### 终端二：启动前端

```powershell
cd frontend

# 首次运行时安装依赖；已安装可跳过
npm install

# 启动 Vue 开发服务
npm run serve
```

打开终端显示的 Local 地址，通常为 **http://localhost:8080**。如果端口被占用，以终端实际输出为准。

使用期间保持两个终端运行；停止服务时，在各自终端按 **Ctrl+C**。

### 前后端连接配置

前端在 `frontend/src/main.js` 中统一配置后端地址：

```javascript
axios.defaults.baseURL = 'http://localhost:5000';
```

页面通过 `/api/translate` 和 `/api/visit-count` 等相对接口路径发起请求，后端使用 Flask-CORS 处理跨域。

若从其他设备访问，需将上述地址改为该设备可访问的后端主机地址；浏览器中的 `localhost` 始终指向浏览器所在的设备。

### 翻译服务配置

后端目前使用 Disroot 提供的 LibreTranslate 公共接口，默认请求地址为：

```text
https://translate.disroot.org/translate
```

当前调用不携带 API Key。公共服务的可用性与限流规则由提供方决定，不保证永久可用或无限额度。输入文本会发送给该服务进行中文到英文的翻译。

如需换成自建或其他兼容的、无需 API Key 的 LibreTranslate 服务，可在启动前设置环境变量（PowerShell）：

```powershell
$env:LIBRETRANSLATE_URL = 'http://127.0.0.1:5001/translate'
python run.py
```

该示例要求另有 LibreTranslate 服务运行在 `5001` 端口，设置变量本身不会启动翻译服务。配置读取于后端启动时，修改后需重启后端。

## 技术栈

| 部分 | 技术 | 用途 |
| --- | --- | --- |
| 页面 | Vue 3、Vue CLI 5 | 组件化界面与开发构建 |
| 组件与图标 | Naive UI、Ionicons 5 | 输入框、弹层、图标等交互元素 |
| HTTP 请求 | Axios | 前端调用后端接口 |
| 后端服务 | Python、Flask、Flask-CORS | 路由、JSON 响应与跨域处理 |
| 翻译调用 | Requests、LibreTranslate | 中文翻译为英文 |
| 数据保存 | localStorage、JSON 文件 | 收藏记录与访问计数 |

## 项目结构

```text
CodeNameX/
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── CodeNameX-HeadInfo.vue  # 顶部工具栏与作者支持弹窗
│   │   │   ├── CodeNameX-Title.vue     # 品牌标题
│   │   │   ├── CodeNameX-Search.vue    # 搜索、结果展示、复制与收藏
│   │   │   └── FavoritesMenu.vue      # 收藏按钮与下拉面板
│   │   ├── styles/header-actions.css  # 顶部按钮共用样式
│   │   ├── util/userHistory.js        # 收藏存取与数量更新通知
│   │   ├── App.vue                    # 页面布局与访问统计
│   │   └── main.js                    # 应用入口、Axios 配置
│   ├── package.json
│   └── vue.config.js
├── backend/
│   ├── app/
│   │   ├── api/translate_api.py       # 翻译接口
│   │   ├── api/accessCount_api.py     # 访问计数接口
│   │   ├── logic/translator.py        # 外部翻译调用与命名格式转换
│   │   └── __init__.py                # Flask 应用初始化
│   ├── run.py                        # 后端启动入口
│   └── visit_count.json              # 访问计数
├── figure/                           # README 界面截图
│   ├── index.png
│   ├── translated_result.png
│   ├── Collect_list.png
│   └── dark_theme.png
└── README.md
```

上方列出主要运行文件，未展开备份文件与其他辅助目录。

## 接口说明

默认地址为 `http://localhost:5000`。

| 方法 | 路径 | 作用 |
| --- | --- | --- |
| POST | `/api/translate` | 翻译文本，返回英文与七种命名格式 |
| GET | `/api/visit-count` | 获取累计访问次数 |
| POST | `/api/visit-count` | 将访问次数加一并返回新值 |

### 翻译请求

请求头：`Content-Type: application/json`。

```json
{
  "text": "用户列表"
}
```

成功响应示例（实际译文由翻译服务决定）：

```json
{
  "translated_text": "User list",
  "variable_formats": {
    "camelCase": "userList",
    "PascalCase": "UserList",
    "snake_case": "user_list",
    "SCREAMING_SNAKE_CASE": "USER_LIST",
    "kebab-case": "user-list",
    "HungarianNotation": "strUserList",
    "Train-Case": "User-List"
  }
}
```

输入无效时返回 HTTP `400`；上游请求失败、超时或返回无效结果时返回 HTTP `502`，响应包含 `error` 字段。当前前端的翻译失败信息主要输出到浏览器控制台。

## 开发命令与常见问题

在 `frontend` 目录执行：

| 命令 | 作用 |
| --- | --- |
| `npm run serve` | 启动开发服务器，支持热更新 |
| `npm run build` | 构建前端，输出至 `frontend/dist` |
| `npm run lint` | 检查并尝试修复代码规范问题 |

**页面打开了，但翻译没有结果？** 先确认后端在 `5000` 端口运行，再查看浏览器 Network 面板和后端日志。外部翻译服务不可用时，后端会返回 `502`；前端页面能打开不代表外部翻译服务一定可用。

**后端根地址返回 404？** 这是正常现象：后端没有首页路由。请通过前端地址使用应用，或访问 `/api/visit-count` 检查后端响应。

**提示缺少 `flask_cors`？** 使用启动后端的同一个 Python 环境执行 `python -m pip install flask-cors`。

**可以直接部署上线吗？** 当前 `run.py` 启用了 Flask 调试模式，适合本地开发。正式部署需另行配置生产 WSGI 服务、前端静态资源托管及后端地址；访问计数的 JSON 文件实现也不适合高并发写入。

---

由 **小陆同学** 开发。欢迎通过 Issue 反馈问题，或通过 Pull Request 改进项目。
