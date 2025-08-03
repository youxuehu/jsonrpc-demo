from jsonrpcserver import method, Result, Success, serve
from google.protobuf.json_format import Parse, MessageToJson
import json
# 在服务端添加详细日志
import logging
import sys
from yeying.api.example import Request, Response
# 配置详细日志
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    stream=sys.stdout
)

logger = logging.getLogger("JSON-RPC-Server")

@method
def SayHello(request_dict: dict) -> Result:
    logger.debug(f"收到请求: {request_dict}")
    # 将 JSON 字典反序列化为 protobuf 消息
    req = Request()
    Parse(json.dumps(request_dict), req)
    logger.debug(f"解析后的请求: {req}")
    # 业务逻辑
    resp = Response(message=f"Hello, {req.name}!")

    # 将 protobuf 消息转为 JSON 字典
    return Success(MessageToJson(resp))

if __name__ == "__main__":
    logger.info("启动 JSON-RPC 服务器，端口: 8080")
    serve('localhost', 8080)