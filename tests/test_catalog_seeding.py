from sqlalchemy import event

from app import seed_catalog
from app.extensions import db
from app.models import Topic


def test_seed_catalog_reads_existing_slugs_in_one_query(app):
    with app.app_context():
        topic_selects = []
        engine = db.engine

        def count_topic_selects(_connection, _cursor, statement, _parameters, _context, _executemany):
            if (
                statement.lstrip().lower().startswith("select")
                and Topic.__tablename__ in statement.lower()
            ):
                topic_selects.append(statement)

        event.listen(engine, "before_cursor_execute", count_topic_selects)
        try:
            seed_catalog()
        finally:
            event.remove(engine, "before_cursor_execute", count_topic_selects)

        assert len(topic_selects) == 1
