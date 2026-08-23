#My first web project

# import libraries
import  streamlit as st
# number1 = 67
# number2 = 78
# Total = number1 + number2
#print("The total of the numbers is", Total)
#st.write("The total of the numbers is", Total)
st.header("File Upload")
number1=st.number_input("Enter number 1")
number2=st.number_input("Enter number 2")
number3=st.number_input("Enter number 3")
number4=st.number_input("Enter number 4")

st.button("Calculate")

st.subheader("File Upload")
st.caption("File Upload")
st.write("File Upload")
