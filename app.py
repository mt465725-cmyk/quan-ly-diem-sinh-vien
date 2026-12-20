import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
# 1. CAU HINH TRANG WEB
st.set_page_config(
    page_title="Quan ly diem sinh vien",
    page_icon="🧸ྀི",
    layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng quản lý điểm và xếp loại sinh viên.")
# 2. TAO DU LIEU
data = {
    "Ho_ten": [
        "An", "Binh", "Chi", "Dung", "Ha",
        "Lan", "Minh", "Nam", "Phuc", "Trang"],
    "Chuyen_can": [8, 9, 7, 10, 8, 6, 9, 7, 8, 10],
    "Giua_ky": [7, 8, 8, 9, 7, 6, 9, 8, 7, 9],
    "Cuoi_ky": [8, 9, 7, 9, 8, 7, 8, 8, 9, 10]}
df = pd.DataFrame(data)
# 3. TINH DIEM TONG KET
df["Tong_ket"] = (
    df["Chuyen_can"] * 0.2
    + df["Giua_ky"] * 0.3
    + df["Cuoi_ky"] * 0.5
).round(2)
# 4. XEP LOAI
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"
df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)
# 5. HIEN THI BANG DIEM
st.subheader("1. Bảng điểm sinh viên")
bang_diem = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"})
st.dataframe(bang_diem, use_container_width=True) 
# 6. THONG KE
st.subheader("2. Thống kê kết quả học tập")
diem_tb = df["Tong_ket"].mean()
cao_nhat = df.loc[df["Tong_ket"].idxmax()]
thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sinh_vien_dat = (df["Tong_ket"] >= 5).sum()
col1, col2, col3 = st.columns(3)
col1.metric("Điểm trung bình", round(diem_tb, 2))
col2.metric("Số sinh viên đạt", so_sinh_vien_dat)
col3.metric("Tổng số sinh viên", len(df))
st.write("Sinh viên có điểm cao nhất:",
         cao_nhat["Ho_ten"], "-", cao_nhat["Tong_ket"])
st.write("Sinh viên có điểm thấp nhất:",
         thap_nhat["Ho_ten"], "-", thap_nhat["Tong_ket"])
# 7. CHON SINH VIEN
st.subheader("3. Tra cứu thông tin sinh viên")
ten_sv = st.selectbox(
    "Chọn sinh viên:",
    df["Ho_ten"])
sv = df[df["Ho_ten"] == ten_sv].iloc[0]
st.write("Họ tên:", sv["Ho_ten"])
st.write("Điểm chuyên cần:", sv["Chuyen_can"])
st.write("Điểm giữa kỳ:", sv["Giua_ky"])
st.write("Điểm cuối kỳ:", sv["Cuoi_ky"])
st.write("Điểm tổng kết:", sv["Tong_ket"])
st.write("Xếp loại:", sv["Xep_loai"])
# 8. VE BIEU DO
st.subheader("4. Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 5))
ax.barh(df["Ho_ten"], df["Tong_ket"])
ax.set_title("TỔNG ĐIỂM KẾT QUẢ CỦA 10 SINH VIÊN")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên sinh viên")
ax.set_xlim(0, 10)
st.pyplot(fig)
# 9. THÔNG TIN NGƯỜI TẠO
st.divider()
st.caption("Người tạo ứng dụng: Trương Minh Hoàng")
st.caption("MSSV: 051208009070")
