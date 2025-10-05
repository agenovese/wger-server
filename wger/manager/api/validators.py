# This file is part of wger Workout Manager.
#
# wger Workout Manager is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# wger Workout Manager is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU Affero General Public License
# along with Workout Manager.  If not, see <http://www.gnu.org/licenses/>.

# Third Party
from rest_framework import serializers


REQUIREMENTS_REQUIRED_KEYS = [
    'rules',
]
REQUIREMENTS_RULES_KEYS = [
    'weight',
    'max_weight',
    'repetitions',
    'max_repetitions',
    'rir',
    'max_rir',
    'rest',
    'max_rest',
]


def validate_requirements(value: dict | None):
    """
    Validates the requirements field for progression configurations.

    Requirements define which logged performance metrics must be achieved before
    a progression rule applies.

    Args:
        value: JSON dict with format {"rules": ["field1", "field2", ...]}, or None

    Valid requirement fields:
        - Minimum thresholds: weight, repetitions, rir, rest
        - Maximum thresholds: max_weight, max_repetitions, max_rir, max_rest

    Raises:
        ValidationError: If requirements structure is invalid or contains invalid field names

    Examples:
        {"rules": ["max_repetitions"]} - requires hitting top of rep range
        {"rules": ["repetitions", "max_weight"]} - requires min reps AND max weight
        {"rules": ["weight", "rir"]} - requires min weight AND min RiR (backward compatible)
    """

    if value is None:
        return

    if not isinstance(value, dict):
        raise serializers.ValidationError('Requirements must be a JSON object.')

    if not all(key in value for key in REQUIREMENTS_REQUIRED_KEYS):
        raise serializers.ValidationError("Missing required keys: 'rules'")

    if 'rules' in value and not isinstance(value['rules'], list):
        raise serializers.ValidationError("'rules' must be a list.")

    for rule in value['rules']:
        if rule not in REQUIREMENTS_RULES_KEYS:
            raise serializers.ValidationError(f'Invalid rule: {rule}')
