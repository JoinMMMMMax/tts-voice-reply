#!/usr/bin/env python3
"""
MimikaStudio 配置检测脚本
检查所有前置条件是否满足
"""

import subprocess
import json
import os

MIMIKA_API = "http://127.0.0.1:7693"

def check_api():
    """检查 API 是否可访问"""
    import urllib.request
    try:
        response = urllib.request.urlopen(f"{MIMIKA_API}/api/health", timeout=5)
        return True, "MimikaStudio 正在运行"
    except Exception as e:
        return False, f"无法连接: {e}"

def check_models():
    """检查模型是否已下载"""
    import urllib.request
    try:
        response = urllib.request.urlopen(f"{MIMIKA_API}/api/models/status", timeout=10)
        data = json.loads(response.read())
        
        qwen3_base = False
        qwen3_custom = False
        
        for m in data.get("models", []):
            if "Qwen3-TTS" in m.get("name", "") and m.get("downloaded"):
                if "Base" in m.get("name", ""):
                    qwen3_base = True
                if "CustomVoice" in m.get("name", ""):
                    qwen3_custom = True
        
        if qwen3_base and qwen3_custom:
            return True, "Qwen3-TTS 模型已下载"
        elif qwen3_base:
            return True, "Qwen3-TTS Base 已下载，需要下载 CustomVoice"
        else:
            return False, "Qwen3-TTS 模型未下载，请在软件界面下载"
    except Exception as e:
        return False, f"无法获取模型状态: {e}"

def check_voices():
    """检查是否有克隆的声音"""
    import urllib.request
    try:
        response = urllib.request.urlopen(f"{MIMIKA_API}/api/voice-prompts", timeout=10)
        data = json.loads(response.read())
        voices = data.get("voices", [])
        if voices:
            names = [v.get("name") for v in voices]
            return True, f"已有声音: {', '.join(names)}"
        else:
            return False, "还没有克隆的声音"
    except Exception as e:
        return False, f"无法获取声音列表: {e}"

def check_ffmpeg():
    """检查 ffmpeg 是否安装"""
    try:
        result = subprocess.run(["which", "ffmpeg"], capture_output=True, timeout=5)
        if result.returncode == 0:
            return True, "ffmpeg 已安装"
        else:
            return False, "ffmpeg 未安装 (运行: brew install ffmpeg)"
    except Exception:
        return False, "ffmpeg 未安装"

def main():
    print("=" * 50)
    print("MimikaStudio 配置检测")
    print("=" * 50)
    
    checks = [
        ("API 服务", check_api),
        ("AI 模型", check_models),
        ("克隆声音", check_voices),
        ("ffmpeg", check_ffmpeg),
    ]
    
    all_passed = True
    
    for name, check_fn in checks:
        ok, msg = check_fn()
        status = "✅" if ok else "❌"
        print(f"{status} {name}: {msg}")
        if not ok:
            all_passed = False
    
    print("=" * 50)
    
    if all_passed:
        print("🎉 所有配置已完成，可以开始使用语音回复！")
    else:
        print("⚠️  请完成上述配置后再使用")
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    import sys
    sys.exit(main())