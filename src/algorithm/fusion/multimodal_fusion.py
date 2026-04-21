"""多模态决策融合（占位）

输入:
  - 视觉通道: 疲劳指标、情绪标签、头部姿态
  - 音频通道: 情绪标签（Calm/Angry/Sad）
  - CAN 通道: 急刹、车速、方向盘异常

输出:
  RiskLevel ∈ {NONE, L1, L2, L3, L4}
"""

from enum import Enum


class RiskLevel(Enum):
    NONE = 0
    L1_GENTLE = 1      # 轻度疲劳 / 分心
    L2_SOOTHING = 2    # 中度疲劳 / 情绪波动
    L3_WARNING = 3     # 重度疲劳 / 危险驾驶
    L4_EMERGENCY = 4   # 危急状态


def fuse(vision_state, audio_state, can_state) -> RiskLevel:
    # TODO: 基于规则 + 权重 + 时序的多模态决策
    raise NotImplementedError
