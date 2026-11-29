# t003 — Chạy lại Hybrid ARIMA–GRU trên đủ 6 bộ biến (FS01–FS06)

- Trạng thái: done
- Người làm: Huy · Hạn: chưa chốt (nhóm muốn xong sớm để Quân tổng hợp lại)
- Nối tiếp: [t002](t002-hybrid-arima-gru.md) (Hybrid ARIMA–GRU, hiện chỉ có FS01)

## Bối cảnh (tin nhắn nhóm 21/11/2026)
- Quân thấy mỗi người chạy một bộ biến khác nhau nên không so được chỉ số chung, định chia 3 bảng
  so sánh theo từng bộ biến.
- Khoa phản đối: muốn công bằng thì **mỗi phương pháp phải chạy trên mọi bộ biến**, cùng một benchmark;
  chỉ cần chốt metric. Quân đồng ý, đã tự thêm đủ 6 bộ và đang chạy lại, nhắn "mọi người cũng làm nha".
- Vĩ hỏi lại và được hiểu là chạy tiếp các phần còn lại giống Khoa.
- Đối chiếu repo nhóm (`origin/main`, commit `e2aac61`): Khoa, Công, Vĩ, Quân đều đã có đủ FS01–FS06.
  **Huy là người duy nhất chỉ có FS01** (bảng 1.2 trong
  `group_benchmark_summary/THONG_KE_CHISO_SIGNIFICANCE_ABLATION.md`).

→ Yêu cầu với Huy: chạy Hybrid ARIMA–GRU (và GRU Direct) trên đủ 6 bộ biến, 4 tỷ lệ chia,
xuất kết quả đúng khuôn để Quân gộp vào bảng chung.

## Sáu bộ biến (định nghĩa của Khoa, `Module1/Mythos_Copper_Module1_V20_V26.md` mục 1.2)
| Mã | Biến đầu vào | F |
|---|---|---:|
| FS01_CU | Copper | 1 |
| FS02_PAPER_CU | Copper, WTI, Gold, Silver | 4 |
| FS03_PAPER_EXO | WTI, Gold, Silver | 3 |
| FS04_METALS_CU | Copper, Aluminium, Tin, Silver, Gold | 5 |
| FS05_METALS_EXO | Aluminium, Tin, Silver, Gold | 4 |
| FS06_WTI_CU | Copper, Aluminium, Tin, WTI | 4 |

Target luôn là giá Copper phiên kế tiếp; dữ liệu `data/raw/commodities_9_daily.csv` (cả 9 cột đã có sẵn).

## Benchmark chung đã khớp (giữ nguyên như t002)
- Dữ liệu 2.710 phiên, 13/01/2016 – 13/11/2026; Naive khớp cả 5 người đến 6 chữ số.
- 4 tỷ lệ chia 80/20, 90/10, 92.5/7.5, 95/5; cửa sổ 22; dự báo 1 phiên; seed 41–45.
- Metric trong bảng tổng hợp của Quân: **MAE, RMSE, DA (%)**, % cải thiện so với Naive, DM-HAC L1/L2.
  t002 đang có MAE, RMSE, MAPE, R², DM — **thiếu DA** → phải thêm.

## Phân tích: Hybrid khác các phương pháp khác ở chỗ nào
ARIMA là mô hình đơn biến trên chuỗi Copper, nên:
1. **ARIMA và Naive giống hệt nhau ở mọi bộ biến** → chỉ tính một lần mỗi split, dùng lại cho 6 FS.
2. Bộ biến chỉ thay đổi **đầu vào của GRU học phần dư**: cửa sổ 22 phiên gồm phần dư ARIMA của Copper
   + các biến ngoại sinh của FS đó.
3. **FS03 và FS05 (không có Copper) không làm "thuần" được**: ARIMA bắt buộc dùng lịch sử Copper.
   Cách gần nhất: GRU chỉ nhận biến ngoại sinh (không có phần dư Copper), ARIMA vẫn chạy trên Copper —
   phải ghi rõ điểm này trong báo cáo.
4. GRU Direct (đối chứng) đổi theo FS giống các bạn khác; với FS03/FS05 thì GRU Direct không thấy giá Copper.

## Câu hỏi cần Huy trả lời
1. **FS03/FS05:** làm theo cách ở mục 3 trên (ARIMA trên Copper, GRU chỉ nhận ngoại sinh), hay bỏ
   2 bộ này cho Hybrid và ghi lý do?
2. **ARIMA giữ đơn biến** (đúng Zhang 2003, biến ngoại sinh chỉ vào GRU), hay đổi sang ARIMAX
   (biến ngoại sinh vào cả ARIMA)? ARIMAX là phương pháp khác, phải chạy lại cả phần ARIMA.
3. **Biến ngoại sinh vào GRU dạng gì:** mức giá chuẩn hoá MinMax fit trên train (giống Khoa, dễ so),
   hay lợi suất / sai phân (ít bị lệch thang khi giá test vượt train)?
4. **Chạy cả GRU Direct cho 6 FS** (để bảng Direct của Quân có đủ dòng Huy) hay chỉ Hybrid?
5. **Chiến lược train:** chỉ fit một lần trên train như t002 (nhóm gọi là Expanding), hay thêm
   Rolling 756 / Recency như Công và Vĩ?
6. **Hạn** và **nộp ở đâu**: giữ cách t002 (`reports/t003/` ở đây, agent chép sang `huy task/`,
   Huy tự push)?

Đề xuất của agent cho bản đầu: (1) cách ở mục 3; (2) ARIMA đơn biến; (3) mức giá MinMax fit trên train
giống Khoa; (4) chạy cả GRU Direct; (5) chỉ fit một lần trên train; (6) giữ cách t002.
Ước lượng khối lượng: 6 FS × 4 split × 5 seed × 2 mô hình = 240 lần train GRU (ARIMA chỉ 4 lần)
→ trên Kaggle GPU có thể mất vài giờ; nếu quá lâu thì giảm còn 3 seed hoặc chạy FS01 + 90/10 trước.

## Kết quả cần có (khi `ready`)
- Notebook `notebooks/04_modeling_hybrid_arima_gru.ipynb` thêm vòng lặp theo FS (không tạo notebook mới).
- `results_by_seed.csv` (FS × split × mô hình × seed) và `results.csv` (trung bình qua seed) có cột
  FS, MAE, RMSE, MAPE, R², DA, ΔMAE vs Naive, DM L1/L2.
- `predictions_<fs>_<split>.csv` từng phiên (cần cho DM chéo của Quân).
- Bảng tóm tắt 6 FS × 4 split cho Hybrid, so với Naive và số tốt nhất của từng người ở cùng FS.

## Trao đổi
<!-- Ghi câu trả lời của Huy / quyết định ở đây -->
- 22/11 (Huy) chốt, nguyên tắc: **làm đúng khung chung của nhóm** (để Quân gộp được), phần mình làm chặt hơn.
  1. **Phương pháp: cách B** — ARIMA đơn biến trên Copper, `auto_arima` chọn bậc (Zhang 2003), GRU học
     phần dư ARIMA. Không làm cách A (Naive + GRU học ΔCopper) vì trùng GRU Residual của Khoa.
     Ở 80/20, 90/10 `auto_arima` chọn (0,1,0) = Naive nên B ≈ A — ghi như một phát hiện, không phải lỗi.
  2. **FS03/FS05:** ARIMA trên Copper, GRU chỉ nhận biến ngoại sinh. Giống Công/Vĩ (đầu vào không có Copper
     nhưng hoàn nguyên vẫn cộng Copper(t−1)); Khoa không chạy Residual Non-SA cho 2 bộ này. Báo cáo ghi rõ
     "không hoàn toàn bỏ lịch sử Copper".
  3. **Đầu vào GRU:** như Khoa — MinMax fit trên phần train (trước validation); với FS có Copper thì cột Copper
     thay bằng phần dư ARIMA. Target = phần dư ARIMA (MinMax).
  4. **Kiến trúc theo Khoa (V20 `gru`):** GRU 64 (return_sequences) → Dropout 0.2 → GRU 32 → Dropout 0.2 →
     Dense 16 ReLU → Dense 1; Adam 1e-3, MSE, tối đa 65 epoch, EarlyStopping patience 9 (restore best),
     batch 64, shuffle=False. Validation = 10% cuối phần trước test (`val_start = int(split·0.9)`).
  5. **Chạy cả GRU Direct** 6 FS (bảng Direct của Quân đang chỉ có FS01 của Huy).
  6. **Chiến lược:** Expanding × 4 split (bảng chính của Quân); thêm Rolling 756 + Recency (half-life 252)
     chỉ ở 90/10 giống Công/Vĩ. Chiến lược chỉ áp cho GRU; ARIMA fit một lần mỗi split, dùng chung.
  7. **Metric:** MAE, RMSE, MAPE, R², DA (%) theo định nghĩa của Khoa (dấu Δ dự báo = dấu Δ thật), ΔMAE vs
     Naive, DM L1/L2 (HAC Newey–West lag 5 + hiệu chỉnh HLN, giống cách nhóm chuẩn hoá). Seed 41–45.
  8. **Làm chặt hơn (không đổi khung chung):** cấu hình cố định trước, không chọn theo test; báo đủ 6 FS và
     trung bình qua FS (không chỉ "Best FS"); DA so với mốc 50% (kiểm định nhị thức); ghi rõ 4 tập test lồng
     nhau nên không phải 4 bằng chứng độc lập; kết luận viết "ngang Naive" nếu DM không có ý nghĩa.
  9. Nộp như t002: `reports/t003/` → agent chép sang `huy task/`, Huy tự push. Hạn: Huy hỏi Quân.
  - Các góp ý cho cách tổng hợp của nhóm (xếp hạng theo Best FS, nhiều phép DM, seed không đều): **tạm chưa
    gửi nhóm**, chỉ làm task của Huy trước.
- 23/11 (Huy) bỏ bản t002 khỏi `huy task/`, thay bằng t003 (cùng tên file notebook và báo cáo).
- 27/11 Bạn trong nhóm góp ý: bản 23/11 không phải walk-forward (ARIMA fit một lần mỗi split, GRU train một lần;
  expanding/rolling/recency chỉ là dữ liệu của lần train đó). Huy chốt: **làm walk-forward theo đúng giao thức của
  Khoa** (Khoa là người kiểm tra; không theo cách của các bạn khác): từ mốc 80%, gập 63 phiên (9 gập), mỗi gập chọn lại
  bậc + fit lại ARIMA và train lại GRU từ đầu, validation 10% cuối trước gập, 45 epoch, patience 7, seed 41–45, đủ 6 FS,
  cả Hybrid và GRU Direct. Giữ phần cũ, gọi đúng tên là holdout.
  - Vì sao lần đầu thiếu: câu hỏi 5 ở trên chỉ cho chọn giữa các chiến lược holdout, agent không đưa walk-forward vào
    lựa chọn dù tài liệu Module1 đã tách holdout/walk-forward.

## Kết quả holdout (Kaggle, 23/11; số mới nhất ở mục walk-forward bên dưới — chạy CPU khoảng 3 giờ, 360 lần train GRU)
- File: `reports/t003/` (45 file + notebook đã chạy). Đã chép sang `huy task/` của repo nhóm, kèm
  `result/hybrid_arima_gru_summary_report.md`; notebook trong `huy task/` thay mô tả không nhắc tên thành viên
  (code y hệt bản đã chạy, chỉ đổi đường dẫn local). Chờ Huy push. Repo nhóm ở máy đang chậm 14 commit so với
  `origin/main` (không đụng `huy task/`) → pull trước khi push.
- ARIMA: (0,1,0) ở 80/20, 90/10 (= Naive); (2,1,2) trend=n ở 92.5, 95 (máy chọn trend=t, Kaggle trend=n).
- Hybrid Expanding, ΔMAE vs Naive (%), trong ngoặc là số seed kém Naive có ý nghĩa (DM L1):

  | FS | 80/20 | 90/10 | 92.5/7.5 | 95/5 |
  |---|---:|---:|---:|---:|
  | FS01 | +5.43 (5) | +0.48 (2) | −0.48 (0) | +0.06 (0) |
  | FS02 | +13.57 (4) | +5.21 (4) | +1.82 (1) | +1.74 (0) |
  | FS03 | +20.49 (5) | +8.13 (3) | +15.72 (2) | +13.88 (2) |
  | FS04 | +9.21 (5) | +6.20 (4) | +1.70 (0) | +3.74 (3) |
  | FS05 | +5.95 (2) | +4.72 (2) | +1.87 (1) | +0.48 (1) |
  | FS06 | +4.08 (4) | +1.77 (2) | +4.94 (3) | +3.16 (2) |
  | TB 6 FS | +9.79 | +4.42 | +4.26 | +3.84 |

- Không thắng Naive có ý nghĩa ở Expanding (L1, L2); 57/120 lần chạy kém có ý nghĩa (L1). Cả 3 chiến lược ở 90/10:
  1/90 lần thắng (Recency, FS01, seed 42).
- DA 44.7–54.0%; 13/180 lần chạy Hybrid có DA khác 50% có ý nghĩa, 12 trong đó thấp hơn 50% (FS01 80/20: 44.7%, 5/5 seed).
- 90/10, TB 6 FS: Expanding +4.42%, Recency +6.18%, Rolling 756 +32.45%.
- GRU Direct kém Naive 180/180 lần (+151% tới +814%), cùng mức với Direct của nhóm — không phải lỗi.
- So với t002: FS01 90/10 MAE 0.07676 → 0.07745 (đổi kiến trúc + cách cắt validation theo khung chung).
- Kết luận: Hybrid ngang hoặc kém Naive; FS01 tốt nhất; thêm biến ngoại sinh làm kém đi; phần nhích ở 92.5/95
  đến từ ARIMA.

## Kết quả walk-forward (Kaggle GPU, 27/11 — 900 lần train GRU: 360 holdout chạy lại + 540 walk-forward)
- File: `reports/t003/` (53 file + `hybrid_arima_gru_summary_report.md`); đã chép sang `huy task/` (notebook đổi đường
  dẫn, mô tả không nhắc tên thành viên; **chưa có output** vì chưa tải bản notebook đã chạy). Chờ Huy push.
- Kiểm tra: đủ 5 seed mỗi ô, 542 phiên đúng ngày (07/10/2024–13/11/2026), MAE tính lại từ file dự báo khớp results.
- Walk-forward Hybrid, ΔMAE vs Naive (%), TB 6 FS: 80/20 +5.98 · 90/10 +7.26 · 92.5 +9.33 · 95 +6.13. FS01 tốt nhất
  (+1.05 tới +3.01). 0/120 thắng, 93/120 thua có ý nghĩa (L1). Theo gập: Hybrid < Naive ở 4/54 cặp FS × gập.
- ARIMA fit lại mỗi gập: (0,1,0) ở gập 1–5; ≈ Naive (−0.10% ở 542 phiên, p 0.71).
- GRU Direct walk-forward: +134% tới +692%, thua 120/120.
- Holdout chạy lại trên GPU lệch nhỏ so với 23/11 (90/10 TB 6 FS +4.55% so với +4.42%).
- Kết luận không đổi: Hybrid ngang hoặc kém Naive ở cả holdout lẫn walk-forward.
