"""基于面部的情绪分类（占位）

输入: 面部 ROI
输出: 情绪标签 (happy / neutral / angry / sad / surprised ...)
"""


class FacialEmotionClassifier:
    def __init__(self, model_path: str):
        self.model_path = model_path

    def predict(self, face_roi):
        raise NotImplementedError
