# 🎙️ TTS Voice Reply - 实时语音回复技能

让 AI 用真实人声与你对话！基于 MimikaStudio 的流式 TTS 技术，支持语音克隆和实时语音生成。

![Python](https://img.shields.io/badge/Python-3.11+-blue)
![macOS](https://img.shields.io/badge/Platform-macOS-lightgrey)
![OpenClaw](https://img.shields.io/badge/For-OpenClaw-green)

---

## ✨ 功能特点

- 🎯 **实时流式语音生成** - 边生成边播放，无需等待完整音频
- 🗣️ **语音克隆** - 用你自己的声音或任何参考音频生成语音
- 🌐 **多语言支持** - 中文、英文、日语、韩语等
- 🔄 **预设声音** - 内置多种风格的预设声音 (Ryan, Vivian, Serena 等)
- 📱 **完美集成 OpenClaw** - 无缝对接飞书、Telegram 等平台

---

## 🚀 快速开始

### 前置条件

1. **安装 MimikaStudio**
   - 下载地址: [GitHub Releases](https://github.com/mimika-ai/mimikastudio/releases)
   - 安装后打开应用（保持后台运行）

2. **下载 AI 模型**
   - 打开 MimikaStudio → Models 页面
   - 下载 `Qwen3-TTS (Base)` 和 `Qwen3-TTS (CustomVoice)`

3. **克隆你的声音**（可选）
   - 准备一段 30秒-2分钟的参考音频
   - 在软件中上传并保存

4. **安装 ffmpeg**
   ```bash
   brew install ffmpeg
   ```

### 配置检测

首次使用前，运行配置检测脚本：

```bash
python3 check_config.py
```

---

## 📖 使用方法

### 命令行使用

```bash
# 使用克隆的声音
python3 tts_voice.py "你好呀！" danyichun

# 使用预设声音
python3 tts_voice.py "Hello world" ryan --mode custom
```

### OpenClaw 集成

1. 将此 skill 复制到 `~/.openclaw/skills/tts-voice-reply/`
2. 当用户请求语音回复时，使用 `tts_voice.py` 生成音频
3. 使用 OpenClaw 的 `message` 工具发送音频文件

---

## 🎵 示例

**输入**: "今天天气真好呀！"

**输出**: (单依纯声音) "今天天气真好呀！"

---

## 🔧 配置选项

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `--voice` | danyichun | 声音名称 |
| `--mode` | clone | clone(克隆) 或 custom(预设) |
| `--output` | ~/.openclaw/workspace/ | 输出目录 |

---

## ⚠️ 注意事项

- **仅在 OpenClaw 3.13 版本测试过**，新版本可能不兼容
- 需要 MimikaStudio 保持运行状态
- 首次生成可能需要加载模型，等待时间稍长

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

---

## 📄 许可证

MIT License