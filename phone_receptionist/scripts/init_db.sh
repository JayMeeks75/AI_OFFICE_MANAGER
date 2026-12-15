#!/bin/bash

echo "Initializing database..."

python - <<EOF
from app.db.base import Base
from app.db.session import engine

Base.metadata.create_all(bind=engine)
EOF

echo "Database initialized."