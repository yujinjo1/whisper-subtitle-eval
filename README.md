# Whisper Subtitle Eval 🎬

이 프로젝트는 Whisper 전사 결과(`.srt`)를 **내부 API**로 정제한 뒤,  
정답 자막(`.vtt`)과 비교하여 **CER(Character Error Rate)**를 평가하는 실험 코드입니다.

---

## 🚀 Features

- ✅ `.vtt` / `.srt` 파일 파서 및 텍스트 추출
- ✅ Whisper 전사 결과와 GPT 후보정 결과의 **CER 비교**
- ✅ 한글만 추출하여 더 정밀한 CER 측정
- ✅ 내부 API를 통해 자막 맞춤법/띄어쓰기 정제
- ✅ 정제 결과를 `.srt` 파일로 저장

---

## 📂 Project Structure

whisper-subtitle-eval/
├─ dong_375.vtt # 정답 자막 (reference)
├─ dong_375_whisper.srt # Whisper 전사 결과
├─ dong_375_cleaned.srt # 내부 API로 정제한 결과
├─ compare_cer.py # CER 비교 스크립트 (기본)
├─ compare_cer_hangul.py # CER 비교 스크립트 (한글 전용)
├─ clean_srt.py # 내부 API로 자막 정제
└─ README.md


---

## 🔧 Installation

```bash
uv sync
uv add requests jiwer

🧪 Usage
1) Whisper 자막 정제
uv run python clean_srt.py


입력: dong_375_whisper.srt

출력: dong_375_cleaned.srt

2) CER 비교 (일반 버전)
uv run python compare_cer.py


출력 예시:

🎯 CER 비교 결과
🟡 Whisper CER: 0.2123
🟢 GPT 후보정 CER: 0.1785

3) CER 비교 (한글 전용)
uv run python compare_cer_hangul.py


출력 예시:

📢 Whisper vs 정답 CER: 0.1902
🤖 GPT 후보정 vs 정답 CER: 0.1558

📊 Example

Whisper 전사:

1
00:00:01,000 --> 00:00:03,000
저는서울중앙지검지능범죄수사팀최인호검사입니다


내부 API 정제 결과:

1
00:00:01,000 --> 00:00:03,000
저는 서울중앙지검 지능범죄수사팀 최인호 검사입니다.

📌 Notes

내부 API URL(http://10.10.110.209:8001/api/call)은 사내용이므로 외부 배포 시 교체 필요

CER 평가에는 jiwer 라이브러리 사용

Whisper 결과 → 후보정 → 평가 전체 파이프라인을 실험하기 위한 목적

📜 License

MIT (단, 내부 API 부분은 외부 사용 불가)


---

👉 이 README에 맞춰서  
- `compare_cer.py`  
- `compare_cer_hangul.py`  
- `clean_srt.py`  

이 3개 스크립트로 정리해두면 레포 구조가 딱 깔끔해져요.  

---

혹시 제가 지금 바로 **README.md 파일 생성 → git commit & push**까지 하는 단계 명령어도 적어드릴까요?
