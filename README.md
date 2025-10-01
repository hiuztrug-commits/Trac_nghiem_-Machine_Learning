# Quiz Pro — Flask
Web trắc nghiệm có chấm điểm, báo câu sai, viết bằng Flask.

## Chạy local (VS Code)
```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# macOS/Linux
# source .venv/bin/activate

pip install -r requirements.txt
python app.py
# truy cập http://127.0.0.1:5000
```

## Deploy nhanh (Render/Railway)
- Tạo repo GitHub, push project này.
- Render.com:
  - New > Web Service > Connect repo
  - Build command: `pip install -r requirements.txt`
  - Start command: `gunicorn app:app`
  - Chọn region gần VN
- Railway.app tương tự.

## Trỏ tên miền tuỳ chỉnh
- Mua domain (Namecheap, Porkbun, Cloudflare Registrar, v.v.).
- Vào phần DNS của domain, thêm bản ghi theo hướng dẫn của nhà cung cấp hosting (CNAME/A/AAAA).
- Ví dụ Render: Settings > Custom Domains > Add Domain -> lấy CNAME và thêm vào DNS. Đợi DNS cập nhật, bật SSL.
