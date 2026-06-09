from flask import Flask, render_template, request

from .pagination import paginate
from .repository import VALID_STATUSES, filter_habits, list_tags


PER_PAGE = 3


def create_app() -> Flask:
    app = Flask(__name__)

    @app.get("/")
    def index():
        return habits()

    @app.get("/habits")
    def habits():
        q = request.args.get("q", "")
        status = request.args.get("status", "")
        tag = request.args.get("tag", "")
        page = request.args.get("page", 1, type=int)

        if status not in VALID_STATUSES:
            status = ""

        page_obj = paginate(filter_habits(q=q, status=status, tag=tag), page, PER_PAGE)

        return render_template(
            "dashboard.html",
            page=page_obj,
            q=q,
            status=status,
            tag=tag,
            statuses=VALID_STATUSES,
            tags=list_tags(),
        )

    return app


if __name__ == "__main__":
    create_app().run(debug=True)
