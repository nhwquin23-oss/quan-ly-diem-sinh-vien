import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
data = {
    "Họ và tên": [
        "Nguyễn Văn An", "Trần Thị Bình",
        "Lê Minh Chi", "Phạm Văn Dũng",
        "Hoàng Thị Hà", "Nguyễn Thị Lan",
        "Trần Văn Minh", "Lê Hoàng Nam",
        "Phạm Minh Phúc", "Đỗ Thị Trang"
    ],
    "Điểm chuyên cần": [9, 8, 7, 10, 8, 9, 7, 8, 9, 10],
    "Điểm giữa kỳ": [8, 7, 8, 9, 8, 7, 9, 6, 8, 9],
    "Điểm cuối kỳ": [8, 9, 6, 8, 7, 8, 9, 8, 7, 9]
}

df = pd.DataFrame(data)

df["Tổng kết"] = (
    df["Điểm chuyên cần"] * 0.2
    + df["Điểm giữa kỳ"] * 0.3
    + df["Điểm cuối kỳ"] * 0.5
).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

st.subheader("1. Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True)

st.subheader("2. Thống kê kết quả")

st.metric("Điểm trung bình", round(df["Tổng kết"].mean(), 2))

cao_nhat = df.loc[df["Tổng kết"].idxmax()]
thap_nhat = df.loc[df["Tổng kết"].idxmin()]

st.write("Sinh viên có điểm cao nhất:", cao_nhat["Họ và tên"])
st.write("Điểm:", cao_nhat["Tổng kết"])

st.write("Sinh viên có điểm thấp nhất:", thap_nhat["Họ và tên"])
st.write("Điểm:", thap_nhat["Tổng kết"])

st.write("Số sinh viên đạt:", (df["Tổng kết"] >= 5).sum())

st.subheader("3. Tra cứu điểm sinh viên")

ten = st.selectbox("Chọn sinh viên:", df["Họ và tên"])

sv = df[df["Họ và tên"] == ten].iloc[0]

st.write("Họ và tên:", sv["Họ và tên"])
st.write("Điểm chuyên cần:", sv["Điểm chuyên cần"])
st.write("Điểm giữa kỳ:", sv["Điểm giữa kỳ"])
st.write("Điểm cuối kỳ:", sv["Điểm cuối kỳ"])
st.write("Điểm tổng kết:", sv["Tổng kết"])
st.write("Xếp loại:", sv["Xếp loại"])

st.subheader("4. Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(10, 5))
ax.barh(df["Họ và tên"], df["Tổng kết"])
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ và tên")
ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlim(0, 10)
fig.tight_layout()

st.pyplot(fig)
plt.close(fig)

st.markdown("---")
st.caption("Người tạo ứng dụng: [Phạm Đỗ Như Quỳnh] - MSSV: [051308009527]")
