"""疲劳检测：EAR 眼部纵横比 + MAR 嘴部纵横比（占位）

EAR = (||p2-p6|| + ||p3-p5||) / (2 * ||p1-p4||)
MAR = (||p2-p8|| + ||p3-p7|| + ||p4-p6||) / (3 * ||p1-p5||)

阈值:
  EAR < 0.25 持续 > 3s  -> 闭眼疲劳
  MAR > 0.5  持续 > 2s  -> 打哈欠疲劳
"""

EAR_THRESHOLD = 0.25
EAR_DURATION_S = 3.0
MAR_THRESHOLD = 0.5
MAR_DURATION_S = 2.0


def compute_ear(eye_points):
    # TODO: 实现 EAR 计算
    raise NotImplementedError


def compute_mar(mouth_points):
    # TODO: 实现 MAR 计算
    raise NotImplementedError


def is_fatigue(ear_series, mar_series):
    # TODO: 滑窗判定是否满足阈值 + 时长
    raise NotImplementedError
