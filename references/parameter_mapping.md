# Parameter Mapping

## Mapping Table

| Parameter ID | Config Path | Implemented Value | Source Paper ID | Evidence (quote/figure/table) | Decision Type | Notes |
|---|---|---|---|---|---|---|
| `condition_weights` | `task.condition_weights` | `None` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `conditions` | `task.conditions` | `['practice_01', 'practice_02', 'practice_03', 'easy_01', 'easy_02', 'easy_03', 'easy_04', 'medium_01', 'medium_02', 'medium_03', 'medium_04', 'hard_01', 'hard_02', 'hard_03', 'hard_04']` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `delta` | `task.delta` | `0.0` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `enable_logging` | `task.enable_logging` | `True` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `force_quit_enabled` | `task.force_quit_enabled` | `True` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `force_quit_shortcut` | `task.force_quit_shortcut` | `ctrl+q` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `hide_cursor` | `task.hide_cursor` | `True` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `input_mode` | `task.input_mode` | `keyboard` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `key_list` | `task.key_list` | `['space', '1', '2', '3', '4']` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `language` | `task.language` | `English` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `overall_seed` | `task.overall_seed` | `49049` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `response_keys` | `task.response_keys` | `['1', '2', '3', '4']` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `save_path` | `task.save_path` | `./outputs/human` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `seed_mode` | `task.seed_mode` | `same_across_sub` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `task_name` | `task.task_name` | `Matrix Reasoning` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `total_blocks` | `task.total_blocks` | `1` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `total_trials` | `task.total_trials` | `15` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `trial_per_block` | `task.trial_per_block` | `15` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `voice_enabled` | `task.voice_enabled` | `False` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `voice_name` | `task.voice_name` | `en-US-AriaNeural` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `blank_duration` | `timing.blank_duration` | `0.1` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `feedback_duration` | `timing.feedback_duration` | `0.8` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `fixation_duration` | `timing.fixation_duration` | `0.5` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `iti_duration` | `timing.iti_duration` | `0.6` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `response_open_duration` | `timing.response_open_duration` | `25.0` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `response_warning_duration` | `timing.response_warning_duration` | `5.0` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `blank_onset` | `triggers.map.blank_onset` | `21` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `block_end` | `triggers.map.block_end` | `11` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `block_onset` | `triggers.map.block_onset` | `10` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `exp_end` | `triggers.map.exp_end` | `2` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `exp_onset` | `triggers.map.exp_onset` | `1` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `fixation_onset` | `triggers.map.fixation_onset` | `20` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `iti_onset` | `triggers.map.iti_onset` | `60` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `matrix_response_open_onset` | `triggers.map.matrix_response_open_onset` | `30` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `matrix_response_warning_onset` | `triggers.map.matrix_response_warning_onset` | `31` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `practice_feedback_onset` | `triggers.map.practice_feedback_onset` | `50` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `response_1` | `triggers.map.response_1` | `41` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `response_2` | `triggers.map.response_2` | `42` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `response_3` | `triggers.map.response_3` | `43` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `response_4` | `triggers.map.response_4` | `44` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
| `response_timeout` | `triggers.map.response_timeout` | `45` | `W2981704638` | Local experimental configuration. | `inferred` | Implementation choice. Timing fields are seconds. |
