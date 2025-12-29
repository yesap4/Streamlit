import streamlit as st
name = text_input = st.text_input('Enter your name: ')

st.title(f'Welcome {name} to  AP\'s Chai App')
st.subheader('Brewed with Streamlit')
st.text('I know you love chai! So do I. Let me help you brew your perfect cup of chai.')
st.write('Can you tell me your favourite chai.')
st.write('Choose your favourite variety of chai')
chai = st.selectbox('Select your favourite chai', ['Normal Chai','Kuhlad Chai','Masala Chai', 'Ginger Chai', 'Cardamom Chai', 'Black Tea'])
st.write(f'Excellent Choice! I love the fragnance of {chai}.')

cups = st.number_input(f'Ok, {name} How many cups of chai do you want?', min_value = 1, max_value = 10,step = 1 )
st.write(f'Ok, {name} {cups} cups of Chai will be Ready Soon...')
if st.button('Make Chai'):
    st.success('Your chai is being brewed!')

tea_type = st.radio('Pick your chai base: ',['Milk','Water','Milk + Water'])

st.write(f'Great! You have selected {tea_type} as your chai base.')

no_sweet = st.checkbox('Do you have diabetes? ')

if no_sweet:

    st.write('Sorry, we cannot add sugar to your chai!')

    st.write('But we can add jaggery instead!')
 
    amt = st.radio('How much jaggery do you want to add? ',['1 spoon', '2 spoon','3 spoon','4 spoon','5 spoon'])    
 
    st.write(f'Ok, {amt} of jagger will be addded to your chai!')


sweet = st.checkbox('You do not have diabetes. ')

if sweet:
    sweetener = st.radio('Choose your sweetener:',['Sugar', 'Honey','Jaggery']) 

    if sweetener == 'Sugar':

        amt = st.slider('Select amount of sugar :', 0,5,0)   
        if amt == 1:
            st.write(f'Ok, {amt} spoon of sugar will be addded to your chai!')   
        else:
            st.write(f'Ok, {amt} spoons of sugar will be addded to your chai!')


    if sweetener == 'Honey':

        amt = st.slider('Select amount of honey :', 0,5,0)
        st.write(f'Ok, {amt} spoons of Honey will be added to your chai! ')

    if sweetener == 'Jaggery':
        amt = st.selectbox('How much jaggery do you want to add? ',['1 spoon', '2 spoon','3 spoon','4 spoon','5 spoon'])        

ingre = st.selectbox('Do you want to add Masala in you chai?', ['Elaichi (Cardamom)', 'Kali Mirch (Black Pepper)', 'Laung (Cloves)', 'Dalchini (Cinnamon)', 'Adrak (Ginger)']) 

if ingre:
    st.write(f'Ok, {ingre} has been added to your chai!')

st.write('Step back!, Chai splashes may fly by.')

st.write(' * Pouring Chai from kettle into glass.')

serving = st.write(f'{name} Your {cups} cups of chai with {tea_type} base and {ingre} is ready to be served! Enjoy your Chai Time!')
greets = st.subheader('Have a great day ahead!')
st.subheader('Enjoy your cup of Chai!')
st.subheader(f'{name} Visit again!')