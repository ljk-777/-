"""视觉唤醒 + 音频确认低功耗策略（占位）

仅当视觉模块检测到潜在异常（闭眼/低头/张嘴>2s 等）时，
才唤醒高功耗的音频分析模块做二次确认。系统整体功耗可降 ~70%。
"""


def audio_low_power_mode():
    # TODO: 关闭 ADC / 降采样 / 减小 buffer
    raise NotImplementedError


def audio_full_analysis_mode():
    # TODO: 开启完整音频流 + MFCC + CNN
    raise NotImplementedError


def run_loop(vision_event_queue, audio_stream, model):
    while True:
        audio_low_power_mode()
        event = vision_event_queue.poll()
        if event and event.should_trigger_audio():
            audio_full_analysis_mode()
            # TODO: extract MFCC, predict emotion, handle result
