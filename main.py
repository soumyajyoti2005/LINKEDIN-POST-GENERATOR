import streamlit as st
from few_shot import FewShotPosts
from post_generator import generate_post

# st.set_page_config(
#     layout="centered"   
# )

st.title("LinkedIn Post Generator")
fs = FewShotPosts()

col1,col2,col3 = st.columns(3)
generate = False

with col1:
    topic = st.selectbox(
        "Tag",
        options=fs.get_tags(),
        key="Topic"
    )

with col2:
    language = st.selectbox(
        "Language",
        options=["English"],
        key="lang"
    )

with col3:
    length = st.selectbox(
        "Length",
        options=["Short","Medium","Large"],
        key="length"
    )
    if st.button("Generate"):
        generate = True

if generate :
     st.write("Generated Post: ")
post_container = st.container(height=500)
       

    