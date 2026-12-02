# 🐉 AI 텍스트 모험 게임

당신의 행동에 따라 이야기가 바뀌는 AI 마스터와 함께하는 텍스트 모험 게임입니다. Streamlit과 Google Gemini API로 만들었습니다.

🔗 **데모**: https://storygameai-95nngrubjanr62m2x7ttj8.streamlit.app/

## 결과 화면

![결과 화면](images/result.png)

## 주요 기능

- AI 게임 마스터(네모트론)가 행동에 맞춰 이야기를 이어 감
- 답변이 나오는 대로 보이는 스트리밍 출력
- 대화 기록을 기억해 이야기가 자연스럽게 이어짐
- 사용 가능한 Gemini 모델을 직접 선택 (느리면 lite 모델 선택)
- 게임 초기화 기능

## 사용 방법

1. 앱에 접속합니다.
2. 왼쪽 사이드바에 Gemini API 키를 입력합니다. 키는 [Google AI Studio](https://aistudio.google.com)에서 무료로 발급받을 수 있고, 저장되지 않으며 현재 세션에서만 사용됩니다.
3. 아래 입력창에 행동을 입력하고 모험을 시작합니다. (예: `문을 연다`, `빛이 새는 곳으로 간다`)

## 로컬 실행

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 기술 스택

- Python, Streamlit
- Google Gemini API (`google-genai`)

## 참고

- 무료 API는 한도가 있고 서버가 바쁠 때 응답이 느릴 수 있습니다.
- API 키는 코드나 저장소에 포함하지 마세요.
