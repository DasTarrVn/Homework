import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import binom, poisson

n = 100
xac_suat_tc_p = 0.04
he_so_lambda = n * xac_suat_tc_p
so_luong_mau = 1000

np.random.seed(42)
mau_nhi_thuc = np.random.binomial(n, xac_suat_tc_p, so_luong_mau)
mau_poisson = np.random.poisson(he_so_lambda, so_luong_mau)

tap_gia_tri_k = np.arange(0, 15)
xs_ly_thuyet_nhi_thuc = binom.pmf(tap_gia_tri_k, n, xac_suat_tc_p)
xs_ly_thuyet_poisson = poisson.pmf(tap_gia_tri_k, he_so_lambda)

tan_suat_mau_nhi_thuc = np.array([np.mean(mau_nhi_thuc == k) for k in tap_gia_tri_k])
tan_suat_mau_poisson = np.array([np.mean(mau_poisson == k) for k in tap_gia_tri_k])

print("SO SANH PHAN PHOI NHI THUC VA POISSON:")
print("Gia tri lambda = n * p:", he_so_lambda)
print("Trung binh mau Nhi thuc:", np.mean(mau_nhi_thuc))
print("Trung binh mau Poisson :", np.mean(mau_poisson))
print("Phuong sai mau Nhi thuc:", np.var(mau_nhi_thuc, ddof=1))
print("Phuong sai mau Poisson :", np.var(mau_poisson, ddof=1))

plt.figure(figsize=(11, 6))

be_rong_cot = 0.35
plt.bar(
    tap_gia_tri_k - be_rong_cot / 2,
    tan_suat_mau_nhi_thuc,
    width=be_rong_cot,
    color="cornflowerblue",
    alpha=0.6,
    label="Tan suat Nhi thuc (1000 mau)",
)
plt.bar(
    tap_gia_tri_k + be_rong_cot / 2,
    tan_suat_mau_poisson,
    width=be_rong_cot,
    color="lightcoral",
    alpha=0.6,
    label="Tan suat Poisson (1000 mau)",
)

plt.plot(
    tap_gia_tri_k,
    xs_ly_thuyet_nhi_thuc,
    "b-o",
    lw=2,
    markersize=5,
    label="Ly thuyet Nhi thuc B(100, 0.04)",
)
plt.plot(
    tap_gia_tri_k,
    xs_ly_thuyet_poisson,
    "r--s",
    lw=2,
    markersize=5,
    label="Ly thuyet Poisson (lambda=4)",
)

plt.xlabel("So lan bien co k", fontsize=11)
plt.ylabel("Xac suat / Tan suat", fontsize=11)
plt.title(
    f"Moi quan he giua Phan phoi Nhi thuc (n={n}, p={xac_suat_tc_p}) va Poisson (lambda={he_so_lambda})",
    fontsize=12,
)
plt.xticks(tap_gia_tri_k)
plt.legend(loc="upper right", framealpha=0.9)
plt.grid(True, linestyle=":", alpha=0.5)

plt.tight_layout()
plt.savefig("Cau5/cau5_do_thi.png", dpi=300)
plt.show()
