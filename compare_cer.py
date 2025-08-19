import re
from jiwer import cer
from pathlib import Path

# ✅ .vtt 파일에서 텍스트만 추출
def extract_text_from_vtt(vtt_path):
    with open(vtt_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    # 타임라인과 메타데이터 제외
    text_lines = []
    for line in lines:
        line = line.strip()
        if "-->" in line or line.startswith("WEBVTT") or line == "":
            continue
        text_lines.append(line)
    return " ".join(text_lines)

# ✅ .srt 파일에서 텍스트만 추출
def extract_text_from_srt(srt_path):
    with open(srt_path, "r", encoding="utf-8") as f:
        content = f.read()

    blocks = content.strip().split("\n\n")
    lines = []
    for block in blocks:
        parts = block.strip().split("\n")
        if len(parts) >= 3:
            lines.append(" ".join(parts[2:]))
    return " ".join(lines)

# ✅ 텍스트 정제 (CER 비교를 위해)
def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)  # 특수문자 제거
    text = re.sub(r"\s+", "", text)      # 공백 제거
    return text

# ✅ 전체 비교 수행
def compare_all():
    ref = clean_text(extract_text_from_vtt("dong_375.vtt"))
    whisper = clean_text(extract_text_from_srt("dong_375_whisper.srt"))
    gpt = clean_text(extract_text_from_srt("dong_375_cleaned.srt"))

    cer_whisper = cer(ref, whisper)
    cer_gpt = cer(ref, gpt)

    print("🎯 CER 비교 결과")
    print(f"🟡 Whisper CER: {cer_whisper:.4f}")
    print(f"🟢 GPT 후보정 CER: {cer_gpt:.4f}")

if __name__ == "__main__":
    compare_all()
