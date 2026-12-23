"""Display your Homework 4 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "5663554f8fcc95e8e8eae64fb664b234"
GRADE_HASH = "8e5e80a22a2704fcde4624ce0a399e0904f633d348444a7173b09b2d25c40e48"

# Match the stored hash against possible whole- and half-point marks.
for half_points in range(201):
    mark = f"{half_points / 2:g}"
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 4: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
