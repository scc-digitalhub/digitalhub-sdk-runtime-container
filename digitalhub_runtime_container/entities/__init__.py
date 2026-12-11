# SPDX-FileCopyrightText: © 2025 DSLab - Fondazione Bruno Kessler
#
# SPDX-License-Identifier: Apache-2.0

from digitalhub.plugins import (
    Action,
    BuildRun,
    ExecFamily,
    ExecutableActions,
    FunctionDef,
    RunDef,
    ServeRun,
    SourceBuilderMixin,
    TaskDef,
)

from digitalhub_runtime_container.entities._commons.enums import EntityKinds
from digitalhub_runtime_container.entities.function.container.entity import FunctionContainer
from digitalhub_runtime_container.entities.function.container.spec import FunctionSpecContainer
from digitalhub_runtime_container.entities.run._base.status import RunStatusContainerRun, RunStatusContainerRunBuild
from digitalhub_runtime_container.entities.run.build.spec import RunSpecContainerRunBuild
from digitalhub_runtime_container.entities.run.job.spec import RunSpecContainerRunJob
from digitalhub_runtime_container.entities.run.serve.spec import RunSpecContainerRunServe
from digitalhub_runtime_container.entities.task.build.spec import TaskSpecContainerBuild
from digitalhub_runtime_container.entities.task.job.spec import TaskSpecContainerJob
from digitalhub_runtime_container.entities.task.serve.spec import TaskSpecContainerServe

container = ExecFamily(
    executable=FunctionDef(
        EntityKinds.FUNCTION_CONTAINER, FunctionSpecContainer, entity=FunctionContainer, mixins=(SourceBuilderMixin,)
    ),
    actions={
        ExecutableActions.BUILD: Action(
            task=TaskDef(EntityKinds.TASK_CONTAINER_BUILD, TaskSpecContainerBuild),
            run=RunDef(
                EntityKinds.RUN_CONTAINER_BUILD,
                RunSpecContainerRunBuild,
                entity=BuildRun,
                status=RunStatusContainerRunBuild,
            ),
        ),
        ExecutableActions.JOB: Action(
            task=TaskDef(EntityKinds.TASK_CONTAINER_JOB, TaskSpecContainerJob),
            run=RunDef(EntityKinds.RUN_CONTAINER_JOB, RunSpecContainerRunJob, status=RunStatusContainerRun),
        ),
        ExecutableActions.SERVE: Action(
            task=TaskDef(EntityKinds.TASK_CONTAINER_SERVE, TaskSpecContainerServe),
            run=RunDef(
                EntityKinds.RUN_CONTAINER_SERVE, RunSpecContainerRunServe, entity=ServeRun, status=RunStatusContainerRun
            ),
        ),
    },
)

entity_plugins = (*container.plugins(),)
