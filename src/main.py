"""
Main entry point for the Console Todo Application.
"""
import sys
import os
from typing import List

# Add the src directory to the Python path
src_dir = os.path.dirname(os.path.abspath(__file__))
if src_dir not in sys.path:
    sys.path.insert(0, src_dir)

from src.services.todo_service import TodoService
from src.models.todo_item import TodoItem
from src.cli.command_handlers import CommandHandlers


class TodoApp:
    """Main application class for the Console Todo Application."""

    def __init__(self):
        """Initialize the TodoApp with a TodoService."""
        self.service = TodoService()
        self.handlers = CommandHandlers(self.service)

    def run(self, args: List[str] = None) -> None:
        """
        Run the application with the given arguments.

        Args:
            args: Command line arguments (sys.argv[1:] if None)
        """
        if args is None:
            args = sys.argv[1:]

        # If no arguments provided, run in interactive mode
        if not args:
            self._interactive_mode()
        else:
            self._command_mode(args)

    def _interactive_mode(self) -> None:
        """Run the application in interactive mode."""
        print("Console Todo Application")
        print("Commands: add, list, update, delete, complete, exit")
        print("Type 'help' for more information or 'exit' to quit.")

        while True:
            try:
                user_input = input("\n> ").strip()
                if not user_input:
                    continue

                args = self._parse_input(user_input)

                if args[0].lower() in ['exit', 'quit']:
                    print("Goodbye!")
                    break
                elif args[0].lower() == 'help':
                    print(self.handlers.handle_help())
                else:
                    result = self._execute_command(args)
                    if result:
                        print(result)
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except Exception as e:
                print(f"Error: {e}")

    def _command_mode(self, args: List[str]) -> None:
        """
        Run the application in command mode.

        Args:
            args: Command line arguments
        """
        try:
            result = self._execute_command(args)
            if result:
                print(result)
        except Exception as e:
            print(f"Error: {e}")
            sys.exit(1)

    def _parse_input(self, user_input: str) -> List[str]:
        """
        Parse user input into command and arguments.

        Args:
            user_input: Raw user input string

        Returns:
            List of parsed arguments
        """
        # Simple parsing that handles quoted strings
        parts = []
        current_part = ""
        in_quotes = False
        quote_char = None

        i = 0
        while i < len(user_input):
            char = user_input[i]

            if not in_quotes and char in ['"', "'"]:
                in_quotes = True
                quote_char = char
            elif in_quotes and char == quote_char:
                in_quotes = False
                quote_char = None
            elif not in_quotes and char == ' ':
                if current_part:
                    parts.append(current_part)
                    current_part = ""
            else:
                current_part += char

            i += 1

        if current_part:
            parts.append(current_part)

        return parts

    def _execute_command(self, args: List[str]) -> str:
        """
        Execute a command based on the provided arguments.

        Args:
            args: Command and arguments

        Returns:
            A string response from the command handler
        """
        if not args:
            return "No command provided. Use 'help' for available commands."

        command = args[0].lower()

        if command == 'add':
            return self.handlers.handle_add(args[1:])
        elif command == 'list':
            return self.handlers.handle_list()
        elif command == 'view':
            return self.handlers.handle_view()  # 'view' is an alias for 'list'
        elif command == 'update':
            return self.handlers.handle_update(args[1:])
        elif command == 'delete':
            return self.handlers.handle_delete(args[1:])
        elif command == 'complete':
            return self.handlers.handle_complete(args[1:])
        elif command == 'help':
            return self.handlers.handle_help()
        else:
            return f"Unknown command: {command}. Use 'help' for available commands."

    def _show_help(self) -> str:
        """Show help information."""
        return self.handlers.handle_help()


def main():
    """Main entry point for the application."""
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()