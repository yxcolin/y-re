# 使用轻量级Python基础镜像
FROM python:3.9-slim

# 设置工作目录
WORKDIR /app

# 先复制依赖文件（利用Docker缓存层）
COPY requirements.txt .

# 安装依赖（使用国内镜像加速）
RUN pip install --no-cache-dir -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple/

# 复制项目文件
COPY . .

# 验证文件存在
RUN ls -la

# 设置容器启动命令
CMD ["python", "chengfengu.py"]