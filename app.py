import streamlit as st
import pdfplumber
import pandas as pd
import io
import os

# Page configuration
st.set_page_config(
    page_title="PDF Table Extractor",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for premium look
st.markdown("""
<style>
    .main {
        background-color: #f8f9fa;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #007bff;
        color: white;
        font-weight: bold;
        border: none;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #0056b3;
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
    }
    .upload-container {
        border: 2px dashed #007bff;
        border-radius: 10px;
        padding: 20px;
        text-align: center;
        background-color: white;
        margin-bottom: 20px;
    }
    h1, h2, h3 {
        color: #343a40;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    .extracted-table {
        background-color: white;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        margin-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)

def extract_tables_from_pdf(pdf_file):
    all_tables = []
    with pdfplumber.open(pdf_file) as pdf:
        for i, page in enumerate(pdf.pages):
            tables = page.extract_tables()
            for j, table in enumerate(tables):
                # Clean table data
                df = pd.DataFrame(table[1:], columns=table[0])
                # Drop rows with all None/Empty values
                df = df.dropna(how='all').reset_index(drop=True)
                if not df.empty:
                    all_tables.append({
                        "page": i + 1,
                        "table_id": j + 1,
                        "df": df
                    })
    return all_tables

def to_excel(tables):
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        for i, table_data in enumerate(tables):
            sheet_name = f"Page_{table_data['page']}_Table_{table_data['table_id']}"
            # Excel sheet names have a limit of 31 characters
            if len(sheet_name) > 31:
                sheet_name = f"Table_{i+1}"
            table_data['df'].to_excel(writer, index=False, sheet_name=sheet_name)
    return output.getvalue()

# Sidebar
with st.sidebar:
    st.image("https://www.gstatic.com/images/branding/product/2x/pdf_64dp.png", width=64)
    st.title("PDF To Excel")
    st.info("Upload a PDF file to extract all tables and save them to an Excel file.")
    st.markdown("---")
    st.markdown("### How to use:")
    st.markdown("1. Upload your PDF file.")
    st.markdown("2. Preview extracted tables.")
    st.markdown("3. Click 'Download Excel' to save.")

# Main content
st.title("📄 PDF Table Extractor")
st.markdown("Biến dữ liệu từ PDF thành bảng Excel một cách nhanh chóng và chính xác.")

uploaded_file = st.file_uploader("Chọn file PDF của bạn", type="pdf")

if uploaded_file is not None:
    st.success(f"Đã tải lên file: {uploaded_file.name}")
    
    with st.spinner("Đang trích xuất dữ liệu bảng..."):
        try:
            extracted_tables = extract_tables_from_pdf(uploaded_file)
            
            if not extracted_tables:
                st.warning("Không tìm thấy bảng nào trong file PDF này.")
            else:
                st.subheader(f"🔍 Đã tìm thấy {len(extracted_tables)} bảng")
                
                for idx, table_data in enumerate(extracted_tables):
                    with st.expander(f"Bảng {idx + 1} (Trang {table_data['page']})", expanded=True):
                        st.dataframe(table_data['df'], use_container_width=True)
                
                st.markdown("---")
                
                # Excel Download Button
                excel_data = to_excel(extracted_tables)
                st.download_button(
                    label="📥 Tải xuống toàn bộ bảng (Excel)",
                    data=excel_data,
                    file_name=f"{os.path.splitext(uploaded_file.name)[0]}_tables.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    key='download-btn'
                )
                
        except Exception as e:
            st.error(f"Đã xảy ra lỗi trong quá trình xử lý: {str(e)}")
else:
    # Placeholder when no file is uploaded
    st.info("Vui lòng tải lên một file PDF để bắt đầu.")
    
    # Show example data if docpdf.pdf exists in the workspace
    local_pdf = "docpdf.pdf"
    if os.path.exists(local_pdf):
        if st.button(f"Sử dụng file mẫu: {local_pdf}"):
            with open(local_pdf, "rb") as f:
                # We can't easily "upload" it back to the file_uploader, but we can process it
                extracted_tables = extract_tables_from_pdf(local_pdf)
                if extracted_tables:
                    st.subheader(f"🔍 Đã tìm thấy {len(extracted_tables)} bảng từ file {local_pdf}")
                    for idx, table_data in enumerate(extracted_tables):
                        with st.expander(f"Bảng {idx + 1} (Trang {table_data['page']})", expanded=True):
                            st.dataframe(table_data['df'], use_container_width=True)
                    
                    excel_data = to_excel(extracted_tables)
                    st.download_button(
                        label="📥 Tải xuống toàn bộ bảng (Excel)",
                        data=excel_data,
                        file_name="example_tables.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )

st.markdown("---")
st.caption("Phát triển bởi Antigravity AI")
