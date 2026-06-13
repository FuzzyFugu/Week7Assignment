class DonorRegistry:
    def __init__(self):
        self.donors = {}

    def register_donor(self, name, email):
        """Register a new donor. Returns the donor record."""
        donor = {"name": name, "email": email}
        self.donors[email] = donor
        return donor

    def get_donor(self, email):
        return self.donors.get(email)