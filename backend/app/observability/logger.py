"""统一日志。TODO Task 14：结构化日志 + 请求 trace_id 贯穿 Dify 与自研两套日志。"""
import logging

logger = logging.getLogger("xiaohao")
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
