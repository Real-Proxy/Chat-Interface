import streamlit as st

from model_client import get_response
from test_data import TEST_DATA


st.set_page_config(
    page_title="ChatBot",
    page_icon="💬",
    layout="wide",
)


st.title("ChatBot")


heading_col1, heading_col2 = st.columns(2)

with heading_col1:
    st.subheader("Transcript")

with heading_col2:
    st.subheader("Predicted Question")

st.divider()

# Configuration
ITEMS_PER_PAGE = 10


# Session state
if "page" not in st.session_state:
    st.session_state.page = 0

if "responses" not in st.session_state:
    st.session_state.responses = {}


# Pagination
total_items = len(TEST_DATA)

total_pages = (
    total_items + ITEMS_PER_PAGE - 1
) // ITEMS_PER_PAGE

start_index = st.session_state.page * ITEMS_PER_PAGE

end_index = min(
    start_index + ITEMS_PER_PAGE,
    total_items,
)

page_data = TEST_DATA[start_index:end_index]


# Space for fixed headings
st.markdown("<div style='height: 45px'></div>", unsafe_allow_html=True)


# Display records
for local_index, test_case in enumerate(page_data):

    index = start_index + local_index

    context = test_case["context"]
    predicted_question = test_case["predicted_question"]

    transcript_col, predicted_col = st.columns(2)


    # Transcript
    with transcript_col:

        st.caption(f"S.No: {test_case['s_no']}  |  "f"Turn: {test_case['turn_index']}")

        # Transcript + arrow
        text_col, arrow_col = st.columns([20, 1])

        with text_col:

            st.markdown(
                context.replace("\n", "  \n")
            )

        with arrow_col:

            run_model = st.button(
                "→",
                key=f"run_{index}",
                help="Send this context to the model",
            )

    
    # Predicted Question
    with predicted_col:

        if index in st.session_state.responses:

            result = st.session_state.responses[index]

            st.write(
                result["predicted_question"]
            )

            if result["model_response"] is not None:

                st.caption("Model Response")

                st.write(
                    result["model_response"]
                )


    # Model call
    if run_model:

        model_response = get_response(context)

        st.session_state.responses[index] = {
            "predicted_question": predicted_question,
            "model_response": model_response,
        }

        st.rerun()

    st.divider()



# Bottom pagination
previous_col, page_col, next_col = st.columns(
    [1, 4, 1]
)


with previous_col:

    if st.button(
        "←",
        disabled=st.session_state.page == 0,
        help="Previous page",
    ):
        st.session_state.page -= 1
        st.rerun()


with page_col:

    st.markdown(
        f"<div style='text-align: center; "
        f"color: #666; padding-top: 6px;'>"
        f"{st.session_state.page + 1} / {total_pages}"
        f"</div>",
        unsafe_allow_html=True,
    )


with next_col:

    if st.button(
        "→",
        disabled=st.session_state.page >= total_pages - 1,
        help="Next page",
    ):
        st.session_state.page += 1
        st.rerun()