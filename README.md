# Logical Clock Simulator

## Thông tin sinh viên

- Họ và tên: Nguyễn Trung Hiếu
- MSSV: N23DCCN088

## Mục tiêu

Mô phỏng ba tiến trình đồng thời sử dụng Lamport clock và vector clock. Sự kiện nhận cập nhật đồng hồ Lamport theo `max(local, remote) + 1` và hợp nhất vector theo từng thành phần.

## Công nghệ

- Python 3.10 trở lên
- `threading` và `queue` (thư viện chuẩn)

## Cài đặt

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Chạy

```powershell
python logical_clock.py
```

## Kiểm thử

```powershell
python -m pytest -q
```
