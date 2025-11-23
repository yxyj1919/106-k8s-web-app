# 工单记录系统（Flask + Jinja2 + PostgreSQL）

本项目用于在容器平台部署的工单记录测试软件：服务端渲染，无外部API；支持用户管理、登录鉴权、工单CRUD与附件上传；UI 显示当前访问的 Web Pod 名。

## 本地快速预览

- 依赖：Python 3.11
- 启动：
  - `python3 app/main.py`（默认监听 `http://localhost:8001`）
- 说明：本地预览不依赖数据库，仅展示首页与 Pod 名（本地使用主机名）。

## 容器构建

```bash
# 构建镜像
DOCKER_BUILDKIT=1 docker build -t your-registry/ticketing-web:latest .
# 运行容器
docker run -p 8001:8001 -e SESSION_SECRET=change-me -e POD_NAME=local your-registry/ticketing-web:latest
```

## Kubernetes 部署

- 资源清单位于 `k8s/`：
  - `web-deployment.yaml`、`web-service.yaml`、`ingress.yaml`
  - `db-statefulset.yaml`、`db-service.yaml`
  - `secrets.yaml`、`networkpolicy.yaml`
- 关键点：
  - Web Deployment 通过 `env.valueFrom.fieldRef` 注入 `POD_NAME`，UI 显示当前 Pod 名。
  - 数据库使用 `StatefulSet` + `PVC`；仅内部访问。
  - 当前简化方案：已关闭附件上传，部署不包含上传PVC与相关ConfigMap。

## 环境变量

- `SESSION_SECRET`：会话密钥（Secret 管理）。
- `POD_NAME`：Pod 名（K8s 自动注入）。
- `DB_HOST/DB_USER/DB_PASSWORD/DB_NAME`：数据库连接信息（Secret）。
  （简化方案已关闭附件上传，不需要上传相关环境变量与ConfigMap）

## 后续开发指引

- 路由：新增登录、用户管理、工单列表与详情、附件上传与下载的页面路由。
- 模型与迁移：SQLAlchemy + Alembic；创建 `users`、`tickets`、`ticket_comments`、`attachments` 等表。
- 安全：会话 Cookie 设置 `HttpOnly/Secure`；表单 CSRF；登录限速与审计日志。
- 监控：暴露 `/healthz` 与 `/readyz`；结构化日志包含 `pod_name` 与 `request_id`。