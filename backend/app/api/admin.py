"""管理路由：数据源接入、语义层、去处理跳转配置（平台层最小集）。

对应 PRD 6.7、6.8。第一期由实施人员代配置（不做租户自助后台）。
"""
from fastapi import APIRouter

router = APIRouter()


@router.post("/datasource/test")
async def test_datasource():
    """数据源连接测试。TODO Task 9（PRD 6.7 R-49）。"""
    return {"status": "not_implemented", "todo": "Task 9: PRD 6.7 R-49"}


@router.post("/datasource/sync")
async def sync_schema():
    """Schema 同步。TODO Task 9（PRD 6.7 R-50）。"""
    return {"status": "not_implemented", "todo": "Task 9: PRD 6.7 R-50"}
