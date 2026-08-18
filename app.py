import streamlit as st
from dotenv import load_dotenv

from rag.youtube import (
    extract_video_id,
    get_transcript
)

from rag.rag_pipeline import (
    create_vector_store,
    get_answer
)


# Load environment variables
load_dotenv()


# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="YouTube RAG Chatbot",
    page_icon="🎥",
    layout="wide"
)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "vector_store" not in st.session_state:

    st.session_state.vector_store = None


if "video_processed" not in st.session_state:

    st.session_state.video_processed = False


if "messages" not in st.session_state:

    st.session_state.messages = []


if "video_id" not in st.session_state:

    st.session_state.video_id = None


if "language" not in st.session_state:

    st.session_state.language = None


# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title("🎥 YouTube RAG Chatbot")

st.write(
    "Enter a YouTube video URL and "
    "ask questions about its content."
)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.header("⚙️ Video Information")

    if st.session_state.video_processed:

        st.success("Video processed")

        st.write(
            f"**Video ID:** "
            f"{st.session_state.video_id}"
        )

        st.write(
            f"**Transcript:** "
            f"{st.session_state.language}"
        )

    else:

        st.info(
            "No video processed yet."
        )


# --------------------------------------------------
# YOUTUBE URL
# --------------------------------------------------

youtube_url = st.text_input(
    "🔗 YouTube Video URL",
    placeholder=(
        "https://www.youtube.com/watch?v=..."
    )
)


# --------------------------------------------------
# PROCESS VIDEO
# --------------------------------------------------

if st.button(
    "🚀 Process Video",
    use_container_width=True
):

    if not youtube_url:

        st.warning(
            "Please enter a YouTube URL."
        )

    else:

        # Extract video ID
        video_id = extract_video_id(
            youtube_url
        )


        if not video_id:

            st.error(
                "❌ Invalid YouTube URL."
            )


        else:

            try:

                with st.spinner(
                    "🎥 Fetching transcript..."
                ):

                    transcript, language = (
                        get_transcript(
                            video_id
                        )
                    )


                with st.spinner(
                    "🧠 Building knowledge base..."
                ):

                    vector_store = (
                        create_vector_store(
                            transcript
                        )
                    )


                # Save everything
                st.session_state.vector_store = (
                    vector_store
                )

                st.session_state.video_id = (
                    video_id
                )

                st.session_state.language = (
                    language
                )

                st.session_state.video_processed = (
                    True
                )

                st.session_state.messages = []


                st.success(
                    "✅ Video processed successfully!"
                )


                st.info(
                    f"Transcript language: "
                    f"**{language}**"
                )


            except Exception as e:

                st.error(
                    f"❌ {str(e)}"
                )


# --------------------------------------------------
# CHAT
# --------------------------------------------------

if st.session_state.video_processed:

    st.divider()

    st.subheader(
        "💬 Chat with the Video"
    )


    # Display previous messages
    for message in (
        st.session_state.messages
    ):

        with st.chat_message(
            message["role"]
        ):

            st.markdown(
                message["content"]
            )


    # Chat input
    question = st.chat_input(
        "Ask something about this video..."
    )


    if question:

        # User message
        with st.chat_message(
            "user"
        ):

            st.markdown(
                question
            )


        st.session_state.messages.append(
            {
                "role": "user",
                "content": question
            }
        )


        # AI response
        with st.chat_message(
            "assistant"
        ):

            with st.spinner(
                "🤔 Thinking..."
            ):

                answer = get_answer(
                    st.session_state.vector_store,
                    question
                )


            st.markdown(
                answer
            )


        # Save response
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )