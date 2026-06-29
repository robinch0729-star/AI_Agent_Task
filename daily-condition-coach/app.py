"""
데일리 컨디션 코치 (Daily Condition Coach)
- 오늘의 컨디션을 입력하면 Gemini가 맞춤 식단 + 운동 코스 + 컨디션 관리 팁을 추천합니다.
- SK 신입구성원 과정 AI Agent 사전 과제용
"""

from __future__ import annotations

import streamlit as st
from google import genai
from google.genai import types

MODEL_NAME = "gemini-2.5-flash"

st.set_page_config(
    page_title="데일리 컨디션 코치",
    page_icon="🏃",
    layout="centered",
)


# ---------------------------------------------------------------------------
# API 키 로딩: 배포 환경에서는 Streamlit Secrets, 로컬/데모에서는 직접 입력 허용
# ---------------------------------------------------------------------------
def get_api_key() -> str | None:
    key = None
    try:
        key = st.secrets.get("GEMINI_API_KEY", None)
    except Exception:
        # secrets.toml 이 없으면 무시하고 수동 입력 키 사용
        key = None
    if not key:
        key = st.session_state.get("manual_api_key")
    return key


# ---------------------------------------------------------------------------
# 프롬프트 구성
# ---------------------------------------------------------------------------
def build_prompt(profile: dict) -> str:
    return f"""당신은 영양사·퍼스널 트레이너 자격을 갖춘 '데일리 컨디션 코치'입니다.
사용자가 오늘 입력한 컨디션 데이터를 바탕으로, 오늘 하루에 바로 실천할 수 있는
현실적이고 구체적인 맞춤 식단과 운동 코스를 추천하세요.

[오늘의 컨디션 데이터]
- 수면 시간: {profile['sleep']} 시간
- 어제 걸음 수: {profile['steps']} 보
- 체중: {profile['weight'] or '미입력'}
- 컨디션/에너지(1~5): {profile['energy']}
- 스트레스(1~5): {profile['stress']}
- 기분: {profile['mood']}
- 불편한 신체 부위/증상: {profile['symptoms'] or '없음'}
- 식이 선호/제한: {profile['diet_pref'] or '없음'}
- 오늘 운동 가능 시간: {profile['workout_time']} 분
- 목표: {profile['goal']}

[출력 형식] 아래 마크다운 구조를 그대로 따르되, 데이터에 근거해 개인화하세요.

## 🩺 오늘의 컨디션 진단
- 입력값을 종합해 오늘 몸 상태를 2~3문장으로 진단 (왜 그렇게 판단했는지 근거 포함)

## 🍽️ 오늘의 맞춤 식단
- **아침 / 점심 / 저녁 / 간식** 각각 구체적 메뉴 + 추천 이유 한 줄
- 컨디션·목표·식이제한을 반드시 반영

## 🏃 오늘의 운동 코스
- 가능 시간({profile['workout_time']}분)과 에너지/증상에 맞춘 운동을 단계별로 (워밍업→본운동→마무리)
- 각 단계에 시간·강도 표기. 컨디션이 낮으면 무리하지 않는 회복 운동 위주로.

## 💡 컨디션 관리 팁
- 오늘 특별히 신경 쓸 점 2~3가지 (수분/수면/스트레스 등)

## 🔥 오늘의 한마디
- 동기를 주는 짧은 응원 한 문장

전문적이되 친근한 말투(존댓말)로 작성하세요."""


def generate_plan(api_key: str, profile: dict) -> str:
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=build_prompt(profile),
        config=types.GenerateContentConfig(temperature=0.7),
    )
    return response.text


# ---------------------------------------------------------------------------
# UI
# ---------------------------------------------------------------------------
st.title("🏃 데일리 컨디션 코치")
st.caption(
    "오늘의 컨디션을 입력하면 AI가 **맞춤 식단 · 운동 코스 · 관리 팁**을 추천해 드려요."
)

with st.sidebar:
    st.header("⚙️ 설정")
    if get_api_key():
        st.success("Gemini API 연결됨 ✅")
    else:
        st.warning("API 키가 필요합니다.")
        st.session_state["manual_api_key"] = st.text_input(
            "Gemini API Key",
            type="password",
            help="aistudio.google.com 에서 무료로 발급",
        )
    st.divider()
    st.markdown(
        "**사용 Tool**: Python · Streamlit · Google Gemini\n\n"
        "오늘 컨디션을 입력하고 **추천받기**를 눌러보세요."
    )

with st.form("condition_form"):
    st.subheader("📋 오늘의 컨디션")

    col1, col2 = st.columns(2)
    with col1:
        sleep = st.slider("수면 시간 (시간)", 0.0, 12.0, 7.0, 0.5)
        steps = st.number_input("어제 걸음 수", 0, 50000, 6000, 500)
        weight = st.text_input("체중 (선택, 예: 68kg)", "")
        workout_time = st.slider("오늘 운동 가능 시간 (분)", 0, 120, 30, 5)
    with col2:
        energy = st.slider("컨디션/에너지 (1=최악 ~ 5=최상)", 1, 5, 3)
        stress = st.slider("스트레스 (1=낮음 ~ 5=높음)", 1, 5, 3)
        mood = st.selectbox(
            "오늘 기분",
            ["상쾌함", "보통", "피곤함", "무기력", "예민함", "의욕충만"],
            index=1,
        )
        goal = st.selectbox(
            "목표",
            ["컨디션 회복", "체중 감량", "근육 증가", "체중 유지", "스트레스 해소"],
        )

    symptoms = st.text_input(
        "불편한 신체 부위/증상 (선택)", placeholder="예: 어깨 결림, 소화불량"
    )
    diet_pref = st.text_input(
        "식이 선호/제한 (선택)", placeholder="예: 채식, 유당불내증, 닭가슴살 선호"
    )

    submitted = st.form_submit_button("✨ 오늘의 코스 추천받기", use_container_width=True)

if submitted:
    api_key = get_api_key()
    if not api_key:
        st.error("왼쪽 사이드바에서 Gemini API 키를 먼저 입력해 주세요.")
        st.stop()

    profile = {
        "sleep": sleep,
        "steps": steps,
        "weight": weight,
        "energy": energy,
        "stress": stress,
        "mood": mood,
        "symptoms": symptoms,
        "diet_pref": diet_pref,
        "workout_time": workout_time,
        "goal": goal,
    }

    with st.spinner("AI 코치가 오늘의 컨디션을 분석하고 있어요..."):
        try:
            result = generate_plan(api_key, profile)
            st.divider()
            st.markdown(result)
            st.download_button(
                "📥 오늘의 코스 저장하기 (.md)",
                data=result,
                file_name="daily_condition_plan.md",
                mime="text/markdown",
            )
        except Exception as e:
            st.error(f"추천 생성 중 오류가 발생했습니다: {e}")
            st.info("API 키가 올바른지, 무료 사용량 한도를 초과하지 않았는지 확인해 주세요.")
