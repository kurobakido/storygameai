# 🐉 AI 텍스트 모험 게임 (Streamlit + Gemini 무료)
from google import genai
from google.genai import types
import streamlit as st

st.set_page_config(page_title="AI 텍스트 모험게임", page_icon="🐉", layout="centered")

DEFAULT_MODEL = "gemini-3.1-flash"
GENRE = "판타지 모험"
MAX_HISTORY = 12  # AI에게 보낼 최근 대화 개수
INTRO = (
    "당신은 어두운 동굴 입구에 서 있습니다. 앞에는 묵직한 문이 보이고, "
    "한쪽 구석에서는 희미한 빛이 새어 나옵니다. 배낭에는 떡과 물병이 들어 있습니다. "
    "무엇을 하시겠습니까?"
)
SYSTEM_PROMPT = (
    f"당신의 이름은 네모트론이고, {GENRE} 장르의 텍스트 모험 게임 마스터입니다. "
    "사용자의 행동에 따라 이야기를 진행하고, 마지막에 선택지를 2개 제시하세요. "
    "항상 자연스러운 한국어로 답하고, 2~4문장 이내로 아주 간결하게 쓰세요."
)


def new_game():
    st.session_state.history = [("assistant", INTRO)]


@st.cache_data(show_spinner=False)
def get_models(key: str):
    client = genai.Client(api_key=key)
    names = []
    for m in client.models.list():
        actions = getattr(m, "supported_actions", None) or []
        if "generateContent" in actions:
            names.append(m.name.replace("models/", ""))
    names.sort(key=lambda n: (0 if "lite" in n else 1 if "flash" in n else 2, n))
    return names


if "history" not in st.session_state:
    new_game()

st.title("🐉 AI 텍스트 모험 게임")
st.caption("당신의 행동에 따라 이야기가 바뀌는 AI 마스터와 모험을 떠나보세요.")

with st.sidebar:
    st.header("🔐 설정")
    api_key = st.text_input(
        "Gemini API 키",
        type="password",
        help="키는 저장되지 않고 이 브라우저 세션에서만 사용돼요.",
    )
    st.markdown("키가 없다면 [Google AI Studio](https://aistudio.google.com)에서 무료로 발급받을 수 있어요.")

    model = DEFAULT_MODEL
    if api_key:
        try:
            models = get_models(api_key)
            if models:
                index = models.index(DEFAULT_MODEL) if DEFAULT_MODEL in models else 0
                model = st.selectbox("모델 선택", models, index=index,
                                     help="느리면 lite가 들어간 모델을 골라보세요.")
        except Exception as e:
            st.warning(f"모델 목록을 불러오지 못했어요: {e}")

    if st.button("게임 초기화"):
        new_game()
        st.rerun()

st.markdown("### 📜 이야기 전개")
for role, text in st.session_state.history:
    with st.chat_message("assistant" if role == "assistant" else "user"):
        st.markdown(text)

action = st.chat_input("무엇을 하시겠습니까? (예: 문을 연다, 빛이 새는 곳으로 간다)")

if action:
    if not api_key:
        st.warning("왼쪽 사이드바에 Gemini API 키를 입력하고 Enter를 눌러주세요.")
    else:
        st.session_state.history.append(("user", action))
        with st.chat_message("user"):
            st.markdown(action)

        recent = st.session_state.history[-MAX_HISTORY:]
        if recent and recent[0][0] == "assistant":
            recent = [("user", "게임을 시작합니다. 첫 장면: " + recent[0][1])] + recent[1:]

        contents = [
            types.Content(
                role="model" if role == "assistant" else "user",
                parts=[types.Part(text=text)],
            )
            for role, text in recent
        ]

        with st.chat_message("assistant"):
            try:
                client = genai.Client(api_key=api_key)

                def stream_text():
                    for chunk in client.models.generate_content_stream(
                        model=model,
                        contents=contents,
                        config=types.GenerateContentConfig(
                            system_instruction=SYSTEM_PROMPT,
                            temperature=0.8,
                            max_output_tokens=500,
                        ),
                    ):
                        if chunk.text:
                            yield chunk.text

                reply = st.write_stream(stream_text())
                st.session_state.history.append(("assistant", reply))
            except Exception as e:
                st.session_state.history.pop()
                st.error(f"AI 오류: {e}")
                st.info("서버가 바쁘면 사이드바에서 다른 모델을 골라 다시 시도해 보세요.")
