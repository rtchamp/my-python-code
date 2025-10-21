# LangChain 기본 예제

LangChain을 사용한 기본적인 예제 모음입니다.

## 설치

```bash
pip install -r requirements.txt
```

## 환경 설정

OpenAI API를 사용하려면 API 키가 필요합니다:

```bash
export OPENAI_API_KEY='your-api-key-here'
```

또는 `.env` 파일 생성:

```
OPENAI_API_KEY=your-api-key-here
```

## 실행

```bash
python basic_example.py
```

## 예제 내용

### 예제 1: 간단한 PromptTemplate
- PromptTemplate 생성 및 사용법
- 변수를 사용한 프롬프트 포맷팅

### 예제 2: LLM Chain
- ChatOpenAI 모델 초기화
- PromptTemplate과 LLM을 연결한 Chain 생성
- 실제 질의응답 실행

### 예제 3: 여러 입력 변수
- 다중 입력 변수를 가진 PromptTemplate
- 역할, 스타일, 질문 등 복합적인 프롬프트 구성

### 예제 4: 대화형 체인
- ConversationChain 사용
- ConversationBufferMemory로 대화 기록 유지
- 컨텍스트를 기억하는 대화형 AI

## 주의사항

- 예제 2-4는 OpenAI API 키가 필요합니다
- API 사용 시 비용이 발생할 수 있습니다
- 예제 1은 API 키 없이도 실행 가능합니다 (프롬프트 포맷팅만 확인)
