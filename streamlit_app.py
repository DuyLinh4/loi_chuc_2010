import streamlit as st

st.set_page_config(page_title="Lời chúc 20/10 💐", page_icon="🌸")

st.title("💌 Gửi lời chúc 20/10")
st.write("Nhập tên bạn vào ô bên dưới để nhận lời chúc đặc biệt ✨")

choice = st.text_input("👉 Nhập tên của bạn:")

if st.button("Nhận lời chúc 🎁"):
    if choice == "Đoàn Quỳnh Hương":
        st.success("Chúc Quỳnh Hương có một ngày 20/10 thật vui vẻ, luôn xinh đẹp, và thành công nhé, 8386💐💐")
    elif choice == "Đỗ Thị Huyền Trang":
        st.success("Chúc Huyền Trang có một ngày 20/10 thật vui vẻ, luôn xinh đẹp, thành công nhé mặc dù t đ biết m chọn cái j :>>")
    elif choice == "Nguyễn Hà Vy":
        st.success("Chúc Hà Vy có một ngày 20/10 thật vui vẻ, luôn xinh đẹp, cố cao thêm 5cm là đc r, 8386 nhé💐")
    elif choice == "Nguyễn Hà Thương":
        st.success("Chúc Hà Thương có một ngày 20/10, luôn xinh đẹp, luôn vui vẻ, và thành công nhé💐🇨🇳🍀")
    elif choice == "Lê Hoàng Kim Ngân":
        st.success("Chúc Kim Ngân một ngày 20/10, luôn xinh đẹp, giỏi giang, vui vẻ, và thành công nha🎉")
    else:
        st.error("Nhập sai tên rồi kìa 😃")
