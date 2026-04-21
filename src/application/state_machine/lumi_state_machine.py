"""Lumi 行为逻辑状态机（占位骨架）

依据 PPT: 根据 driver_state 在 IDLE / FATIGUE_INTERVENTION / EMOTION_COMFORT /
OBSERVING 等状态间转换，驱动萌宠动画与音频播放。
"""


class LumiStateMachine:
    def __init__(self):
        self.current_state = "IDLE"

    def update(self, driver_state):
        if self.current_state == "IDLE":
            if driver_state.is_sleepy():
                self.current_state = "FATIGUE_INTERVENTION"
                self.perform_action("yawn_animation", "play_energetic_music")
            elif driver_state.is_angry():
                self.current_state = "EMOTION_COMFORT"
                self.perform_action("calming_gesture", "play_relaxing_music")
        elif self.current_state == "FATIGUE_INTERVENTION":
            if driver_state.is_alert():
                self.current_state = "OBSERVING"
        # TODO: 其他状态转换逻辑

    def perform_action(self, animation: str, audio: str):
        raise NotImplementedError
