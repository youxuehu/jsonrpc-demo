# -*- coding:utf-8 -*-
import requests
from google.protobuf.json_format import MessageToDict
# 在服务端添加详细日志
import logging
import sys
from yeying.api.example import Request
# 配置详细日志
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    stream=sys.stdout
)

logger = logging.getLogger("JSON-RPC-Server")

def debug_request():
    # 构建 protobuf 请求
    req = Request(name="Alice")
    request_dict = MessageToDict(req)  # 转为字典

    logger.debug(f"请求参数: {request_dict}")

    # 尝试不同参数格式
    payload_formats = [
        {"params": [request_dict]},  # 原始格式
        {"params": request_dict},  # 直接对象格式
        {"params": {"request": request_dict}}  # 命名参数格式
    ]

    for format in payload_formats:
        json_data = {
            "jsonrpc": "2.0",
            "method": "SayHello",
            "id": 1,
            **format
        }

        logger.debug("\n尝试参数格式: {json_data}")

        try:
            # 尝试带认证的请求
            response = requests.post(
                "http://localhost:8080",
                auth=('test', 'test123'),  # 常用测试凭证
                json=json_data,
                timeout=5
            )

            logger.debug(f"状态码: {response.status_code}")
            logger.debug(f"响应内容: {response.text}")

            if response.status_code == 200:
                logger.debug("成功!")
                return response.json()

        except requests.exceptions.RequestException as e:
            logger.debug(f"请求异常: {e}")

    # 尝试获取更多调试信息
    try:
        logger.debug("\n尝试获取服务器信息...")
        response = requests.get("http://localhost:8080", timeout=3)
        logger.debug(f"GET 响应: {response.status_code}, {response.text[:200]}")

        response = requests.options("http://localhost:8080", timeout=3)
        logger.debug(f"OPTIONS 响应: {response.status_code}, Headers: {response.headers}")

    except requests.exceptions.RequestException as e:
        logger.debug(f"调试请求失败: {e}")

    return None


if __name__ == "__main__":
    result = debug_request()
    if result:
        print("最终结果:", result)
    else:
        print("所有尝试均未成功，请检查服务器配置")