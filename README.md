# 제주 소상공인 순이익 시뮬레이터

이 프로젝트는 Streamlit 기반 대시보드로, 소상공인의 매출/비용 데이터를 입력하면
순이익을 시뮬레이션하고 시간대별 매출 기여도까지 분석할 수 있습니다.

## 🚀 실행 방법

### 1) 로컬 실행
```bash
pip install -r requirements.txt
streamlit run app.py
```

### 2) Streamlit Cloud 배포
1. 이 저장소를 GitHub에 업로드
2. [Streamlit Cloud](https://streamlit.io/cloud)에서 "New App" 선택
3. app.py 선택 후 Deploy → 자동 배포 URL 발급

### 3) Hugging Face Spaces 배포
1. Hugging Face 계정 생성 후 Spaces → New Space
2. SDK: Streamlit 선택
3. 이 저장소 업로드 → 자동 실행

## 📊 기능
- 기본 순이익 계산 (매출/비용 입력)
- 업종별 비교 (카페, 분식점, 횟집, 편의점)
- 시간대별 순이익 기여도 (원형 차트)
- 요일 × 시간대 매출 히트맵
- 특정 시간대 선택 시 매출/순이익/기여도 지표 확인
