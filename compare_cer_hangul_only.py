import re
import jiwer

# ✅ 자막 파일에서 한글 음절만 추출
def extract_hangul_text(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    # 타임코드 및 자막 번호 제거
    content = re.sub(r"\d+\n\d{2}:\d{2}:\d{2}[.,]\d{3} --> .*?\n", "", content)
    content = re.sub(r"\d{2}:\d{2}:\d{2}[.,]\d{3} --> .*?\n", "", content)
    content = re.sub(r"\n+", " ", content)
    # 한글만 추출
    hangul_only = re.sub(r"[^가-힣]", "", content)
    return hangul_only

# ✅ 각 자막 파일에서 한글 텍스트 추출
ref_text = extract_hangul_text("dong_375.vtt")                 # 정답
whisper_text = extract_hangul_text("dong_375_whisper.srt")     # Whisper 결과
gpt_text = extract_hangul_text("dong_375_cleaned.srt")         # GPT 후보정 결과

# ✅ CER 계산
cer_whisper = jiwer.cer(ref_text, whisper_text)
cer_gpt = jiwer.cer(ref_text, gpt_text)

# ✅ 결과 출력
print(f"📢 Whisper vs 정답 CER: {cer_whisper:.4f}")
print(f"🤖 GPT 후보정 vs 정답 CER: {cer_gpt:.4f}")
