"""
LangChain 기본 예제
- PromptTemplate 사용
- LLM Chain 구성
- 간단한 질의응답
"""

from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate, ChatPromptTemplate
from langchain.chains import LLMChain
import os


def example1_simple_prompt():
    """예제 1: 간단한 PromptTemplate 사용"""
    print("=== 예제 1: 간단한 PromptTemplate ===")

    # PromptTemplate 생성
    template = """
    질문: {question}

    위 질문에 대해 친절하고 상세하게 답변해주세요.
    """

    prompt = PromptTemplate(
        input_variables=["question"],
        template=template
    )

    # 프롬프트 포맷팅 예제
    formatted_prompt = prompt.format(question="Python에서 리스트와 튜플의 차이점은 무엇인가요?")
    print(formatted_prompt)
    print()


def example2_llm_chain():
    """예제 2: LLM Chain 구성하기"""
    print("=== 예제 2: LLM Chain 사용 ===")

    # OpenAI API 키 확인
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  OPENAI_API_KEY 환경변수를 설정해주세요.")
        return

    # LLM 초기화
    llm = ChatOpenAI(
        model="gpt-3.5-turbo",
        temperature=0.7
    )

    # PromptTemplate 생성
    prompt = ChatPromptTemplate.from_template(
        "다음 주제에 대해 3문장으로 설명해주세요: {topic}"
    )

    # Chain 생성
    chain = prompt | llm

    # 실행
    topic = "인공지능"
    print(f"주제: {topic}")
    response = chain.invoke({"topic": topic})
    print(f"답변: {response.content}")
    print()


def example3_multiple_inputs():
    """예제 3: 여러 입력 변수 사용"""
    print("=== 예제 3: 여러 입력 변수 사용 ===")

    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  OPENAI_API_KEY 환경변수를 설정해주세요.")
        return

    # LLM 초기화
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.9)

    # 여러 변수를 가진 PromptTemplate
    template = """
    당신은 {role} 전문가입니다.

    다음 질문에 대해 {style} 스타일로 답변해주세요:
    {question}
    """

    prompt = ChatPromptTemplate.from_template(template)

    # Chain 생성
    chain = prompt | llm

    # 실행
    response = chain.invoke({
        "role": "Python 프로그래밍",
        "style": "초보자도 이해하기 쉬운",
        "question": "데코레이터란 무엇인가요?"
    })

    print(f"답변: {response.content}")
    print()


def example4_conversation_chain():
    """예제 4: 대화형 체인"""
    print("=== 예제 4: 대화형 체인 ===")

    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  OPENAI_API_KEY 환경변수를 설정해주세요.")
        return

    from langchain.chains import ConversationChain
    from langchain.memory import ConversationBufferMemory

    # LLM과 메모리 초기화
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7)
    memory = ConversationBufferMemory()

    # 대화 체인 생성
    conversation = ConversationChain(
        llm=llm,
        memory=memory,
        verbose=True
    )

    # 여러 차례 대화
    print("대화 1:")
    response1 = conversation.predict(input="안녕하세요! 제 이름은 철수입니다.")
    print(f"AI: {response1}\n")

    print("대화 2:")
    response2 = conversation.predict(input="제 이름이 뭐였죠?")
    print(f"AI: {response2}\n")


if __name__ == "__main__":
    # 예제 1: PromptTemplate (API 키 불필요)
    example1_simple_prompt()

    # 예제 2-4는 OPENAI_API_KEY가 필요합니다
    print("\n" + "="*50)
    print("다음 예제들은 OPENAI_API_KEY 환경변수가 필요합니다.")
    print("="*50 + "\n")

    example2_llm_chain()
    example3_multiple_inputs()
    example4_conversation_chain()
