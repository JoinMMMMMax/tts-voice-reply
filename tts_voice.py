#!/usr/bin/env python3
"""
TTS Voice Reply - 通过 MimikaStudio 实时流式 TTS 生成语音

用法:
    python3 tts_voice.py "文字内容" [声音名称] [输出路径]

示例:
    python3 tts_voice.py "你好呀！" danyichun
    python3 tts_voice.py "Hello" ryan ~/output.wav
"""

import subprocess
import sys
import urllib.request
import urllib.error
import json
import os
import uuid
import argparse

# 配置
MIMIKA_API = os.environ.get("MIMIKA_API", "http://127.0.0.1:7693")
DEFAULT_VOICE = os.environ.get("DEFAULT_TTS_VOICE", "danyichun")
DEFAULT_MODE = "clone"


def generate_voice(text, voice_name=DEFAULT_VOICE, mode="clone", speaker=None, output_path=None):
    """调用 MimikaStudio 流式 API 生成语音"""
    
    url = f"{MIMIKA_API}/api/qwen3/generate/stream"
    
    data = {
        "text": text,
        "mode": mode,
        "voice_name": voice_name if mode == "clone" else None,
        "speaker": speaker if mode == "custom" else None,
        "language": "Chinese" if mode == "clone" else "Auto",
        "speed": 1.0,
        "streaming_interval": 0.3
    }
    data = {k: v for k, v in data.items() if v is not None}
    
    req = urllib.request.Request(
        url,
        data=json.dumps(data).encode('utf-8'),
        headers={
            'Content-Type': 'application/json',
            'Accept': 'audio/L16; rate=24000; channels=1'
        }
    )
    
    print(f"正在调用 MimikaStudio API...", flush=True)
    
    try:
        response = urllib.request.urlopen(req, timeout=120)
    except urllib.error.HTTPError as e:
        print(f"API 错误: {e.code} - {e.reason}")
        try:
            error_body = e.read().decode('utf-8')
            print(f"错误详情: {error_body}")
        except:
            pass
        return None
    except urllib.error.URLError as e:
        print(f"连接错误: {e.reason}")
        print("提示: 确保 MimikaStudio 正在运行")
        return None
    except Exception as e:
        print(f"未知错误: {e}")
        return None
    
    audio_data = bytearray()
    bytes_received = 0
    
    print("正在接收音频流...", end="", flush=True)
    
    while True:
        chunk = response.read(4096)
        if not chunk:
            break
        audio_data.extend(chunk)
        bytes_received += len(chunk)
        print(".", end="", flush=True)
    
    print(f" 完成! ({bytes_received} bytes)")
    
    if bytes_received == 0:
        print("错误: 没有收到音频数据")
        return None
    
    # 确定输出路径
    if output_path is None:
        output_dir = os.path.expanduser("~/.openclaw/workspace")
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, f"voice_reply_{uuid.uuid4().hex[:8]}.wav")
    
    # 转换为 WAV
    print("正在转换为 WAV...", end="", flush=True)
    
    try:
        result = subprocess.run(
            ['ffmpeg', '-y', '-f', 's16le', '-ar', '24000', '-ac', '1', '-i', 'pipe:0', output_path],
            input=audio_data,
            capture_output=True,
            timeout=30
        )
        
        if result.returncode != 0:
            print(f"ffmpeg 转换失败!")
            print(f"错误: {result.stderr.decode('utf-8', errors='ignore')}")
            return None
            
    except FileNotFoundError:
        print("错误: ffmpeg 未安装")
        print("提示: brew install ffmpeg")
        return None
    except subprocess.TimeoutExpired:
        print("错误: ffmpeg 转换超时")
        return None
    except Exception as e:
        print(f"转换错误: {e}")
        return None
    
    print(" 完成!")
    print(f"已保存到: {output_path}")
    return output_path


def main():
    parser = argparse.ArgumentParser(description="TTS Voice Reply - 实时语音生成")
    parser.add_argument("text", nargs="?", help="要转语音的文字")
    parser.add_argument("voice", nargs="?", default=DEFAULT_VOICE, help="声音名称 (默认: danyichun)")
    parser.add_argument("-o", "--output", help="输出文件路径")
    parser.add_argument("--mode", default="clone", choices=["clone", "custom"], help="模式: clone 或 custom")
    parser.add_argument("--speaker", help="custom 模式下的预设声音")
    
    args = parser.parse_args()
    
    if not args.text:
        parser.print_help()
        sys.exit(1)
    
    output_file = generate_voice(
        text=args.text,
        voice_name=args.voice,
        mode=args.mode,
        speaker=args.speaker,
        output_path=args.output
    )
    
    if output_file:
        # 输出 JSON 格式供其他工具解析
        print(f"{{\"audio_path\": \"{output_file}\", \"voice\": \"{args.voice}\", \"text\": \"{args.text}\"}}")
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()