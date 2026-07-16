from typing import List, Optional
from app.dto.base_dto import BaseDTO


class CpuInfoDTO(BaseDTO):
    """CPU 信息 DTO"""
    percent: float
    count: int
    message: Optional[str] = None

    def __init__(self, percent: float, count: int, message: Optional[str] = None):
        self.percent = percent
        self.count = count
        self.message = message


class MemoryInfoDTO(BaseDTO):
    """内存信息 DTO"""
    total: int
    used: int
    percent: float
    message: Optional[str] = None

    def __init__(self, total: int, used: int, percent: float, message: Optional[str] = None):
        self.total = total
        self.used = used
        self.percent = percent
        self.message = message


class DiskInfoDTO(BaseDTO):
    """磁盘信息 DTO"""
    device: str
    total: int
    used: int
    percent: float
    message: Optional[str] = None

    def __init__(self, device: str, total: int, used: int, percent: float, message: Optional[str] = None):
        self.device = device
        self.total = total
        self.used = used
        self.percent = percent
        self.message = message


class SystemMonitorDTO(BaseDTO):
    """系统监控响应 DTO"""
    cpu: CpuInfoDTO
    memory: MemoryInfoDTO
    disk: List[DiskInfoDTO]

    def __init__(self, cpu: CpuInfoDTO, memory: MemoryInfoDTO, disk: List[DiskInfoDTO]):
        self.cpu = cpu
        self.memory = memory
        self.disk = disk
