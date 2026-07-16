from typing import Dict, Any
from datetime import datetime


class BaseDTO:
    """
    DTO 基类，提供通用的转换方法
    """

    def to_dict(self) -> Dict[str, Any]:
        """
        将 DTO 对象转换为字典

        Returns:
            Dict[str, Any]: 包含所有非 None 属性的字典
        """
        result = {}
        for key, value in self.__dict__.items():
            if value is not None:
                # 处理 datetime 对象
                if isinstance(value, datetime):
                    result[key] = value.isoformat()
                # 处理嵌套的 DTO 对象
                elif isinstance(value, BaseDTO):
                    result[key] = value.to_dict()
                # 处理列表中的 DTO 对象
                elif isinstance(value, list) and value and isinstance(value[0], BaseDTO):
                    result[key] = [item.to_dict() for item in value]
                else:
                    result[key] = value
        return result

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'BaseDTO':
        """
        从字典创建 DTO 对象

        Args:
            data: 源数据字典

        Returns:
            BaseDTO: 创建的 DTO 对象
        """
        return cls(**data)
