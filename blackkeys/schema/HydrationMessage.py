from __future__ import annotations

import flatbuffers
from flatbuffers.number_types import UOffsetTFlags


class HydrationMessage:
    __slots__ = ("_tab",)

    @classmethod
    def GetRootAs(cls, buffer: bytes, offset: int = 0) -> HydrationMessage:
        position = flatbuffers.encode.Get(
            flatbuffers.packer.uoffset, buffer, offset
        )
        value = cls()
        value.Init(buffer, position + offset)
        return value

    def Init(self, buffer: bytes, position: int) -> None:
        self._tab = flatbuffers.table.Table(buffer, position)

    def Name(self) -> bytes | None:
        offset = UOffsetTFlags.py_type(self._tab.Offset(4))
        if offset:
            return self._tab.String(offset + self._tab.Pos)
        return None


def HydrationMessageStart(builder: flatbuffers.Builder) -> None:
    builder.StartObject(1)


def HydrationMessageAddName(builder: flatbuffers.Builder, name: int) -> None:
    builder.PrependUOffsetTRelativeSlot(0, name, 0)


def HydrationMessageEnd(builder: flatbuffers.Builder) -> int:
    return builder.EndObject()
