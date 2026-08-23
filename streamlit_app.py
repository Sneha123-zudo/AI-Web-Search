import httpx
import streamlit as st


# =========================================================
# CONFIGURATION
# =========================================================

API_URL = "http://127.0.0.1:8000/research"


st.set_page_config(
    page_title="AI Web Research Assistant",
    page_icon="🔎",
    layout="centered",
)


# =========================================================
# HEADER
# =========================================================

st.title("🔎 AI Web Research Assistant")

st.write(
    "Search the web, analyze relevant sources, "
    "and generate an AI-powered research answer."
)

st.divider()


# =========================================================
# INPUT
# =========================================================

query = st.text_area(
    "What would you like to research?",
    placeholder="Example: Explain Machine Learning",
    height=120,
)


research_button = st.button(
    "🔍 Start Research",
    type="primary",
    use_container_width=True,
)


# =========================================================
# RESEARCH
# =========================================================

if research_button:

    # -----------------------------------------------------
    # Validate query
    # -----------------------------------------------------

    if not query.strip():

        st.warning(
            "Please enter a research question."
        )

    else:

        try:

            # -------------------------------------------------
            # Call backend
            # -------------------------------------------------

            with st.spinner(
                "Searching the web and generating your answer..."
            ):

                response = httpx.post(
                    API_URL,
                    json={
                        "query": query.strip()
                    },
                    timeout=360,
                )

                response.raise_for_status()

                data = response.json()


            # -------------------------------------------------
            # Debug - optional
            # -------------------------------------------------

            # Uncomment this temporarily if needed:
            #
            # st.write(data)


            # -------------------------------------------------
            # Get answer
            # -------------------------------------------------

            answer = data.get("answer")

            sources = data.get(
                "sources",
                [],
            )


            # -------------------------------------------------
            # Success message
            # -------------------------------------------------

            st.success(
                "Research completed!"
            )


            # =================================================
            # ANSWER
            # =================================================

            st.subheader(
                "✨ Research Answer"
            )


            if answer:

                st.markdown(
                    answer
                )

            else:

                st.warning(
                    "The backend completed the request "
                    "but no answer was returned."
                )

                st.write(
                    "Backend response:"
                )

                st.json(
                    data
                )


            # =================================================
            # SOURCES
            # =================================================

            if sources:

                st.divider()

                st.subheader(
                    "🔗 Sources"
                )


                for index, source in enumerate(
                    sources,
                    start=1,
                ):

                    title = source.get(
                        "title",
                        "Untitled Source",
                    )

                    url = source.get(
                        "url",
                        "",
                    )


                    with st.container(
                        border=True,
                    ):

                        st.markdown(
                            f"**{index}. {title}**"
                        )


                        if url:

                            st.markdown(
                                f"[Open Source ↗]({url})"
                            )


        # =====================================================
        # CONNECTION ERROR
        # =====================================================

        except httpx.RequestError as exc:

            st.error(
                "Could not connect to the FastAPI backend."
            )

            st.write(
                "Make sure the backend is running:"
            )

            st.code(
                "python main.py"
            )

            st.caption(
                str(exc)
            )


        # =====================================================
        # HTTP ERROR
        # =====================================================

        except httpx.HTTPStatusError as exc:

            st.error(
                f"Backend returned an error: "
                f"{exc.response.status_code}"
            )

            st.code(
                exc.response.text
            )


        # =====================================================
        # OTHER ERROR
        # =====================================================

        except Exception as exc:

            st.error(
                "Something went wrong."
            )

            st.exception(
                exc
            )


# =========================================================
# INITIAL INFORMATION
# =========================================================

if not research_button:

    st.subheader(
        "How it works"
    )


    col1, col2, col3 = st.columns(3)


    with col1:

        st.markdown(
            "### 🌐 Search"
        )

        st.caption(
            "Searches the web for relevant information."
        )


    with col2:

        st.markdown(
            "### 📄 Analyze"
        )

        st.caption(
            "Reads and extracts content from webpages."
        )


    with col3:

        st.markdown(
            "### 🤖 Generate"
        )

        st.caption(
            "Uses Ollama to generate the final answer."
        )


# =========================================================
# FOOTER
# =========================================================

st.divider()

st.caption(
    "AI Web Research Assistant · "
    "FastAPI · DDGS · BeautifulSoup · Ollama"
)