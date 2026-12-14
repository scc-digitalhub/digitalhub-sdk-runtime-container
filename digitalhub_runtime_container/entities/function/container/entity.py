# SPDX-FileCopyrightText: © 2025 DSLab - Fondazione Bruno Kessler
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from digitalhub.plugins import (
    EntityError,
    ExecutableBuildMixin,
    Function,
    SourceEntityMixin,
    eval_zip_type,
    read_source,
)

from digitalhub_runtime_container.entities.function.container.spec import FunctionSpecContainer


class FunctionContainer(SourceEntityMixin, ExecutableBuildMixin, Function[FunctionSpecContainer]):
    """
    FunctionContainer class.
    """

    def _is_inlineable_source(self, path: str) -> bool:
        return not eval_zip_type(path)

    def _read_inline_source(self, path: str) -> str:
        try:
            return read_source(path)
        except (OSError, UnicodeError) as error:
            raise EntityError(f"Error reading source {path}: {error}") from error
