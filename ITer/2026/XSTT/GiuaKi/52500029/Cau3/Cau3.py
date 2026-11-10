import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

a = 2
b = 9

rd = np.random.default_rng(2026)
r = 0.5
pi_chuan = np.pi
cac_muc_co_mau = [100, 1000, 10000, 100000]

du_lieu_ket_qua = []
diem_x_ve = None
diem_y_ve = None
dieu_kien_trong_ve = None

for co_mau in cac_muc_co_mau:
    toa_do_x = rd.uniform(a - r, a + r, co_mau)
    toa_do_y = rd.uniform(b - r, b + r, co_mau)

    binh_phuong_khoang_cach = (toa_do_x - a) ** 2 + (toa_do_y - b) ** 2
    trong_tron = binh_phuong_khoang_cach <= (r**2)
    so_diem_trong = np.count_nonzero(trong_tron)

    pi_tinh_duoc = 4.0 * so_diem_trong / co_mau
    do_lech = abs(pi_tinh_duoc - pi_chuan)

    du_lieu_ket_qua.append(
        {
            "So_luong_diem_n": co_mau,
            "So_diem_trong_tron": so_diem_trong,
            "Gia_tri_pi_uoc_tinh": pi_tinh_duoc,
            "Sai_so_tuyet_doi": do_lech,
        }
    )

    if co_mau == 10000:
        diem_x_ve = toa_do_x[:2000]
        diem_y_ve = toa_do_y[:2000]
        dieu_kien_trong_ve = trong_tron[:2000]

bang_tong_ket = pd.DataFrame(du_lieu_ket_qua)
print("\nBANG KET QUA UOC LUONG PI BANG MONTE CARLO:")
print(bang_tong_ket.to_string(index=False))

khung_ve, (o_do_thi_1, o_do_thi_2) = plt.subplots(1, 2, figsize=(14, 6))

o_do_thi_1.scatter(
    diem_x_ve[dieu_kien_trong_ve],
    diem_y_ve[dieu_kien_trong_ve],
    color="teal",
    s=9,
    label="Diem ben trong",
)
o_do_thi_1.scatter(
    diem_x_ve[~dieu_kien_trong_ve],
    diem_y_ve[~dieu_kien_trong_ve],
    color="salmon",
    s=9,
    label="Diem ben ngoai",
)

goc_quay = np.linspace(0, 2 * np.pi, 400)
vien_x = a + r * np.cos(goc_quay)
vien_y = b + r * np.sin(goc_quay)
o_do_thi_1.plot(vien_x, vien_y, color="navy", lw=2, label="Duong tron (R=0.5)")

hinh_vuong_x = [a - r, a + r, a + r, a - r, a - r]
hinh_vuong_y = [b - r, b - r, b + r, b + r, b - r]
o_do_thi_1.plot(
    hinh_vuong_x, hinh_vuong_y, color="black", linestyle="--", label="Hinh vuong bao"
)

o_do_thi_1.set_xlabel("Truc toa do X")
o_do_thi_1.set_ylabel("Truc toa do Y")
o_do_thi_1.set_title(f"Mo phong Monte Carlo (Tam ({a}, {b}))")
o_do_thi_1.axis("equal")
o_do_thi_1.legend(loc="upper right")
o_do_thi_1.grid(True, linestyle=":", alpha=0.5)

o_do_thi_2.plot(
    bang_tong_ket["So_luong_diem_n"],
    bang_tong_ket["Sai_so_tuyet_doi"],
    "o-",
    color="darkred",
    lw=1.8,
)
o_do_thi_2.set_xscale("log")
o_do_thi_2.set_xlabel("So luong mau n (log scale)")
o_do_thi_2.set_ylabel("Sai so tuyet doi |pi_uoc_luong - pi|")
o_do_thi_2.set_title("Do thi sai so tuyet doi theo n")
o_do_thi_2.grid(True, which="both", linestyle=":", alpha=0.6)

khung_ve.tight_layout()
plt.savefig("Cau3/cau3_do_thi.png", dpi=300)
plt.show()
