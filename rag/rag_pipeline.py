from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS


def create_vector_store(transcript):

    # --------------------------------
    # 1. Split transcript into chunks
    # --------------------------------

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    documents = splitter.create_documents(
        [transcript]
    )


    # --------------------------------
    # 2. Create embedding model
    # --------------------------------

    embedding_model = OpenAIEmbeddings()


    # --------------------------------
    # 3. Create FAISS vector store
    # --------------------------------

    vector_store = FAISS.from_documents(
        documents,
        embedding_model
    )


    return vector_store


def get_answer(vector_store, question):

    # --------------------------------
    # 1. Create retriever
    # --------------------------------

    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={
            "k": 4
        }
    )


    # --------------------------------
    # 2. Retrieve relevant documents
    # --------------------------------

    docs = retriever.invoke(
        question
    )


    # --------------------------------
    # 3. Create context
    # --------------------------------

    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )


    # --------------------------------
    # 4. Create LLM
    # --------------------------------

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0
    )


    # --------------------------------
    # 5. Create prompt
    # --------------------------------

    prompt = f"""
You are a helpful YouTube video assistant.

The transcript may be in English, Hindi,
Bengali, or another language.

Answer the user's question based ONLY
on the provided transcript.

If the answer cannot be found in the
transcript, say:

"The information is not available
in the video."

Transcript:

{context}

Question:

{question}

Answer:
"""


    # --------------------------------
    # 6. Get response
    # --------------------------------

    response = llm.invoke(
        prompt
    )


    return response.content