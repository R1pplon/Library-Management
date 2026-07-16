-- 角色
INSERT INTO role VALUES (1, 'ADMIN', '系统管理员');
INSERT INTO role VALUES (2, 'USER', '普通用户');

-- 用户（密码: 123456 / user123，pbkdf2_sha256 加密）
INSERT INTO user (id, username, password, email, status, description, register_time)
VALUES (1, 'admin', '$pbkdf2-sha256$29000$EwKglHKOUcp5b02p1XpvjQ$ZVLkGzdi3qChejjXNOImWa2NthWoXGdsxxhR6SaTCDo', 'admin@library.com', 1, '系统管理员', NOW());
INSERT INTO user (id, username, password, email, status, description, register_time)
VALUES (2, 'zhangsan', '$pbkdf2-sha256$29000$x3hPyZlTSomxNkZIaU1JyQ$BGoFoyl8UrHI/NPzhMQq06P1eRl/3z6xeufS3KsqOIY', 'zhangsan@test.com', 1, '普通用户', NOW());
INSERT INTO user (id, username, password, email, status, description, register_time)
VALUES (3, 'lisi', '$pbkdf2-sha256$29000$x3hPyZlTSomxNkZIaU1JyQ$BGoFoyl8UrHI/NPzhMQq06P1eRl/3z6xeufS3KsqOIY', 'lisi@test.com', 1, '普通用户', NOW());

-- 用户角色关联
INSERT INTO user_role VALUES (1, 1);
INSERT INTO user_role VALUES (2, 2);
INSERT INTO user_role VALUES (3, 2);

-- 出版社
INSERT INTO publisher VALUES (1, '人民文学出版社', NOW());
INSERT INTO publisher VALUES (2, '机械工业出版社', NOW());
INSERT INTO publisher VALUES (3, '清华大学出版社', NOW());

-- 作者
INSERT INTO author VALUES (1, '鲁迅', '中国现代文学奠基人');
INSERT INTO author VALUES (2, '余华', '中国当代作家');
INSERT INTO author VALUES (3, '马丁·福勒', '软件工程与设计模式专家');

-- 分类
INSERT INTO category VALUES (1, '文学', '文学作品');
INSERT INTO category VALUES (2, '计算机科学', '计算机与编程');
INSERT INTO category VALUES (3, '历史', '历史类图书');

-- 图书
INSERT INTO book (id, title, isbn, publisher_id, category_id, price, score, status, create_time)
VALUES (1, '活着', '9787530217023', 1, 1, 39.50, 9.3, 0, NOW());
INSERT INTO book (id, title, isbn, publisher_id, category_id, price, score, status, create_time)
VALUES (2, '重构：改善既有代码的设计', '9787115546081', 2, 2, 99.00, 9.1, 0, NOW());
INSERT INTO book (id, title, isbn, publisher_id, category_id, price, score, status, create_time)
VALUES (3, '呐喊', '9787020104482', 1, 1, 29.00, 9.0, 1, NOW());
INSERT INTO book (id, title, isbn, publisher_id, category_id, price, score, status, create_time)
VALUES (4, '企业应用架构模式', '9787111302677', 2, 2, 89.00, 8.8, 0, NOW());
INSERT INTO book (id, title, isbn, publisher_id, category_id, price, score, status, create_time)
VALUES (5, '深入理解计算机系统', '9787111544937', 2, 2, 139.00, 9.5, 1, NOW());

-- 图书-作者关联
INSERT INTO book_author VALUES (1, 2);
INSERT INTO book_author VALUES (2, 3);
INSERT INTO book_author VALUES (3, 1);
INSERT INTO book_author VALUES (4, 3);

-- 借阅记录
INSERT INTO borrow_record (user_id, book_id, borrow_time, due_time, return_time, status)
VALUES (2, 1, '2026-05-01 10:00:00', '2026-05-15 10:00:00', '2026-05-10 10:00:00', 2);
INSERT INTO borrow_record (user_id, book_id, borrow_time, due_time, status)
VALUES (3, 3, '2026-05-20 10:00:00', '2026-06-03 10:00:00', 0);
INSERT INTO borrow_record (user_id, book_id, borrow_time, due_time, status)
VALUES (2, 5, '2026-05-25 10:00:00', '2026-06-08 10:00:00', 0);

-- 公告
INSERT INTO notice (title, content, create_time)
VALUES ('系统上线通知', '图书管理系统已正式上线运行，欢迎使用。', NOW());
INSERT INTO notice (title, content, create_time)
VALUES ('借阅规则说明', '每位用户最多同时借阅 5 本图书，借阅期限为 14 天，可续借一次。', NOW());
INSERT INTO notice (title, content, create_time)
VALUES ('新书推荐', '《深入理解计算机系统》已入库，欢迎借阅。', NOW());
