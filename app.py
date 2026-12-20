import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("QUẢN LÝ ĐIỂM SINH VIÊN-")

# #1. Tạo frame
data = {'Họ và tên': ['An', 'Bình', 'Chi', 'Dũng', 'Hà', 'Lan', 'Minh', 'Nam', 'Phúc', 'Trang'],
        'Điểm chuyên cần':,
        'Điểm giữa kỳ':,
        'Điểm cuối kỳ':}
df = pd.DataFrame(data)

# #2. Tính điểm tổng kết
df['Điểm tổng kết'] = (
    0.2 * df['Điểm chuyên cần']
    + 0.3 * df['Điểm giữa kỳ']
    + 0.5 * df['Điểm cuối kỳ'])
df['Điểm tổng kết'] = df['Điểm tổng kết']

# #3. Xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"
df["xep_loai"] = df["Điểm tổng kết"].apply(xep_loai)

# Hiển thị bảng điểm
st.dataframe(df)

# #4. Thống kê
diem_tb = df['Điểm tổng kết'].mean()
st.write("1. Điểm tổng kết trung bình của lớp:", round(diem_tb, 2))
sv_cao_nhat = df.loc[df['Điểm tổng kết'].idxmax()]
st.write("2. Sinh viên có điểm cao nhất:", sv_cao_nhat['Họ và tên'], "-", sv_cao_nhat['Điểm tổng kết'])
sv_thap_nhat = df.loc[df['Điểm tổng kết'].idxmin()]
st.write("3. Sinh viên có điểm thấp nhất:", sv_thap_nhat['Họ và tên'], "-", sv_thap_nhat['Điểm tổng kết'])
so_sv_dat = (df['Điểm tổng kết'] >= 5).sum()
st.write("4. Số sinh viên đạt (điểm >= 5):", so_sv_dat)

# Chọn sinh viên (Selectbox)
chon_sv = st.selectbox("Chọn sinh viên:", df['Họ và tên'])
st.write(df[df['Họ và tên'] == chon_sv])

# #5. Trực quan hóa
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(df["Họ và tên"], df["Điểm tổng kết"], color="cornflowerblue")
ax.set_title("BIỂU ĐỒ ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ và tên sinh viên")
ax.set_xlim(0, 10)
ax.grid(axis="x", linestyle="--", alpha=0.6)
st.pyplot(fig)

# Họ tên và MSSV cỡ chữ nhỏ ở cuối trang
st.caption("Họ và tên: Trần Thị Diễm Thúy - MSSV: 082308010828")
