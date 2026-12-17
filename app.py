import streamlit as st
from translator import language_names, translate, speak, speakable

st.set_page_config(page_title="Language Translator", page_icon="🌐")
st.title("🌐 Language Translation Tool")
st.caption("Type text, pick languages, get an instant translation. Built for CodeAlpha AI Internship (Task 1).")

names = language_names()
st.session_state.setdefault("result", None)


def swap_languages():
    # Runs before the widgets are drawn, so changing their values is allowed
    st.session_state.src, st.session_state.tgt = st.session_state.tgt, st.session_state.src

col1, col_swap, col2 = st.columns([5, 1, 5])
with col1:
    source = st.selectbox("From", ["auto"] + names, index=0,
                          format_func=lambda x: "Detect language" if x == "auto" else x.title(), key="src")
with col_swap:
    st.write("")
    st.write("")
    st.button("⇄", help="Swap languages", on_click=swap_languages,
              disabled=st.session_state.src == "auto")
with col2:
    target = st.selectbox("To", names, index=names.index("hindi"), format_func=str.title, key="tgt")

text = st.text_area("Enter text", height=150, max_chars=5000, placeholder="Type or paste text here...")
st.caption(f"{len(text)}/5000 characters")

if st.button("Translate", type="primary", use_container_width=True):
    try:
        with st.spinner("Translating..."):
            st.session_state.result = {"text": translate(text, source, target), "target": target}
    except ValueError as e:
        st.warning(str(e))
    except Exception as e:
        st.error(f"Translation failed. Check your internet connection and try again.\n\n{e}")

res = st.session_state.result
if res:
    st.subheader(f"Translation ({res['target'].title()})")
    st.code(res["text"], language=None, wrap_lines=True)  # hover the box: built-in copy button
    st.caption("📋 Use the copy icon at the top-right of the box above.")
    if speakable(res["target"]):
        if st.button("🔊 Listen"):
            try:
                st.audio(speak(res["text"], res["target"]), format="audio/mp3")
            except Exception as e:
                st.error(f"Text-to-speech failed: {e}")
    else:
        st.info("Text-to-speech isn't available for this language.")
