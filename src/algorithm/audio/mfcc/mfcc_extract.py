"""MFCC 特征提取（占位）

7 步流程:
  01 预加重 -> 02 分帧 -> 03 加窗（汉明）-> 04 FFT
  -> 05 Mel 滤波 -> 06 对数 -> 07 DCT

核心公式: m(f) = 2595 * log10(1 + f / 700)
"""


def extract_mfcc(audio_signal, sample_rate: int = 16000, n_mfcc: int = 40):
    # TODO: 1. pre_emphasis
    # TODO: 2. framing
    # TODO: 3. hamming window
    # TODO: 4. FFT
    # TODO: 5. mel filter bank
    # TODO: 6. log
    # TODO: 7. DCT
    raise NotImplementedError
