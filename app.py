import io
import os
import zipfile
import streamlit as st

FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".csv"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Archives": [".zip", ".rar", ".tar", ".gz", ".7z"],
}

def get_category(extension):
    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category
    return "Others"

st.set_page_config(page_title="File Organizer", page_icon="🗂️")
st.title("🗂️ Web File Organizer")
st.write("Upload a batch of messy files and download them sorted into category folders.")

uploaded_files = st.file_uploader("Choose files to organize", accept_multiple_files=True)

if uploaded_files:
    zip_buffer = io.BytesIO()
    summary = []
    used_paths = set()

    with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zf:
        for uploaded_file in uploaded_files:
            filename = uploaded_file.name
            base_name, ext = os.path.splitext(filename)
            category = get_category(ext.lower())

            # Duplicate filename protection inside the zip
            candidate = f"{category}/{filename}"
            counter = 1
            while candidate in used_paths:
                candidate = f"{category}/{base_name}_{counter}{ext}"
                counter += 1
            used_paths.add(candidate)

            zf.writestr(candidate, uploaded_file.getvalue())
            summary.append(f"✅ `{filename}` → **{candidate}**")

    st.success(f"Organized {len(uploaded_files)} files!")
    for line in summary:
        st.markdown(line)

    st.download_button(
        label="⬇️ Download Organized ZIP",
        data=zip_buffer.getvalue(),
        file_name="organized_files.zip",
        mime="application/zip",
    )