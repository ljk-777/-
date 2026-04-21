"""ULFD 超轻量级人脸检测器（占位）

输入：BGR 图像
输出：list[(x1, y1, x2, y2)]
"""


class UltraLightFaceDetector:
    def __init__(self, model_path: str):
        self.model_path = model_path
        # TODO: 加载 ONNX / Tengine 模型

    def detect(self, image, score: float = 0.7):
        # TODO: 前向推理 + 阈值过滤 + NMS
        raise NotImplementedError
