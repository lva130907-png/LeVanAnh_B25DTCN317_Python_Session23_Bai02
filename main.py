""" 
    Câu 1: 
        Tác hại của from datetime import *:
            + Import toàn bộ tên từ thư viện vào chương trình.
            + Dễ xảy ra trùng tên (Name Collision).
            + Khó biết hàm hoặc biến đến từ đâu.
            + Làm code khó đọc và bảo trì.

        VD: 
            time = 120
            from datetime import *

        -> Nếu thư viện cũng có tên time, tên đó có thể ghi đè hoặc gây nhầm lẫn với biến time của chương trình
        -> Nên dùng import datetime hoặc from datetime import datetime

    Câu 2:
        Thư viện os cung cấp hàm tối ưu hơn os.mkdir() để tạo các thư mục lồng nhau mà không lo văng lỗi 
        nếu thư mục cha đã tồn tại: os.makedirs()
    
    Câu 3:

        ├── main.py
        │
        ├── storage/
        │   ├── __init__.py
        │   ├── disk_manager.py
        │   └── io_helper.py
        │
        └── analytics/
            ├── __init__.py
            └── time_validator.py

 """

from storage.disk_manager import calculate_disk_blocks
from storage.io_helper import safe_create_dir
from analytics.time_validator import parse_and_inspect_date


raw_files = [
    {"filename": "pod_ep1.mp3", "size_bytes": 4500, "duration_sec": 180, "upload_at": "2026-06-10"}, # Hợp lệ
    {"filename": "movie_trailer.mp4", "size_bytes": 105000, "duration_sec": 145, "upload_at": "2026-06-31"}, # Sai ngày (Tháng 6 chỉ có 30 ngày -> ValueError)
    {"filename": "clip_short.mp4", "size_bytes": 8200, "duration_sec": 15, "upload_at": "2026-05-15"} # Hợp lệ
]

success_count = 0

print("======== HỆ THỐNG QUẢN LÝ LƯU TRỮ RIKKEI MEDIA ======")

safe_create_dir("media_vault")

print("[SYSTEM] Kiểm tra hạ tầng lưu trữ... Hoàn tất.")
print("-" * 75)

for media_file in raw_files:

    upload_date = parse_and_inspect_date(media_file["upload_at"])

    print(f"\n[TỆP TIN: {media_file['filename']}]")

    if upload_date is None:
        print(f" + Trạng thái phân loại: 🔴 THẤT BẠI (Lỗi: Định dạng ngày upload '{media_file['upload_at']}' không tồn tại)")
        continue

    blocks = calculate_disk_blocks(media_file["size_bytes"])

    if media_file["filename"].endswith(".mp3"):
        folder = "audio"
    else:
        folder = "video"

    print(f" + Dung lượng thực tế: {media_file['size_bytes']:,} Bytes")

    print(f" + Số khối phân vùng (4KB Block): {blocks} Blocks")

    print(f" + Trạng thái phân loại: 🟢 HỢP LỆ (Lưu trữ vào thư mục '{folder}')")

    success_count += 1

print("=" * 56)

print(f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý {success_count}/{len(raw_files)} tệp tin thành công.")