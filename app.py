
# QUẢN LÝ ĐIỂM SINH VIÊN BẰNG STREAMLIT

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# #1. Tạo DataFrame

data = {
    "Họ và tên": ["An", "Bình", "Chi", "Dũng", "Hà",
                  "Lan", "Minh", "Nam", "Phúc", "Trang"],

    "Điểm chuyên cần": [9, 8, 7, 9, 8, 7, 9, 8, 8, 10],

    "Điểm giữa kỳ": [8, 7, 8, 9, 7, 8, 9, 7, 8, 9],

    "Điểm cuối kỳ": [8, 9, 6, 8, 9, 7, 8, 9, 7, 10]
}

df = pd.DataFrame(data)

# #2. Tính điểm tổng kết

df["Điểm tổng kết"] = (
    0.2 * df["Điểm chuyên cần"]
    + 0.3 * df["Điểm giữa kỳ"]
    + 0.5 * df["Điểm cuối kỳ"]
)

# #3. Xếp loại sinh viên

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = df["Điểm tổng kết"].apply(xep_loai)

# #4. Thống kê

diem_trung_binh = df["Điểm tổng kết"].mean()

sinh_vien_cao_nhat = df.loc[
    df["Điểm tổng kết"].idxmax()
]

sinh_vien_thap_nhat = df.loc[
    df["Điểm tổng kết"].idxmin()
]

so_sinh_vien_dat = (
    df["Điểm tổng kết"] >= 5
).sum()

# #5. Tiêu đề Web App

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

st.subheader("Bảng điểm của 10 sinh viên")

# Hiển thị bảng điểm
st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)

# #6. Hiển thị thống kê

st.subheader("THỐNG KÊ KẾT QUẢ HỌC TẬP")

col1, col2 = st.columns(2)
col3, col4 = st.columns(2)

col1.metric(
    "Điểm trung bình của lớp",
    f"{diem_trung_binh:.2f}"
)

col2.metric(
    "Điểm tổng kết cao nhất",
    f"{sinh_vien_cao_nhat['Điểm tổng kết']:.2f}"
)

col3.metric(
    "Điểm tổng kết thấp nhất",
    f"{sinh_vien_thap_nhat['Điểm tổng kết']:.2f}"
)

col4.metric(
    "Số sinh viên đạt",
    so_sinh_vien_dat
)

st.write(
    "Sinh viên có điểm cao nhất:",
    sinh_vien_cao_nhat["Họ và tên"]
)

st.write(
    "Sinh viên có điểm thấp nhất:",
    sinh_vien_thap_nhat["Họ và tên"]
)

# #7. Selectbox tra cứu sinh viên

st.subheader("TRA CỨU ĐIỂM SINH VIÊN")

ten_sinh_vien = st.selectbox(
    "Vui lòng chọn sinh viên:",
    df["Họ và tên"]
)

sinh_vien = df[
    df["Họ và tên"] == ten_sinh_vien
].iloc[0]

st.write("Họ và tên:", sinh_vien["Họ và tên"])

st.write(
    "Điểm chuyên cần:",
    sinh_vien["Điểm chuyên cần"]
)

st.write(
    "Điểm giữa kỳ:",
    sinh_vien["Điểm giữa kỳ"]
)

st.write(
    "Điểm cuối kỳ:",
    sinh_vien["Điểm cuối kỳ"]
)

st.write(
    "Điểm tổng kết:",
    round(sinh_vien["Điểm tổng kết"], 2)
)

st.write(
    "Xếp loại:",
    sinh_vien["Xếp loại"]
)

# #8. Biểu đồ điểm tổng kết

st.subheader("BIỂU ĐỒ ĐIỂM TỔNG KẾT")

plt.rcParams["font.family"] = "DejaVu Sans"

fig, ax = plt.subplots(figsize=(10, 5))

ax.barh(
    df["Họ và tên"],
    df["Điểm tổng kết"]
)

ax.set_title("BIỂU ĐỒ ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ và tên sinh viên")

ax.set_xlim(0, 10)

ax.grid(
    axis="x",
    linestyle="--",
    alpha=0.5
)

plt.tight_layout()

st.pyplot(fig)

# #9. Thông tin người tạo ứng dụng

st.markdown("---")

st.caption("Người tạo ứng dụng: Nguyễn Nữ Hà Linh")
st.caption("MSSV: NHẬP MSSV CỦA BẠN")
