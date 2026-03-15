import streamlit as st
st.title('Calcii')
a = st.text_input('enter the number')
b = st.text_input('enter 2nd number')
add = st.button("add(+)",type='primary')
if add:
    sum= (int(a)+int(b))
    st.write(sum)
sub = st.button("sub(-)",type='primary')
if sub:
    st.write(int(a)-int(b))
mul = st.button("multiply(*)",type='primary')
if mul:
    st.write(int(a)*int(b))
div = st.button("divide(/)",type='primary')
if div:
    st.write(int(a)/int(b))
exp = st.button("exponential(^)",type='primary')
if exp:
    st.write(int(a)**int(b))
