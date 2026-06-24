import streamlit as st
import boto3
from botocore.exceptions import ClientError
import humanize
 
st.set_page_config(page_title="CloudVault", page_icon="☁️", layout="wide")
st.title("☁️ CloudVault — S3 File Manager")
 
# ── Step 1: Credentials in sidebar ───────────────────────────────────────────
with st.sidebar:
    st.header("AWS Credentials")
    key_id  = st.text_input("Access Key ID",     type="password")
    secret  = st.text_input("Secret Access Key", type="password")
    region  = st.selectbox("Region", ["us-east-1", "us-east-2", "us-west-1",
                                       "ap-south-1", "eu-west-1"])
    bucket  = st.text_input("Bucket Name", placeholder="my-bucket-name")
 
# ── Step 2: Build S3 client ───────────────────────────────────────────────────
s3 = boto3.client("s3",
    aws_access_key_id=key_id,
    aws_secret_access_key=secret,
    region_name=region)
 
# ── Step 3: Stop if no bucket entered ────────────────────────────────────────
if not bucket:
    st.info("Enter your AWS credentials and bucket name in the sidebar.")
    st.stop()
 
# ── Step 4: Upload ────────────────────────────────────────────────────────────
st.subheader("Upload")
file = st.file_uploader("Choose a file")
if file and st.button("Upload"):
    try:
        s3.upload_fileobj(file, bucket, file.name)
        st.success(f"Uploaded '{file.name}' successfully!")
        st.rerun()
    except ClientError as e:
        st.error(e.response["Error"]["Message"])
 
# ── Step 5: List & manage files ───────────────────────────────────────────────
st.subheader("Files")
try:
    response = s3.list_objects_v2(Bucket=bucket)
    files    = response.get("Contents", [])
except ClientError as e:
    st.error(e.response["Error"]["Message"])
    st.stop()
 
if not files:
    st.write("Bucket is empty.")
else:
    for f in files:
        col1, col2, col3, col4 = st.columns([3, 1, 1, 1])
        col1.write(f["Key"])
        col2.write(humanize.naturalsize(f["Size"]))
 
        # Download
        with col3:
            if st.button("Download", key=f"dl_{f['Key']}"):
                obj  = s3.get_object(Bucket=bucket, Key=f["Key"])
                data = obj["Body"].read()
                st.download_button("Save", data, f["Key"], key=f"save_{f['Key']}")
 
        # Delete
        with col4:
            if st.button("Delete", key=f"del_{f['Key']}"):
                s3.delete_object(Bucket=bucket, Key=f["Key"])
                st.success(f"Deleted '{f['Key']}'")
                st.rerun()