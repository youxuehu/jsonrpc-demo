python3 -m grpc_tools.protoc -I ../jsonrpc-idl \
        --python_out=./ \
        --pyi_out=./ \
        --grpc_python_out=./ \
        --init_python_out=./ \
        --init_python_opt=imports=protobuf+grpcio \
        ../jsonrpc-idl/yeying/api/**/*.proto
