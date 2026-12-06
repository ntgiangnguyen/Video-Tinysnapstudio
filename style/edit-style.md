# Style dựng video

> Mặc định: talking-head / b-roll + đồ hoạ scrapbook. Câu lệnh khởi tạo có thể đổi theo video mẫu của bạn.

## Khung hình
- 1080×1920, 30fps, dài đúng bằng voice.
- **Cảnh theo thứ tự thời gian quay** (xem `creation_time` bằng ffprobe): chạy hết clip này rồi mới sang clip khác,
  **không cắt xen kẽ**, không quay lại clip cũ. Chỉ cắt ở ranh giới câu (lấy từ `transcript.json`); bỏ bớt phần đầu/cuối clip nếu dư.
- Mỗi clip zoom chậm 7% suốt đoạn cho đỡ tĩnh.

## Màu
**Không làm đẹp mặt / chỉnh dáng tự động** (đã thử, kết quả không đẹp). Chủ kênh tự chỉnh source trước khi up nếu cần.
Toàn khung chỉ chỉnh nhẹ: brightness +0.015, saturation 1.06, contrast 1.03.

## Đồ hoạ (`pipeline/gfx/lib.py`)
- **Hook**: chữ viết tay (Dancing Script) + tiêu đề lớn Fraunces 800 màu kem `#f8eda0`. **Hiện đủ cả câu ngay từ 0s** (dùng `t0` âm, không reveal từng chữ) để người xem biết ngay nội dung.
- **Giấy ghi chú** dán băng keo, giấy xé (`paper(..., cls="paper torn")`), chữ tay Patrick Hand, chữ đánh máy IBM Plex Mono.
- **Nhãn highlight vàng** + **ngôi sao đánh số** cho từng ý (`star(n)` + `label lg`).
- **Gạch ngang** `S(t, text)` khi nói điều sai / kém hiệu quả; **highlight** `H(t, text)` cho từ khoá đúng.
- Số liệu to: `num red` / `num grey`.
- Giấy nhớ vàng có dòng kẻ cho danh sách N ý.
- Đặt đồ hoạ ở vùng **y 90–650** (trên đầu người), không che mặt. Xuất hiện đúng từ khoá (lấy mốc từ word timestamps).
- **Phụ đề**: Fraunces italic 58px, 1–3 chữ/cụm, góc trái y≈1240, ẩn trong lúc hook.

## Âm thanh
highpass 80Hz → khử ồn → compressor → loudnorm −14 LUFS. Chưa có nhạc nền (chờ chủ kênh gửi nhạc).

## Kiểu vlog không voice (Video 01, 01/12/2026)
- Dài theo yêu cầu (vd 20s), độ dài do nhạc quyết định thay cho voice. Nhạc nền tự tạo: `python3 pipeline/music.py <out.wav> <giây> 120` (ukulele + glockenspiel, vui tươi).
- Cắt cảnh **đúng phách** (120 bpm = 0.5s/phách). Cảnh vẫn theo thứ tự quay.
- **Chủ kênh góp ý (01/12): KHÔNG tua nhanh**, mọi cảnh tốc độ thật. **Mỗi cảnh ~3 giây** (6 phách) — cắt 0.5–1s/cảnh là QUÁ NHANH. Video tổng **20–30s**. Chọn khung hình đẹp nhất của từng file quay.
- Kết video bằng **ảnh thành phẩm** (nếu chủ kênh gửi): mỗi ảnh 1–1.5s, ảnh in viền trắng nghiêng nhẹ trên nền chính ảnh làm mờ (`pipeline/render_photo.sh`), tiếng màn trập mỗi ảnh; ảnh cuối 2s kèm thẻ kết đặt **phía dưới** để không che mặt.
- Cắt cảnh: `edl.txt` dạng `n source start src_dur out_dur mode`, chạy `pipeline/render_clip.sh`.
- Chữ tiếng Anh: hook đủ từ 0s, mỗi bước một ngôi sao đánh số + nhãn vàng, thẻ giấy phụ; cảnh cuối thẻ màu sage "see you at Tiny Snap Studio · book your little one's session".
- SFX (bộ Lead With Zoe, chỉ để local trong `tai-nguyen/`): pop khi hiện bước, click lúc chụp thử, chime ở cảnh cuối. Loudnorm −14 LUFS rồi alimiter trước khi mã hoá AAC.

## Màu (chủ kênh góp ý 06/12/2026, Video 03)
- Tông màu chủ kênh thích: **sáng, trong, tường trắng sạch hơi lạnh (không ám vàng), đỏ – xanh rực, vùng tối nâng nhẹ, tương phản thấp**.
- Cách làm: khớp màu theo video mẫu chủ kênh gửi bằng `python3 pipeline/match_grade.py <video_mau> <base.mp4> <grade.cube> 0.85`, rồi `-vf lut1d=file=grade.cube,eq=saturation=1.04`. LUT đã làm cho set Noel: `projects/03-christmas-mini/grade.cube` (dùng lại được cho footage cùng studio, cùng ánh sáng).
- Mục tiêu đo được: độ sáng TB khung hình ~155, vùng trắng RGB ~(236, 238, 238).

## Video khuyến mãi / last call (Video 03, 06/12/2026)
- Hook 0–3,5s là thẻ đỏ "LAST CALL" + ưu đãi + **ngày cụ thể**; nhãn vàng nhắc ngày giữ suốt giữa video; 3,5s cuối là CTA lớn (DM "<từ khoá>") kèm ngày.
- Chỉ ghi thông tin chủ kênh đã đưa (ngày, từ khoá DM) — không tự bịa giá, số suất còn lại.
