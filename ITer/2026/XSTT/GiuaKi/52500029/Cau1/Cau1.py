import numpy as np
from sklearn.naive_bayes import GaussianNB

X_train = np.array(
    [
        [1.0, 2.0],
        [1.5, 1.8],
        [2.0, 1.5],
        [1.8, 2.2],
        [2.5, 2.0],
        [2.2, 2.5],
        [4.0, 4.5],
        [4.5, 4.0],
        [5.0, 4.5],
        [4.8, 5.2],
        [5.5, 5.0],
        [5.2, 4.8],
    ]
)

y_train = np.array([0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1])

X_test = np.array([[1.7, 2.0], [4.7, 4.6], [2.8, 3.0], [3.8, 4.2]])

y_test = np.array([0, 1, 0, 1])

bo_phan_loai_nb = GaussianNB()
bo_phan_loai_nb.fit(X_train, y_train)

nhan_du_doan = bo_phan_loai_nb.predict(X_test)
xac_suat_hau_nghiem = bo_phan_loai_nb.predict_proba(X_test)

print("KET QUA DU DOAN GAUSSIAN NAIVE BAYES:")
for chi_so, (toa_do, thuc_te, du_doan, xs) in enumerate(
    zip(X_test, y_test, nhan_du_doan, xac_suat_hau_nghiem), start=1
):
    print(f"\nMau thu {chi_so}: {toa_do}")
    print(f"Nhan thuc te: {thuc_te}")
    print(f"Nhan du doan: {du_doan}")
    print(f"Xac suat lop 0: {xs[0]:.6f}")
    print(f"Xac suat lop 1: {xs[1]:.6f}")

do_chinh_xac = np.mean(nhan_du_doan == y_test)
print(f"\nDo chinh xac tong the: {do_chinh_xac * 100:.2f}%")
