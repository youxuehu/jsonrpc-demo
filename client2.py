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
# 构建 protobuf 请求
req = Request(name="Alice")
request_dict = MessageToDict(req)  # 转为字典

# 发送 JSON-RPC 请求
response = requests.post(
    "http://localhost:8080",
    json={
        "jsonrpc": "2.0",
        "method": "SayHello",
        "params": [request_dict],  # 参数列表
        "id": 1
    }
)

# 输出结果
logger.debug(response.json())
# 输出示例: {"result": {"message": "Hello, Alice!"}, "id": 1, "jsonrpc": "2.0"}