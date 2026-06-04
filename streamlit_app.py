import streamlit as st
from google import genai
from google.genai import types

# 1. 페이지 기본 설정 및 디자인 스타일 지정
st.set_page_config(
    page_title="딸깍 스터디 AI 챗봇 🤖",
    page_icon="🤖",
    layout="centered"
)

# 멋진 그라데이션 타이틀 디자인을 위한 CSS 적용
st.markdown("""
    <style>
    .main-title {
        font-size: 2.8rem;
        font-weight: 800;
        background: linear-gradient(90deg, #4F46E5, #06B6D4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
        font-family: 'Outfit', 'Inter', sans-serif;
    }
    .sub-title {
        color: #4B5563;
        font-size: 1.1rem;
        margin-bottom: 2rem;
        font-weight: 400;
    }
    /* 사이드바 스타일 커스텀 */
    .css-1d391kg {
        background-color: #F3F4F6;
    }
    </style>
""", unsafe_allow_html=True)

# 그라데이션 타이틀 출력
st.markdown('<h1 class="main-title">딸깍 스터디 AI 챗봇 🤖</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Google Gemini 2.5 Flash 모델과 이어나가는 스마트한 대화 공간</p>', unsafe_allow_html=True)

# 2. API 키 검증 (st.secrets["GEMINI_API_KEY"]가 올바르게 세팅되었는지 확인)
api_key_configured = True

if "GEMINI_API_KEY" not in st.secrets:
    api_key_configured = False
elif st.secrets["GEMINI_API_KEY"] in ["여기에_키", "YOUR_API_KEY_HERE", ""]:
    api_key_configured = False

# API 키가 설정되지 않은 경우 친절한 안내 메시지 표시 및 중단
if not api_key_configured:
    st.warning("🔑 Gemini API 키 설정이 필요합니다.")
    st.info(
        """
        **챗봇 실행을 위한 API 키 설정 방법:**
        
        1. 프로젝트 폴더의 `.streamlit/secrets.toml` 파일을 엽니다.
        2. `GEMINI_API_KEY = "여기에_키"` 라고 되어 있는 부분에서, `"여기에_키"` 대신 본인의 **Google Gemini API Key**를 입력하고 저장합니다.
           - *예시: `GEMINI_API_KEY = "AIzaSyD..."`*
        3. 키를 입력한 후 브라우저 페이지를 새로고침(F5)해 주세요!
        
        *참고: Gemini API 키는 [Google AI Studio](https://aistudio.google.com/)에서 무료로 발급받으실 수 있습니다.*
        """
    )
    st.stop()

# 3. Gemini API 클라이언트 초기화
# 세션 상태(st.session_state)에 API 클라이언트가 없으면 생성하여 유지합니다.
if "genai_client" not in st.session_state:
    try:
        st.session_state.genai_client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
    except Exception as e:
        st.error(f"API 클라이언트 초기화에 실패했습니다: {e}")
        st.stop()

# 4. 대화 세션 및 메시지 기록 초기화
# st.session_state.messages: 화면에 대화 말풍선을 그리기 위한 텍스트 리스트
if "messages" not in st.session_state:
    st.session_state.messages = []

# st.session_state.chat: Gemini SDK의 대화 히스토리 유지용 객체
if "chat" not in st.session_state:
    try:
        st.session_state.chat = st.session_state.genai_client.chats.create(model="gemini-2.5-flash")
    except Exception as e:
        st.error(f"대화 세션을 시작하지 못했습니다: {e}")
        st.stop()

# 5. 사이드바 구성 (대화 초기화 기능 제공)
with st.sidebar:
    st.header("⚙️ 설정 및 도구")
    st.markdown("---")
    st.write("현재 사용 중인 모델: `gemini-2.5-flash`")
    
    # 대화 초기화 버튼 클릭 시 세션에 담긴 대화 내용과 채팅 객체를 리셋합니다.
    if st.button("🔄 대화 기록 초기화", use_container_width=True):
        st.session_state.messages = []
        try:
            st.session_state.chat = st.session_state.genai_client.chats.create(model="gemini-2.5-flash")
            st.toast("대화 기록이 성공적으로 초기화되었습니다!", icon="🧹")
            st.rerun()
        except Exception as e:
            st.error(f"초기화 도중 오류가 발생했습니다: {e}")

# 6. 이전 대화 기록 화면에 표시하기
# 사용자가 입력할 때마다 Streamlit이 재실행되므로, 기존 대화 내용을 말풍선으로 쭉 그려줍니다.
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 7. 사용자 입력창 생성 및 입력 처리
if prompt := st.chat_input("Gemini에게 질문을 입력하세요..."):
    
    # 사용자 입력 화면에 띄우기
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # 사용자 입력 기록 저장
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # AI 응답 출력 영역 준비
    with st.chat_message("assistant"):
        # 로딩 표시(st.spinner)와 함께 결과 대기
        response_placeholder = st.empty()
        with st.spinner("Gemini가 생각하고 있습니다..."):
            try:
                # Gemini API로 메시지 전송 및 답변 받기 (이전 히스토리가 자동으로 유지됩니다)
                response = st.session_state.chat.send_message(prompt)
                ai_response = response.text
                
                # 화면에 답변 렌더링
                response_placeholder.markdown(ai_response)
                
                # 답변 내용 세션 상태에 저장
                st.session_state.messages.append({"role": "assistant", "content": ai_response})
                
            except Exception as e:
                # API 호출 오류 처리 (예: 잘못된 API 키 등)
                error_msg = f"대답을 생성하는 중 오류가 발생했습니다: {str(e)}"
                if "API_KEY_INVALID" in str(e) or "API key not valid" in str(e):
                    error_msg = "⚠️ API 키가 올바르지 않습니다. `.streamlit/secrets.toml` 파일에 입력된 키 값을 다시 한번 확인해 주세요."
                
                response_placeholder.error(error_msg)
