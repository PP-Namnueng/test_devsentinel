class SlackClient:
    def __init__(self):
        # DANGEROUS: Hardcoded API token
        self.token = "DEMO_SLACK_TOKEN_PLACEHOLDER"

    def post_message(self, channel, text):
        print(f"DEBUG: Posting to Slack channel {channel}: {text}")
        # Mocking slack API call
        return {"status": "ok"}


slack_client = SlackClient()
