"""PFLD / MobileNetV3 关键点检测（占位）

输出 68 或 98 点面部关键点，供 EAR / MAR 疲劳判定使用。
计算量相对传统 CNN 降低约 50%。
"""


class LandmarkDetector:
    def __init__(self, model_path: str):
        self.model_path = model_path

    def predict(self, face_roi):
        # TODO: 返回 landmark 数组
        raise NotImplementedError
