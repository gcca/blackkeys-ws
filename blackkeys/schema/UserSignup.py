from __future__ import annotations

import flatbuffers
from flatbuffers.number_types import UOffsetTFlags


class UserSignup:
    __slots__ = ("_tab",)

    @classmethod
    def GetRootAs(cls, buffer: bytes, offset: int = 0) -> UserSignup:
        position = flatbuffers.encode.Get(
            flatbuffers.packer.uoffset, buffer, offset
        )
        value = cls()
        value.Init(buffer, position + offset)
        return value

    def Init(self, buffer: bytes, position: int) -> None:
        self._tab = flatbuffers.table.Table(buffer, position)

    def Username(self) -> bytes | None:
        offset = UOffsetTFlags.py_type(self._tab.Offset(4))
        if offset:
            return self._tab.String(offset + self._tab.Pos)
        return None

    def Password(self) -> bytes | None:
        offset = UOffsetTFlags.py_type(self._tab.Offset(6))
        if offset:
            return self._tab.String(offset + self._tab.Pos)
        return None


def UserSignupStart(builder: flatbuffers.Builder) -> None:
    builder.StartObject(2)


def UserSignupAddUsername(builder: flatbuffers.Builder, username: int) -> None:
    builder.PrependUOffsetTRelativeSlot(0, username, 0)


def UserSignupAddPassword(builder: flatbuffers.Builder, password: int) -> None:
    builder.PrependUOffsetTRelativeSlot(1, password, 0)


def UserSignupEnd(builder: flatbuffers.Builder) -> int:
    return builder.EndObject()
