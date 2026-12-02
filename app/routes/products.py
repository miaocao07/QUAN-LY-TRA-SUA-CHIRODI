
from flask import (
    Blueprint, render_template, request,
    redirect, url_for, flash, session
)

from app.services.product_service import (
    get_all_products,
    add_product,
    get_product_by_id,
    update_product,
    delete_product
)

products_bp = Blueprint(
    "products",
    __name__,
    url_prefix="/products"
)


# Kiểm tra quyền truy cập
def admin_required():
    return (
        session.get("user_id") is not None
        and session.get("role") == "ADMIN"
    )


# 1. Hiển thị danh sách sản phẩm
@products_bp.route("/")
def index():
    products = get_all_products()

    return render_template(
        "products/index.html",
        products=products
    )


# 2. Thêm sản phẩm
@products_bp.route("/add", methods=["GET", "POST"])
def add():
    if not admin_required():
        flash("Bạn không có quyền thực hiện chức năng này!")
        return redirect(url_for("products.index"))

    if request.method == "POST":
        tensp = request.form.get("tensp", "").strip()
        mota = request.form.get("mota", "").strip()
        gia = request.form.get("gia", "").strip()
        soluong = request.form.get("soluong", "").strip()

        if not tensp or not gia or not soluong:
            flash("Vui lòng nhập đầy đủ thông tin!")
            return redirect(url_for("products.add"))

        try:
            gia = float(gia)
            soluong = int(soluong)

            if gia <= 0 or soluong < 0:
                raise ValueError

            add_product(tensp, mota, gia, soluong)

            flash("Thêm sản phẩm thành công!")
            return redirect(url_for("products.index"))

        except ValueError:
            flash("Giá hoặc số lượng không hợp lệ!")

    return render_template("products/add.html")


# 3. Sửa sản phẩm
@products_bp.route("/edit/<int:masp>", methods=["GET", "POST"])
def edit(masp):
    if not admin_required():
        flash("Bạn không có quyền thực hiện chức năng này!")
        return redirect(url_for("products.index"))

    product = get_product_by_id(masp)

    if product is None:
        flash("Không tìm thấy sản phẩm!")
        return redirect(url_for("products.index"))

    if request.method == "POST":
        tensp = request.form.get("tensp", "").strip()
        mota = request.form.get("mota", "").strip()
        gia = request.form.get("gia", "").strip()
        soluong = request.form.get("soluong", "").strip()

        try:
            gia = float(gia)
            soluong = int(soluong)

            if not tensp or gia <= 0 or soluong < 0:
                raise ValueError

            update_product(
                masp, tensp, mota, gia, soluong
            )

            flash("Cập nhật sản phẩm thành công!")
            return redirect(url_for("products.index"))

        except ValueError:
            flash("Thông tin sản phẩm không hợp lệ!")

    return render_template(
        "products/edit.html",
        product=product
    )


# 4. Xóa sản phẩm
@products_bp.route("/delete/<int:masp>", methods=["POST"])
def delete(masp):
    if not admin_required():
        flash("Bạn không có quyền thực hiện chức năng này!")
        return redirect(url_for("products.index"))

    deleted = delete_product(masp)

    if deleted:
        flash("Xóa sản phẩm thành công!")
    else:
        flash("Không tìm thấy sản phẩm!")

    return redirect(url_for("products.index"))
