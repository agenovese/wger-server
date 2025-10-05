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

# Django
from django.test import TestCase

# Third Party
from rest_framework import serializers

# wger
from wger.manager.api.validators import validate_requirements


class ValidateRequirementsTestCase(TestCase):
    """
    Test the validate_requirements function for progression requirement rules
    """

    # T001: Test validator accepts max_weight requirement
    def test_validate_requirements_accepts_max_weight(self):
        """Test that max_weight is accepted as a valid requirement rule"""
        requirements = {'rules': ['max_weight']}
        try:
            validate_requirements(requirements)
        except serializers.ValidationError:
            self.fail("validate_requirements raised ValidationError unexpectedly for max_weight")

    # T002: Test validator accepts max_repetitions requirement
    def test_validate_requirements_accepts_max_repetitions(self):
        """Test that max_repetitions is accepted as a valid requirement rule"""
        requirements = {'rules': ['max_repetitions']}
        try:
            validate_requirements(requirements)
        except serializers.ValidationError:
            self.fail(
                "validate_requirements raised ValidationError unexpectedly for max_repetitions"
            )

    # T003: Test validator accepts max_rir requirement
    def test_validate_requirements_accepts_max_rir(self):
        """Test that max_rir is accepted as a valid requirement rule"""
        requirements = {'rules': ['max_rir']}
        try:
            validate_requirements(requirements)
        except serializers.ValidationError:
            self.fail("validate_requirements raised ValidationError unexpectedly for max_rir")

    # T004: Test validator accepts max_rest requirement
    def test_validate_requirements_accepts_max_rest(self):
        """Test that max_rest is accepted as a valid requirement rule"""
        requirements = {'rules': ['max_rest']}
        try:
            validate_requirements(requirements)
        except serializers.ValidationError:
            self.fail("validate_requirements raised ValidationError unexpectedly for max_rest")

    # T005: Test validator accepts mixed min/max requirements
    def test_validate_requirements_accepts_mixed_min_max(self):
        """Test that mixed minimum and maximum requirements are accepted"""
        requirements = {'rules': ['repetitions', 'max_weight', 'rir']}
        try:
            validate_requirements(requirements)
        except serializers.ValidationError:
            self.fail(
                "validate_requirements raised ValidationError unexpectedly for mixed min/max"
            )

    # T006: Test validator accepts all max fields simultaneously
    def test_validate_requirements_accepts_all_max_fields(self):
        """Test that all max fields can be specified simultaneously"""
        requirements = {'rules': ['max_weight', 'max_repetitions', 'max_rir', 'max_rest']}
        try:
            validate_requirements(requirements)
        except serializers.ValidationError:
            self.fail(
                "validate_requirements raised ValidationError unexpectedly for all max fields"
            )

    # T007: Test validator accepts all fields (min and max)
    def test_validate_requirements_accepts_all_fields(self):
        """Test that all minimum and maximum fields can be specified simultaneously"""
        requirements = {
            'rules': [
                'weight',
                'max_weight',
                'repetitions',
                'max_repetitions',
                'rir',
                'max_rir',
                'rest',
                'max_rest',
            ]
        }
        try:
            validate_requirements(requirements)
        except serializers.ValidationError:
            self.fail(
                "validate_requirements raised ValidationError unexpectedly for all fields"
            )

    # T008: Test validator maintains backward compatibility
    def test_validate_requirements_backward_compatible(self):
        """Test that existing minimum-only requirements continue to work"""
        requirements = {'rules': ['weight', 'repetitions']}
        try:
            validate_requirements(requirements)
        except serializers.ValidationError:
            self.fail(
                "validate_requirements raised ValidationError unexpectedly "
                "for backward compatibility"
            )

    # T009: Test validator rejects invalid max field names
    def test_validate_requirements_rejects_invalid_max_field(self):
        """Test that invalid max field names are rejected"""
        requirements = {'rules': ['max_invalid_field']}
        with self.assertRaises(serializers.ValidationError) as cm:
            validate_requirements(requirements)

        self.assertIn('Invalid rule: max_invalid_field', str(cm.exception))

    # Additional validation tests for contract scenarios
    def test_validate_requirements_accepts_null(self):
        """Test that null requirements are accepted"""
        requirements = None
        try:
            validate_requirements(requirements)
        except serializers.ValidationError:
            self.fail("validate_requirements raised ValidationError unexpectedly for null")

    def test_validate_requirements_rejects_non_object(self):
        """Test that non-object requirements are rejected"""
        requirements = "not an object"
        with self.assertRaises(serializers.ValidationError) as cm:
            validate_requirements(requirements)

        self.assertIn('Requirements must be a JSON object', str(cm.exception))

    def test_validate_requirements_rejects_missing_rules_key(self):
        """Test that missing 'rules' key is rejected"""
        requirements = {'other_key': []}
        with self.assertRaises(serializers.ValidationError) as cm:
            validate_requirements(requirements)

        self.assertIn("Missing required keys: 'rules'", str(cm.exception))

    def test_validate_requirements_rejects_rules_not_a_list(self):
        """Test that 'rules' must be a list"""
        requirements = {'rules': 'not a list'}
        with self.assertRaises(serializers.ValidationError) as cm:
            validate_requirements(requirements)

        self.assertIn("'rules' must be a list", str(cm.exception))
