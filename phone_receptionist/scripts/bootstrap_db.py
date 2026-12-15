from app.db.base import Base
from app.db.session import engine

# Import models so SQLAlchemy sees them
from app.db.models.tenant import Tenant  # noqa: F401
from app.db.models.call import Call  # noqa: F401
from app.db.models.subscription import Subscription  # noqa: F401
from app.db.models.usage_event import UsageEvent  # noqa: F401


if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    print("Database tables created.")
