#!/usr/bin/env python3
# Copyright 2025 SCHUNK SE & Co. KG
#
# This program is free software: you can redistribute it and/or modify it
# under the terms of the GNU General Public License as published by the Free
# Software Foundation, either version 3 of the License, or (at your option)
# any later version.
#
# This program is distributed in the hope that it will be useful, but WITHOUT
# ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or
# FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for
# more details.
#
# You should have received a copy of the GNU General Public License along with
# this program. If not, see <https://www.gnu.org/licenses/>.
# --------------------------------------------------------------------------------

from schunk_gripper_interfaces.srv import (
    Grip,
    GripWithGPE,
    GripAtPosition,
    GripAtPositionWithGPE,
    GripWithVelocity,
    GripWithVelocityAndGPE,
    GripAtPositionWithVelocity,
    GripAtPositionWithVelocityAndGPE,
    Release,
    ReleaseWithGPE,
    MoveToAbsolutePosition,
    MoveToAbsolutePositionGPE,
    MoveToRelativePosition,
    MoveToRelativePositionGPE,
)

SERVICE_TYPE_MAP = {
    "EGK": {
        False: {
            "move_to_absolute_position": MoveToAbsolutePosition,
            "move_to_relative_position": MoveToRelativePosition,
            "grip": GripWithVelocity,
            "grip_at_position": GripAtPositionWithVelocity,
            "release": Release,
        },
        True: {
            "move_to_absolute_position": MoveToAbsolutePositionGPE,
            "move_to_relative_position": MoveToRelativePositionGPE,
            "grip": GripWithVelocityAndGPE,
            "grip_at_position": GripAtPositionWithVelocityAndGPE,
            "release": ReleaseWithGPE,
        },
    },
    "EGU": {
        False: {
            "move_to_absolute_position": MoveToAbsolutePosition,
            "move_to_relative_position": MoveToRelativePosition,
            "grip": Grip,
            "grip_at_position": GripAtPosition,
            "release": Release,
        },
        True: {
            "move_to_absolute_position": MoveToAbsolutePositionGPE,
            "move_to_relative_position": MoveToRelativePositionGPE,
            "grip": GripWithGPE,
            "grip_at_position": GripAtPositionWithGPE,
            "release": ReleaseWithGPE,
        },
    },
    "EZU": {
        False: {
            "move_to_absolute_position": MoveToAbsolutePosition,
            "move_to_relative_position": MoveToRelativePosition,
            "grip": Grip,
            "grip_at_position": GripAtPosition,
            "release": Release,
        },
        True: {
            "move_to_absolute_position": MoveToAbsolutePositionGPE,
            "move_to_relative_position": MoveToRelativePositionGPE,
            "grip": GripWithGPE,
            "grip_at_position": GripAtPositionWithGPE,
            "release": ReleaseWithGPE,
        },
    },
}

def get_service_types(variant: str, use_gpe: bool) -> dict:
    """Returns a dictionary of service names to service types for the given gripper configuration.

    Args:
        variant: The gripper variant family (e.g., 'EGK', 'EGU', 'EZU').
        use_gpe: Whether Grip Parameter Extension (GPE) is enabled/available.
    """
    variant_map = SERVICE_TYPE_MAP.get(variant, SERVICE_TYPE_MAP["EGU"])
    return variant_map.get(use_gpe, variant_map[False])
