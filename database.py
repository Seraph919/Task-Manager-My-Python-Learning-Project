from datetime import datetime

from sqlalchemy import Column, ForeignKey, Integer, MetaData, String, Table, create_engine, delete, insert, inspect, select, update


engine = create_engine("sqlite:///database/database.db", future=True)
meta = MetaData()

first = 1
Users = Table(
    "Users", meta,
    Column("id", Integer, primary_key=True),
    Column("username", String(30), nullable=False),
    Column("email", String(100), nullable=False),
    Column("created_at", String),
    Column("password", String(256), nullable=False),
)

Projects = Table(
    "Projects", meta,
    Column("id", Integer, primary_key=True),
    Column("name", String(50), nullable=False),
    Column("user_id", Integer, ForeignKey("Users.id"), nullable=False),
)

Tasks = Table(
    "Tasks", meta,
    Column("id", Integer, primary_key=True),
    Column("title", String(50), nullable=False),
    Column("description", String),
    Column("created_at", String),
    Column("deadline", String),
    Column("status", String, nullable=False),
    Column("priority", String, nullable=False),
    Column("category", String(50)),
    Column("project_id", Integer, ForeignKey("Projects.id")),
    Column("user_id", Integer, ForeignKey("Users.id"), nullable=False),
)


if first:
    meta.create_all(engine)
    first = 0


def _now():
    return datetime.now().strftime("%Y-%m-%d %H:%M")


def get_user_by_id(user_id):
    with engine.connect() as connection:
        return connection.execute(select(Users).where(Users.c.id == user_id)).mappings().first()


def get_user_by_email(email):
    with engine.connect() as connection:
        return connection.execute(select(Users).where(Users.c.email == email.lower())).mappings().first()


def add_user(username, email, password):
    with engine.begin() as connection:
        result = connection.execute(insert(Users).values(
            username=username.strip(), email=email.strip().lower(), password=password, created_at=_now()
        ))
        return result.inserted_primary_key[0]


def get_projects_by_user(user_id):
    with engine.connect() as connection:
        return connection.execute(
            select(Projects).where(Projects.c.user_id == user_id).order_by(Projects.c.name)
        ).mappings().all()


def add_project(name, user_id):
    with engine.begin() as connection:
        connection.execute(insert(Projects).values(name=name.strip(), user_id=user_id))


def get_tasks_by_user(user_id, search="", status="", priority="", category="", project_id=None):
    statement = (
        select(Tasks, Projects.c.name.label("project_name"))
        .outerjoin(Projects, Tasks.c.project_id == Projects.c.id)
        .where(Tasks.c.user_id == user_id)
        .order_by(Tasks.c.created_at.desc())
    )
    if search:
        pattern = f"%{search.strip()}%"
        statement = statement.where(
            Tasks.c.title.ilike(pattern) | Tasks.c.description.ilike(pattern) | Tasks.c.category.ilike(pattern)
        )
    if status:
        statement = statement.where(Tasks.c.status == status)
    if priority:
        statement = statement.where(Tasks.c.priority == priority)
    if category:
        statement = statement.where(Tasks.c.category == category)
    if project_id:
        statement = statement.where(Tasks.c.project_id == project_id)
    with engine.connect() as connection:
        return connection.execute(statement).mappings().all()


def get_task(task_id, user_id):
    with engine.connect() as connection:
        return connection.execute(
            select(Tasks).where(Tasks.c.id == task_id, Tasks.c.user_id == user_id)
        ).mappings().first()


def add_task(title, description, priority, deadline, status, user_id, category="", project_id=None):
    deadline_value = deadline.strftime("%Y-%m-%d %H:%M") if deadline else None
    with engine.begin() as connection:
        connection.execute(insert(Tasks).values(
            title=title.strip(), description=description.strip(), priority=priority, deadline=deadline_value,
            status=status, category=category.strip() or None, project_id=project_id or None,
            created_at=_now(), user_id=user_id,
        ))


def update_task(task_id, user_id, title, description, priority, deadline, status, category="", project_id=None):
    deadline_value = deadline.strftime("%Y-%m-%d %H:%M") if deadline else None
    with engine.begin() as connection:
        connection.execute(update(Tasks).where(Tasks.c.id == task_id, Tasks.c.user_id == user_id).values(
            title=title.strip(), description=description.strip(), priority=priority, deadline=deadline_value,
            status=status, category=category.strip() or None, project_id=project_id or None,
        ))


def delete_task(task_id, user_id):
    with engine.begin() as connection:
        connection.execute(delete(Tasks).where(Tasks.c.id == task_id, Tasks.c.user_id == user_id))


def toggle_task_done(task_id, user_id):
    task = get_task(task_id, user_id)
    if not task:
        return
    new_status = "Not Done" if task["status"] == "Done" else "Done"
    with engine.begin() as connection:
        connection.execute(update(Tasks).where(Tasks.c.id == task_id, Tasks.c.user_id == user_id).values(status=new_status))
