# 🤖 딸깍 스터디 AI 챗봇 실행 가이드

이 프로젝트는 **Streamlit**과 최신 **Google Gemini API**(`google-genai` 라이브러리)를 사용하여 만든 인공지능 챗봇 웹 애플리케이션입니다.
코딩을 모르는 초보자분들도 차근차근 따라 하시면 본인의 컴퓨터에서 챗봇을 실행하실 수 있습니다!

---

## 🛠️ 준비 단계 (환경 구성 및 API 키 발급)

### 1. Google Gemini API 키 발급 받기
챗봇의 뇌 역할을 해줄 Gemini 모델을 사용하기 위해 API 키가 필요합니다.
1. [Google AI Studio](https://aistudio.google.com/) 사이트에 접속하여 로그인합니다 (구글 계정 필요).
2. 화면 상단의 **"Get API key"** 버튼을 클릭합니다.
3. **"Create API key"** 버튼을 클릭하고 지시에 따라 키를 생성합니다.
4. 생성된 영어와 숫자로 이루어진 긴 문자열(예: `AIzaSy...`)을 **복사(Copy)**해 둡니다.

### 2. 복사한 API 키 설정하기
1. 프로젝트 폴더 내에 있는 `.streamlit` 폴더로 들어갑니다.
2. `secrets.toml` 파일을 메모장이나 코드 편집기(VS Code 등)로 엽니다.
3. 아래와 같은 내용을 확인합니다:
   ```toml
   GEMINI_API_KEY = "여기에_키"
   ```
4. `"여기에_키"` 부분을 지우고 복사해 둔 API 키를 붙여넣습니다. (큰따옴표는 유지해야 합니다!)
   - *올바른 예시:*
     ```toml
     GEMINI_API_KEY = "AIzaSyD-your-actual-api-key-here"
     ```
5. 파일을 **저장**하고 닫습니다.

---

## 🚀 내 컴퓨터에서 실행하는 방법

윈도우(Windows) 운영체제를 기준으로 설명해 드릴게요. 컴퓨터에 파이썬(Python)이 설치되어 있어야 합니다.

### 1. 터미널(명령 프롬프트) 실행하기
1. 윈도우 작업 표시줄 검색창에 **cmd** 또는 **명령 프롬프트**를 검색하여 실행합니다.
2. 터미널에서 이 프로젝트 폴더로 이동합니다. (명령어: `cd 폴더경로`)
   - *예시 (현재 워크스페이스인 경우):*
     ```bash
     cd C:\Users\조수현\repos\ddalkkak-study
     ```

### 2. 필요한 라이브러리 설치하기
터미널에 아래 명령어를 입력하고 엔터(Enter)를 누릅니다. `requirements.txt`에 적힌 라이브러리들이 자동으로 설치됩니다.
```bash
pip install -r requirements.txt
```
*(만약 pip 명령어가 동작하지 않는다면 파이썬 설치 시 'Add Python to PATH' 옵션이 켜져 있는지 확인해 주세요.)*

### 3. Streamlit 앱 실행하기
라이브러리 설치가 완료되었다면, 터미널에 아래 명령어를 입력합니다.
```bash
streamlit run streamlit_app.py
```

### 4. 웹 브라우저에서 확인하기
명령어를 실행하면 터미널 창에 주소가 나타나고, **잠시 후 웹 브라우저가 자동으로 열리면서** 챗봇 화면이 켜집니다.
- 브라우저가 자동으로 열리지 않는다면, 터미널에 나타난 주소(`http://localhost:8501`)를 인터넷 브라우저 주소창에 직접 복사해서 접속하시면 됩니다.
- 챗봇 화면이 정상적으로 나타나면 이제 Gemini와 자유롭게 대화를 시작해 보세요! 🎉

---

## 📁 주요 파일 설명

- 📄 [streamlit_app.py](file:///C:/Users/조수현/repos/ddalkkak-study/streamlit_app.py): 챗봇의 화면을 그리고 대화를 주고받는 핵심 파이썬 소스 코드입니다.
- 📂 [.streamlit/secrets.toml](file:///C:/Users/조수현/repos/ddalkkak-study/.streamlit/secrets.toml): API 키가 안전하게 보관되는 설정 파일입니다.
- 📄 [.gitignore](file:///C:/Users/조수현/repos/ddalkkak-study/.gitignore): 이 중요한 설정 파일(`secrets.toml`)이 GitHub 같은 인터넷 상에 노출되지 않도록 막아주는 필터 파일입니다.
- 📄 [requirements.txt](file:///C:/Users/조수현/repos/ddalkkak-study/requirements.txt): 챗봇 구동에 필요한 외부 도구(라이브러리)의 리스트입니다.
