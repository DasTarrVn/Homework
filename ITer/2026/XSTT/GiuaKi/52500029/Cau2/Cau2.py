import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

rd = np.random.default_rng(100)

ky_vong_chuan = 0
do_lech_chuan = 1
phan_phoi_chuan = stats.norm(loc=ky_vong_chuan, scale=do_lech_chuan)
xac_suat_chuan = phan_phoi_chuan.cdf(1) - phan_phoi_chuan.cdf(-1)
mau_chuan = phan_phoi_chuan.rvs(size=1000, random_state=rd)

print("1. PHAN PHOI CHUAN")
print("Xac suat P(-1 <= X <= 1):", xac_suat_chuan)

so_phep_thu = 10
xac_suat_thanh_cong = 0.5
phan_phoi_nhi_thuc = stats.binom(n=so_phep_thu, p=xac_suat_thanh_cong)
xac_suat_nhi_thuc = phan_phoi_nhi_thuc.pmf(5)
mau_nhi_thuc = phan_phoi_nhi_thuc.rvs(size=1000, random_state=rd)

print("\n2. PHAN PHOI NHI THUC")
print("Xac suat k = 5 thanh cong:", xac_suat_nhi_thuc)

toc_do_tb = 4
phan_phoi_poisson = stats.poisson(mu=toc_do_tb)
xac_suat_poisson = phan_phoi_poisson.pmf(3)
mau_poisson = phan_phoi_poisson.rvs(size=1000, random_state=rd)

print("\n3. PHAN PHOI POISSON")
print("Xac suat co dung 3 su kien:", xac_suat_poisson)

xac_suat_don = 0.3
phan_phoi_hinh_hoc = stats.geom(p=xac_suat_don)
xac_suat_hinh_hoc = phan_phoi_hinh_hoc.pmf(3)
mau_hinh_hoc = phan_phoi_hinh_hoc.rvs(size=1000, random_state=rd)

print("\n4. PHAN PHOI HINH HOC")
print("Xac suat thanh cong lan dau o phep thu 3:", xac_suat_hinh_hoc)

ti_le_mu = 2
phan_phoi_mu = stats.expon(scale=1 / ti_le_mu)
xac_suat_mu = phan_phoi_mu.cdf(1)
mau_mu = phan_phoi_mu.rvs(size=1000, random_state=rd)

print("\n5. PHAN PHOI MU")
print("Xac suat thoi gian cho <= 1:", xac_suat_mu)

khung_hinh, luoi_o = plt.subplots(2, 3, figsize=(15, 8))

truc_x_chuan = np.linspace(-4, 4, 300)
luoi_o[0, 0].hist(
    mau_chuan,
    bins=25,
    density=True,
    color="steelblue",
    alpha=0.5,
    edgecolor="black",
    label="Mau thuc nghiem",
)
luoi_o[0, 0].plot(
    truc_x_chuan,
    phan_phoi_chuan.pdf(truc_x_chuan),
    color="darkblue",
    lw=2,
    label="Ham mat do",
)
luoi_o[0, 0].set_title("Phan phoi Chuan")
luoi_o[0, 0].set_xlabel("Gia tri")
luoi_o[0, 0].set_ylabel("Mat do")
luoi_o[0, 0].legend()
luoi_o[0, 0].grid(True, linestyle=":", alpha=0.5)

tap_k_nhi_thuc = np.arange(so_phep_thu + 1)
tan_suat_nhi_thuc = np.bincount(mau_nhi_thuc, minlength=so_phep_thu + 1) / len(
    mau_nhi_thuc
)
luoi_o[0, 1].bar(
    tap_k_nhi_thuc,
    tan_suat_nhi_thuc,
    width=0.5,
    color="coral",
    alpha=0.6,
    label="Tan suat mau",
)
luoi_o[0, 1].plot(
    tap_k_nhi_thuc,
    phan_phoi_nhi_thuc.pmf(tap_k_nhi_thuc),
    "ro--",
    label="PMF ly thuyet",
)
luoi_o[0, 1].set_title("Phan phoi Nhi thuc")
luoi_o[0, 1].set_xlabel("So lan thanh cong")
luoi_o[0, 1].set_ylabel("Xac suat")
luoi_o[0, 1].legend()
luoi_o[0, 1].grid(True, linestyle=":", alpha=0.5)

tap_k_poisson = np.arange(15)
tan_suat_poisson = np.array(
    [np.mean(mau_poisson == gia_tri) for gia_tri in tap_k_poisson]
)
luoi_o[0, 2].bar(
    tap_k_poisson,
    tan_suat_poisson,
    width=0.5,
    color="mediumseagreen",
    alpha=0.6,
    label="Tan suat mau",
)
luoi_o[0, 2].plot(
    tap_k_poisson, phan_phoi_poisson.pmf(tap_k_poisson), "go--", label="PMF ly thuyet"
)
luoi_o[0, 2].set_title("Phan phoi Poisson")
luoi_o[0, 2].set_xlabel("So su kien")
luoi_o[0, 2].set_ylabel("Xac suat")
luoi_o[0, 2].legend()
luoi_o[0, 2].grid(True, linestyle=":", alpha=0.5)

tap_k_hinh_hoc = np.arange(1, 16)
tan_suat_hinh_hoc = np.array(
    [np.mean(mau_hinh_hoc == gia_tri) for gia_tri in tap_k_hinh_hoc]
)
luoi_o[1, 0].bar(
    tap_k_hinh_hoc,
    tan_suat_hinh_hoc,
    width=0.5,
    color="plum",
    alpha=0.6,
    label="Tan suat mau",
)
luoi_o[1, 0].plot(
    tap_k_hinh_hoc,
    phan_phoi_hinh_hoc.pmf(tap_k_hinh_hoc),
    "mo--",
    label="PMF ly thuyet",
)
luoi_o[1, 0].set_title("Phan phoi Hinh hoc")
luoi_o[1, 0].set_xlabel("So phep thu")
luoi_o[1, 0].set_ylabel("Xac suat")
luoi_o[1, 0].legend()
luoi_o[1, 0].grid(True, linestyle=":", alpha=0.5)

truc_x_mu = np.linspace(0, 4, 300)
luoi_o[1, 1].hist(
    mau_mu,
    bins=25,
    density=True,
    color="goldenrod",
    alpha=0.5,
    edgecolor="black",
    label="Mau thuc nghiem",
)
luoi_o[1, 1].plot(
    truc_x_mu,
    phan_phoi_mu.pdf(truc_x_mu),
    color="darkgoldenrod",
    lw=2,
    label="Ham mat do",
)
luoi_o[1, 1].set_title("Phan phoi Mu")
luoi_o[1, 1].set_xlabel("Thoi gian")
luoi_o[1, 1].set_ylabel("Mat do")
luoi_o[1, 1].legend()
luoi_o[1, 1].grid(True, linestyle=":", alpha=0.5)

luoi_o[1, 2].axis("off")

khung_hinh.suptitle("KHAO SAT 5 PHAN PHOI XAC SUAT VOI SCIPY.STATS", fontsize=14)
khung_hinh.tight_layout()
plt.savefig("Cau2/cau2_do_thi.png", dpi=300)
plt.show()
