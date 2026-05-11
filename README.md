# 岗位求职智能分析系统

岗位求职智能分析系统是一个基于 Django 搭建的系统，包含前端页面展示、数据可视化和岗位推荐预测功能。

## 项目简介

- 项目名称：岗位求职智能分析系统
- 技术栈：Django、Pandas、PyECharts、Scikit-learn、PyMySQL
- 前端页面：`templates/index.html`、`templates/sklearnl.html`
- 预测模型：`BigData/skl_pkl/model.pkl`、`BigData/skl_pkl/label_encoder.pkl`
- 数据源：MySQL 数据库 `job`，表 `recru`

## 目录结构

```
project/
├── BigData/                  # Django 项目根目录
│   ├── App/                  # Django 应用
│   │   ├── views.py          # 视图逻辑
│   │   ├── models.py         # 数据模型（当前未定义模型类）
│   │   └── ...
│   ├── BigData/              # Django 项目配置
│   │   ├── settings.py       # 项目设置
│   │   ├── urls.py           # URL 路由配置
│   │   └── wsgi.py           # WSGI 入口
│   ├── skl_pkl/              # 机器学习模型及生成脚本
│   │   ├── create_model.py   # 模型训练与保存脚本
│   │   ├── data.json         # 模型标签映射文件
│   │   └── model.pkl         # 保存好的模型
│   ├── static/               # 静态资源
│   │   ├── bootstrap-3.4.1/
│   │   ├── css/
│   │   ├── images/
│   │   └── js/
│   └── templates/            # 前端模板
│       ├── index.html
│       └── sklearnl.html
├── job.sql                   # 可能的数据库导出或建表脚本
```

## 核心功能

### 首页数据可视化

- 通过 `App/views.py` 中的 `all` 视图读取 MySQL 表 `recru` 数据
- 生成图表类型：饼图、雷达图、地图、折线图、柱状图、词云
- 页面模板：`templates/index.html`

### 岗位推荐预测

- 页面入口：`/skl/`
- 表单参数：`salary`、`location`、`experience`、`education`、`solfware`
- 预测逻辑：加载 `model.pkl` 和 `label_encoder.pkl`，返回推荐岗位
- 页面模板：`templates/sklearnl.html`

## 运行前准备

1. 安装 Python 包：
   - Django
   - pandas
   - pyecharts
   - scikit-learn
   - pymysql
   - joblib

   或使用项目根目录中的 `requirements.txt`：

   ```bash
   pip install -r requirements.txt
   ```

2. 配置 MySQL 数据库
   - 数据库名：`job`
   - 用户：`root`
   - 密码：`123456`
   - 主机：`127.0.0.1`
   - 端口：`3306`
   - 表名：`recru`

3. 检查 `BigData/BigData/settings.py` 中数据库配置是否与本地环境一致。

## 启动项目

在 `BigData/` 目录下运行：

```bash
python manage.py runserver
```

然后访问：

- 首页：`http://127.0.0.1:8000/`
- 岗位推荐页面：`http://127.0.0.1:8000/skl/`

## 说明与注意事项

- `App/models.py` 当前未定义具体 Django 模型，项目通过直接 SQL 查询获取数据。
- `BigData/BigData/settings.py` 中 `DEBUG=True`，仅用于开发环境。
- 若需重新训练模型，可使用 `BigData/skl_pkl/create_model.py`，前提是数据库中已有 `recru` 表数据。
- 静态文件通过 `STATICFILES_DIRS` 加载，开发时可直接访问模板引用的静态资源。

## 维护建议

- 建议将敏感信息（如数据库密码、SECRET_KEY）移动到环境变量或 `.env` 文件。
- 若需扩展项目，可在 `App/` 中新增模型类、表单和更完整的路由配置。
- 生产部署前请关闭 `DEBUG` 并设置 `ALLOWED_HOSTS`。
