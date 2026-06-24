# ☁️ CloudVault — AWS S3 File Manager

A clean, dark-themed Streamlit web app for managing files in AWS S3 buckets — upload, download, and delete with a polished UI built on top of `boto3`.

---

## Features

- **Upload** files directly to any S3 bucket (supports multiple files at once)
- **Download** files with one click
- **Delete** files with a confirmation step to prevent accidents
- **Live bucket stats** — file count, total size, last upload date
- **IAM-based auth** — enter credentials in the sidebar UI or use environment variables
- **Multi-bucket support** — auto-lists all buckets your IAM user can access

---

## Setup

### 1. Clone & install

```bash
git clone https://github.com/yourname/cloudvault
cd cloudvault
pip install -r requirements.txt
```

### 2. AWS IAM Setup (Free Tier)

1. Log in to [AWS Console](https://console.aws.amazon.com)
2. Go to **IAM → Users → Create user**
3. Attach policy: `AmazonS3FullAccess` (or a custom scoped policy below)
4. Go to **Security credentials → Create access key**
5. Copy the **Access Key ID** and **Secret Access Key**

#### Recommended scoped IAM policy (least privilege)

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "s3:ListBucket",
        "s3:GetObject",
        "s3:PutObject",
        "s3:DeleteObject"
      ],
      "Resource": [
        "arn:aws:s3:::YOUR-BUCKET-NAME",
        "arn:aws:s3:::YOUR-BUCKET-NAME/*"
      ]
    },
    {
      "Effect": "Allow",
      "Action": "s3:ListAllMyBuckets",
      "Resource": "*"
    }
  ]
}
```

### 3. Configure credentials

**Option A — Sidebar UI (recommended for demo)**
Enter your credentials directly in the app sidebar. They're stored only in session state and never persisted.

**Option B — Environment variables**
```bash
cp .env.example .env
# Edit .env with your actual credentials
```

### 4. Run the app

```bash
streamlit run app.py
```

App runs at `http://localhost:8501`

---

## Project Structure

```
cloudvault/
├── app.py               # Main Streamlit application
├── requirements.txt     # Python dependencies
├── .env.example         # Credential template
├── .gitignore           # Excludes .env and secrets
└── .streamlit/
    └── config.toml      # Dark theme + upload size config
```

---

## AWS Free Tier Notes

- S3 Free Tier: **5 GB storage**, **20,000 GET requests**, **2,000 PUT requests** per month
- No EC2 needed — runs locally or on any free Python host (Streamlit Cloud, Render, Railway)
- Streamlit Cloud deployment: add credentials to `st.secrets` instead of `.env`

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.11+ | Language |
| Streamlit | Web UI framework |
| boto3 | AWS SDK for Python |
| python-dotenv | Local credential management |
| humanize | Human-readable file sizes |

---

## Security Notes

- **Never commit `.env`** — it's in `.gitignore`
- For production: use IAM roles (not user keys), enable S3 bucket versioning, and restrict bucket policies by IP or VPC
- MFA delete can be enabled on the bucket for extra protection against accidental deletions
