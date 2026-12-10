# SPDX-FileCopyrightText: © 2025 DSLab - Fondazione Bruno Kessler
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from digitalhub.plugins import CorePullPolicy, Spec

from digitalhub_runtime_container.entities.function.container.models import ContainerSourceCode


class FunctionSpecContainer(Spec):
    """Function specification for container functions."""

    image: str | None = None
    base_image: str | None = None
    image_pull_policy: CorePullPolicy | None = None
    command: str | None = None
    source: ContainerSourceCode | None = None
