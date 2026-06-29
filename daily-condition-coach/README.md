# 🏃 데일리 컨디션 코치 (Daily Condition Coach)

오늘의 컨디션(수면·걸음수·기분·에너지·증상 등)을 입력하면, AI가 **맞춤 식단 · 운동 코스 · 컨디션 관리 팁**을 추천해 주는 개인 일상 관리 AI Agent입니다.

- **사용 Tool**: Python · Streamlit · Google Gemini
- **주제**: 개인의 일상과 성장을 돕는 AI Agent

---

## 🚀 배포 가이드 (Streamlit Community Cloud — 무료)

### STEP 0. Gemini API 키 발급 (1분, 무료)
1. https://aistudio.google.com/app/apikey 접속 (구글 로그인)
2. **Create API key** 클릭 → 생성된 키 복사
3. 안전한 곳에 보관 (배포 STEP 3에서 사용)

### STEP 1. GitHub에 코드 올리기
1. https://github.com 로그인 → **New repository** → 이름 예: `daily-condition-coach` (Public)
2. 이 폴더(`daily-condition-coach`) 안의 파일들을 그 레포에 업로드
   - 웹에서 간단히: 레포 화면 → **Add file > Upload files** → `app.py`, `requirements.txt`, `README.md` 드래그 → Commit
   - ⚠️ `secrets.toml`(키 들어간 파일)은 **절대 올리지 마세요.** (.gitignore가 막아줍니다)

### STEP 2. Streamlit Cloud에서 앱 배포
1. https://share.streamlit.io 접속 → GitHub 계정으로 로그인
2. **Create app** → **Deploy a public app from GitHub**
3. 항목 선택:
   - Repository: 방금 만든 레포
   - Branch: `main`
   - Main file path: `app.py`
4. **Deploy** 클릭

### STEP 3. API 키를 Secrets에 등록 (중요!)
앱이 방문자에게도 동작하려면 키가 서버에 저장돼야 합니다.
1. 배포된 앱 화면 우측 하단 또는 **Manage app > ⋮ > Settings > Secrets**
2. 아래 내용 붙여넣고 저장:
   ```
   GEMINI_API_KEY = "복사해둔_본인_키"
   ```
3. 앱이 자동 재시작되면 완료 ✅ (사이드바에 "Gemini API 연결됨 ✅" 표시)

### STEP 4. 외부 접속 확인 (과제 필수 체크)
- 생성된 URL(`https://...streamlit.app`)을 **시크릿 창** 또는 **휴대폰**에서 열어보기
- 로그인 없이 접속되고, 입력 후 결과가 정상 출력되는지 확인
- 이 URL을 제출 양식의 "에이전트 URL"에 기입

---

## 💻 로컬 실행 (선택)
```bash
pip install -r requirements.txt
# .streamlit/secrets.toml.example 을 secrets.toml 로 복사 후 키 입력
streamlit run app.py
```
> 사이드바에 키를 직접 붙여넣어 테스트할 수도 있습니다.
