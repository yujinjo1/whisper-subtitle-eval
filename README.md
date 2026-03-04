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

1. 프로젝트 요약

  이 프로젝트는 OpenAI의 Whisper 모델로 생성된 자막을
  후처리(Post-processing)했을 때 얼마나 품질이 개선되는지를 정량적으로
  평가하는 실험입니다.

  핵심 아이디어는 다음과 같습니다.
   - 원본(Ground Truth): 사람이 직접 작성한 정확한 자막 파일 (.vtt)
   - AI 생성본 (Raw): Whisper가 생성한 원본 자막 파일 (..._whisper.srt)
   - AI 후처리본 (Cleaned): AI 생성본의 맞춤법, 띄어쓰기 등을 외부 API(GPT
     추정)를 통해 수정한 결과물 (..._cleaned.srt)

  이 세 가지를 비교하여, '단순히 Whisper를 사용했을 때'와 'Whisper 결과물을
  한 번 더 가공했을 때'의 성능 차이를 문자 오류율(CER)이라는 지표로
  측정합니다.

  ---

  2. 핵심 작업 흐름 (Workflow)

   1. 자막 생성: dong_375.mp3 음성 파일로부터 Whisper를 이용해 원본
      자막(dong_375_whisper.srt)을 생성합니다.
   2. 자막 후처리: test.py 스크립트가 원본 자막(..._whisper.srt)을 읽어,
      외부 API로 전송하여 맞춤법과 띄어쓰기를 교정한 뒤 새로운
      파일(..._cleaned.srt)로 저장합니다.
   3. 성능 평가:
       * compare_cer.py: 전체 문자에 대해 'AI 생성본'과 'AI 후처리본'이 각각
         '원본'과 얼마나 다른지 문자 오류율(CER)을 계산합니다.
       * compare_cer_hangul_only.py: 한글만 추출하여 CER을 계산합니다. 이를
         통해 순수하게 한글 인식 성능의 개선도를 측정할 수 있습니다.

  ---

  3. 주요 파일 분석

   * test.py
       * 역할: Whisper가 만든 자막을 외부 API(LLM)에 보내 교정하는
         후처리(cleaning) 를 수행하는 핵심 스크립트입니다.
       * 주요 기능: .srt 파일을 블록 단위로 파싱하고, 각 블록의 텍스트를
         API로 보내고, 교정된 텍스트로 새로운 .srt 파일을 만듭니다.
       * 참고: README.md에는 clean_srt.py로 언급되었으나, 실제로는 test.py가
         그 역할을 하고 있습니다.

   * compare_cer.py
       * 역할: 메인 평가 스크립트로, 전체적인 문자 오류율(CER)을 계산합니다.
       * 주요 기능: jiwer 라이브러리를 사용하여 CER을 계산하며, 평가 전
         구두점, 공백 등을 제거하는 clean_text 함수로 텍스트를 정규화합니다.

   * compare_cer_hangul_only.py
       * 역할: 한글에만 초점을 맞춘 특수 평가 스크립트입니다.
       * 주요 기능: 정규표현식 [^가-힣]을 사용하여 자막에서 한글을 제외한
         모든 문자를 제거하고, 오직 한글에 대한 CER만을 계산합니다.

   * README.md
       * 프로젝트의 목적, 각 파일의 역할, 평가 기준(CER)을 명확히 설명하는
         기본 문서입니다.

   * 데이터 파일
       * dong_375.vtt: 사람이 검수한 정답(Ground Truth) 자막입니다.
       * dong_375_whisper.srt: Whisper가 생성한 순수 AI 결과물입니다.
       * dong_375_cleaned.srt: test.py를 통해 후처리된 개선된 AI
         결과물입니다.

---

혹시 제가 지금 바로 **README.md 파일 생성 → git commit & push**까지 하는 단계 명령어도 적어드릴까요?
