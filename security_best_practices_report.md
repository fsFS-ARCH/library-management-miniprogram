# 微信一键登录安全检查报告

## 执行摘要

小程序用户端**已实现微信一键登录功能**。前端通过 `wx.login()` 获取授权 code，后端通过微信 `jscode2session` 接口换取 openid 完成身份认证。初始实现存在多个严重安全隐患，现已全部修复。

---

## 修复状态总览

| 编号 | 严重级别 | 问题描述 | 状态 |
|------|---------|---------|------|
| SEC-001 | Critical | 微信 AppSecret 硬编码 | ✅ 已修复 |
| SEC-002 | Critical | Django SECRET_KEY 弱值 | ✅ 已修复 |
| SEC-003 | Critical | JWT_SECRET 硬编码 | ✅ 已修复 |
| SEC-004 | High | 数据库密码硬编码 | ✅ 已修复 |
| SEC-005 | High | DEBUG=True | ✅ 已修复 |
| SEC-006 | High | ALLOWED_HOSTS=['*'] | ✅ 已修复 |
| SEC-007 | High | CORS 全开放 | ✅ 已修复 |
| SEC-008 | Medium | Token 存 localStorage | ⚠️ 架构限制（见说明） |
| SEC-009 | Medium | session_key 未使用 | ✅ 已修复 |
| SEC-010 | Medium | 自动创建用户无防护 | ✅ 已修复（添加速率限制） |
| SEC-011 | Medium | SMS 验证码 print | ✅ 已修复 |
| SEC-012 | Medium | refresh_token 无过期窗口 | ✅ 已修复 |
| SEC-013 | Low | 微信登录无速率限制 | ✅ 已修复 |

---

## 已修复问题详情

### SEC-001 ✅: 微信 AppSecret 硬编码在源码中

- **Rule ID**: DJANGO-CONFIG-001
- **Severity**: Critical
- **修复**: 将 `WECHAT_APPID` 和 `WECHAT_SECRET` 移至环境变量，通过 `_get_env('WECHAT_SECRET', required=True)` 加载
- **修改文件**: [settings.py](file:///e:/book_manage_system/backend/config/settings.py#L156-L157)

### SEC-002 ✅: Django SECRET_KEY 使用不安全默认值

- **Rule ID**: DJANGO-CONFIG-001
- **Severity**: Critical
- **修复**: 通过 `_get_env('DJANGO_SECRET_KEY', required=True)` 加载，启动时若未配置则直接报错
- **修改文件**: [settings.py](file:///e:/book_manage_system/backend/config/settings.py#L33)

### SEC-003 ✅: JWT 签名密钥硬编码

- **Rule ID**: DJANGO-CONFIG-001
- **Severity**: Critical
- **修复**: 通过 `_get_env('JWT_SECRET', required=True)` 加载
- **修改文件**: [settings.py](file:///e:/book_manage_system/backend/config/settings.py#L159)

### SEC-004 ✅: 数据库密码硬编码

- **Rule ID**: DJANGO-CONFIG-001
- **Severity**: High
- **修复**: 所有数据库配置项通过 `_get_env()` 加载
- **修改文件**: [settings.py](file:///e:/book_manage_system/backend/config/settings.py#L90-L101)

### SEC-005 ✅: DEBUG 模式在生产环境中开启

- **Rule ID**: DJANGO-DEPLOY-002
- **Severity**: High
- **修复**: `DEBUG = _get_env('DJANGO_DEBUG', 'False').lower() == 'true'`，默认关闭
- **修改文件**: [settings.py](file:///e:/book_manage_system/backend/config/settings.py#L35)

### SEC-006 ✅: ALLOWED_HOSTS 设置为通配符

- **Rule ID**: DJANGO-HOST-001
- **Severity**: High
- **修复**: 通过 `ALLOWED_HOSTS` 环境变量配置，默认仅 `localhost,127.0.0.1`
- **修改文件**: [settings.py](file:///e:/book_manage_system/backend/config/settings.py#L37)

### SEC-007 ✅: CORS 允许所有来源

- **Rule ID**: DJANGO-CSRF-001 (related)
- **Severity**: High
- **修复**: `CORS_ALLOW_ALL_ORIGINS = False`，通过 `CORS_ALLOWED_ORIGINS` 环境变量配置白名单
- **修改文件**: [settings.py](file:///e:/book_manage_system/backend/config/settings.py#L152-L154)

### SEC-009 ✅: 微信登录未利用 session_key 进行数据解密

- **Rule ID**: DJANGO-AUTHZ-001 (related)
- **Severity**: Medium
- **修复**:
  1. 将 `session_key` 存储在服务端缓存中（2小时过期），不返回给前端
  2. 支持前端传入 `encrypted_data` 和 `iv`，使用 `session_key` 解密获取手机号
  3. 自动将解密出的手机号关联到用户
- **修改文件**: [views.py](file:///e:/book_manage_system/backend/apps/users/views.py#L129-L210)

### SEC-010 ✅: 微信登录自动创建用户缺少防护

- **Rule ID**: DJANGO-AUTHZ-001
- **Severity**: Medium
- **修复**: 为 `wechat_login`、`send_sms`、`sms_login` 接口添加 `AnonRateThrottle`（5次/分钟/IP）
- **修改文件**: [views.py](file:///e:/book_manage_system/backend/apps/users/views.py#L130)

### SEC-011 ✅: SMS 验证码打印到控制台

- **Rule ID**: DJANGO-LOG-001
- **Severity**: Medium
- **修复**: 移除 `print` 语句，改用 `logging` 模块，且日志中手机号脱敏显示
- **修改文件**: [views.py](file:///e:/book_manage_system/backend/apps/users/views.py#L76-L78)

### SEC-012 ✅: refresh_token 允许过期 Token 刷新

- **Rule ID**: DJANGO-AUTH-001 (related)
- **Severity**: Medium
- **修复**: 添加 24 小时刷新窗口期，过期超过 24 小时的 token 不再允许刷新
- **修改文件**: [utils.py](file:///e:/book_manage_system/backend/apps/users/utils.py#L52-L65)

### SEC-013 ✅: 微信登录接口缺少速率限制

- **Rule ID**: DJANGO-AUTHZ-001 (related)
- **Severity**: Low
- **修复**: 使用 DRF 内置 `AnonRateThrottle`，配置匿名用户 5 次/分钟
- **修改文件**: [views.py](file:///e:/book_manage_system/backend/apps/users/views.py#L130), [settings.py](file:///e:/book_manage_system/backend/config/settings.py#L147-L149)

---

## 未修复问题（架构限制）

### SEC-008 ⚠️: Token 存储在微信小程序本地存储中

- **Rule ID**: JS-STORAGE-001
- **Severity**: Medium
- **说明**: 微信小程序的 `wx.setStorageSync` 是该平台存储 token 的标准做法，微信小程序的 storage 相对隔离（不同于浏览器 localStorage），风险较低。如需更高安全性，建议：
  1. 缩短 JWT 有效期（如改为 1 天）
  2. 在 token 中绑定设备指纹
  3. 实现服务端 token 黑名单机制

---

## 新增文件

| 文件 | 用途 |
|------|------|
| [backend/.env](file:///e:/book_manage_system/backend/.env) | 开发环境配置（含密钥，已被 .gitignore 排除） |
| [backend/.env.example](file:///e:/book_manage_system/backend/.env.example) | 环境变量模板（可提交到代码仓库） |
| [.gitignore](file:///e:/book_manage_system/.gitignore) | 确保 .env 等敏感文件不被提交 |

---

## 微信一键登录功能完整性评估

| 检查项 | 状态 | 说明 |
|--------|------|------|
| 前端 UI 按钮 | ✅ 已实现 | "微信一键登录"按钮 |
| wx.login() 调用 | ✅ 已实现 | 获取 code |
| API 接口定义 | ✅ 已实现 | POST `/auth/wechat_login/` |
| 后端 code 换 openid | ✅ 已实现 | 调用 jscode2session |
| User 模型 openid 字段 | ✅ 已实现 | openid 字段 |
| 新用户自动注册 | ✅ 已实现 | 自动创建用户 |
| 新用户引导完善信息 | ✅ 已实现 | 跳转注册完善页 |
| 微信 AppSecret 安全存储 | ✅ 已修复 | 环境变量加载 |
| session_key 安全管理 | ✅ 已修复 | 服务端缓存 + 手机号解密 |
| 手机号获取功能 | ✅ 已实现 | 支持 encrypted_data/iv 解密 |
| 登录速率限制 | ✅ 已修复 | AnonRateThrottle 5次/分钟 |

---

## 部署注意事项

1. **生产环境必须**：在服务器上创建 `.env` 文件，填入真实的密钥值（使用强随机值）
2. **微信 AppSecret 重置**：由于旧密钥已在源码历史中暴露，建议在微信公众平台重置 AppSecret
3. **CORS 配置**：生产环境需将 `CORS_ALLOWED_ORIGINS` 设置为实际的前端域名
4. **cryptography 依赖**：session_key 解密手机号功能需要 `cryptography` 库，请执行 `pip install cryptography`
