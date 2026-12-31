class Claim:
    def __init__(self, customer_name, policy_number,
                 claim_type, claim_amount, description):
        self.customer_name = customer_name
        self.policy_number = policy_number
        self.claim_type = claim_type
        self.claim_amount = claim_amount
        self.description = description
        self.status = "Submitted"