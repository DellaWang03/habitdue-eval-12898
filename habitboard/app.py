import csv
import io

from flask import Flask, Response, render_template, request

from .pagination import paginate
from .repository import VALID_DUE_STATUSES, VALID_STATUSES, filter_habits, list_tags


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
        due_status = request.args.get("due_status", "")
        page = request.args.get("page", 1, type=int)

        if status not in VALID_STATUSES:
            status = ""
        if due_status not in VALID_DUE_STATUSES:
            due_status = ""

        page_obj = paginate(
            filter_habits(q=q, status=status, tag=tag, due_status=due_status),
            page,
            PER_PAGE,
        )

        return render_template(
            "dashboard.html",
            page=page_obj,
            q=q,
            status=status,
            tag=tag,
            due_status=due_status,
            statuses=VALID_STATUSES,
            due_statuses=VALID_DUE_STATUSES,
            tags=list_tags(),
        )

    @app.get("/habits/export.csv")
    def habits_csv():
        q = request.args.get("q", "")
        status = request.args.get("status", "")
        tag = request.args.get("tag", "")
        due_status = request.args.get("due_status", "")

        if status not in VALID_STATUSES:
            status = ""
        if due_status not in VALID_DUE_STATUSES:
            due_status = ""

        results = filter_habits(q=q, status=status, tag=tag, due_status=due_status)

        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(["name", "status", "tag", "next_due", "due_status"])
        for habit in results:
            writer.writerow([
                habit.name,
                habit.status,
                ";".join(habit.tags),
                habit.next_due.isoformat() if habit.next_due else "",
                habit.due_status,
            ])

        return Response(
            output.getvalue(),
            mimetype="text/csv",
            headers={"Content-Disposition": "attachment; filename=habits.csv"},
        )

    return app


if __name__ == "__main__":
    create_app().run(debug=True)
