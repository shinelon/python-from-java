"""API Key 生成（第 3 章认证）。"""
import secrets

# 前缀便于识别来源；生产中应哈希存储（这里为教学清晰，明文存储）
KEY_PREFIX = "bm_"


def generate_api_key() -> str:
    """生成一个 URL 安全的随机 API key。"""
    return KEY_PREFIX + secrets.token_urlsafe(32)
