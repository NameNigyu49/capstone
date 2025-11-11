📘 캡스톤 프로젝트 소개 웹 (Flask + Docker + EC2)

본 저장소는 시각장애인분들의 사회진출과 편의성을 위한 보조앱을 주제로 한
캡스톤 프로젝트 단일 소개 페이지와 API를 제공합니다.

#1. 작품주제 (Subject)

제목: 시각장애인분들의 사회진출과 편의성을 위한 보조 앱

요약:
기존의 음성인식 기반 복지 앱이 가진 한계를 극복하기 위해
음성 피드백 구조를 도입한 보조 애플리케이션입니다.
사용자의 동작을 감지하고 그 상태를 음성으로 전달하여,
더 다양한 입력과 기능 수행이 가능하도록 돕습니다.

#2. 실용적 근거 (Rationale)

문제:
기존 복지 앱은 음성인식을 중심으로 작동하지만,
시각장애인에게는 인식 시작/종료 타이밍이나 인식 실패 원인 전달이 어렵습니다.

근거(수치/사례):
복지 앱 사용자 중 다수가 음성인식 오류로 인해
기능 사용이 제한된다는 문제 제기가 있었습니다.

문제 정리:

음성인식은 긴 문장을 처리하기 어렵고 정보가 제한적입니다.

따라서 앱은 단순 기능만 수행합니다.

앱 하나당 기능이 하나로 제한됩니다.

해결방식:
→ 음성 피드백 구조(Voice Feedback Structure) 도입
사용자의 행동을 감지해 앱 상태 변화 시 음성으로 피드백을 제공합니다.

기대 가치:

다양한 입력 방식으로 앱 기능 확장

하나의 앱에서 다기능 수행 가능

시각장애인의 사회활동과 자립성 향상

#3. 핵심기능 (Features)
👤 사용자 버전 기능

보호자가 작성한 일정표 확인

도보 네비게이션

바코드 상품 인식

손 감각 훈련

지폐 인식

요금 고지서 OCR

AI 의상 추천

🧑‍🤝‍🧑 보호자 버전 기능

일정표 전달

사용자 실시간 위치 확인

복지 혜택 정보 제공

#4. 구현환경 (Environment)

Front-End(프론트엔드): HTML, CSS, JavaScript

Back-End(백엔드): Flask (Python)

Runtime(런타임): Docker Compose

Database(데이터 교환): Firebase

Deploy(배포): 로컬 / AWS EC2 / (선택) AWS ECS

#5. 팀원 구성 및 역할 (Team)
이름	역할
고유찬	음성 피드백 구조 / 도보 네비게이션 / 손 감각 훈련
김민준	바코드 인식 / 지폐 인식 / 일정표 기능 / 실시간 위치 / DB 구성
탁재현	요금 고지서 OCR / AI 의상 추천
#6. 실행 방법 (Run)
🧩 로컬 실행
pip install -r requirements.txt
python app/routes.py


접속 주소: http://localhost:5000

🐳 Docker Compose 실행
docker compose up --build -d


접속 주소: http://localhost:5000

(또는 EC2 배포 시 → http://<EC2 Public IP>:5000)

#7. API 목록 (API)
구분	Endpoint
작품주제	/api/subject
실용적 근거	/api/rationale
핵심기능	/api/features
구현환경	/api/environment
팀원구성	/api/team