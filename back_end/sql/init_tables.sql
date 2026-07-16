-- 角色表
CREATE TABLE role (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  role_name VARCHAR(50) NOT NULL UNIQUE,
  role_desc VARCHAR(100)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 用户表
CREATE TABLE user (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  username VARCHAR(50) NOT NULL UNIQUE,
  password VARCHAR(255) NOT NULL,
  email VARCHAR(100),
  status TINYINT DEFAULT 1 COMMENT '1正常 0禁用',
  description VARCHAR(255),
  register_time DATETIME,
  last_login_time DATETIME
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 用户角色关联表
CREATE TABLE user_role (
  user_id BIGINT,
  role_id BIGINT,
  PRIMARY KEY (user_id, role_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 出版社表
CREATE TABLE publisher (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(100) NOT NULL UNIQUE,
  create_time DATETIME
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 作者表
CREATE TABLE author (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(100) NOT NULL,
  description VARCHAR(255)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 图书分类表
CREATE TABLE category (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(100) NOT NULL UNIQUE,
  description VARCHAR(255)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 图书表
CREATE TABLE book (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  title VARCHAR(200) NOT NULL,
  cover_url VARCHAR(255),
  isbn VARCHAR(50) UNIQUE,
  publisher_id BIGINT,
  category_id BIGINT,
  price DECIMAL(10,2),
  score DECIMAL(3,1),
  status TINYINT COMMENT '0未借出 1已借出 2挂失',
  create_time DATETIME
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 图书-作者关联表
CREATE TABLE book_author (
  book_id BIGINT,
  author_id BIGINT,
  PRIMARY KEY (book_id, author_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 借阅记录表
CREATE TABLE borrow_record (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  user_id BIGINT,
  book_id BIGINT,
  borrow_time DATETIME,
  due_time DATETIME,
  return_time DATETIME,
  status TINYINT COMMENT '0未到期 1逾期 2已归还'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 收藏表
CREATE TABLE book_collect (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  user_id BIGINT,
  book_id BIGINT,
  collect_time DATETIME
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 公告表
CREATE TABLE notice (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  title VARCHAR(200),
  content TEXT,
  create_time DATETIME
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 审计日志表
CREATE TABLE audit_log (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  username VARCHAR(50),
  operation_type VARCHAR(50),
  operation_time DATETIME,
  operator VARCHAR(50),
  event_info TEXT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
