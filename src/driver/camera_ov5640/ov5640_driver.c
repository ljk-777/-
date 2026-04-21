/* OV5640 摄像头驱动（占位）
 * 500 万像素 / 720p，通过 MIPI-CSI 或 DVP 接入 T113-S3
 */
int ov5640_init(void)  { /* TODO: power, reset, I2C config */ return 0; }
int ov5640_start(void) { /* TODO: 启动采集 DMA */ return 0; }
int ov5640_stop(void)  { /* TODO */ return 0; }
