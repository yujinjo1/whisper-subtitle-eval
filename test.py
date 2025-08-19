import re
import requests

# ✅ SRT 파일을 블록 단위로 파싱
def parse_srt_blocks(srt_path):
    with open(srt_path, "r", encoding="utf-8") as f:
        content = f.read().strip()

    blocks = content.split("\n\n")
    parsed = []
    for block in blocks:
        lines = block.strip().split("\n")
        if len(lines) >= 3:
            index = lines[0]
            timestamp = lines[1]
            text = " ".join(lines[2:])
            parsed.append((index, timestamp, text))
    return parsed

# ✅ 내부 API 호출 함수
def send_to_internal_api(text):
    API_URL = "http://10.10.110.209:8001/api/call"
    headers = {"Content-Type": "application/json"}

    # 📌 프롬프트 문장: 의미는 바꾸지 말고 문장 흐름만 자연스럽게
    prompt = f"다음 자막 문장을 문맥에 맞게 수정해주세요. 맞춤법과 띄어쓰기 위주로 고쳐주시고, 의미는 바꾸지 마세요.고유명사, 존칭, 어투를 임의로 바꾸지 마세요.\n입력: {text}\n출력:"
    payload = {"message": prompt}

    try:
        response = requests.post(API_URL, json=payload, headers=headers, timeout=10)
        if response.status_code == 200:
            return response.json().get("response", "").strip()
        else:
            print(f"⚠️ 서버 응답 오류 ({response.status_code}): {response.text}")
            return text  # 실패 시 원문 유지
    except requests.exceptions.Timeout:
        print("⏰ 요청 시간 초과! 원문으로 대체")
        return text
    except requests.exceptions.ConnectionError:
        print("❌ 서버 연결 실패! 원문으로 대체")
        return text

# ✅ SRT 형식으로 저장
def save_cleaned_srt(blocks, output_path):
    with open(output_path, "w", encoding="utf-8") as f:
        for index, timestamp, text in blocks:
            f.write(f"{index}\n{timestamp}\n{text}\n\n")

# ✅ 실행
if __name__ == "__main__":
    print("📥 SRT 자막 불러오는 중...")
    srt_blocks = parse_srt_blocks("dong_375_whisper.srt")

    print("✨ 각 블록을 내부 API로 정제 중...")
    cleaned_blocks = []
    for i, (index, timestamp, text) in enumerate(srt_blocks, start=1):
        print(f"▶️ 블록 {index} 처리 중...")
        cleaned_text = send_to_internal_api(text)
        cleaned_blocks.append((index, timestamp, cleaned_text))

    print("📄 SRT 파일로 저장 중...")
    save_cleaned_srt(cleaned_blocks, "dong_375_cleaned.srt")

    print("✅ 완료! 결과 파일: dong_375_cleaned.srt")
