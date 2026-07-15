from langchain_core.prompts import PromptTemplate
# from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama



from dotenv import load_dotenv

load_dotenv()

def main():
    print("Hello from langchain-course!")
    information = """"
    John Felix Anthony Cena (/ˈsiːnə/ SEE-nə; born April 23, 1977) is an American actor, retired professional wrestler, and former rapper. He is signed to WWE as a brand ambassador. Cena wrestled for WWE for 24 years, becoming a record-setting 17-time world champion, before transitioning fully into his acting career.

Cena began professional wrestling in 1999 and signed with the World Wrestling Federation in 2001 (renamed WWE in 2002), where he began in its then-developmental territory Ohio Valley Wrestling (OVW). After debuting on the main roster on WWE SmackDown! in 2002, he rose to prominence as a brash heel rapper, before becoming the company's franchise player from the mid-2000s to the mid-2010s. He wrestled on a part-time schedule from 2017 until his retirement in 2025. His run as a face from 2003 to 2025 was the longest continuous portrayal of a heroic character in WWE history.
    """
    summary_template = """
    given the information {information} about a person I want you to create:
    1. A short summary
    2. two interesting facts about them
    """

    summary_prompt_template = PromptTemplate(input_variables=["information"],template=summary_template)
    # llm = ChatOpenAI(temperature=0, model="gpt-5")
    llm = ChatOllama(temperature=0, model="gemma3:270m")
    chain = summary_prompt_template | llm
    response = chain.invoke(input={"information": information})
    print(response.content)
if __name__ == "__main__":
    main()
