# Python Scenery

个人 Python 学习笔记。每个 `.py` 都是可以单独阅读、单独运行的示例，不是一个可安装的项目。

```bash
python language/grammar/1.1_grammar.py
```

`requirements.txt` 只列了一部分第三方库。笔记里的 import 缺包是正常的，按你要跑的那一个文件再装即可。MySQL、Redis、Elasticsearch、消息队列、Tornado、gRPC 的示例需要本机服务；连接串里的 `127.0.0.1` / `user` / `root` 是占位，不是真实账号。

## 目录

| 路径 | 内容 |
|---|---|
| `language/` | 语法、魔法方法、闭包与装饰器、标准库、正则、日志、命令行 |
| `concurrency/` | 线程、进程、asyncio、gevent |
| `web/` | socket、手写静态服务器、WSGI、Tornado、gRPC、etcd |
| `libraries/` | 第三方库、GUI、MinIO、小项目 |
| `patterns/` | 设计模式 |
| `algorithms/` | 数据结构、经典算法、LeetCode、移植的题解 |
| `middleware/` | MySQL、Redis、Elasticsearch、Neo4j、RabbitMQ、Kafka |
| `security/` | openssl 证书脚本 |
| `notes/` | 自己写的 markdown |

`algorithms/ported/` 来自 [akzare/Algorithms](https://github.com/akzare/Algorithms)，仅供学习，版权归原作者。
