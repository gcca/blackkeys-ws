from __future__ import annotations

import os
import secrets
from collections.abc import Mapping
from dataclasses import dataclass
from typing import ClassVar


@dataclass(frozen=True, slots=True)
class Settings:

    AUTH_TTL_SECONDS_DEFAULT: ClassVar[int] = 7 * 24 * 60 * 60
    MQ_USER_DEFAULT: ClassVar[str] = "guest"
    MQ_PASSWORD_DEFAULT: ClassVar[str] = "guest"
    MQ_VHOST_DEFAULT: ClassVar[str] = "/"
    MQ_SIGNUP_QUEUE_DEFAULT: ClassVar[str] = "blackkeys-signup"
    MQ_HYDRATION_QUEUE_DEFAULT: ClassVar[str] = "blackkeys-hydration"

    secret: str
    auth_ttl_seconds: int
    cache_nodes: tuple[str, ...] = ()
    mq_nodes: tuple[str, ...] = ()
    mq_user: str = MQ_USER_DEFAULT
    mq_password: str = MQ_PASSWORD_DEFAULT
    mq_vhost: str = MQ_VHOST_DEFAULT
    mq_signup_queue: str = MQ_SIGNUP_QUEUE_DEFAULT
    mq_hydration_queue: str = MQ_HYDRATION_QUEUE_DEFAULT
    assets_host: str | None = None

    @staticmethod
    def ReadNodes(value: str, name: str) -> tuple[str, ...]:
        nodes = tuple(node.strip() for node in value.split(","))
        if nodes == ("",):
            return ()
        if any(not node for node in nodes):
            raise ValueError(f"{name} contains an empty node")
        return nodes

    @staticmethod
    def FromEnv(environ: Mapping[str, str] | None = None) -> Settings:
        values = os.environ if environ is None else environ

        secret = values.get("SECRET")
        if secret is None:
            secret = secrets.token_urlsafe(32)

        try:
            auth_ttl_seconds = int(
                values.get(
                    "AUTH_TTL_SECONDS",
                    str(Settings.AUTH_TTL_SECONDS_DEFAULT),
                )
            )
        except ValueError as error:
            raise ValueError("AUTH_TTL_SECONDS must be an integer") from error

        if not secret:
            raise ValueError("SECRET must not be empty")
        if auth_ttl_seconds <= 0:
            raise ValueError("AUTH_TTL_SECONDS must be greater than zero")

        cache_nodes = Settings.ReadNodes(
            values.get("CACHE_NODES", ""), "CACHE_NODES"
        )
        mq_nodes = Settings.ReadNodes(values.get("MQ_NODES", ""), "MQ_NODES")

        mq_signup_queue = values.get(
            "MQ_SIGNUP_QUEUE", Settings.MQ_SIGNUP_QUEUE_DEFAULT
        )
        if not mq_signup_queue:
            raise ValueError("MQ_SIGNUP_QUEUE must not be empty")

        mq_hydration_queue = values.get(
            "MQ_HYDRATION_QUEUE", Settings.MQ_HYDRATION_QUEUE_DEFAULT
        )
        if not mq_hydration_queue:
            raise ValueError("MQ_HYDRATION_QUEUE must not be empty")

        assets_host = values.get("ASSETS_HOST") or None

        return Settings(
            secret=secret,
            auth_ttl_seconds=auth_ttl_seconds,
            cache_nodes=cache_nodes,
            mq_nodes=mq_nodes,
            mq_user=values.get("MQ_USER", Settings.MQ_USER_DEFAULT),
            mq_password=values.get("MQ_PASSWORD", Settings.MQ_PASSWORD_DEFAULT),
            mq_vhost=values.get("MQ_VHOST", Settings.MQ_VHOST_DEFAULT),
            mq_signup_queue=mq_signup_queue,
            mq_hydration_queue=mq_hydration_queue,
            assets_host=assets_host,
        )


settings = Settings.FromEnv()
