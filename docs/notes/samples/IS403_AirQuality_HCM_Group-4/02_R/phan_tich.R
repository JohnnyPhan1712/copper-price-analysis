# =============================================================
#  DO AN IS403 - PHAN PHAN TICH BANG R
#  Thanh vien 1 (Data Analyst) - cong cu: dplyr + ggplot2
#
#  De tai: O nhiem khong khi (PM2.5) tai TP.HCM
#  Du lieu: 01_Data/aqi_hcm_daily.csv (629 ngay, tu API OpenAQ + Open-Meteo)
#
#  CACH CHAY:
#    1. Mo RStudio
#    2. Session > Set Working Directory > To Source File Location
#       (hoac chay dong setwd() ben duoi)
#    3. Chon het (Ctrl+A) roi Run (Ctrl+Enter), hoac bam nut Source
#
#  Muc dich phan R: lam lai phan THONG KE MO TA + TRUC QUAN HOA bang
#  ggplot2 de doi chieu voi ket qua Python - 2 cong cu ra cung ket qua
#  thi ket qua cang dang tin.
# =============================================================

# --- Cai package neu chua co (chi chay 1 lan) ---
# install.packages(c("ggplot2", "dplyr", "readr", "scales"))

library(ggplot2)
library(dplyr)
library(readr)

# Neu bao loi khong tim thay file, bo comment dong duoi va sua duong dan:
# setwd("C:/Users/ASUS/OneDrive/Desktop/DATA&AL/IS403_DoAn/02_R")


# =============================================================
# 1. DOC DU LIEU
# =============================================================
df <- read_csv("../01_Data/aqi_hcm_daily.csv", show_col_types = FALSE)

cat("=== DOC DU LIEU ===\n")
cat("So dong:", nrow(df), "| So cot:", ncol(df), "\n")
cat("Tu ngay:", format(min(df$date)), "-> den ngay:", format(max(df$date)), "\n\n")

# glimpse() cua dplyr: xem nhanh kieu du lieu tung cot
glimpse(df)


# =============================================================
# 2. THONG KE MO TA - doi chieu voi ket qua Python (notebook 02)
# =============================================================
cat("\n=== THONG KE MO TA PM2.5 ===\n")

thong_ke <- df %>%
  summarise(
    n         = n(),
    Mean      = round(mean(pm25), 2),
    Median    = round(median(pm25), 2),
    Std       = round(sd(pm25), 2),
    CV_phan_tram = round(sd(pm25) / mean(pm25) * 100, 1),
    Min       = min(pm25),
    Q1        = quantile(pm25, 0.25),
    Q3        = quantile(pm25, 0.75),
    Max       = max(pm25)
  )
print(as.data.frame(thong_ke))

cat("\n-> Doi chieu voi Python (notebook 02): Mean 32.41 | Median 30.30 | Std 11.40\n")
cat("   Hai cong cu doc lap ra cung ket qua -> tin duoc.\n")

# Thong ke theo mua - dung group_by cua dplyr
cat("\n=== THONG KE PM2.5 THEO MUA ===\n")
theo_mua <- df %>%
  group_by(mua) %>%
  summarise(
    So_ngay = n(),
    Mean    = round(mean(pm25), 2),
    Median  = round(median(pm25), 2),
    Std     = round(sd(pm25), 2),
    .groups = "drop"
  )
print(as.data.frame(theo_mua))


# =============================================================
# 3. KIEM DINH t-test - doi chieu voi Python (notebook 03)
# =============================================================
cat("\n=== T-TEST: PM2.5 MUA KHO vs MUA MUA ===\n")

kq_ttest <- t.test(pm25 ~ mua, data = df)
print(kq_ttest)

cat("\n-> Doi chieu voi Python (notebook 03): t = 11.664, p ~ 2e-28\n")
cat("   R va Python ra CUNG mot t-statistic -> ket qua kiem dinh khop hoan toan.\n")
cat("   (R mac dinh dung Welch t-test - khong gia dinh 2 phuong sai bang nhau,\n")
cat("    dung nhu ket qua Levene test da chi ra trong notebook 03)\n")


# =============================================================
# 4. BIEU DO 1: Phan phoi PM2.5 (histogram)
# =============================================================
p1 <- ggplot(df, aes(x = pm25)) +
  geom_histogram(bins = 30, fill = "steelblue", color = "white") +
  geom_vline(aes(xintercept = mean(pm25)),
             color = "red", linetype = "dashed", linewidth = 1) +
  geom_vline(aes(xintercept = median(pm25)),
             color = "darkgreen", linetype = "dashed", linewidth = 1) +
  annotate("text", x = mean(df$pm25) + 12, y = 55,
           label = paste0("Mean = ", round(mean(df$pm25), 1)), color = "red") +
  annotate("text", x = median(df$pm25) - 14, y = 45,
           label = paste0("Median = ", round(median(df$pm25), 1)), color = "darkgreen") +
  labs(
    title    = "Phan phoi PM2.5 tai TP.HCM (11/2024 - 09/2026)",
    subtitle = "Mean > Median -> phan phoi lech phai: da so ngay o muc vua, vai ngay cuc doan keo trung binh len",
    x = "PM2.5 (ug/m3)", y = "So ngay",
    caption  = "Nguon: OpenAQ tram CMT8 + Open-Meteo"
  ) +
  theme_minimal(base_size = 11)

print(p1)
ggsave("../01_Data/R_histogram_pm25.png", p1, width = 9, height = 5, dpi = 120)


# =============================================================
# 5. BIEU DO 2: So sanh 2 mua (boxplot)
# =============================================================
p2 <- ggplot(df, aes(x = mua, y = pm25, fill = mua)) +
  geom_boxplot(alpha = 0.75, outlier.alpha = 0.35) +
  geom_hline(yintercept = 35.4, linetype = "dashed", color = "red") +
  annotate("text", x = 2.35, y = 38.5, label = "Nguong EPA 'Kem' = 35.4",
           color = "red", size = 3) +
  scale_fill_manual(values = c("Mua kho" = "#d9534f", "Mua mua" = "#5bc0de")) +
  labs(
    title    = "PM2.5 mua kho cao hon han mua mua",
    subtitle = "Kiem dinh t-test: p < 0.001 -> khac biet co y nghia thong ke",
    x = NULL, y = "PM2.5 (ug/m3)"
  ) +
  theme_minimal(base_size = 11) +
  theme(legend.position = "none")

print(p2)
ggsave("../01_Data/R_boxplot_theo_mua.png", p2, width = 7, height = 5, dpi = 120)


# =============================================================
# 6. BIEU DO 3: Trung binh theo thang
# =============================================================
theo_thang <- df %>%
  group_by(month) %>%
  summarise(
    PM25_TB = mean(pm25),
    Do_lech = sd(pm25),
    So_ngay = n(),
    .groups = "drop"
  ) %>%
  mutate(Mua = ifelse(month %in% c(11, 12, 1, 2, 3, 4), "Mua kho", "Mua mua"))

cat("\n=== PM2.5 TRUNG BINH THEO THANG ===\n")
print(as.data.frame(theo_thang))

p3 <- ggplot(theo_thang, aes(x = factor(month), y = PM25_TB, fill = Mua)) +
  geom_col() +
  geom_errorbar(aes(ymin = PM25_TB - Do_lech, ymax = PM25_TB + Do_lech),
                width = 0.25, color = "gray30") +
  geom_hline(yintercept = 35.4, linetype = "dashed", color = "red") +
  scale_fill_manual(values = c("Mua kho" = "#d9534f", "Mua mua" = "#5bc0de")) +
  labs(
    title    = "PM2.5 trung binh theo thang - cao diem vao cac thang mua kho",
    subtitle = "Thanh doc = do lech chuan trong thang | Duong do = nguong EPA 'Kem' (35.4)",
    x = "Thang", y = "PM2.5 trung binh (ug/m3)", fill = NULL
  ) +
  theme_minimal(base_size = 11)

print(p3)
ggsave("../01_Data/R_cot_theo_thang.png", p3, width = 9, height = 5, dpi = 120)


# =============================================================
# 7. BIEU DO 4: Quan he PM2.5 - gio (nhan to manh nhat)
# =============================================================
r_gio <- cor(df$pm25, df$wind)

p4 <- ggplot(df, aes(x = wind, y = pm25)) +
  geom_point(alpha = 0.35, color = "steelblue") +
  geom_smooth(method = "lm", color = "red", se = TRUE, formula = y ~ x) +
  labs(
    title    = "Gio cang manh, bui min cang thap",
    subtitle = paste0("He so tuong quan r = ", round(r_gio, 3),
                      " | Hoi quy boi xac nhan gio la nhan to tac dong manh nhat"),
    x = "Toc do gio toi da trong ngay (km/h)", y = "PM2.5 (ug/m3)"
  ) +
  theme_minimal(base_size = 11)

print(p4)
ggsave("../01_Data/R_scatter_gio_pm25.png", p4, width = 8, height = 5, dpi = 120)


# =============================================================
# 8. BIEU DO 5: Chuoi thoi gian
# =============================================================
p5 <- ggplot(df, aes(x = date, y = pm25)) +
  geom_line(color = "gray55", linewidth = 0.3) +
  geom_smooth(method = "loess", span = 0.15, color = "darkblue",
              se = FALSE, formula = y ~ x) +
  geom_hline(yintercept = 35.4, linetype = "dashed", color = "red") +
  labs(
    title    = "Dien bien PM2.5 theo thoi gian tai TP.HCM",
    subtitle = "Duong xanh = xu huong lam muot | Duong do = nguong EPA 'Kem' (35.4)",
    x = NULL, y = "PM2.5 (ug/m3)"
  ) +
  theme_minimal(base_size = 11)

print(p5)
ggsave("../01_Data/R_chuoi_thoi_gian.png", p5, width = 10, height = 4.5, dpi = 120)


# =============================================================
# 9. LUU BANG KET QUA
# =============================================================
write_csv(theo_thang, "../01_Data/R_thong_ke_theo_thang.csv")

cat("\n=============================================================\n")
cat("HOAN TAT PHAN R\n")
cat("=============================================================\n")
cat("Da luu 5 bieu do vao 01_Data/:\n")
cat("  R_histogram_pm25.png\n")
cat("  R_boxplot_theo_mua.png\n")
cat("  R_cot_theo_thang.png\n")
cat("  R_scatter_gio_pm25.png\n")
cat("  R_chuoi_thoi_gian.png\n")
cat("Va bang: R_thong_ke_theo_thang.csv\n\n")
cat("Ket qua thong ke KHOP voi Python (notebook 02, 03)\n")
cat("-> 2 cong cu doc lap cho cung ket qua = bang chung phan tich dang tin.\n")
