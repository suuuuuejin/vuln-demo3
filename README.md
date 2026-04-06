# VulnLab Multi-File

로컬 격리 환경에서 정적/동적 분석 연습용으로 만든 **의도적으로 취약한 Flask 애플리케이션**입니다.

## 실행

### 로컬 실행
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python run.py
```

### Docker 실행
```bash
docker compose up --build
```

브라우저: `http://127.0.0.1:5000`

## 기본 계정
- `admin / admin123`
- `alice / alicepw`
- `bob / bobpw`

## 파일 구조
- `run.py` - 엔트리포인트
- `config.py` - 설정, 하드코딩 시크릿
- `init_db.py` - DB 초기화/시드
- `app/db.py` - DB 헬퍼
- `app/routes/` - 블루프린트 라우트 분리
- `app/services/` - 취약 로직 분리
- `app/templates/` - 템플릿

## 포함된 취약점
1. SQL Injection
   - `/auth/login`
   - `/search`
   - `/api/users/<id>`
   - `/admin/note`

2. Reflected / Stored XSS
   - `/echo`
   - `/render`
   - `/admin/note`로 note 저장 후 API/관리 화면에서 반사 가능

3. Command Injection
   - `/admin/diag`

4. Path Traversal
   - `/files/download`

5. IDOR / Broken Access Control
   - `/api/users/<id>`

6. Unsafe File Upload
   - `/files/upload`

7. Unsafe YAML Deserialization
   - `/api/import`

8. SSRF-style Fetch
   - `/api/fetch`

9. Open Redirect
   - `/go`

10. Mass Assignment / Privilege Escalation Pattern
    - `/admin/profile`

11. Weak Secrets / Insecure Defaults
    - `SECRET_KEY` 하드코딩
    - 평문 비밀번호 저장
    - `DEBUG=True`

## 분석 시 기대 포인트
- 정적 분석: 문자열 결합 SQL, 템플릿 렌더링, subprocess 조합, 경로 결합, yaml unsafe load, requests 외부 fetch, mass assignment, hardcoded secret
- 동적 분석: 로그인 우회, XSS 발생, 명령어 주입, 상위 경로 읽기, 다른 사용자 데이터 열람, 임의 파일 업로드, 임의 URL fetch

## 주의
- 인터넷에 공개 배포하지 마세요.
- 실서버/실데이터/사내망에서 실행하지 마세요.
- 교육/테스트용 격리 환경에서만 사용하세요.
