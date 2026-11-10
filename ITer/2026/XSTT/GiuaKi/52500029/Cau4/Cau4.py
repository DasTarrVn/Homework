import numpy as np
import random

a = 0
b = 29

random.seed(42)
np.random.seed(42)


population_data = list(np.random.normal(a, b, 30000))

phuong_sai_tong_the = np.var(population_data, ddof=0)

kich_thuoc_mau = 50
so_lan_lay_mau = 1000

ds_phuong_sai_khong_chech = []
ds_phuong_sai_co_chech = []

for lan in range(so_lan_lay_mau):
    mau_ngau_nhien = random.sample(population_data, kich_thuoc_mau)
    phuong_sai_s2 = np.var(mau_ngau_nhien, ddof=1)
    phuong_sai_sn2 = np.var(mau_ngau_nhien, ddof=0)
    ds_phuong_sai_khong_chech.append(phuong_sai_s2)
    ds_phuong_sai_co_chech.append(phuong_sai_sn2)

trung_binh_s2 = np.mean(ds_phuong_sai_khong_chech)
trung_binh_sn2 = np.mean(ds_phuong_sai_co_chech)
sai_lech_s2 = abs(trung_binh_s2 - phuong_sai_tong_the)

print("Phuong sai tong the (sigma^2):", phuong_sai_tong_the)
print("Phuong sai mau S^2 (ddof=1) lan cuoi:", ds_phuong_sai_khong_chech[-1])
print("Ky vong thuc nghiem E[S^2] (ddof=1):", trung_binh_s2)
print("Sai lech giua E[S^2] va sigma^2:", sai_lech_s2)
print("Ky vong thuc nghiem E[S_n^2] (ddof=0):", trung_binh_sn2)
print("Ti le E[S_n^2] / E[S^2]:", trung_binh_sn2 / trung_binh_s2)
