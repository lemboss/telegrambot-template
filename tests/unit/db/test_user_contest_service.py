from datetime import datetime
import pytest
from sqlalchemy import extract
from bot.infrastructure.database.models import User, UserContest, Contest
from bot.utils.contest1_data import contest_extra_field, get_default_contest_id

@pytest.fixture(autouse=True)
async def seed_users(session):
    contest_id=get_default_contest_id()
    extra=contest_extra_field()
    session.add_all([
        User(id=1, registered_at=datetime(year=2025, month=1, day=1)),
        User(id=2, referrer_id=1, registered_at=datetime(year=2025, month=2, day=1)),
        User(id=3, referrer_id=1, registered_at=datetime(year=2025, month=2, day=2)),
        Contest(id=1),
        UserContest(telegram_id=1, contest_id=contest_id, extra=extra, prizes=["small"]),
        UserContest(telegram_id=2, contest_id=contest_id, extra=extra),
        UserContest(telegram_id=3, contest_id=contest_id, extra=extra)
    ])
    await session.commit()

@pytest.mark.parametrize(
    "telegram_id, contest_id, extra, expected", 
    [
        (1, 1, contest_extra_field(), UserContest)
    ]
)
async def test_join_contest(db_container, session, telegram_id, contest_id, extra, expected):
    service = db_container.user_contest_service
    res = await service.join_contest(telegram_id=telegram_id, contest_id=contest_id, extra=extra)
    assert isinstance(res, expected)
    await session.commit()
    
    res = await service.user_contest_repo.get(res.id)
    assert res.telegram_id == telegram_id
    assert res.contest_id == contest_id
    
@pytest.mark.parametrize(
    "telegram_id, contest_id, expected", 
    [
        (1, 1, UserContest),
        (2, 1, type(None))
    ]
)
async def test_get_member(db_container, telegram_id, contest_id, expected):
    service = db_container.user_contest_service
    res = await db_container.user_contest_service.user_contest_repo.get_member_by_contest_id(
        telegram_id=telegram_id, 
        contest_id=contest_id
    )
    assert isinstance(res, expected)
    if res:
        print(res.extra.get("vk_sub"))
        
@pytest.mark.parametrize(
    "telegram_id, contest_id, key, value, expected", 
    [
        (1, 1, "tg_sub", True, True),
        (1, 1, "vk_sub", True, True),
        (1, 1, "ok_sub", True, True),
        (1, 1, "rutube_sub", True, True),
        (1, 1, "tgg_sub", True, None),
        (1, 1, "", True, None),
    ]
)   
async def test_get_member(db_container, session, telegram_id, contest_id, key, value, expected):
    service = db_container.user_contest_service
    success = await db_container.user_contest_service.update_sub(
        telegram_id=telegram_id, 
        contest_id=contest_id, 
        key=key, 
        value=value
    )
    assert success
    assert success.extra.get(key) == expected
    await session.commit()
    
    contest = await service.user_contest_repo.get(success.id)
    assert contest.extra.get(key) == expected


async def test_get_all_member(db_container, session):
    data = await db_container.user_contest_service.get_members_contest()
    assert data
    from bot.infrastructure.service.members_to_xlsx import export_db_to_xlsx
    from io import BytesIO
    bytesio = export_db_to_xlsx(data)
    assert isinstance(bytesio, BytesIO)

@pytest.mark.parametrize(
    "telegram_id, contest_id, prize", 
    [
        (1, 1, "small"),
        (1, 1, "main")
    ]
) 
async def test_add_prize(db_container, session, telegram_id, contest_id, prize):
    uc = await db_container.user_contest_service.add_prize(telegram_id, contest_id, prize)
    await session.commit()
    uc = await db_container.user_contest_service.user_contest_repo.get_member_by_contest_id(telegram_id, contest_id)
    assert prize in uc.prizes


async def test_get_members_weighed(db_container, session):
    uc = await db_container.user_contest_service.get_members_weighed()
    # тут бы модель pydantic для прода
    import random 
    names = [p["chat_id"] for p in uc]
    weights = [p["weight"] for p in uc]

    winner = random.choices(names, weights=weights, k=1)[0]
  

async def test_count_prizes(db_container, session):
    uc = await db_container.user_contest_service.count_prizes()
    assert uc.get("small") == 1
    assert uc.get("big") == 0


async def test_join_user__user_contest(db_container, session):
    uc = await db_container.user_contest_service.join_user__user_contest(get_default_contest_id())
    