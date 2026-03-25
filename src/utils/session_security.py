from __future__ import annotations

import hashlib
from ipaddress import ip_address, ip_network

from flask import Request, session


def ip_prefix(raw_ip: str, cidr: int) -> str:
    try:
        addr = ip_address(raw_ip)
    except ValueError:
        return "unknown"

    if addr.version == 4:
        mask = max(8, min(32, int(cidr)))
    else:
        mask = 64
    network = ip_network(f"{addr}/{mask}", strict=False)
    return str(network.network_address) + f"/{mask}"


def build_session_fingerprint(request: Request) -> str:
    remote = ip_prefix(request.remote_addr or "0.0.0.0", 24)
    ua = (request.user_agent.string or "").strip().lower()
    basis = f"{remote}|{ua}"
    return hashlib.sha256(basis.encode("utf-8")).hexdigest()


def renew_authenticated_session(request: Request) -> None:
    preserved = {"_permanent": bool(session.get("_permanent", False))}
    session.clear()
    session.update(preserved)
    session["session_fingerprint"] = build_session_fingerprint(request)


def clear_authenticated_session() -> None:
    session.clear()
