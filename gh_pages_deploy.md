# GitHub Pages 部署指南

本指南说明如何将中文本地化版本部署到 GitHub Pages。

## 重要提示

**不使用 Makefile**：本项目的 Makefile 中的 `run` 目标会用 `cat` 命令覆盖 `game.json`，导致中文翻译丢失。我们直接使用 `npm run build` 构建。

## 前置要求

1. 一个 GitHub 账号
2. 项目的 fork 仓库（或你有推送权限的仓库）
3. Docker（推荐，避免 Node.js 版本兼容性问题）

## 部署方式

### 方式一：使用 Docker 构建 + 手动部署（推荐）

#### 1. 构建项目

```bash
# 在项目根目录下
docker-compose up -d --build

# 或者单独构建
docker build -t can-you-break-the-algorithm:latest .
```

#### 2. 从容器中复制构建产物

```bash
# 创建一个临时容器并复制 dist 目录
docker create --name temp-gh-pages can-you-break-the-algorithm:latest
docker cp temp-gh-pages:/app/dist ./dist
docker rm temp-gh-pages
```

#### 3. 推送到 gh-pages 分支

```bash
# 进入 dist 目录
cd dist

# 初始化 git（如果需要）
git init
git add .
git commit -m "Deploy to GitHub Pages"

# 推送到你的仓库的 gh-pages 分支
git remote add origin git@github.com:<your-username>/can-you-break-the-algorithm.git
git push -f origin master:gh-pages

# 或者如果你已经有 gh-pages 分支
cd ..
git subtree push --prefix dist origin gh-pages
```

---

### 方式二：使用修改后的 Gulp deploy 任务

#### 1. 设置环境变量

```bash
# 设置你的 GitHub 仓库地址
export GH_PAGES_REMOTE=git@github.com:<your-username>/can-you-break-the-algorithm.git
```

#### 2. 在 Docker 容器中构建并部署

```bash
# 启动容器
docker-compose up -d

# 进入容器
docker exec -it can-you-break-the-algorithm-game-1 bash

# 在容器内设置环境变量并部署
export GH_PAGES_REMOTE=git@github.com:<your-username>/can-you-break-the-algorithm.git

# 注意：容器内需要配置好 GitHub SSH 密钥才能推送
# 这种方式比较复杂，推荐使用方式一
```

---

### 方式三：使用 gh-pages npm 包（简单方式）

#### 1. 安装 gh-pages（本地）

```bash
# 在你的本地环境中（非 Docker）
npm install -g gh-pages
```

#### 2. 用 Docker 构建

```bash
docker-compose up -d --build
docker cp can-you-break-the-algorithm-game-1:/app/dist ./dist
```

#### 3. 部署

```bash
gh-pages -d dist -r git@github.com:<your-username>/can-you-break-the-algorithm.git
```

---

## 访问你的部署

部署成功后，可以通过以下地址访问：

```
https://<your-username>.github.io/can-you-break-the-algorithm/
```

### 多语言访问

- 英文: `https://<your-username>.github.io/can-you-break-the-algorithm/`
- 中文: `https://<your-username>.github.io/can-you-break-the-algorithm/zh.html`
- 德语: `https://<your-username>.github.io/can-you-break-the-algorithm/de.html`
- 西班牙语: `https://<your-username>.github.io/can-you-break-the-algorithm/es.html`

---

## 自定义域名（可选）

如果你想使用自定义域名：

1. 在 dist 目录下创建 `CNAME` 文件：
```bash
echo "your-custom-domain.com" > dist/CNAME
```

2. 按照上述方式重新部署

3. 在你的域名 DNS 提供商处配置 CNAME 记录指向 `<your-username>.github.io`

---

## 常见问题

### Q: 为什么不使用 `make deploy`？
A: 原项目的 Makefile 中的 `run` 目标会用 `cat src/components/game/partials/*.json > src/components/game/game.json` 覆盖我们合并好的包含中文翻译的 game.json，导致中文翻译丢失。

### Q: 部署后中文不显示怎么办？
A: 确保：
1. 使用了我们的 game.json（包含 @zh 字段）
2. translate.js 中已添加 'zh' 到可用语言列表
3. 访问的是 zh.html 而不是 index.html

### Q: 如何更新部署？
A: 重新运行构建流程，然后再次推送 dist 目录到 gh-pages 分支。

### Q: 可以部署到其他静态托管服务吗？
A: 可以！dist 目录是纯静态文件，可以部署到任何静态托管服务：
- Netlify
- Vercel
- Cloudflare Pages
- 阿里云 OSS + CDN
- 腾讯云 COS
- 等等

只需把 dist 目录的内容上传即可！
