/* 分级反馈调度器（占位）
 *
 * L1 轻度疲劳/分心    -> Lumi 提醒手势 + 蓝色光晕
 * L2 中度疲劳/情绪波动 -> 舒缓 α 波音乐 + 平静蓝光
 * L3 重度疲劳/危险驾驶 -> 语音警示 + 座椅/方向盘振动
 * L4 危急状态         -> 高频警报 + 紧急联系人求助短信
 */

typedef enum {
    FB_L1_GENTLE = 1,
    FB_L2_SOOTHING,
    FB_L3_WARNING,
    FB_L4_EMERGENCY,
} feedback_level_t;

void feedback_dispatch(feedback_level_t level) {
    switch (level) {
        case FB_L1_GENTLE:    /* TODO */ break;
        case FB_L2_SOOTHING:  /* TODO */ break;
        case FB_L3_WARNING:   /* TODO */ break;
        case FB_L4_EMERGENCY: /* TODO */ break;
    }
}
