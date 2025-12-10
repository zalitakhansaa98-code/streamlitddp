import streamlit as st

# halaman utama
st.title('Aplikasi Perhitungan Luas Bangun Datar')
st.header('Ini Buatan Anak SI')

menu = st.sidebar.selectbox('Menu', ['luas persegi', 'luas segitiga', 'luas lingkaran'])

if menu == 'luas persegi':
    st.write('halaman ini untuk menghitung luas persegi')
    st.image('https://www.doyanblog.com/wp-content/uploads/2023/05/rumus-luas-persegi.jpg', caption='gambar persegi')
    def luasPersegi(a):
        return a*a
    sisi = st.number_input('Silahkan Masukkan Sisi', min_value=0)

    if st.button('hitung'):
        luas = luasPersegi(sisi)
        st.success(f'luas persegi adalah {luas}')

elif menu == 'luas segitiga':
    st.write('halaman ini untuk menghitung luas segitiga')