import streamlit as st
from mathparse import mathparse
# комментарий

st.title('Калькулятор')

# проверяем что ключ equasion есть в st.session_state
if 'equasion' not in st.session_state:
    st.session_state.equasion = ''

st.write('Введите выражение:')

def add_digit(digit):
    st.session_state.equasion += str(digit)



def solve():
    if not st.session_state.equasion.strip():
        st.session_state.equasion = ''
    elif st.session_state.equasion.isalpha():
        st.session_state.equasion = 'Ошибка, числовое введите выражение для вычисления'
    else:
        try:
            result = mathparse.parse(st.session_state.equasion)
            st.session_state.equasion = str(result)
            return result
        except:
            st.session_state.equasion = 'Ошибка'

def negation():
    if not st.session_state.equasion.strip():
        st.session_state.equasion = ''
    elif st.session_state.equasion.isalpha():
        st.session_state.equasion = 'Ошибка, числовое введите выражение для вычисления'
    else:
        try:
            result = mathparse.parse(st.session_state.equasion) * -1
            st.session_state.equasion = str(result)
            return result
        except:
            st.session_state.equasion = 'Ошибка'




equasion = st.text_input('Введите выражение:', key = 'equasion', on_change=solve)

def deletion():
    st.session_state.equasion = ''

preview = ""

eq = st.session_state.equasion
if eq and eq != 'Ошибка':
    try:
        res = mathparse.parse(eq.replace(',', '.'))
        # показываем превью если результат отличается от ввода
        if str(res) != eq.replace(',', '.'):
            preview = f"= {res}"
    except Exception:
        preview = ""

st.caption(preview if preview else " ")

col1, col2, col3, col4 = st.columns(4, gap="xxsmall")

with col1:
    number7 = st.button('7', width="stretch", on_click=add_digit, args=("7",))
    number4 = st.button('4', width="stretch", on_click=add_digit, args=("4",))
    number1 = st.button('1', width="stretch", on_click=add_digit, args=("1",))
    negationbutton = st.button('+/-', width="stretch", on_click=negation, args=())
    deletionbutton = st.button('C', width="stretch", on_click=deletion) 
    deletionbutton1 = st.button('C1', width="stretch", on_click=lambda: st.session_state.update({"equasion": ''})) 

with col2:
    number8 = st.button('8', width="stretch", on_click=add_digit, args=("8",))
    number5 = st.button('5', width="stretch", on_click=add_digit, args=("5",))
    number2 = st.button('2', width="stretch", on_click=add_digit, args=("2",))
    number0 = st.button('0', width="stretch", on_click=add_digit, args=("0",))

with col3:
    number9 = st.button('9', width="stretch", on_click=add_digit, args=("9",))
    number6 = st.button('6', width="stretch", on_click=add_digit, args=("6",))
    number3 = st.button('3', width="stretch", on_click=add_digit, args=("3",))
    comma = st.button(',', width="stretch", on_click=add_digit, args=(",",))


with col4:
    plus = st.button('+', width="stretch", on_click=add_digit, args=("+",))
    minus = st.button('-', width="stretch", on_click=add_digit, args=("-",))
    multiplication = st.button('*', width="stretch", on_click=add_digit, args=("*",))
    division = st.button('/', width="stretch", on_click=add_digit, args=("/",))
    solve_button = st.button('=', width="stretch", on_click=solve, args=())