from storage.disk_manager import calculate_disk_blocks
from storage.io_helper import safe_create_dir
from analytics.time_validator import parse_and_inspect_date

raw_files = [
    {"filename": "pod_ep1.mp3", "size_bytes": 4500, "duration_sec": 180, "upload_at": "2026-06-10"},
    {"filename": "movie_trailer.mp4", "size_bytes": 105000, "duration_sec": 145, "upload_at": "2026-06-31"},
    {"filename": "clip_short.mp4", "size_bytes": 8200, "duration_sec": 15, "upload_at": "2026-05-15"}
]

print("======== HỆ THỐNG QUẢN LÝ LƯU TRỮ RIKKEI MEDIA =======")
safe_create_dir("media_vault")
print("[SYSTEM] Kiểm tra hạ tầng lưu trữ... Hoàn tất.")
print("-" * 75)

success_count = 0
for file in raw_files:
    date_obj = parse_and_inspect_date(file["upload_at"])
    
    if date_obj:
        blocks = calculate_disk_blocks(file["size_bytes"])
        ext = "audio" if file["filename"].endswith(".mp3") else "video"
        print(f"[TỆP TIN: {file['filename']}]")
        print(f" + Dung lượng thực tế: {file['size_bytes']:,} Bytes")
        print(f" + Số khối phân vùng: {blocks} Blocks")
        print(f" + Trạng thái: 🟢 HỢP LỆ (Lưu trữ vào '{ext}')\n")
        success_count += 1
    else:
        print(f"[TỆP TIN: {file['filename']}]")
        print(f" + Trạng thái: 🔴 THẤT BẠI (Lỗi: Định dạng ngày '{file['upload_at']}' không tồn tại)\n")

print("=" * 55)
print(f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý {success_count}/{len(raw_files)} tệp tin thành công. Hệ thống ổn định.")