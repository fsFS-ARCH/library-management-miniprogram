-- 图书管理系统数据库初始化脚本

CREATE DATABASE IF NOT EXISTS library_system DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE library_system;

-- 用户表
CREATE TABLE IF NOT EXISTS `users` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `password` VARCHAR(128) NOT NULL,
    `last_login` DATETIME NULL,
    `is_superuser` TINYINT(1) NOT NULL DEFAULT 0,
    `username` VARCHAR(50) NOT NULL UNIQUE,
    `openid` VARCHAR(64) NULL UNIQUE,
    `phone` VARCHAR(20) NULL UNIQUE,
    `email` VARCHAR(100) NULL,
    `role` VARCHAR(20) NOT NULL DEFAULT 'student' COMMENT 'student/teacher/admin',
    `student_id` VARCHAR(20) NULL COMMENT '学号/工号',
    `real_name` VARCHAR(50) NOT NULL,
    `department` VARCHAR(100) NULL,
    `avatar` VARCHAR(255) NULL,
    `status` TINYINT NOT NULL DEFAULT 1 COMMENT '0禁用/1正常',
    `is_active` TINYINT(1) NOT NULL DEFAULT 1,
    `create_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    `update_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX `idx_username` (`username`),
    INDEX `idx_openid` (`openid`),
    INDEX `idx_role` (`role`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户表';

-- 用户扩展信息表
CREATE TABLE IF NOT EXISTS `user_profiles` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `user_id` INT NOT NULL UNIQUE,
    `gender` VARCHAR(10) NULL COMMENT 'male/female/other',
    `email` VARCHAR(100) NULL,
    `address` VARCHAR(255) NULL,
    `birthday` DATE NULL,
    `bio` TEXT NULL,
    FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户扩展信息表';

-- 借阅限制表
CREATE TABLE IF NOT EXISTS `borrowing_limits` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `role` VARCHAR(20) NOT NULL COMMENT 'student/teacher',
    `max_borrow_count` INT NOT NULL DEFAULT 5 COMMENT '最大借阅数量',
    `borrow_days` INT NOT NULL DEFAULT 15 COMMENT '借阅天数',
    `renew_times` INT NOT NULL DEFAULT 2 COMMENT '可续借次数',
    `renew_extra_days` INT NOT NULL DEFAULT 7 COMMENT '续借额外天数',
    UNIQUE KEY `uk_role` (`role`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='借阅限制表';

-- 图书分类表
CREATE TABLE IF NOT EXISTS `book_categories` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `name` VARCHAR(50) NOT NULL,
    `parent_id` INT NULL,
    `sort` INT NOT NULL DEFAULT 0,
    `icon` VARCHAR(255) NULL,
    `create_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (`parent_id`) REFERENCES `book_categories` (`id`) ON DELETE SET NULL,
    INDEX `idx_parent` (`parent_id`),
    INDEX `idx_sort` (`sort`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='图书分类表';

-- 图书表
CREATE TABLE IF NOT EXISTS `books` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `isbn` VARCHAR(20) NULL UNIQUE,
    `title` VARCHAR(200) NOT NULL,
    `author` VARCHAR(100) NOT NULL,
    `publisher` VARCHAR(100) NULL,
    `publish_date` DATE NULL,
    `category_id` INT NULL,
    `cover_url` VARCHAR(255) NULL,
    `description` TEXT NULL,
    `total_count` INT NOT NULL DEFAULT 1 COMMENT '馆藏总数',
    `available_count` INT NOT NULL DEFAULT 1 COMMENT '可借数量',
    `price` DECIMAL(10,2) NOT NULL DEFAULT 0,
    `location` VARCHAR(100) NULL COMMENT '馆藏位置',
    `status` TINYINT NOT NULL DEFAULT 1 COMMENT '0下架/1上架',
    `is_hot` TINYINT(1) NOT NULL DEFAULT 0,
    `is_new` TINYINT(1) NOT NULL DEFAULT 0,
    `create_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    `update_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (`category_id`) REFERENCES `book_categories` (`id`) ON DELETE SET NULL,
    INDEX `idx_isbn` (`isbn`),
    INDEX `idx_category` (`category_id`),
    INDEX `idx_status` (`status`),
    INDEX `idx_is_hot` (`is_hot`),
    INDEX `idx_is_new` (`is_new`),
    FULLTEXT INDEX `ft_search` (`title`, `author`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='图书表';

-- 图书图片表
CREATE TABLE IF NOT EXISTS `book_images` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `book_id` INT NOT NULL,
    `image_url` VARCHAR(255) NOT NULL,
    `is_primary` TINYINT(1) NOT NULL DEFAULT 0,
    `create_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (`book_id`) REFERENCES `books` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='图书图片表';

-- 借阅记录表
CREATE TABLE IF NOT EXISTS `borrow_records` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `user_id` INT NOT NULL,
    `book_id` INT NOT NULL,
    `borrow_date` DATE NULL,
    `due_date` DATE NULL,
    `return_date` DATE NULL,
    `status` VARCHAR(20) NOT NULL DEFAULT 'pending' COMMENT 'pending/approved/returned/rejected/overdue',
    `renew_count` INT NOT NULL DEFAULT 0,
    `overdue_fee` DECIMAL(10,2) NOT NULL DEFAULT 0,
    `operator_id` INT NULL,
    `remark` TEXT NULL,
    `create_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    `update_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
    FOREIGN KEY (`book_id`) REFERENCES `books` (`id`) ON DELETE CASCADE,
    FOREIGN KEY (`operator_id`) REFERENCES `users` (`id`) ON DELETE SET NULL,
    INDEX `idx_user` (`user_id`),
    INDEX `idx_book` (`book_id`),
    INDEX `idx_status` (`status`),
    INDEX `idx_due_date` (`due_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='借阅记录表';

-- 预约记录表
CREATE TABLE IF NOT EXISTS `reservation_records` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `user_id` INT NOT NULL,
    `book_id` INT NOT NULL,
    `reserve_date` DATE NOT NULL,
    `pickup_date` DATE NULL,
    `expire_date` DATE NULL,
    `status` VARCHAR(20) NOT NULL DEFAULT 'pending' COMMENT 'pending/ready/expired/cancelled/completed',
    `operator_id` INT NULL,
    `create_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
    FOREIGN KEY (`book_id`) REFERENCES `books` (`id`) ON DELETE CASCADE,
    FOREIGN KEY (`operator_id`) REFERENCES `users` (`id`) ON DELETE SET NULL,
    INDEX `idx_user` (`user_id`),
    INDEX `idx_book` (`book_id`),
    INDEX `idx_status` (`status`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='预约记录表';

-- 续借记录表
CREATE TABLE IF NOT EXISTS `renew_records` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `borrow_id` INT NOT NULL,
    `user_id` INT NOT NULL,
    `old_due_date` DATE NOT NULL,
    `new_due_date` DATE NOT NULL,
    `renew_date` DATE NOT NULL,
    `operator_id` INT NULL,
    FOREIGN KEY (`borrow_id`) REFERENCES `borrow_records` (`id`) ON DELETE CASCADE,
    FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
    FOREIGN KEY (`operator_id`) REFERENCES `users` (`id`) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='续借记录表';

-- 逾期设置表
CREATE TABLE IF NOT EXISTS `overdue_settings` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `fee_per_day` DECIMAL(10,2) NOT NULL DEFAULT 0.10 COMMENT '每日逾期费用',
    `max_overdue_days` INT NOT NULL DEFAULT 30,
    `auto_remind_days` INT NOT NULL DEFAULT 3
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='逾期设置表';

-- 消息通知表
CREATE TABLE IF NOT EXISTS `notifications` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `user_id` INT NOT NULL,
    `title` VARCHAR(100) NOT NULL,
    `content` TEXT NOT NULL,
    `type` VARCHAR(20) NOT NULL DEFAULT 'system' COMMENT 'borrow/return/reserve/overdue/system',
    `is_read` TINYINT(1) NOT NULL DEFAULT 0,
    `send_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
    INDEX `idx_user` (`user_id`),
    INDEX `idx_is_read` (`is_read`),
    INDEX `idx_type` (`type`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='消息通知表';

-- 丢损报修表
CREATE TABLE IF NOT EXISTS `loss_reports` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `user_id` INT NOT NULL,
    `book_id` INT NOT NULL,
    `borrow_record_id` INT NULL,
    `type` VARCHAR(20) NOT NULL COMMENT 'loss/damage',
    `description` TEXT NOT NULL,
    `compensation_fee` DECIMAL(10,2) NOT NULL DEFAULT 0,
    `status` VARCHAR(20) NOT NULL DEFAULT 'pending' COMMENT 'pending/approved/rejected/paid',
    `handle_by_id` INT NULL,
    `handle_time` DATETIME NULL,
    `create_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
    FOREIGN KEY (`book_id`) REFERENCES `books` (`id`) ON DELETE CASCADE,
    FOREIGN KEY (`borrow_record_id`) REFERENCES `borrow_records` (`id`) ON DELETE SET NULL,
    FOREIGN KEY (`handle_by_id`) REFERENCES `users` (`id`) ON DELETE SET NULL,
    INDEX `idx_user` (`user_id`),
    INDEX `idx_status` (`status`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='丢损报修表';

-- 图书漂流表
CREATE TABLE IF NOT EXISTS `book_drifts` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `donor_id` INT NOT NULL,
    `book_id` INT NULL,
    `title` VARCHAR(200) NOT NULL,
    `author` VARCHAR(100) NULL,
    `cover_url` VARCHAR(255) NULL,
    `description` TEXT NULL,
    `donor_message` TEXT NULL,
    `status` VARCHAR(20) NOT NULL DEFAULT 'donated' COMMENT 'donated/claimed/expired',
    `claimer_id` INT NULL,
    `claim_time` DATETIME NULL,
    `create_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (`donor_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
    FOREIGN KEY (`book_id`) REFERENCES `books` (`id`) ON DELETE SET NULL,
    FOREIGN KEY (`claimer_id`) REFERENCES `users` (`id`) ON DELETE SET NULL,
    INDEX `idx_status` (`status`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='图书漂流表';

-- 闲置捐赠表
CREATE TABLE IF NOT EXISTS `book_donations` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `user_id` INT NOT NULL,
    `title` VARCHAR(200) NOT NULL,
    `author` VARCHAR(100) NULL,
    `isbn` VARCHAR(20) NULL,
    `cover_url` VARCHAR(255) NULL,
    `description` TEXT NULL,
    `quantity` INT NOT NULL DEFAULT 1,
    `status` VARCHAR(20) NOT NULL DEFAULT 'pending' COMMENT 'pending/approved/rejected/received',
    `admin_note` TEXT NULL,
    `create_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
    INDEX `idx_status` (`status`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='闲置捐赠表';

-- 公告表
CREATE TABLE IF NOT EXISTS `announcements` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `title` VARCHAR(200) NOT NULL,
    `content` TEXT NOT NULL,
    `type` VARCHAR(20) NOT NULL DEFAULT 'notice' COMMENT 'notice/rule/event',
    `is_top` TINYINT(1) NOT NULL DEFAULT 0,
    `publish_date` DATE NOT NULL,
    `create_by_id` INT NULL,
    `create_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (`create_by_id`) REFERENCES `users` (`id`) ON DELETE SET NULL,
    INDEX `idx_type` (`type`),
    INDEX `idx_is_top` (`is_top`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='公告表';

-- 意见反馈表
CREATE TABLE IF NOT EXISTS `feedback` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `user_id` INT NOT NULL,
    `type` VARCHAR(50) NOT NULL,
    `content` TEXT NOT NULL,
    `images` VARCHAR(500) NULL,
    `status` VARCHAR(20) NOT NULL DEFAULT 'pending' COMMENT 'pending/replied/closed',
    `reply` TEXT NULL,
    `reply_time` DATETIME NULL,
    `create_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
    INDEX `idx_user` (`user_id`),
    INDEX `idx_status` (`status`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='意见反馈表';

-- 收藏表
CREATE TABLE IF NOT EXISTS `favorites` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `user_id` INT NOT NULL,
    `book_id` INT NOT NULL,
    `create_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
    FOREIGN KEY (`book_id`) REFERENCES `books` (`id`) ON DELETE CASCADE,
    UNIQUE KEY `uk_user_book` (`user_id`, `book_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='收藏表';

-- 借阅统计表
CREATE TABLE IF NOT EXISTS `borrow_statistics` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `book_id` INT NOT NULL,
    `borrow_count` INT NOT NULL DEFAULT 0,
    `stat_date` DATE NOT NULL,
    FOREIGN KEY (`book_id`) REFERENCES `books` (`id`) ON DELETE CASCADE,
    INDEX `idx_book` (`book_id`),
    INDEX `idx_stat_date` (`stat_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='借阅统计表';

-- 插入默认管理员账号 (密码: admin123)
INSERT INTO `users` (`username`, `password`, `role`, `real_name`, `is_staff`, `is_superuser`) VALUES
('admin', 'pbkdf2_sha256$600000$placeholder$placeholder', 'admin', '系统管理员', 1, 1);

-- 插入默认借阅设置
INSERT INTO `borrowing_limits` (`role`, `max_borrow_count`, `borrow_days`, `renew_times`, `renew_extra_days`) VALUES
('student', 5, 15, 2, 7),
('teacher', 10, 30, 3, 15);

-- 插入默认逾期设置
INSERT INTO `overdue_settings` (`fee_per_day`, `max_overdue_days`, `auto_remind_days`) VALUES
(0.10, 30, 3);

-- 插入默认图书分类
INSERT INTO `book_categories` (`name`, `parent_id`, `sort`) VALUES
('文学', NULL, 1),
('专业教材', NULL, 2),
('考研资料', NULL, 3),
('工具书', NULL, 4),
('计算机', 2, 1),
('机械工程', 2, 2),
('电子信息', 2, 3),
('经济管理', 2, 4),
('外语', 2, 5);

-- 插入示例图书
INSERT INTO `books` (`isbn`, `title`, `author`, `publisher`, `category_id`, `description`, `total_count`, `available_count`, `price`, `location`, `is_hot`, `is_new`) VALUES
('978-7-111-54742-6', 'Python编程：从入门到实践', 'Eric Matthes', '人民邮电出版社', 5, '本书是一本针对所有层次的Python读者而作的Python入门书', 5, 5, 89.00, 'A区-101', 1, 1),
('978-7-115-42839-1', 'Django企业开发实战', '刘 级', '人民邮电出版社', 5, '零起点入门Django', 3, 3, 79.00, 'A区-102', 1, 0),
('978-7-115-49024-4', '深入理解计算机系统', 'Randal E. Bryant', '人民邮电出版社', 5, '计算机系统经典教材', 2, 2, 139.00, 'A区-103', 0, 1);
