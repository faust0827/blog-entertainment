#!/usr/bin/env python3
import sys
from pathlib import Path
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ["https://www.googleapis.com/auth/blogger"]
HERE = Path(__file__).resolve().parent
CLIENT_SECRET = HERE / "client_secret.json"
TOKEN = HERE / "token.json"

flow = InstalledAppFlow.from_client_secrets_file(str(CLIENT_SECRET), SCOPES)
flow.redirect_uri = "http://localhost"
auth_url, _ = flow.authorization_url(prompt="consent", access_type="offline")

print("=== 아래 URL을 브라우저에서 열어주세요 ===")
print(auth_url)
print()
print("승인 후 리디렉션된 URL의 code= 값을 여기에 붙여넣으세요:")
code = input("code: ").strip()

flow.fetch_token(code=code)
creds = flow.credentials
TOKEN.write_text(creds.to_json(), encoding="utf-8")
print("인증 완료. 토큰 저장: " + str(TOKEN))

from googleapiclient.discovery import build
service = build("blogger", "v3", credentials=creds)
blogs = service.blogs().listByUser(userId="self").execute()
print("연결된 블로그:")
for b in blogs.get("items", []):
    print("  - " + b["name"] + ": " + b["url"] + " (ID: " + b["id"] + ")")