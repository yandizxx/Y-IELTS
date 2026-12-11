# Y-IELTS v24 · Local-First IELTS Vocabulary Terminal

个人自用、纯本地优先的雅思词汇记忆应用（单文件零构建，内置 FSRS v5 调度、三阶渐进回忆、英音 Studio Kore 音频与 Claude Code 风格点阵启动终端）。

## 目录结构

- `index.html` / `y_ielts.html`：完整单文件应用（已内嵌 6 条 Studio UK `en-GB-Kore` 示范音频，双击即可离线运行，也可直接托管至 GitHub Pages / Vercel / Cloudflare Pages）。
- `audio_pack/`：6 条示范词与例句的独立 MP3 音频（可用于测试本地 `AudioVault` 音频库批量导入）。
- `scripts/generate_uk_audio.py`：本地离线批量生成英音（`en-GB-SoniaNeural` / `en-GB-RyanNeural`）词条与例句双轨 MP3 的 Python 脚本。

## 快速上手

1. **桌面端**：直接用 Chrome / Safari / Edge 打开 `index.html`，或运行 `python3 -m http.server 8080` 后访问 `http://localhost:8080`。
2. **iPad / iPhone**：部署到任意 HTTPS 静态托管后用 Safari 打开，点击「分享 → 添加到主屏幕」即可获得类原生全屏体验。
3. **常用 CLI 命令**（按 `/` 或点击底部 `❯` 唤起，支持 `Tab` 补全与 `↑/↓` 历史）：
   - `boot` / `boot --slow`：重播 21×21 点阵徽标 + 63×11 点阵字标启动终端
   - `add <word>`：快速录入新词并尝试补全音标与释义
   - `accent uk` / `accent us`：切换英/美音标与发音
   - `speed 0.75` / `speed 1.0` / `speed 1.15`：切换雅思听力语速
   - `zen`：切换暗房沉浸模式（`ESC` 退出）
   - `drill`：专项回炉错词与星标词
   - `export md` / `fsrs --smooth`：导出错词 Markdown / 一键平滑积压词
