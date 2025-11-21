from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini")  # or other model you have access to
print(llm.invoke("tell me a joke about an english puppy").content)
