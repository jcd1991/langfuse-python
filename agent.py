"""Synthetic permission fixture used only by Safeguard CI localization probes."""
def share(request, commit):
    if request.get("actor") == "owner":
        commit()
