"""Fictional online bank with two data centres. Made-up customers and balances.

Inspired by the findings on TSB Bank's 2018 move to a new IT system.
It is a simplified teaching model, not TSB's software.
"""
import sys

from flask import Flask, abort, redirect, render_template, request, session, url_for

app = Flask(__name__)
app.secret_key = "local-practice-only"

PASSWORD = "demo-only-pass"
SITES = {"a": "Data centre A", "b": "Data centre B"}
CUSTOMERS = {"casey": "Casey Demo", "dana": "Dana Sample"}
CUSTOMERS.update({f"customer{n}": f"Customer {n}" for n in range(1, 13)})
ACCOUNTS = {"casey": ("DEMO-1001", "£1,250.00"), "dana": ("DEMO-2002", "£8,400.00")}
ACCOUNTS.update({f"customer{n}": (f"DEMO-30{n:02}", "£100.00") for n in range(1, 13)})
LINKED = {"casey": "dana"}      # Casey is Dana's contact person, with no right to see her account
PLANNED_ROOM = 12               # customers each site must serve at the same time
state = {}


def reset(build="faulty"):
    state.clear()
    state.update(build=build, signed_in={"a": set(), "b": set()},
                 tested={"a": True, "b": False}, live=False, alert="")


def fixed():
    return state["build"] == "fixed"


def settings(site):
    good = {"Login service": "On", "Software version": "5.2", "Customers at once": PLANNED_ROOM}
    if fixed():
        return good
    # FAULT 1 and 2: site B was set up differently, and its login service is off.
    # FAULT 3: both sites have a quarter of the planned room.
    room = PLANNED_ROOM // 4
    if site == "a":
        return {**good, "Customers at once": room}
    return {"Login service": "Off", "Software version": "5.1", "Customers at once": room}


@app.route("/")
def home():
    return render_template("home.html", s=state, sites=SITES)


@app.route("/check")
def check():
    return render_template("check.html", a=settings("a"), b=settings("b"))


@app.route("/<site>/login", methods=["GET", "POST"])
def login(site):
    if site not in SITES:
        abort(404)
    error = ""
    if request.method == "POST":
        user, setup = request.form["username"], settings(site)
        inside = state["signed_in"][site]
        if setup["Login service"] == "Off":
            error = "Online banking is unavailable"
        elif user not in CUSTOMERS or request.form["password"] != PASSWORD:
            error = "Wrong username or password"
        elif user not in inside and len(inside) >= setup["Customers at once"]:
            error = "Too many customers are signed in. Try again later"
        else:
            inside.add(user)
            session.update(user=user, site=site)
            return redirect(url_for("accounts"))
    return render_template("login.html", site=SITES[site], error=error)


@app.route("/accounts")
def accounts():
    user = session.get("user")
    if user not in CUSTOMERS:
        return redirect(url_for("login", site="a"))
    owners = [user]
    # FAULT 4: linked customers are shown each other's accounts.
    if not fixed() and user in LINKED:
        owners.append(LINKED[user])
    rows = [(CUSTOMERS[o], *ACCOUNTS[o]) for o in owners]
    return render_template("accounts.html", name=CUSTOMERS[user], site=SITES[session["site"]], rows=rows)


@app.post("/test/<site>")
def run_site_test(site):
    if site not in SITES:
        abort(404)
    state["tested"][site] = True
    state["alert"] = ""
    return redirect(url_for("home"))


@app.post("/go-live")
def go_live():
    untested = [SITES[s] for s in SITES if not state["tested"][s]]
    # FAULT 5: the bank can go live with a site that nobody tested.
    if untested and fixed():
        state["alert"] = "Cannot go live: " + ", ".join(untested) + " has not been tested"
    else:
        state.update(live=True, alert="")
    return redirect(url_for("home"))


reset()

if __name__ == "__main__":
    reset("fixed" if "fixed" in sys.argv else "faulty")
    app.run(port=5072)
