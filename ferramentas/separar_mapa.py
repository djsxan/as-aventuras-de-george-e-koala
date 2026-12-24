import cv2, numpy as np
im = cv2.imread('/mnt/user-data/uploads/833d8cb8-image.png').astype(np.int16)
b, g, r = im[..., 0], im[..., 1], im[..., 2]
H, W = r.shape
def near(c, tol):
    return (abs(r - c[0]) <= tol) & (abs(g - c[1]) <= tol) & (abs(b - c[2]) <= tol)
water = near((144, 218, 238), 10)
green = near((195, 241, 213), 8) | near((211, 248, 226), 7) | near((171, 234, 195), 10) | near((155, 217, 191), 8)
road_white = (r >= 249) & (g >= 249) & (b >= 249)
casing = (b > r + 6) & (r >= 196) & (r <= 232) & (g >= 208) & (g <= 236) & (b >= 216)
traffic = ((g > 180) & (r < 80) & (b > 110) & (b < 190)) | ((r > 230) & (g > 170) & (g < 220) & (b < 110)) | ((r > 200) & (g < 90) & (b < 90)) | ((r > 120) & (r < 190) & (g < 50) & (b < 50))
sand = near((244, 236, 204), 7)
edge = (casing | traffic).astype(np.uint8)
nearEdge = cv2.dilate(edge, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))) > 0
road = casing | traffic | (road_white & nearEdge)
seg = np.zeros((H, W, 3), np.uint8); seg[:] = (235, 235, 235)
seg[green] = (90, 170, 90); seg[water] = (220, 160, 60); seg[sand] = (120, 210, 240); seg[road] = (60, 60, 60)
seg[:122] = 0; seg[:, :72] = 0
cv2.imwrite('seg.png', seg)
np.savez_compressed('masks.npz', water=water, green=green, road=road, sand=sand, traffic=traffic)
print(road.sum(), green.sum(), water.sum(), sand.sum())
