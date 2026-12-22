# 上传到 GitHub 仓库指南

## 仓库信息

**仓库名称**: `Universal-Document-Exporter`  
**仓库地址**: `https://github.com/YOUR_USERNAME/Universal-Document-Exporter.git`

⚠️ **注意**: 请将 `YOUR_USERNAME` 替换为你的 GitHub 用户名。

## 上传步骤

### 1. 添加远程仓库

```bash
# 添加远程仓库（请替换 YOUR_USERNAME 为你的 GitHub 用户名）
git remote add origin https://github.com/YOUR_USERNAME/Universal-Document-Exporter.git

# 或者如果远程仓库已存在，可以使用 set-url 更新
# git remote set-url origin https://github.com/YOUR_USERNAME/Universal-Document-Exporter.git
```

### 2. 检查远程仓库配置

```bash
# 查看远程仓库
git remote -v
```

应该显示：
```
origin  https://github.com/YOUR_USERNAME/Universal-Document-Exporter.git (fetch)
origin  https://github.com/YOUR_USERNAME/Universal-Document-Exporter.git (push)
```

### 3. 重命名分支为 main（如果 GitHub 仓库使用 main 分支）

```bash
# 将当前分支重命名为 main
git branch -M main
```

### 4. 推送到 GitHub

```bash
# 首次推送
git push -u origin main

# 或者如果使用的是 master 分支
git push -u origin master
```

### 5. 验证上传

推送成功后，访问你的 GitHub 仓库页面：
```
https://github.com/YOUR_USERNAME/Universal-Document-Exporter
```

你应该能看到：
- ✅ README.md 文件
- ✅ README_EN.md 文件
- ✅ 所有源代码文件
- ✅ 配置文件
- ✅ 文档文件
- ❌ 没有 `venv/`、`__pycache__/`、生成的文件（已被 .gitignore 排除）

## 如果遇到错误

### 错误：remote origin already exists

如果远程仓库已存在，需要先删除或更新：

```bash
# 查看现有远程仓库
git remote -v

# 删除现有远程仓库
git remote remove origin

# 然后重新添加
git remote add origin https://github.com/YOUR_USERNAME/Universal-Document-Exporter.git
```

### 错误：分支名称不匹配

如果 GitHub 仓库使用的是 `main` 分支，而本地是 `master`：

```bash
# 重命名本地分支
git branch -M main

# 推送到 main 分支
git push -u origin main
```

### 错误：认证失败

如果遇到认证问题，可以：

1. **使用 GitHub Personal Access Token**（推荐）：
   ```bash
   git remote set-url origin https://YOUR_TOKEN@github.com/YOUR_USERNAME/Universal-Document-Exporter.git
   ```

2. **使用 SSH**（如果配置了 SSH 密钥）：
   ```bash
   git remote set-url origin git@github.com:YOUR_USERNAME/Universal-Document-Exporter.git
   ```

3. **使用 GitHub CLI**：
   ```bash
   gh auth login
   gh repo create Universal-Document-Exporter --public --source=. --remote=origin --push
   ```

## 后续更新

上传成功后，如果需要更新代码：

```bash
# 添加更改
git add .

# 提交更改
git commit -m "Update: 描述你的更改"

# 推送到 GitHub
git push
```

## 完成！

🎉 上传成功后，你的项目就托管在 GitHub 上了！

其他用户可以通过以下方式克隆你的项目：
```bash
git clone https://github.com/YOUR_USERNAME/Universal-Document-Exporter.git
```

