# Django Cloud Starter

这是一个面向云端部署的 Django 后端骨架，覆盖登录、权限、CRUD、审计日志、PostgreSQL、Docker 部署基础。

## 技术栈

- Django
- Django REST Framework
- PostgreSQL
- Redis
- Celery 预留
- Gunicorn
- Docker Compose
- 阿里云 ECS / RDS / OSS 预留配置

## 本地启动

当前环境还没有安装 Django。确认允许安装依赖后，可以执行：

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Docker 方式：

```bash
cp .env.example .env
docker compose up --build
```

## API

- `POST /api/accounts/login/`
- `POST /api/accounts/logout/`
- `GET /api/accounts/me/`
- `GET /api/accounts/users/`
- `GET /api/accounts/groups/`
- `GET /api/projects/projects/`

## 权限设计

项目使用 Django 原生用户、组、权限模型，并增加自定义用户模型。接口层默认要求登录，业务对象使用 Django model permission 控制增删改查。

后续可以把示例 `projects` 应用替换成你的真实业务模块。
