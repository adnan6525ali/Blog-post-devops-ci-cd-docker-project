from flask import Blueprint, flash, redirect, render_template, request, url_for

from app import db
from app.models import BlogPost


blog_bp = Blueprint("blog", __name__)


@blog_bp.route("/")
def index():
    posts = BlogPost.query.order_by(BlogPost.created_at.desc()).all()
    return render_template("index.html", posts=posts)


@blog_bp.route("/create", methods=["GET", "POST"])
def create_post():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()

        if not title or not content:
            flash("Title and content are required.", "error")
            return render_template(
                "post_form.html",
                post=None,
                action_url=url_for("blog.create_post"),
                submit_label="Create Post",
            )

        post = BlogPost(title=title, content=content)
        db.session.add(post)
        db.session.commit()
        flash("Blog post created successfully.", "success")
        return redirect(url_for("blog.index"))

    return render_template(
        "post_form.html",
        post=None,
        action_url=url_for("blog.create_post"),
        submit_label="Create Post",
    )


@blog_bp.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_post(id):
    post = db.get_or_404(BlogPost, id)

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()

        if not title or not content:
            flash("Title and content are required.", "error")
            return render_template(
                "post_form.html",
                post=post,
                action_url=url_for("blog.edit_post", id=post.id),
                submit_label="Update Post",
            )

        post.title = title
        post.content = content
        db.session.commit()
        flash("Blog post updated successfully.", "success")
        return redirect(url_for("blog.index"))

    return render_template(
        "post_form.html",
        post=post,
        action_url=url_for("blog.edit_post", id=post.id),
        submit_label="Update Post",
    )


@blog_bp.route("/delete/<int:id>", methods=["POST"])
def delete_post(id):
    post = db.get_or_404(BlogPost, id)
    db.session.delete(post)
    db.session.commit()
    flash("Blog post deleted successfully.", "success")
    return redirect(url_for("blog.index"))
