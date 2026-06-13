class RegistrationError(Exception):
    # Raises an error when registration cannot be completed
    pass
class DonorRegistry:
    def __init__(self):
        self.donors = {}

    def register_donor(self, name, email):
        # Register a new donor. Returns the donor record.

        # Validating the email format
        if "@" not in email or "." not in email.split("@")[-1]:
            raise RegistrationError(f"Invalid email address: '{email}'")
        
        # Prevent duplicate emails
        if email in self.donors:
            raise RegistrationError(
                f"A donor with email '{email}' is already registered."
            )

        donor = {"name": name, "email": email}
        self.donors[email] = donor
        return donor

    def get_donor(self, email):
        return self.donors.get(email)