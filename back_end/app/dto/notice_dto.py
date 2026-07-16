from typing import Optional
from datetime import datetime
from app.dto.base_dto import BaseDTO
from app.models import Notice


class NoticeDTO(BaseDTO):
    """公告 DTO"""
    notice_id: int
    title: str
    content: Optional[str] = None
    create_time: Optional[datetime] = None

    def __init__(
        self,
        notice_id: int,
        title: str,
        content: Optional[str] = None,
        create_time: Optional[datetime] = None
    ):
        self.notice_id = notice_id
        self.title = title
        self.content = content
        self.create_time = create_time

    @classmethod
    def from_model(cls, notice: Notice) -> 'NoticeDTO':
        """从 Notice 模型创建 DTO"""
        return cls(
            notice_id=notice.id,
            title=notice.title,
            content=notice.content,
            create_time=notice.create_time
        )

    @classmethod
    def create_result(cls, notice: Notice) -> dict:
        """创建公告发布结果的字典"""
        return {
            "notice_id": notice.id,
            "title": notice.title,
            "create_time": notice.create_time.isoformat() if notice.create_time else None
        }
