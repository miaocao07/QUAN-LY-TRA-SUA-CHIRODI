
from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session
)

from app.services.auth_service import (
    register_user,
    login_user
)

auth_bp = Blueprint(
    "auth",
    __name__,
    url_prefix="/auth"
)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        full_name = request.form.get("full_name", "")
        email = request.form.get("email", "")
        password = request.form.get("password", "")
        confirm_password = request.form.get(
            "confirm_password", ""
        )

        if password != confirm_password:
            flash("Mật khẩu xác nhận không khớp.", "danger")
            return redirect(url_for("auth.register"))

        success, message = register_user(
            full_name,
            email,
            password
        )

        if success:
            flash(message, "success")
            return redirect(url_for("auth.login"))

        flash(message, "danger")

    return render_template("auth/register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "")
        password = request.form.get("password", "")

        user = login_user(email, password)

        if user:

            session.clear()

            session["user_id"] = user["id"]
            session["user_name"] = user["name"]
            session["user_email"] = user["email"]
            session["user_role"] = user["role"]

            flash("Đăng nhập thành công!", "success")

            return redirect(url_for("main.home"))

        flash(
            "Email hoặc mật khẩu không đúng, "
            "hoặc tài khoản đã bị khóa.",
            "danger"
        )

    return render_template("auth/login.html")


@auth_bp.route("/logout")
def logout():

    session.clear()

    flash("Bạn đã đăng xuất.", "success")

    return redirect(url_for("auth.login"))


from functools import wraps
from flask import session, redirect, url_for, flash, abort


def login_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):

        if "user_id" not in session:
            flash("Vui lòng đăng nhập để tiếp tục.", "warning")
            return redirect(url_for("auth.login"))

        return func(*args, **kwargs)

    return wrapper


def role_required(*allowed_roles):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):

            if "user_id" not in session:
                return redirect(url_for("auth.login"))

            if session.get("user_role") not in allowed_roles:
                abort(403)

            return func(*args, **kwargs)

        return wrapper

    return decorator
