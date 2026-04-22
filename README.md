# Mini Cloud Memo API

간단한 메모 API를 만들고,  
로컬 실행 → Docker 컨테이너화 → Kubernetes 배포 → GitHub Actions CI까지 실습한 미니 프로젝트입니다.

---

## 프로젝트 목적

이 프로젝트는 Docker, Kubernetes, CI/CD가 왜 필요한지 흐름을 이해하기 위해 진행했습니다.

단순한 FastAPI 앱을 만들고,  
이를 Docker로 포장한 뒤 Kubernetes에 배포하고,  
GitHub Actions를 통해 코드 push 시 자동 검사와 빌드가 실행되도록 구성했습니다.

---

## 사용 기술

- Python
- FastAPI
- Docker
- Kubernetes
- GitHub Actions
- Git / GitHub

---

## 주요 기능

- `GET /health` : 서버 상태 확인
- `GET /memos` : 메모 목록 조회
- `POST /memos` : 메모 추가

---

## 프로젝트 구조

```text
mini-cloud-memo/
├─ app/
│  ├─ main.py
│  └─ requirements.txt
├─ k8s/
│  ├─ deployment.yaml
│  └─ service.yaml
├─ .github/
│  └─ workflows/
│     └─ ci.yml
├─ Dockerfile
└─ README.md