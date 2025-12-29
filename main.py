import streamlit as st

st.title('Hello Chai App')
st.subheader('Brewed with Streamlit')
st.text('Welcome to your first interactive app')
st.write('Choose your favourite variety of chai')

chai = st.selectbox('Select your fav. chai', ['Normal Chai','Kuhlad Chai','Masala Chai', 'Ginger Chai', 'Cardamom Chai', 'Black Tea'])
st.write(f'Excellent Choice! You have selected {chai}.')


if st.button('Make Chai'):
    st.success('Your chai is being brewed!')

tea_type = st.radio('Pick your chai base: ',['Milk','Water','Milk + Water'])

st.write(f'Great! You have selected {tea_type} as your chai base.')

sweet = st.checkbox('Do you have diabetes? ')

if sweet:

    st.write('Sorry, we cannot add sugar to your chai!')

    st.write('But we can add jaggery instead!')
 
    amt = st.radio('How much jaggery do you want to add? ',['1 spoon', '2 spoon','3 spoon','4 spoon','5 spoon'])    
 
    st.write(f'Ok, {amt} of jagger will be addded to your chai!')


no_sweet = st.checkbox('You do not have diabetes. ')

if no_sweet:
    sweetener = st.radio('Choose your sweetener:',['Sugar', 'Honey','Jaggery']) 

    if sweetener == 'Sugar':

        amt = st.slider('Select amount of sugar :', 0,5,2)   

    if sweetener == 'Honey':

        amt = st.slider('Select amount of honey :', 0,5,2)

    if sweetener == 'Jaggery':
        amt = st.selectbox('How much jaggery do you want to add? ',['1 spoon', '2 spoon','3 spoon','4 spoon','5 spoon'])        

ingre = st.selectbox('Do you want to add Masala in you chai?', ['Elaichi (Cardamom)', 'Kali Mirch (Black Pepper)', 'Laung (Cloves)', 'Dalchini (Cinnamon)', 'Adrak (Ginger)']) 

if ingre:
    st.write(f'Ok, {ingre} has been added to your chai!')
