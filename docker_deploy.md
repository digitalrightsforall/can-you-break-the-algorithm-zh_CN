# Docker 部署指南

本文档提供在云端服务器部署 "Can you break the algorithm?" 游戏的详细说明。

## 部署要求

### 硬件要求
- **CPU**: 1 核心或以上
- **内存**: 512MB 或以上（推荐 1GB）
- **磁盘空间**: 至少 2GB 可用空间
- **网络**: 公网访问能力

### 软件环境要求
- **操作系统**: Linux（推荐 Ubuntu 20.04+ / Debian 10+ / CentOS 7+）
- **Docker**: 20.10.0 或更高版本
- **Docker Compose**: 1.29.0 或更高版本（可选）

## 部署步骤

### 方法一：使用 Docker Compose（推荐）

#### 1. 安装 Docker 和 Docker Compose

**Ubuntu/Debian:**
```bash
# 更新包索引
sudo apt-get update

# 安装依赖
sudo apt-get install -y ca-certificates curl gnupg lsb-release

# 添加 Docker 官方 GPG 密钥
sudo mkdir -p /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg

# 设置 Docker 仓库
echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu \
  $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

# 安装 Docker Engine
sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin

# 验证安装
sudo docker --version
sudo docker compose version
```

**CentOS/RHEL:**
```bash
# 安装 Docker
sudo yum install -y yum-utils
sudo yum-config-manager --add-repo https://download.docker.com/linux/centos/docker-ce.repo
sudo yum install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin

# 启动 Docker
sudo systemctl start docker
sudo systemctl enable docker
```

#### 2. 获取项目代码

```bash
# 克隆项目（如果使用 git）
git clone <repository-url>
cd can-you-break-the-algorithm

# 或者直接上传项目文件到服务器
```

#### 3. 构建并启动容器

```bash
# 在项目根目录下
sudo docker-compose up -d --build
```

#### 4. 验证部署

```bash
# 查看容器状态
sudo docker-compose ps

# 查看日志
sudo docker-compose logs -f
```

访问 `http://<your-server-ip>:3000/zh.html` 验证中文版本是否正常工作。

---

### 方法二：使用纯 Docker

#### 1. 构建 Docker 镜像

```bash
# 在项目根目录下
sudo docker build -t can-you-break-the-algorithm:latest .
```

#### 2. 运行容器

```bash
sudo docker run -d \
  --name can-you-break-the-algorithm \
  -p 3000:3000 \
  --restart unless-stopped \
  can-you-break-the-algorithm:latest
```

#### 3. 验证部署

```bash
# 查看容器状态
sudo docker ps

# 查看日志
sudo docker logs -f can-you-break-the-algorithm
```

---

## 配置反向代理（可选，推荐用于生产环境）

### 使用 Nginx

#### 1. 安装 Nginx

```bash
# Ubuntu/Debian
sudo apt-get install -y nginx

# CentOS/RHEL
sudo yum install -y nginx
```

#### 2. 配置 Nginx

创建配置文件 `/etc/nginx/sites-available/can-you-break-the-algorithm`:

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:3000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }
}
```

#### 3. 启用配置

```bash
# 创建软链接
sudo ln -s /etc/nginx/sites-available/can-you-break-the-algorithm /etc/nginx/sites-enabled/

# 测试配置
sudo nginx -t

# 重启 Nginx
sudo systemctl restart nginx
```

### 配置 SSL（HTTPS）

使用 Let's Encrypt 免费证书：

```bash
# 安装 Certbot
sudo apt-get install -y certbot python3-certbot-nginx

# 获取并安装证书
sudo certbot --nginx -d your-domain.com
```

---

## 常用管理命令

### Docker Compose
```bash
# 启动服务
sudo docker-compose up -d

# 停止服务
sudo docker-compose down

# 重启服务
sudo docker-compose restart

# 查看日志
sudo docker-compose logs -f

# 更新并重新构建
sudo docker-compose up -d --build
```

### 纯 Docker
```bash
# 启动容器
sudo docker start can-you-break-the-algorithm

# 停止容器
sudo docker stop can-you-break-the-algorithm

# 重启容器
sudo docker restart can-you-break-the-algorithm

# 查看日志
sudo docker logs -f can-you-break-the-algorithm

# 删除容器
sudo docker rm -f can-you-break-the-algorithm

# 删除镜像
sudo docker rmi can-you-break-the-algorithm:latest
```

---

## 安全建议

1. **防火墙配置**
   - 仅开放必要端口（80, 443, 3000 如需要）
   - 使用 ufw 或 firewalld 管理防火墙

2. **定期更新**
   - 定期更新系统和 Docker 版本
   - 关注项目更新并重新部署

3. **日志监控**
   - 定期检查访问日志和错误日志
   - 配置日志轮转避免磁盘占满

4. **资源限制**
   - 可在 docker-compose.yml 中添加资源限制
   ```yaml
   services:
     game:
       deploy:
         resources:
           limits:
             cpus: '0.5'
             memory: 512M
   ```

---

## 故障排查

### 容器无法启动
```bash
# 查看详细日志
sudo docker-compose logs game

# 检查端口占用
sudo netstat -tlnp | grep 3000
```

### 访问被拒绝
- 检查防火墙设置
- 确认云服务器安全组规则开放了对应端口
- 检查 SELinux/AppArmor 设置

### 页面显示异常
- 清除浏览器缓存
- 检查容器是否正常运行
- 查看容器日志排查错误

---

## 多语言访问

部署成功后，可以通过以下 URL 访问不同语言版本：

- 英文: `http://your-domain.com/` 或 `http://your-domain.com/en.html`
- 中文: `http://your-domain.com/zh.html`
- 德语: `http://your-domain.com/de.html`
- 西班牙语: `http://your-domain.com/es.html`
