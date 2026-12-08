"""Colossus AI Memory Layer — Pinecone + Supermemory dual-write."""

from src.memory.gauntlet_memory_patch import (
    REPO_SCENARIO_MAP,
    patch_gauntlet,
    patch_known_gauntlet,
)
from src.memory.memory_hooks import (
    GauntletSession,
    apex_decision,
    ej_event,
    gauntlet_memory,
    recall_last_incident,
)
from src.memory.memory_router import MemoryRouter
from src.memory.pinecone_client import PineconeClient
from src.memory.supermemory_client import SupermemoryClient

__all__ = [
    "REPO_SCENARIO_MAP",
    "GauntletSession",
    "MemoryRouter",
    "PineconeClient",
    "SupermemoryClient",
    "apex_decision",
    "ej_event",
    "gauntlet_memory",
    "patch_gauntlet",
    "patch_known_gauntlet",
    "recall_last_incident",
]
