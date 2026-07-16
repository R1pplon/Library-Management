#!/bin/bash
# 图书管理系统 - 项目管理脚本
# 用法: ./manage.sh {init|start|stop|destroy}

set -e

PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"
BACKEND_DIR="$PROJECT_DIR/back_end"
FRONTEND_DIR="$PROJECT_DIR/front_end"
SQL_DIR="$BACKEND_DIR/sql"
LOGS_DIR="$PROJECT_DIR/logs"

REMOTE_HOST="192.168.20.100"
MYSQL_PORT="32768"
BACKEND_PORT="5000"
FRONTEND_PORT="32769"
CONTAINER_NAME="library-mysql"
MYSQL_IMAGE="10.223.28.163:8888/docker.io/library/mysql:latest"

# ============================================================
# 工具函数
# ============================================================

yellow() { echo -e "\033[33m$1\033[0m"; }
green()  { echo -e "\033[32m$1\033[0m"; }
red()    { echo -e "\033[31m$1\033[0m"; }

check_cmd() {
    if ! command -v "$1" &>/dev/null; then
        red "错误: $1 未安装"
        exit 1
    fi
}

# ============================================================
# init - 初始化
# ============================================================

do_init() {
    yellow "=== [1/4] 检查运行环境 ==="
    check_cmd python3
    check_cmd node
    check_cmd npm
    check_cmd ssh
    echo "  Python $(python3 --version 2>&1)"
    echo "  Node   $(node --version)"
    echo "  npm    $(npm --version)"

    yellow "=== [2/4] 安装后端依赖 ==="
    pip install flask flask-sqlalchemy flask-jwt-extended flask-cors pymysql passlib psutil
    green "  后端依赖安装完成"

    yellow "=== [3/4] 安装前端依赖 ==="
    cd "$FRONTEND_DIR"
    npm install
    green "  前端依赖安装完成"

    yellow "=== [4/4] 部署数据库 ==="
    db_exists=$(ssh "$REMOTE_HOST" "docker ps -a --filter name=$CONTAINER_NAME -q" 2>/dev/null || true)

    if [ -n "$db_exists" ]; then
        db_running=$(ssh "$REMOTE_HOST" "docker ps --filter name=$CONTAINER_NAME -q" 2>/dev/null || true)
        if [ -n "$db_running" ]; then
            green "  MySQL 容器已在运行，跳过部署"
        else
            yellow "  MySQL 容器已存在但未运行，正在启动..."
            ssh "$REMOTE_HOST" "docker start $CONTAINER_NAME"
            green "  已启动"
        fi
    else
        yellow "  创建并启动 MySQL 容器..."
        ssh "$REMOTE_HOST" "docker run -d \
            --name $CONTAINER_NAME \
            -p $MYSQL_PORT:3306 \
            --restart=unless-stopped \
            -e MYSQL_ROOT_PASSWORD=root \
            -e MYSQL_DATABASE=library_management \
            $MYSQL_IMAGE \
            --character-set-server=utf8mb4 \
            --collation-server=utf8mb4_unicode_ci"
        green "  容器已创建"
    fi

    yellow "  等待 MySQL 就绪..."
    ssh "$REMOTE_HOST" "until docker exec $CONTAINER_NAME mysqladmin ping -uroot -proot --silent 2>/dev/null; do sleep 2; done"
    sleep 2

    table_count=$(ssh "$REMOTE_HOST" "docker exec $CONTAINER_NAME mysql -uroot -proot -N --default-character-set=utf8mb4 library_management -e 'SELECT COUNT(*) FROM information_schema.tables WHERE table_schema=\"library_management\" AND table_name=\"role\"'" 2>/dev/null || true)
    if [ "$table_count" -eq 1 ] 2>/dev/null; then
        yellow "  数据库已有数据，跳过导入"
    else
        yellow "  导入表结构..."
        ssh "$REMOTE_HOST" "docker exec -i $CONTAINER_NAME mysql -uroot -proot --default-character-set=utf8mb4 library_management" < "$SQL_DIR/init_tables.sql"
        yellow "  导入样例数据..."
        ssh "$REMOTE_HOST" "docker exec -i $CONTAINER_NAME mysql -uroot -proot --default-character-set=utf8mb4 library_management" < "$SQL_DIR/sample_data.sql"
    fi

    green "  数据库初始化完成"
    echo ""
    green "=== 初始化完成 ==="
}

# ============================================================
# start - 启动
# ============================================================

do_start() {
    mkdir -p "$LOGS_DIR"

    # 启动后端
    if lsof -ti:$BACKEND_PORT &>/dev/null; then
        yellow "后端已在运行 (端口 $BACKEND_PORT)"
    else
        yellow "启动后端 (端口 $BACKEND_PORT)..."
        cd "$BACKEND_DIR"
        nohup python3 run.py > "$LOGS_DIR/backend.log" 2>&1 &
        sleep 2
        if lsof -ti:$BACKEND_PORT &>/dev/null; then
            green "  后端已启动"
        else
            red "  后端启动失败，查看日志: $LOGS_DIR/backend.log"
        fi
    fi

    # 启动前端
    if lsof -ti:$FRONTEND_PORT &>/dev/null; then
        yellow "前端已在运行 (端口 $FRONTEND_PORT)"
    else
        yellow "启动前端 (端口 $FRONTEND_PORT)..."
        cd "$FRONTEND_DIR"
        nohup npm run dev > "$LOGS_DIR/frontend.log" 2>&1 &
        sleep 3
        if lsof -ti:$FRONTEND_PORT &>/dev/null; then
            green "  前端已启动"
        else
            red "  前端启动失败，查看日志: $LOGS_DIR/frontend.log"
        fi
    fi

    echo ""
    echo "服务状态:"
    echo "  前端  http://localhost:$FRONTEND_PORT"
    echo "  后端  http://localhost:$BACKEND_PORT"
    echo "  MySQL $REMOTE_HOST:$MYSQL_PORT"
}

# ============================================================
# stop - 停止
# ============================================================

do_stop() {
    if lsof -ti:$BACKEND_PORT &>/dev/null; then
        yellow "停止后端 (端口 $BACKEND_PORT)..."
        kill $(lsof -ti:$BACKEND_PORT) 2>/dev/null
        green "  后端已停止"
    else
        yellow "后端未运行"
    fi

    if lsof -ti:$FRONTEND_PORT &>/dev/null; then
        yellow "停止前端 (端口 $FRONTEND_PORT)..."
        kill $(lsof -ti:$FRONTEND_PORT) 2>/dev/null
        green "  前端已停止"
    else
        yellow "前端未运行"
    fi
}

# ============================================================
# destroy - 删除
# ============================================================

do_destroy() {
    yellow "=== [1/3] 停止服务 ==="
    do_stop

    yellow "=== [2/3] 删除数据库容器 ==="
    if ssh "$REMOTE_HOST" "docker ps -a --filter name=$CONTAINER_NAME -q" 2>/dev/null | grep -q .; then
        ssh "$REMOTE_HOST" "docker rm -f $CONTAINER_NAME"
        green "  容器已删除"
    else
        yellow "  容器不存在，跳过"
    fi

    yellow "=== [3/3] 清理日志 ==="
    rm -rf "$LOGS_DIR"
    green "  日志已清理"

    echo ""
    green "=== 已全部删除 ==="
}

# ============================================================
# 主入口
# ============================================================

case "${1:-}" in
    init)    do_init ;;
    start)   do_start ;;
    stop)    do_stop ;;
    destroy) do_destroy ;;
    *)
        echo "用法: ./manage.sh {init|start|stop|destroy}"
        echo ""
        echo "  init     - 安装依赖 + 部署数据库"
        echo "  start    - 启动前后端服务"
        echo "  stop     - 停止前后端服务"
        echo "  destroy  - 停止服务 + 删除数据库容器"
        exit 1
        ;;
esac
