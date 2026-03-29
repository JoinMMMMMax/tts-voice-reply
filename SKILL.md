# TTS Voice Reply Skill

用 MimikaStudio 的实时流式 TTS 生成语音并发送给用户。

## 触发条件

当用户希望我用语音回复时自动使用此技能。

---

## ⚠️ 首次使用前必须配置

### 步骤 1: 安装 MimikaStudio

- 下载地址: https://github.com/mimika-ai/mimikastudio (或从官网)
- 安装后打开应用（保持运行状态，后台 API 端口 7693）

### 步骤 2: 检查并下载模型

首次使用需要检查模型是否已下载。如果没有，请告诉用户在 MimikaStudio 的 **Models** 页面下载：

- **Qwen3-TTS (Base)** - 语音克隆基础模型
- **Qwen3-TTS (CustomVoice)** - 自定义声音模型

### 步骤 3: 克隆声音

如果还没有克隆声音，需要：

1. 准备一段参考音频（30秒-2分钟最好）
2. 调用 API 上传声音：
```bash
curl -X POST "http://127.0.0.1:7693/api/voice-prompts" \
  -F "file=@your_voice.wav" \
  -F "name=your_voice_name" \
  -F "transcript=音频的文字内容" \
  -F "gender=female" \
  -F "language=Chinese"
```

### 步骤 4: 安装 ffmpeg

```bash
brew install ffmpeg
```

---

## 自动检测 & 配置（首次使用时执行）

当用户首次请求语音回复时，按以下顺序检查：

### 1. 检查 MimikaStudio 是否运行

```bash
curl -s http://127.0.0.1:7693/api/health
```

如果返回 `{"status":"ok",...` 表示正在运行。

**如果未运行**：提示用户打开 MimikaStudio 应用。

### 2. 检查模型是否已下载

```bash
curl -s http://127.0.0.1:7693/api/models/status
```

查看 Qwen3-TTS 模型是否 `downloaded: true`。

**如果未下载**：提示用户在软件界面下载，或调用下载 API。

### 3. 检查声音是否已克隆

```bash
curl -s http://127.0.0.1:7693/api/voice-prompts | jq '.voices[].name'
```

**如果没有克隆**：帮助用户上传参考音频并克隆。

---

## 配置

- **API 地址**: `http://127.0.0.1:7693`
- **默认声音**: `danyichun` (单依纯)
- **预设声音**: Ryan, Aiden, Vivian, Serena, Uncle_Fu, Dylan, Eric, Ono_Anna, Sohee

---

## 使用方式

### 生成语音

```bash
python3 tts_voice.py "要说的内容" [声音名称]

# 示例
python3 tts_voice.py "你好呀！" danyichun
python3 tts_voice.py "Hello" ryan --mode custom
```

### 在 OpenClaw 中使用

1. 调用 `tts_voice.py` 生成音频
2. 使用 `message` 工具的 `filePath` 发送音频

---

## 故障排除

| 问题 | 解决方法 |
|------|----------|
| API 连接失败 | 确保 MimikaStudio 应用正在运行 |
| 模型未下载 | 在软件界面下载 Qwen3-TTS |
| 声音找不到 | 先克隆声音，参考上面的步骤 3 |
| ffmpeg 未安装 | `brew install ffmpeg` |

---

## 输出

音频文件: `~/.openclaw/workspace/voice_reply_*.wav` (24kHz, 16-bit, mono)