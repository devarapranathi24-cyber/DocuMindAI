
import streamlit as st

from document_loader import extract_text
from text_chunker import split_text
from embeddings import generate_embeddings
from vector_store import create_vector_store, search_similar_chunks
from qa_engine import answer_question

# Page configuration
st.set_page_config(
    page_title="DocuMind AI",
    page_icon="📚",
    layout="wide"
)

# Application title
st.title("📚 DocuMind AI")
st.subheader("Intelligent Document Question Answering Assistant")

st.write(
    "Upload your PDF or TXT document to extract, "
    "split and generate text embeddings."
)

# Document upload
uploaded_file = st.file_uploader(
    "Upload your document",
    type=["pdf", "txt"]
)

if uploaded_file is not None:

    try:
        # STEP 1: Document Extraction
        st.header("1. Document Extraction")

        text = extract_text(uploaded_file)

        st.success("Document extracted successfully!")

        st.text_area(
            "Extracted Document Content",
            text,
            height=250
        )

        st.write("Total characters:", len(text))

        # STEP 2: Text Chunking
        st.divider()
        st.header("2. Text Chunking")

        chunks = split_text(
            text,
            chunk_size=500,
            overlap=100
        )

        st.success(
            f"Successfully created {len(chunks)} text chunks!"
        )

        st.write("Total chunks:", len(chunks))

        for i, chunk in enumerate(chunks):
            with st.expander(f"Chunk {i + 1}"):
                st.write(chunk)

        # STEP 3: Embedding Generation
        st.divider()
        st.header("3. Embedding Generation")

        with st.spinner("Generating embeddings..."):
            embeddings = generate_embeddings(chunks)

        st.success("Embeddings generated successfully!")

        st.write("Number of vectors:", embeddings.shape[0])
        st.write("Vector dimensions:", embeddings.shape[1])

        st.write("First vector preview:")
        st.write(embeddings[0][:10])

        # STEP 4: FAISS Vector Storage
        st.divider()
        st.header("4. FAISS Vector Storage")

        with st.spinner("Creating FAISS vector store..."):
            index = create_vector_store(embeddings)

        st.success("FAISS vector store created successfully!")
        st.write("Total vectors stored:", index.ntotal)

        # STEP 5: Similarity Search
        st.divider()
        st.header("5. Similarity Search")

        user_query = st.text_input(
            "Ask a question about your document:"
        )

        if user_query.strip():

            with st.spinner("Searching for relevant information..."):

                query_embedding = generate_embeddings([user_query])

                scores, indices = search_similar_chunks(
                    index,
                    query_embedding,
                    top_k=min(3, len(chunks))
                )

            st.success("Relevant document chunks found!")

            # Collect relevant chunks
            relevant_chunks = [
                chunks[idx]
                for idx in indices
                if idx >= 0
            ]

            for rank, (score, idx) in enumerate(
                zip(scores, indices), start=1
            ):
                if idx >= 0:
                    st.write(
                        f"Result {rank} | Similarity Score: {score:.4f}"
                    )
                    st.write(chunks[idx])

            # STEP 6: Gemini Question Answering
            st.divider()
            st.header("6. AI Generated Answer")

            context = "\n\n".join(relevant_chunks)

            with st.spinner("Gemini is generating your answer..."):

                answer = answer_question(context, user_query)

            st.success("Answer generated successfully!")
            st.write(answer)

    except Exception as error:
        st.error(f"Something went wrong: {error}")

else:
    st.info("Please upload a PDF or TXT document to begin.")
