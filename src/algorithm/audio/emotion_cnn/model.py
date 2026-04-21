"""轻量化 CNN 情绪识别模型（占位）

输入: MFCC 特征
输出: 3 类 - Calm / Angry / Sad
结构: 3 Conv + 2 FC
"""

import torch.nn as nn


class EmotionCNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.conv = nn.Sequential(
            nn.Conv2d(1, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
            nn.Conv2d(32, 64, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
            nn.Conv2d(64, 128, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
        )
        self.fc = nn.Sequential(
            nn.Linear(128 * 12 * 1, 256), nn.ReLU(),
            nn.Linear(256, 3),
        )

    def forward(self, x):
        x = self.conv(x)
        x = x.flatten(1)
        return self.fc(x)
