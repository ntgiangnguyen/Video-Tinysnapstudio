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
- Chữ tiếng Anh: hook đủ từ 0s, mỗi bước một ngôi sao đánh số + nhãn vàng, thẻ giấy phụ; cảnh cuối thẻ màu sage "see you at Tiny Snaps Studio · book your little one's session".
- SFX (bộ Lead With Zoe, chỉ để local trong `tai-nguyen/`): pop khi hiện bước, click lúc chụp thử, chime ở cảnh cuối. Loudnorm −14 LUFS rồi alimiter trước khi mã hoá AAC.

## Màu (chủ kênh chốt 06/12/2026, Video 03)
- **Giữ tông ấm nhẹ, gần màu gốc**: `eq=brightness=0.01:saturation=1.08:contrast=1.03,colorbalance=rs=0.03:bs=-0.03:rm=0.02:bm=-0.02`.
- Đã thử khớp màu theo video mẫu (sáng, trắng lạnh — `pipeline/match_grade.py`): **chủ kênh chê "màu xấu quá"**, quay lại tông ấm. Không tự đẩy sáng / làm lạnh trắng nữa; `match_grade.py` chỉ dùng khi chủ kênh yêu cầu lại, và nên gửi ảnh so sánh trước khi render cả video.

## Video khuyến mãi / last call (Video 03, 06/12/2026)
- Hook 0–3,5s là thẻ đỏ "LAST CALL" + ưu đãi + **ngày cụ thể**; nhãn vàng nhắc ngày giữ suốt giữa video; 3,5s cuối là CTA lớn (DM "<từ khoá>") kèm ngày.
- Chỉ ghi thông tin chủ kênh đã đưa (ngày, từ khoá DM) — không tự bịa giá, số suất còn lại.

## Vùng an toàn Instagram (chủ kênh góp ý 12/12/2026, Video 01 bản 4)
- Chữ đặt trong y ≈ 330–1400, x 60–920 (tránh cột nút bên phải và mép trên/dưới bị che khi đăng Reels). Nhãn bước y≈380, ghi chú y≈560, thẻ cuối y≈380 nếu phía dưới có mặt bé.
## Riêng tư khách hàng
- Video hậu trường: tập trung vào bé + đội chụp, không lấy mặt ba mẹ/người nhà (cảnh nào dính thì bỏ hoặc crop, kiểm tra contact sheet trước khi giao).

## Kiểu chữ thanh lịch (chủ kênh chọn 12/12/2026, theo video mẫu "Turning One Birthday Vlog")
- Dùng class `.soft` trong `pipeline/gfx/lib.py`: số nhỏ "01 ——", tiêu đề Playfair Display nghiêng trắng ~96px, phụ đề Montserrat ~34px, 1–2 emoji; hiện mờ dần, không xoay/nảy, không thẻ giấy.
- Mở đầu & kết: căn giữa, có chữ in hoa giãn cách + gạch mảnh. Trên nền trắng (ảnh thành phẩm) dùng chữ đậm `.ink`.
## Cảnh có bé
- Mặt bé phải rõ: nguồn 4K → phóng 2–2.8× quanh mặt bé (mặt ở y≈1000–1100, chữ ở trên).

## Kiểm tra set trước khi gộp (chủ kênh nhắc 12/12/2026)
- Clip/ảnh cùng một bé chưa chắc cùng một set/chủ đề. Set gấu bông hồng (IMG_1458–1464, ảnh 193A3513) KHÔNG phải set Noel. Nội dung theo mùa chỉ dùng đúng set đó; chưa chắc thì hỏi chủ kênh.
- Chữ hook mở đầu: thật ngắn, 2–3 chữ + 1 dòng nhỏ (vd "sleepy smiles 🥹 · first Christmas"). Chủ kênh không thích câu dài (12/12).
- **Tên xưởng viết đúng: "Tiny Snaps Studio"** (có chữ **s** sau Snap). Hashtag: #tinysnapsstudio. Chủ kênh nhắc 13/12 — mọi chữ trên video, post, caption đều phải dùng đúng tên này (lấy từ `studio.json` → `ten_xuong`).
