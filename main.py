from re import template
from tabnanny import verbose
from dotenv import load_dotenv
import os

from langchain.llms import OpenAI
from langchain import PromptTemplate
from langchain.chains import LLMChain
from langchain.chains import SequentialChain
from langchain.memory import ConversationBufferMemory
import streamlit as st

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# streamlit app
st.title("Lang 1")
input_text = st.text_input("Enter character name")

llm = OpenAI(temperature=0.8)
prompt_template = PromptTemplate(
    input_variables=["name"],
    template="List {name} character top 5 attacks"
)

name_memory = ConversationBufferMemory(input_key="name",memory_key="name_memory")
ability_memory = ConversationBufferMemory(input_key="anime",memory_key="ability_memory")

chain = LLMChain(llm=llm, prompt=prompt_template,verbose=True,output_key="anime",memory=name_memory)

prompt_template2 = PromptTemplate(
    input_variables=["anime"],
    template="Main ability of {anime}"
)

chain2 = LLMChain(llm=llm, prompt=prompt_template2,verbose=True,output_key="ability",memory=ability_memory)

parent_chain = SequentialChain(chains=[chain, chain2], input_variables=["name"], output_variables=["anime", "ability"], verbose=True)


if input_text:
    st.write(parent_chain({'name':input_text}))

    with st.expander('Attacks'):
        st.info(name_memory.buffer)
    with st.expander('Ability'):
        st.info(ability_memory.buffer)