# 二级学院图书管理系统 - 设计规范文档

## 一、项目概述

### 1.1 项目名称
二级学院图书管理系统（Library Management System for College）

### 1.2 项目类型
微信小程序 + Django REST API 后端

### 1.3 技术栈
- **后端**：Python 3.x + Django 4.x + Django REST Framework
- **数据库**：MySQL 5.7+
- **前端**：微信小程序（原生框架）
- **认证**：微信授权登录 + JWT Token

### 1.4 系统架构
```
┌─────────────────┐      ┌─────────────────┐      ┌─────────────────┐
│   微信小程序    │      │   Django API    │      │     MySQL       │
│  (用户端/管理员) │◄────►│   REST Framework│◄────►│    Database     │
└─────────────────┘      └─────────────────┘      └─────────────────┘
```

---

## 二、系统角色划分

### 2.1 角色说明
| 角色 | 说明 | 数量 |
|------|------|------|
| 学生/教师 | 普通用户，使用用户端 | 多个 |
| 学院图书管理员 | 管理员，使用管理员端 | 1-2个 |

### 2.2 用户端 vs 管理员端功能对比
| 功能模块 | 用户端 | 管理员端 |
|----------|--------|----------|
| 登录注册 | ✓ | ✓ |
| 图书浏览检索 | ✓ | ✓ |
| 借阅/预约/续借 | ✓ | - |
| 个人信息管理 | ✓ | ✓ |
| 图书管理 | - | ✓ |
| 用户管理 | - | ✓ |
| 借阅管理 | - | ✓ |
| 数据统计 | - | ✓ |
| 丢损报修 | ✓ | ✓ |
| 图书漂流 | ✓ | ✓ |

---

## 三、数据库设计

### 3.1 数据表清单

#### 3.1.1 用户相关表

**users - 用户表**
| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | INT PRIMARY KEY | 用户ID |
| openid | VARCHAR(64) | 微信OpenID |
| username | VARCHAR(50) | 用户名 |
| password | VARCHAR(128) | 密码（加密） |
| phone | VARCHAR(20) | 手机号 |
| role | ENUM('student','teacher','admin') | 角色 |
| student_id | VARCHAR(20) | 学号/工号 |
| real_name | VARCHAR(50) | 真实姓名 |
| department | VARCHAR(100) | 院系/部门 |
| avatar | VARCHAR(255) | 头像URL |
| status | TINYINT | 账号状态(0禁用/1正常) |
| create_time | DATETIME | 创建时间 |
| update_time | DATETIME | 更新时间 |

**user_profile - 用户扩展信息表**
| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | INT PRIMARY KEY | ID |
| user_id | INT FK | 用户ID |
| gender | ENUM('male','female','other') | 性别 |
| email | VARCHAR(100) | 邮箱 |
| address | VARCHAR(255) | 地址 |
| birthday | DATE | 生日 |
| bio | TEXT | 个人简介 |

#### 3.1.2 图书相关表

**books - 图书表**
| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | INT PRIMARY KEY | 图书ID |
| isbn | VARCHAR(20) | ISBN |
| title | VARCHAR(200) | 书名 |
| author | VARCHAR(100) | 作者 |
| publisher | VARCHAR(100) | 出版社 |
| publish_date | DATE | 出版日期 |
| category_id | INT FK | 分类ID |
| cover_url | VARCHAR(255) | 封面图 |
| description | TEXT | 简介 |
| total_count | INT | 馆藏总数 |
| available_count | INT | 可借数量 |
| price | DECIMAL(10,2) | 价格 |
| location | VARCHAR(100) | 馆藏位置 |
| status | TINYINT | 状态(0下架/1上架) |
| is_hot | TINYINT | 是否热门 |
| is_new | TINYINT | 是否新书 |
| create_time | DATETIME | 创建时间 |
| update_time | DATETIME | 更新时间 |

**book_categories - 图书分类表**
| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | INT PRIMARY KEY | 分类ID |
| name | VARCHAR(50) | 分类名 |
| parent_id | INT | 父分类ID |
| sort | INT | 排序 |
| icon | VARCHAR(255) | 图标 |
| create_time | DATETIME | 创建时间 |

**book_covers - 图书封面表**
| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | INT PRIMARY KEY | ID |
| book_id | INT FK | 图书ID |
| cover_url | VARCHAR(255) | 封面URL |
| is_primary | TINYINT | 是否主图 |

#### 3.1.3 借阅相关表

**borrow_records - 借阅记录表**
| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | INT PRIMARY KEY | 记录ID |
| user_id | INT FK | 用户ID |
| book_id | INT FK | 图书ID |
| borrow_date | DATE | 借阅日期 |
| due_date | DATE | 应还日期 |
| return_date | DATE | 实际归还日期 |
| status | ENUM('borrowing','returned','overdue') | 状态 |
| renew_count | INT | 续借次数 |
| overdue_fee | DECIMAL(10,2) | 逾期费用 |
| operator_id | INT FK | 操作员ID |
| create_time | DATETIME | 创建时间 |
| update_time | DATETIME | 更新时间 |

**reservation_records - 预约记录表**
| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | INT PRIMARY KEY | 预约ID |
| user_id | INT FK | 用户ID |
| book_id | INT FK | 图书ID |
| reserve_date | DATE | 预约日期 |
| pickup_date | DATE | 取书日期 |
| expire_date | DATE | 过期日期 |
| status | ENUM('pending','ready','expired','cancelled','completed') | 状态 |
| create_time | DATETIME | 创建时间 |

**renew_records - 续借记录表**
| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | INT PRIMARY KEY | 续借ID |
| borrow_id | INT FK | 借阅记录ID |
| user_id | INT FK | 用户ID |
| old_due_date | DATE | 原应还日期 |
| new_due_date | DATE | 新应还日期 |
| renew_date | DATE | 续借日期 |
| operator_id | INT FK | 操作员ID |

#### 3.1.4 消息通知表

**notifications - 消息通知表**
| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | INT PRIMARY KEY | 通知ID |
| user_id | INT FK | 用户ID |
| title | VARCHAR(100) | 标题 |
| content | TEXT | 内容 |
| type | ENUM('borrow','return','reserve','overdue','system') | 类型 |
| is_read | TINYINT | 是否已读 |
| send_time | DATETIME | 发送时间 |
| create_time | DATETIME | 创建时间 |

#### 3.1.5 丢损/漂流相关表

**loss_reports - 丢损报修表**
| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | INT PRIMARY KEY | 报修ID |
| user_id | INT FK | 用户ID |
| book_id | INT FK | 图书ID |
| borrow_id | INT FK | 借阅记录ID |
| type | ENUM('loss','damage') | 类型 |
| description | TEXT | 说明 |
| compensation_fee | DECIMAL(10,2) | 赔偿金额 |
| status | ENUM('pending','approved','rejected','paid') | 状态 |
| handle_by | INT FK | 处理人 |
| handle_time | DATETIME | 处理时间 |
| create_time | DATETIME | 创建时间 |

**book_drift - 图书漂流表**
| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | INT PRIMARY KEY | 漂流ID |
| donor_id | INT FK | 捐赠者ID |
| book_id | INT FK | 图书ID |
| title | VARCHAR(200) | 书名 |
| author | VARCHAR(100) | 作者 |
| cover_url | VARCHAR(255) | 封面 |
| description | TEXT | 图书描述 |
| donor_message | TEXT | 捐赠留言 |
| status | ENUM('donated','claimed','expired') | 状态 |
| claimer_id | INT FK | 领取者 |
| claim_time | DATETIME | 领取时间 |
| create_time | DATETIME | 捐赠时间 |

**book_donations - 闲置捐赠表**
| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | INT PRIMARY KEY | 捐赠ID |
| user_id | INT FK | 捐赠用户 |
| title | VARCHAR(200) | 书名 |
| author | VARCHAR(100) | 作者 |
| isbn | VARCHAR(20) | ISBN |
| cover_url | VARCHAR(255) | 封面 |
| description | TEXT | 描述 |
| quantity | INT | 数量 |
| status | ENUM('pending','approved','rejected','received') | 状态 |
| admin_note | TEXT | 管理员备注 |
| create_time | DATETIME | 提交时间 |

#### 3.1.6 公告/反馈表

**announcements - 公告表**
| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | INT PRIMARY KEY | 公告ID |
| title | VARCHAR(200) | 标题 |
| content | TEXT | 内容 |
| type | ENUM('notice','rule','event') | 类型 |
| is_top | TINYINT | 是否置顶 |
| publish_date | DATE | 发布日期 |
| create_by | INT FK | 创建人 |
| create_time | DATETIME | 创建时间 |

**feedback - 意见反馈表**
| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | INT PRIMARY KEY | 反馈ID |
| user_id | INT FK | 用户ID |
| type | VARCHAR(50) | 反馈类型 |
| content | TEXT | 反馈内容 |
| images | VARCHAR(500) | 图片 |
| status | ENUM('pending','replied','closed') | 状态 |
| reply | TEXT | 回复 |
| reply_time | DATETIME | 回复时间 |
| create_time | DATETIME | 提交时间 |

**favorites - 收藏表**
| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | INT PRIMARY KEY | 收藏ID |
| user_id | INT FK | 用户ID |
| book_id | INT FK | 图书ID |
| create_time | DATETIME | 收藏时间 |

#### 3.1.7 统计数据表

**borrow_statistics - 借阅统计表**
| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | INT PRIMARY KEY | 统计ID |
| book_id | INT FK | 图书ID |
| borrow_count | INT | 借阅次数 |
| stat_date | DATE | 统计日期 |
| update_time | DATETIME | 更新时间 |

---

## 四、API 接口设计

### 4.1 认证模块 /api/auth/

| 接口 | 方法 | 说明 | 权限 |
|------|------|------|------|
| /api/auth/login/ | POST | 账号密码登录 | 公开 |
| /api/auth/register/ | POST | 注册账号 | 公开 |
| /api/auth/wechat/login/ | POST | 微信授权登录 | 公开 |
| /api/auth/sms/send/ | POST | 发送验证码 | 公开 |
| /api/auth/sms/verify/ | POST | 验证验证码 | 公开 |
| /api/auth/logout/ | POST | 退出登录 | 登录 |
| /api/auth/password/change/ | POST | 修改密码 | 登录 |
| /api/auth/password/reset/ | POST | 重置密码 | 公开 |

### 4.2 用户模块 /api/users/

| 接口 | 方法 | 说明 | 权限 |
|------|------|------|------|
| /api/users/profile/ | GET | 获取个人资料 | 登录 |
| /api/users/profile/ | PUT | 更新个人资料 | 登录 |
| /api/users/avatar/ | POST | 上传头像 | 登录 |
| /api/users/list/ | GET | 用户列表 | 管理员 |
| /api/users/{id}/ | GET | 用户详情 | 管理员 |
| /api/users/{id}/status/ | PUT | 修改用户状态 | 管理员 |
| /api/users/{id}/role/ | PUT | 修改用户角色 | 管理员 |

### 4.3 图书模块 /api/books/

| 接口 | 方法 | 说明 | 权限 |
|------|------|------|------|
| /api/books/ | GET | 图书列表 | 公开 |
| /api/books/{id}/ | GET | 图书详情 | 公开 |
| /api/books/hot/ | GET | 热门图书 | 公开 |
| /api/books/new/ | GET | 新书上架 | 公开 |
| /api/books/search/ | GET | 搜索图书 | 公开 |
| /api/books/categories/ | GET | 分类列表 | 公开 |
| /api/books/ | POST | 添加图书 | 管理员 |
| /api/books/{id}/ | PUT | 编辑图书 | 管理员 |
| /api/books/{id}/ | DELETE | 删除图书 | 管理员 |
| /api/books/batch/ | POST | 批量导入 | 管理员 |
| /api/books/categories/ | POST | 添加分类 | 管理员 |
| /api/books/categories/{id}/ | PUT | 编辑分类 | 管理员 |
| /api/books/categories/{id}/ | DELETE | 删除分类 | 管理员 |

### 4.4 借阅模块 /api/borrow/

| 接口 | 方法 | 说明 | 权限 |
|------|------|------|------|
| /api/borrow/records/ | GET | 我的借阅记录 | 登录 |
| /api/borrow/apply/ | POST | 申请借书 | 登录 |
| /api/borrow/return/ | POST | 申请还书 | 登录 |
| /api/borrow/renew/ | POST | 续借图书 | 登录 |
| /api/borrow/reservation/ | GET | 我的预约 | 登录 |
| /api/borrow/reservation/ | POST | 预约图书 | 登录 |
| /api/borrow/reservation/{id}/cancel/ | POST | 取消预约 | 登录 |
| /api/borrow/pending/ | GET | 待处理申请 | 管理员 |
| /api/borrow/{id}/approve/ | POST | 审批借书 | 管理员 |
| /api/borrow/{id}/reject/ | POST | 拒绝借书 | 管理员 |
| /api/borrow/return/{id}/process/ | POST | 处理还书 | 管理员 |
| /api/borrow/reservation/{id}/ready/ | POST | 预约可取 | 管理员 |
| /api/borrow/overdue/ | GET | 逾期列表 | 管理员 |
| /api/borrow/fee/set/ | POST | 设置罚金 | 管理员 |

### 4.5 消息模块 /api/notifications/

| 接口 | 方法 | 说明 | 权限 |
|------|------|------|------|
| /api/notifications/ | GET | 我的消息 | 登录 |
| /api/notifications/{id}/read/ | POST | 标记已读 | 登录 |
| /api/notifications/unread/count/ | GET | 未读数量 | 登录 |
| /api/notifications/broadcast/ | POST | 群发消息 | 管理员 |

### 4.6 丢损报修模块 /api/loss/

| 接口 | 方法 | 说明 | 权限 |
|------|------|------|------|
| /api/loss/report/ | POST | 提交报修 | 登录 |
| /api/loss/my/ | GET | 我的报修 | 登录 |
| /api/loss/list/ | GET | 报修列表 | 管理员 |
| /api/loss/{id}/handle/ | POST | 处理报修 | 管理员 |
| /api/loss/{id}/compensation/ | POST | 设置赔偿 | 管理员 |

### 4.7 图书漂流模块 /api/drift/

| 接口 | 方法 | 说明 | 权限 |
|------|------|------|------|
| /api/drift/donate/ | POST | 捐赠图书 | 登录 |
| /api/drift/list/ | GET | 漂流图书列表 | 公开 |
| /api/drift/{id}/ | GET | 漂流图书详情 | 公开 |
| /api/drift/{id}/claim/ | POST | 领取图书 | 登录 |
| /api/drift/my/donations/ | GET | 我的捐赠 | 登录 |
| /api/drift/my/claims/ | GET | 我的领取 | 登录 |
| /api/drift/pending/ | GET | 待审核列表 | 管理员 |
| /api/drift/{id}/approve/ | POST | 审核通过 | 管理员 |
| /api/drift/{id}/reject/ | POST | 审核拒绝 | 管理员 |

### 4.8 公告模块 /api/announcements/

| 接口 | 方法 | 说明 | 权限 |
|------|------|------|------|
| /api/announcements/ | GET | 公告列表 | 公开 |
| /api/announcements/{id}/ | GET | 公告详情 | 公开 |
| /api/announcements/ | POST | 发布公告 | 管理员 |
| /api/announcements/{id}/ | PUT | 编辑公告 | 管理员 |
| /api/announcements/{id}/ | DELETE | 删除公告 | 管理员 |

### 4.9 反馈模块 /api/feedback/

| 接口 | 方法 | 说明 | 权限 |
|------|------|------|------|
| /api/feedback/ | POST | 提交反馈 | 登录 |
| /api/feedback/my/ | GET | 我的反馈 | 登录 |
| /api/feedback/list/ | GET | 反馈列表 | 管理员 |
| /api/feedback/{id}/reply/ | POST | 回复反馈 | 管理员 |

### 4.10 收藏模块 /api/favorites/

| 接口 | 方法 | 说明 | 权限 |
|------|------|------|------|
| /api/favorites/ | GET | 我的收藏 | 登录 |
| /api/favorites/ | POST | 添加收藏 | 登录 |
| /api/favorites/{id}/ | DELETE | 取消收藏 | 登录 |

### 4.11 统计模块 /api/stats/

| 接口 | 方法 | 说明 | 权限 |
|------|------|------|------|
| /api/stats/overview/ | GET | 数据概览 | 管理员 |
| /api/stats/borrow/ranking/ | GET | 借阅排行 | 管理员 |
| /api/stats/book/ranking/ | GET | 图书排行 | 管理员 |
| /api/stats/overdue/ | GET | 逾期统计 | 管理员 |
| /api/stats/category/ | GET | 分类统计 | 管理员 |

---

## 五、微信小程序前端设计

### 5.1 项目结构
```
miniprogram/
├── library_user/          # 用户端
│   ├── pages/
│   │   ├── index/         # 首页
│   │   ├── search/        # 搜索
│   │   ├── book-detail/   # 图书详情
│   │   ├── borrow/        # 借阅
│   │   ├── my-borrow/     # 我的借阅
│   │   ├── profile/       # 个人中心
│   │   ├── notifications/  # 消息通知
│   │   ├── favorites/     # 我的收藏
│   │   ├── announcements/ # 公告列表
│   │   ├── announcement-detail/ # 公告详情
│   │   ├── feedback/      # 意见反馈
│   │   ├── loss-report/   # 丢损报修
│   │   ├── drift/         # 图书漂流
│   │   ├── login/         # 登录
│   │   └── register/      # 注册
│   ├── components/
│   └── utils/
├── library_admin/        # 管理员端
│   ├── pages/
│   │   ├── dashboard/     # 数据面板
│   │   ├── book-manage/   # 图书管理
│   │   ├── book-add/      # 添加图书
│   │   ├── book-edit/     # 编辑图书
│   │   ├── category-manage/ # 分类管理
│   │   ├── user-manage/   # 用户管理
│   │   ├── borrow-manage/ # 借阅管理
│   │   ├── reservation-manage/ # 预约管理
│   │   ├── overdue-manage/ # 逾期管理
│   │   ├── loss-manage/   # 丢损管理
│   │   ├── drift-manage/  # 漂流管理
│   │   ├── feedback-manage/ # 反馈管理
│   │   ├── announcement-manage/ # 公告管理
│   │   ├── stats/         # 统计报表
│   │   └── profile/       # 管理员设置
│   ├── components/
│   └── utils/
└── shared/                # 共享组件
```

### 5.2 用户端页面流

#### 5.2.1 首页 (index)
- 轮播图（公告/活动）
- 分类导航（文学、专业教材、考研资料、工具书等）
- 热门图书推荐（横向滚动）
- 新书上架（横向滚动）
- 快捷入口（借阅查询、预约、通知）

#### 5.2.2 搜索页 (search)
- 搜索框（支持书名、作者、ISBN、分类）
- 搜索历史
- 热门搜索标签
- 搜索结果列表

#### 5.2.3 图书详情页 (book-detail)
- 封面图
- 书名、作者、出版社
- ISBN、出版时间
- 馆藏数量、可借数量
- 图书简介
- 操作按钮（借阅、预约、收藏）

#### 5.2.4 我的借阅 (my-borrow)
- Tab切换：在借、已还、逾期
- 借阅卡片（书名、应还日期、状态）
- 续借按钮
- 归还按钮

#### 5.2.5 个人中心 (profile)
- 头像、昵称、角色
- 借阅信息（借阅中、待还）
- 功能菜单
  - 我的收藏
  - 借阅历史
  - 丢损报修
  - 图书漂流/捐赠
  - 意见反馈
  - 消息通知
  - 修改资料
  - 修改密码

### 5.3 管理员端页面流

#### 5.3.1 数据面板 (dashboard)
- 今日借阅/归还统计
- 在借图书数量
- 逾期未还数量
- 待处理事项（预约申请、借阅申请）
- 借阅趋势图
- 热门图书TOP10

#### 5.3.2 图书管理 (book-manage)
- 图书列表（支持筛选、搜索）
- 分类筛选
- 批量操作
- 添加/编辑图书

#### 5.3.3 借阅管理 (borrow-manage)
- 借阅申请待审批
- 预约申请待处理
- 还书申请待处理
- 逾期未还列表
- 罚金设置

---

## 六、业务规则

### 6.1 借阅规则
- 借阅天数：学生15天，教师30天
- 续借次数：最多2次
- 续借后借期延长：学生+7天，教师+15天
- 逾期费用：0.1元/天/本

### 6.2 预约规则
- 预约保留天数：3天
- 预约取消：可随时取消
- 同一图书同时预约上限：1本

### 6.3 丢损赔偿规则
- 丢失图书：按原价赔偿
- 损坏图书：根据损坏程度赔偿
- 赔偿金额由管理员设置

---

## 七、微信服务通知

### 7.1 通知模板
| 通知类型 | 模板ID | 触发条件 |
|----------|--------|----------|
| 借阅成功 | TEMPLATE_BORROW_SUCCESS | 管理员审批通过借书 |
| 还书提醒 | TEMPLATE_RETURN_REMIND | 借阅到期前3天 |
| 逾期提醒 | TEMPLATE_OVERDUE | 借阅到期当天未还 |
| 预约成功 | TEMPLATE_RESERVE_SUCCESS | 预约图书可取 |
| 预约过期 | TEMPLATE_RESERVE_EXPIRE | 预约保留期到期 |

### 7.2 实现方式
- 使用微信小程序订阅消息
- 用户需主动订阅消息
- 后端使用wx.sendTemplateMessage发送

---

## 八、项目文件结构

```
library_system/
├── backend/                    # Django后端
│   ├── manage.py
│   ├── requirements.txt
│   ├── config/                 # 项目配置
│   │   ├── __init__.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── apps/
│   │   ├── users/              # 用户模块
│   │   ├── books/              # 图书模块
│   │   ├── borrow/             # 借阅模块
│   │   ├── notifications/      # 消息模块
│   │   ├── loss/               # 丢损模块
│   │   ├── drift/              # 漂流模块
│   │   ├── announcements/      # 公告模块
│   │   ├── feedback/           # 反馈模块
│   │   └── stats/              # 统计模块
│   └── utils/                  # 工具类
│       ├── auth.py
│       ├── responses.py
│       └── wechat.py
├── miniprogram/                # 微信小程序
│   ├── library_user/           # 用户端
│   └── library_admin/          # 管理端
├── database/                   # 数据库脚本
│   └── init.sql
└── docs/                       # 文档
    └── API.md
```

---

## 九、部署说明

### 9.1 后端部署
- Python 3.8+
- Django 4.0+
- MySQL 5.7+
- Nginx + uWSGI

### 9.2 小程序配置
- 需申请微信小程序AppID
- 配置服务器域名白名单
- 申请订阅消息模板

---

## 十、验收标准

### 10.1 功能验收
- [ ] 微信授权登录正常
- [ ] 账号密码登录正常
- [ ] 图书搜索、浏览正常
- [ ] 借阅、预约、续借功能正常
- [ ] 管理员图书管理功能正常
- [ ] 管理员借阅审批功能正常
- [ ] 消息通知功能正常
- [ ] 丢损报修功能正常
- [ ] 图书漂流功能正常
- [ ] 数据统计功能正常

### 10.2 性能要求
- API响应时间 < 500ms
- 小程序页面切换流畅
- 支持100+并发用户

### 10.3 安全要求
- 用户密码加密存储
- JWT Token认证
- SQL注入防护
- XSS攻击防护
