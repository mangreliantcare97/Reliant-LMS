import time

import frappe
from frappe import _
from frappe.core.doctype.user.user import get_signup_limit
from frappe.model.naming import append_number_if_name_exists
from frappe.rate_limiter import rate_limit
from frappe.utils import cint, escape_html, random_string
from frappe.website.utils import cleanup_page_name, is_signup_disabled

from lms.lms.people import ADMIN_SITE_ROLES, STAFF_SITE_ROLES
from lms.lms.utils import get_country_code, get_lms_route


def validate_username_duplicates(doc, method):
	while not doc.username or doc.username_exists():
		doc.username = append_number_if_name_exists(
			doc.doctype, cleanup_page_name(doc.full_name), fieldname="username"
		)
	if " " in doc.username:
		doc.username = doc.username.replace(" ", "")

	if len(doc.username) < 4:
		doc.username = doc.email.replace("@", "").replace(".", "")


def add_lms_student_role(doc, method):
	doc.append_roles("LMS Student")


# Any role but a learner may activate an account made by sign-up.
STAFF_ROLES = {"Moderator", "Course Creator", "Batch Evaluator", "System Manager"}

# What decides what an account may do. A learner's own save must not touch any of it.
PRIVILEGE_FIELDS = ("roles", "user_type", "enabled", "signup_pending")


def signup_role(default_role: str | None) -> str:
	"""The role a sign-up gets. Portal Settings' default role is an admin's choice
	and can point at a staff role, but self-registration makes learners: anything
	with desk access, or any staff role, falls back to LMS Student."""
	if (
		default_role
		and default_role not in STAFF_ROLES
		and frappe.db.exists("Role", default_role)
		and not frappe.db.get_value("Role", default_role, "desk_access")
	):
		return default_role
	return "LMS Student"


def keep_privilege_fields_to_staff(doc, method=None):
	"""Frappe lets a user write their own User document, and a role written there
	is a role they hold. Roles, the user type and the flags that let an account in
	are staff-only, so no self-service save can turn a learner into a moderator."""
	if doc.is_new() or STAFF_ROLES & set(frappe.get_roles()):
		return

	previous = doc.get_doc_before_save()
	if not previous:
		return

	roles_changed = {row.role for row in doc.roles} != {row.role for row in previous.roles}
	if roles_changed:
		frappe.throw(
			_("Only an instructor, moderator, evaluator or administrator can change an account's roles."),
			frappe.PermissionError,
		)

	for field in PRIVILEGE_FIELDS[1:]:
		if (doc.get(field) or "") != (previous.get(field) or ""):
			frappe.throw(
				_("Only an instructor, moderator, evaluator or administrator can change this account."),
				frappe.PermissionError,
			)


MIN_PASSWORD_LENGTH = 8


def password_error(password: str | None) -> str | None:
	"""What the sign-up page has to fix before an account can be made.

	Answered through the same tuple the rest of sign-up returns, rather than a
	throw: the page's error banner reads that tuple, and a 417 would surface it
	somewhere else on the login page.
	"""
	if password is None:
		return None
	if not isinstance(password, str) or len(password) < MIN_PASSWORD_LENGTH:
		return _("Your password must be at least {0} characters long.").format(MIN_PASSWORD_LENGTH)
	return None


def create_pending_user(
	email: str,
	full_name: str,
	default_role: str | None = None,
	password: str | None = None,
	**values,
) -> "frappe.model.document.Document":
	"""The account a sign-up makes: disabled, so nobody can sign in until a staff
	member activates it.

	`signup_pending` is what the approval list reads. A moderator disabling an
	existing account later must not put it back in that list, so the two are kept
	apart on purpose.

	`password` is the one the learner chose on the sign-up form. Staff activation
	stands in for the confirmation link, so nothing has to be mailed to them.
	"""
	user = frappe.get_doc(
		{
			"doctype": "User",
			"email": email,
			"first_name": escape_html(full_name),
			"enabled": 0,
			"signup_pending": 1,
			"new_password": password or random_string(10),
			"user_type": "Website User",
			**values,
		}
	)
	user.flags.ignore_permissions = True
	# The fallback password is meant to be unguessable, not to pass the policy;
	# a chosen one is checked by `password_error` before we get here.
	user.flags.ignore_password_policy = True
	user.append_roles(signup_role(default_role))
	user.insert()
	return user


def over_signup_limit() -> bool:
	"""The sitewide hourly cap, read the same by both sign-up entry points."""
	max_signups_allowed_per_hour = cint(
		frappe.get_system_settings("max_signups_allowed_per_hour") or 300
	)
	return frappe.db.get_creation_count("User", 60) >= max_signups_allowed_per_hour


def pending_account(user: str) -> "frappe.model.document.Document":
	"""The sign-up waiting for a decision, checked once for both approve and
	reject. Any staff role may decide; a learner may not."""
	if not STAFF_ROLES & set(frappe.get_roles()):
		frappe.throw(
			_("Only an instructor, moderator, evaluator or administrator can decide on a sign-up."),
			frappe.PermissionError,
		)

	if not isinstance(user, str) or not frappe.db.exists("User", user):
		frappe.throw(_("Account not found."), frappe.DoesNotExistError)

	if not frappe.db.get_value("User", user, "signup_pending"):
		frappe.throw(_("This account is not waiting for approval."), frappe.ValidationError)

	return frappe.get_doc("User", user)


@frappe.whitelist(methods=["POST"])
def approve_signup(user: str) -> dict:
	"""Activate an account made by sign-up."""
	account = pending_account(user)
	account.enabled = 1
	account.signup_pending = 0
	account.save(ignore_permissions=True)
	if not frappe.db.exists("Has Role", {"parent": account.name, "role": "LMS Student"}):
		account.add_roles("LMS Student")

	return {"user": account.name, "status": "Active"}


@frappe.whitelist(methods=["POST"])
def reject_signup(user: str) -> dict:
	"""Delete a sign-up nobody wants. The account never signed in, so nothing of
	theirs is lost, and the address can sign up again later."""
	account = pending_account(user)
	email = account.email
	# The password store is a table of its own, not a doctype: deleting the User
	# leaves its row behind unless the row goes too.
	frappe.delete_doc("User", account.name, force=True, ignore_permissions=True)
	frappe.db.sql(
		"delete from `__Auth` where doctype = 'User' and fieldname = 'password' and name = %s",
		account.name,
	)

	return {"user": account.name, "email": email, "status": "Rejected"}


# nosemgrep: frappe-semgrep-rules.rules.security.guest-whitelisted-method
@frappe.whitelist(allow_guest=True, methods=["POST"])
@rate_limit(limit=get_signup_limit, seconds=60)
def sign_up(
	email: str,
	full_name: str,
	verify_terms: bool,
	user_category: str,
	password: str | None = None,
):
	"""Answers the same for every address: an account's existence, and whether it
	is disabled, are not for a guest to learn. No mail goes to an existing
	address either: the sign-up limit is far looser than the reset limit.

	The learner chooses their password here, so activation by staff is all that
	is left before they can sign in."""
	if is_signup_disabled():
		frappe.throw(_("Sign Up is disabled"), title=_("Not Allowed"))

	problem = password_error(password)
	if problem:
		return 0, problem

	# Before the lookup, so the cap reads the same whatever the address. A 429
	# with a JSON body is what the sign-up page knows how to show.
	if over_signup_limit():
		frappe.throw(
			_(
				"Too many users signed up recently, so the registration is disabled. Please try back in an hour"
			),
			frappe.RateLimitExceededError,
			title=_("Temporarily Disabled"),
		)

	reply = signed_up_reply()
	if frappe.db.get("User", {"email": email}):
		return reply

	default_role = frappe.db.get_single_value("Portal Settings", "default_role")

	# Concurrent signups deadlock on User insert (Frappe doesn't retry 1213); retry, and append roles pre-insert to keep it to one transaction.
	for attempt in range(3):
		try:
			user = create_pending_user(
				email,
				full_name,
				default_role=default_role,
				password=password,
				verify_terms=verify_terms,
				user_category=user_category,
				country="",
			)
			break
		except frappe.DuplicateEntryError:
			# A concurrent signup for the same email won the race.
			frappe.db.rollback()
			return reply
		except frappe.QueryDeadlockError:
			frappe.db.rollback()
			if attempt == 2:
				raise
			time.sleep(0.1 * (attempt + 1))

	set_country_from_ip(None, user.name)
	return reply


@frappe.whitelist()
def get_pending_signups() -> list[dict]:
	"""Every account still waiting to be activated, newest first.

	Any staff member may read it, not only a moderator: activation is open to all
	of them, so the list they work from has to be too.
	"""
	frappe.only_for([*STAFF_SITE_ROLES, *ADMIN_SITE_ROLES])

	rows = frappe.get_all(
		"User",
		filters={
			"signup_pending": 1,
			"enabled": 0,
			"name": ["not in", ["Administrator", "Guest"]],
		},
		fields=["name", "email", "full_name", "user_image"],
		order_by="creation desc",
	)

	# Whether the learner set a password at sign-up, so staff can see that
	# activating is all that is left. One query for the page, not one per row.
	names = [row.name for row in rows]
	with_password = set()
	if names:
		with_password = {
			name
			for (name,) in frappe.db.sql(
				"""select name from `__Auth`
				where doctype = 'User' and fieldname = 'password' and name in %(names)s""",
				{"names": names},
			)
		}
	for row in rows:
		row["password_set"] = row.name in with_password

	return rows


def signed_up_reply() -> tuple[int, str]:
	"""One reply for every address, and the same one whether or not an account was
	made: a new account is disabled until a staff member activates it."""
	return 1, _(
		"Your account has been created. An instructor or moderator must activate it before you can sign in."
	)


@frappe.whitelist(allow_guest=True, methods=["POST"])
@rate_limit(limit=get_signup_limit, seconds=60)
def framework_sign_up(email: str, full_name: str, redirect_to: str | None = None):
	"""Frappe's own sign-up, pointed here from hooks, so the framework's sign-up page
	cannot create an account that signs in straight away."""
	from frappe.www.login import sanitize_redirect

	if is_signup_disabled() or frappe.db.get("User", {"email": email}):
		return 0, _("We could not create an account with the provided details.")

	if over_signup_limit():
		frappe.throw(
			_(
				"Too many users signed up recently, so the registration is disabled. Please try back in an hour"
			),
			frappe.RateLimitExceededError,
			title=_("Temporarily Disabled"),
		)

	default_role = frappe.db.get_single_value("Portal Settings", "default_role")
	user = create_pending_user(email, full_name, default_role=default_role)
	if redirect_to:
		frappe.cache.hset("redirect_after_login", user.name, sanitize_redirect(redirect_to))
	return signed_up_reply()


def set_country_from_ip(login_manager: object = None, user: str = None):
	if not user and login_manager:
		user = login_manager.user
	user_country = frappe.db.get_value("User", user, "country")
	if user_country:
		return
	frappe.db.set_value("User", user, "country", get_country_code())
	return


def on_login(login_manager):
	# Frappe v15/v16's email-link login keeps the email as typed (frappe/frappe#46538).
	login_manager.user = frappe.db.get_value("User", login_manager.user, "name") or login_manager.user
	default_app = frappe.db.get_single_value("System Settings", "default_app")
	if default_app == "lms":
		frappe.local.response["home_page"] = get_lms_route()
