"""INT8 量化脚本（占位）

基于 Tengine AI 框架的自动化量化工具链：
  FP32 model -> calibration -> INT8 model
  预期：推理速度 ↑3x，内存占用 ↓75%
"""


def quantize(src_model: str, dst_model: str, calib_dataset: str):
    # TODO: 调 Tengine quant tool
    raise NotImplementedError
