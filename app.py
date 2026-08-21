import streamlit as st
import time

from model_client import get_response
from test_data import read_json

import os
import pandas as pd
import json


st.set_page_config(
    page_title="ChatBot",
    page_icon="💬",
    layout="wide",
)


# ============================================================
# PALETTE + FONT
# ============================================================

st.markdown(
    """
    <style>

    html, body, [class*="css"] {
        font-family: "Johnson Text", "Times New Roman", Times, serif;
        color: #151b17;
    }

    h1, h2, h3, h4, h5, h6 {
        font-family: "Johnson Display", "Times New Roman", Times, serif;
    }

    .chatbot-title {
        color: #eb1700 !important;
        font-family: "Johnson Display", "Times New Roman", Times, serif !important;
    }

    [data-testid="stSidebar"] {
        background-color: #eb1700 !important;
    }

    .sidebar-title {
        font-family: "Johnson Display", "Times New Roman", Times, serif !important;
    }

    /* Sticky column headings */
    div[data-testid="stVerticalBlock"] div:has(div.fixed-header) {
        position: sticky;
        top: 3.5rem;
        background-color: white;
        z-index: 999;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


##### Title
# st.title("ChatBot")

st.markdown(
    """
    <style>
        .chatbot-title {
            color: #eb1700;
            font-size: 42px;
            font-family: "Johnson Display",
                         "Times New Roman",
                         Times,
                         serif;
            font-weight: 800;
            margin-bottom: 20px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="chatbot-title">ChatBot</div>',
    unsafe_allow_html=True,
)


####

### Sidebar

st.markdown(
    """
    <style>
        /* Sidebar background */
        [data-testid="stSidebar"] {
            background-color: #eb1700;
        }

        /* Custom Navigation title */
        .sidebar-title {
            color: white;
            font-size: 28px;
            font-family: "Johnson Display",
                         "Times New Roman",
                         Times,
                         serif;
            font-weight: 800;
            margin-bottom: 20px;
            text-align: left;
        }

        /* Radio text */
        [data-testid="stSidebar"] [role="radiogroup"] label p {
            color: white !important;
            font-size: 20px;
            font-family: "Johnson Text",
                         "Times New Roman",
                         Times,
                         serif;
        }

        [data-testid="stSidebar"] label {
            color: white !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


with st.sidebar:

    st.markdown(
        '<div class="sidebar-title">APPLICATION TITLE</div>',
        unsafe_allow_html=True,
    )

    selected_page = st.radio(
        "Go to",
        ["Home", "Upload Transcript", "About"],
        label_visibility="collapsed",
    )


###
if selected_page == "Home":

    # st.title("Home")

    save_folder = "saved_transcript"

    if os.path.exists(save_folder):

        transcript_files = [
            file
            for file in os.listdir(save_folder)
            if os.path.isfile(
                os.path.join(save_folder, file)
            )
        ]

    else:
        transcript_files = []


    # Transcript Dropdown

    if transcript_files:

        selected_transcript = st.selectbox(
            "Select Transcript",
            [""] + transcript_files,
            index=0,
            format_func=lambda x:
                "Select a transcript" if x == "" else x
        )

        if selected_transcript:

            selected_file_path = os.path.join(
                save_folder,
                selected_transcript
            )

            st.write(
                f"Selected Transcript: **{selected_transcript}**"
            )
            
            # Reset responses when switching transcripts
            if "active_transcript" not in st.session_state:
                st.session_state.active_transcript = None

            if "responses" not in st.session_state:
                st.session_state.responses = {}

            if selected_transcript != st.session_state.active_transcript:
                st.session_state.responses = {}
                st.session_state.page = 0
                st.session_state.active_transcript = selected_transcript


            #################
            # Sticky column headings

            header_container = st.container()

            with header_container:

                heading_col1, heading_col2 = st.columns(2)

                st.markdown(
                    """
                    <style>
                        div[data-testid="stHeadingWithActionElements"] h3 {
                            color: #eb1700 !important;
                            font-family: "Johnson Display",
                                         "Times New Roman",
                                         Times,
                                         serif !important;
                        }
                    </style>
                    """,
                    unsafe_allow_html=True,
                )

                with heading_col1:
                    st.subheader("Transcript")

                with heading_col2:
                    st.subheader("Predicted Question")

                st.markdown(
                    "<div class='fixed-header'></div>",
                    unsafe_allow_html=True,
                )


            #### DIVIDER

            # st.divider()

            st.markdown(
                """
                <hr style='
                    border: none;
                    height: 2px;
                    background-color: #eb1700;
                '>
                """,
                unsafe_allow_html=True,
            )


            #### DIVIDER


            # Configuration

            ITEMS_PER_PAGE = 10


            # Session state

            if "page" not in st.session_state:
                st.session_state.page = 0

            if "responses" not in st.session_state:
                st.session_state.responses = {}


            # Pagination

            TEST_DATA = read_json(
                f"./saved_transcript/{selected_transcript}"
            )

            total_items = len(TEST_DATA)

            total_pages = (
                total_items + ITEMS_PER_PAGE - 1
            ) // ITEMS_PER_PAGE

            start_index = (
                st.session_state.page * ITEMS_PER_PAGE
            )

            end_index = min(
                start_index + ITEMS_PER_PAGE,
                total_items,
            )

            page_data = TEST_DATA[
                start_index:end_index
            ]


            # Space for fixed headings

            st.markdown(
                "<div style='height: 45px'></div>",
                unsafe_allow_html=True,
            )


            # Display records

            for local_index, test_case in enumerate(page_data):

                index = start_index + local_index

                context = test_case["context"]
                predicted_question = test_case["predicted_question"]


                transcript_col, predicted_col = st.columns(2)


                # Transcript

                with transcript_col:

                    st.caption(
                        f"S.No: {test_case['s_no']}  |  "
                        f"Turn: {test_case['turn_index']}"
                    )


                    # Transcript + arrow

                    text_col, arrow_col = st.columns(
                        [20, 1]
                    )


                    with text_col:

                        st.markdown(
                            context.replace(
                                "\n",
                                "  \n"
                            )
                        )


                    with arrow_col:

                        ############ Button

                        # run_model = st.button(
                        #     "→",
                        #     key=f"run_{index}",
                        #     help="Send this context to the model",
                        # )

                        st.markdown(
                            f"""
                            <style>
                                .st-key-run_{index} button {{
                                    border: 2px solid #eb1700 !important;
                                    color: #eb1700 !important;
                                }}
                            </style>
                            """,
                            unsafe_allow_html=True,
                        )

                        run_model = st.button(
                            "→",
                            key=f"run_{index}",
                            help="Send this context to the model",
                        )


                ##############

                # Predicted Question

                with predicted_col:

                    if index in st.session_state.responses:

                        result = st.session_state.responses[index]


                        # Existing conversation

                        st.markdown(
                            context.replace(
                                "\n",
                                "  \n"
                            )
                        )


                        # Predicted next AI question

                        st.markdown(
                            f"AI: {result['predicted_question']}"
                        )


                        # Model response

                        if result["model_response"] is not None:

                            st.caption(
                                "Model Response"
                            )

                            st.write(
                                result["model_response"]
                            )

                            st.caption(
                                f"Response time: "
                                f"{result['response_time']:.2f} seconds"
                            )


                # Model call

                if run_model:

                    start_time = time.perf_counter()

                    model_response = get_response(
                        context
                    )

                    response_time = (
                        time.perf_counter()
                        - start_time
                    )

                    st.session_state.responses[index] = {
                        "predicted_question":
                            predicted_question,

                        "model_response":
                            model_response,

                        "response_time":
                            response_time,
                    }

                    st.rerun()


                #### DIVIDER

                # st.divider()

                st.markdown(
                    """
                    <hr style='
                        border: none;
                        height: 2px;
                        background-color: #eb1700;
                    '>
                    """,
                    unsafe_allow_html=True,
                )


                #### DIVIDER


            # Bottom pagination

            previous_col, page_col, next_col = st.columns(
                [1, 4, 1]
            )


            with previous_col:

                if st.button(
                    "←",
                    disabled=(
                        st.session_state.page == 0
                    ),
                    help="Previous page",
                ):

                    st.session_state.page -= 1
                    st.rerun()


            with page_col:

                st.markdown(
                    f"""
                    <div style='
                        text-align: center;
                        color: #151b17;
                        padding-top: 6px;
                    '>
                        {st.session_state.page + 1}
                        / {total_pages}
                    </div>
                    """,
                    unsafe_allow_html=True,
                )


            with next_col:

                if st.button(
                    "→",
                    disabled=(
                        st.session_state.page
                        >= total_pages - 1
                    ),
                    help="Next page",
                ):

                    st.session_state.page += 1
                    st.rerun()


    else:

        st.info(
            "No transcripts available. "
            "Please upload a transcript first."
        )


# Upload work

if selected_page == "Upload Transcript":

    st.write(
        "Upload Transcript for Examine!"
    )


    uploaded_file = st.file_uploader(
        "Choose a file",
        type=["json"]
    )


    if uploaded_file is not None:

        # Upload button

        upload_button = st.button(
            "Upload Transcript",
            type="primary"
        )


        if upload_button:

            # --------------------------------
            # Create save folder
            # --------------------------------

            save_folder = "saved_transcript"

            os.makedirs(
                save_folder,
                exist_ok=True
            )


            file_path = os.path.join(
                save_folder,
                uploaded_file.name
            )


            # --------------------------------
            # Save uploaded file
            # --------------------------------

            with open(
                file_path,
                "wb"
            ) as f:

                f.write(
                    uploaded_file.getbuffer()
                )


            st.success(
                f"'{uploaded_file.name}' uploaded successfully!"
            )


            # --------------------------------
            # Preview
            # --------------------------------

            st.subheader(
                "File Preview"
            )


            file_extension = os.path.splitext(
                uploaded_file.name
            )[1].lower()


            try:

                # ==============================
                # CSV
                # ==============================

                if file_extension == ".csv":

                    uploaded_file.seek(0)

                    df = pd.read_csv(
                        uploaded_file
                    )

                    st.dataframe(
                        df,
                        use_container_width=True,
                        height=400
                    )

                    st.caption(
                        f"Rows: {df.shape[0]} | "
                        f"Columns: {df.shape[1]}"
                    )


                # ==============================
                # Excel
                # ==============================

                elif file_extension in [
                    ".xlsx",
                    ".xls"
                ]:

                    uploaded_file.seek(0)

                    df = pd.read_excel(
                        uploaded_file
                    )

                    st.dataframe(
                        df,
                        use_container_width=True,
                        height=400
                    )

                    st.caption(
                        f"Rows: {df.shape[0]} | "
                        f"Columns: {df.shape[1]}"
                    )


                # ==============================
                # JSON
                # ==============================

                elif file_extension == ".json":

                    uploaded_file.seek(0)

                    json_data = json.load(
                        uploaded_file
                    )

                    st.json(
                        json_data
                    )


                # ==============================
                # TXT
                # ==============================

                elif file_extension == ".txt":

                    uploaded_file.seek(0)

                    text_data = uploaded_file.read().decode(
                        "utf-8"
                    )

                    st.text_area(
                        "Transcript Content",
                        text_data,
                        height=400
                    )


            except Exception as e:

                st.error(
                    f"Unable to preview file: {str(e)}"
                )


if selected_page == "About":

    st.write(
        "About the Application!"
    )