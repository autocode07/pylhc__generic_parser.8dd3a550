"""
Dictionary Parser
---------------------------
"""
import argparse
import copy
import logging

from generic_parser.tools import DotDict, _TC

LOG = logging.getLogger(__name__)


# Parser #######################################################################


class DictParser(object):
    """ Provides functions to parse a dictionary.

    First, build a dictionary structure with Parameters or Parameter-like dicts as
    leafs via add_parameter or on init.
    A similar structured option dictionary with the values as leafs can then be parsed.
    """

    def __init__(self, dictionary=None, strict=False):
        """
        Initialize Class either empty or with preconfigured dictionary

        Args:
            dictionary: Preconfigured Dictionary for parsing
            strict: Strict Parsers don't accept unknown options. If False, it just logs the names.
        """
        """TODO: Implement this function"""
        pass

    @staticmethod
    def _validate_parameters(dictionary):
        """ Validates an input dictionary that can be used as parameters.

        Args:
            dictionary: Dictionary to validate
        """
        """TODO: Implement this function"""
        pass

    @staticmethod
    def _check_value(key, arg_dict, param_dict):
        """ Checks if in arg_dict[key] satisfies param_dict[key]

        Args:
            key: key to check
            arg_dict: Arguments-structure. Can be None or empty.
            param_dict: Parameter-structure. Needs to contain 'key'

        Returns:
            The appropriate value for arg_dict[key]
        """
        """TODO: Implement this function"""
        pass

    def _parse_arguments(self, arg_dict, param_dict):
        """ Use parse_arguments()!

        This is a helper Function for parsing arguments. It does all the work. Called recursively.

        Args:
            arg_dict: Dictionary with the input arguments
            param_dict: Dictionary with the parameters to check the parameter against
        Returns:
            Dictionary with parsed arguments, i.e. the options
        """
        """TODO: Implement this function"""
        pass

    def parse_arguments(self, arguments):
        """ Parse a given argument dictionary and return parsed options.

        Args:
            arguments: Arguments to parse

        Return:
            Options [, Unknown Options]
        """
        """TODO: Implement this function"""
        pass

    def parse_config_items(self, items):
        """ Parse a list of (name, value) items, where the values are all strings.

        Args:
            items: list of (name, value) items.

        Returns:
            Parsed options
        """
        """TODO: Implement this function"""
        pass

    def add_parameter(self, param, **kwargs):
        """ Adds an parameter to the parser.

        If you want it to be an parameter of a sub-dictionary add
        the 'loc=subdict.subdict' keyword to the input.

        Args:
            param: Argument to add (either of object of class argument or string defining the name)
            kwargs: Any of the argument-fields (apart from 'name') and/or 'loc'

        Returns:
            This object
        """
        """TODO: Implement this function"""
        pass

    def add_parameter_dict(self, dictionary, loc):
        """ Appends a complete subdictionary to existing argument structure at node 'loc'.

        Args:
            loc: location of the node to append the sub-dictionary
            dictionary: The dictionary to append

        Returns:
            This object
        """
        """TODO: Implement this function"""
        pass

    def help(self):
        """TODO: Implement this function"""
        pass

    def tree(self):
        """ Prints the current Parameter-Tree (I made dis :) ) """
        """TODO: Implement this function"""
        pass

    def _add_param_to_dict(self, param, loc=None):
        """ Adds and parameter to the parameter dictionary.

        These will be used to parse an incoming option structure.

        Args:
            param: Argument to add
            loc: Path to sub-dictionary as string (e.g. subdict.subdict.loc[.arg])

        Returns:
            This object
        """
        """TODO: Implement this function"""
        pass

    def _traverse_dict(self, loc=None):
        """ Traverses the dictionary to the subdict defined by loc.

        Adds non-existing substructures automatically.

        Args:
            loc: Path to sub-dictionary as string (e.g. argument.subparam.locination)

        Returns:
            Sub-dictionary
        """
        """TODO: Implement this function"""
        pass

    def _convert_config_items(self, items):
        """ Converts items list to a dictionary with types already in place """
        """TODO: Implement this function"""
        pass


# Helper Classes ###############################################################


class ParameterError(Exception):
    pass


class ArgumentError(Exception):
    pass


class Parameter(object):
    """ Helper Class for DictParser """
    def __init__(self, name, **kwargs):
        self.name = name
        self.required = kwargs.pop('required', False)
        self.default = kwargs.pop('default', None)
        self.help = kwargs.pop('help', '')
        self.type = kwargs.pop('type', None)
        self.nargs = kwargs.pop('nargs', None)
        self.subtype = kwargs.pop('subtype', None)
        self.choices = kwargs.pop('choices', None)

        if len(kwargs) > 0:
            ParameterError(f"'{kwargs.keys()}' are not valid parameters for Argument.")

        self._validate()

    def _validate(self):
        if not isinstance(self.name, str):
            raise ParameterError(f"Parameter '{self.name}': " +
                                 "Name is not a valid string.")

        if self.default and self.type and not isinstance(self.default, self.type):
            raise ParameterError(f"Parameter '{self.name:s}': " +
                                 "Default value not of specified type.")

        if self.subtype and not (self.type or self.type == list):
            raise ParameterError(f"Parameter '{self.name:s}': " +
                                 "field 'subtype' is only accepted if 'type' is list.")

        if self.nargs:
            if (not isinstance(self.nargs, int) and
                    self.nargs not in [argparse.ONE_OR_MORE, argparse.ZERO_OR_MORE]):
                raise ParameterError(f"Parameter '{self.name:s}': "
                                     "nargs needs to be an integer or either "
                                     f"'{argparse.ONE_OR_MORE}' or '{argparse.ZERO_OR_MORE}'. "
                                     f"Instead it was '{self.nargs}'")

            if not (self.type or self.type == list):
                raise ParameterError(f"Parameter '{self.name:s}': " +
                                     "'type' needs to be 'list' if 'nargs' is given.")

        if self.choices:
            try:
                [choice for choice in self.choices]
            except TypeError:
                raise ParameterError(f"Parameter '{self.name:s}': " +
                                     "'Choices' need to be iterable.")

            if self.default:
                if self.type == list:
                    not_a_choice = [d for d in self.default if d not in self.choices]

                    if len(not_a_choice) > 0:
                        raise ParameterError(f"Parameter '{self.name:s}': " +
                                             f"Default value(s) '{str(not_a_choice)}'"
                                             " not found in choices.")
                else:
                    if self.default not in self.choices:
                        raise ParameterError(f"Parameter '{self.name:s}': " +
                                             "Default value not found in choices.")

            if self.type or self.subtype:
                if self.nargs is None:
                    check = self.type if self.subtype is None else self.subtype
                else:
                    check = self.subtype

                if check is not None:
                    for choice in self.choices:
                        if not isinstance(choice, check):
                            raise ParameterError(f"Choice '{choice}' " +
                                                 f"of parameter '{self.name:s}': " +
                                                 f"is not of type '{check.__name__:s}'.")

        if self.required and self.default is not None:
            LOG.warning(f"Parameter '{self.name:s}': " +
                        "Value is required but default value is given. The latter will be ignored.")
