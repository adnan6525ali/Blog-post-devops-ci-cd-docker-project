import pytest

from app import create_app, db
from app.models import BlogPost
from config import TestingConfig


@pytest.fixture()
def app():
    app = create_app(TestingConfig)

    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture()
def client(app):
    return app.test_client()


def test_home_page_loads_successfully(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"All Blog Posts" in response.data


def test_creating_a_post_works(client, app):
    response = client.post(
        "/create",
        data={"title": "First Post", "content": "This is a test post."},
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"First Post" in response.data

    with app.app_context():
        post = BlogPost.query.one()
        assert post.title == "First Post"
        assert post.content == "This is a test post."


def test_editing_a_post_works(client, app):
    with app.app_context():
        post = BlogPost(title="Old Title", content="Old content")
        db.session.add(post)
        db.session.commit()
        post_id = post.id

    response = client.post(
        f"/edit/{post_id}",
        data={"title": "Updated Title", "content": "Updated content"},
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"Updated Title" in response.data
    assert b"Updated content" in response.data

    with app.app_context():
        updated_post = db.session.get(BlogPost, post_id)
        assert updated_post.title == "Updated Title"
        assert updated_post.content == "Updated content"


def test_deleting_a_post_works(client, app):
    with app.app_context():
        post = BlogPost(title="Delete Me", content="Remove this post")
        db.session.add(post)
        db.session.commit()
        post_id = post.id

    response = client.post(f"/delete/{post_id}", follow_redirects=True)

    assert response.status_code == 200
    assert b"Delete Me" not in response.data

    with app.app_context():
        assert db.session.get(BlogPost, post_id) is None
