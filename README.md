# QA Automation Practice (Playwright + Pytest)

This project contains automated UI test scenarios using **Playwright** (Python) and **Pytest**.

##  기술 스택
- Python 3.11
- Playwright
- Pytest

##  구현된 자동화 시나리오

### ✔ 로그인 성공
- 올바른 계정 입력 → 대시보드 진입 확인

### ✔ 로그인 실패
- 잘못된 비밀번호 입력 → 에러 메시지 검증

### ✔ 장바구니 담기
- 상품 Add to cart → cart_item 확인

### ✔ 장바구니 제거
- Add → Cart → Remove → cart_item = 0 검증

### ✔ Checkout (결제 완료 플로우)
- 장바구니 → Checkout → 사용자 정보 입력 → Finish  
- “Thank you for your order!” 문구 검증

##  실행 방법

```bash
pip install playwright pytest
playwright install
pytest -s
