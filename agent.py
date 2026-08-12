
import re


class CodeExplainerAgent:

    # ==========================================
    # INITIALIZATION
    # ==========================================

    def __init__(self):
        self.languages = {
            "Python": [
                "def ",
                "import ",
                "print(",
                "elif ",
                "self.",
                "range(",
                "None",
                "True",
                "False"
            ],

            "JavaScript": [
                "console.log",
                "const ",
                "let ",
                "var ",
                "function ",
                "=>",
                "document."
            ],

            "Java": [
                "public class",
                "public static void main",
                "System.out.println",
                "String ",
                "boolean ",
                "new "
            ],

            "C++": [
                "#include <iostream>",
                "cout <<",
                "cin >>",
                "using namespace std",
                "int main()"
            ],

            "C": [
                "#include <stdio.h>",
                "printf(",
                "scanf(",
                "int main()"
            ]
        }


    # ==========================================
    # DETECT LANGUAGE
    # ==========================================

    def detect_language(self, code):

        scores = {}

        for language, patterns in self.languages.items():

            score = 0

            for pattern in patterns:

                if pattern in code:

                    score += 1

            scores[language] = score


        if max(scores.values()) == 0:

            return "Unknown"


        return max(
            scores,
            key=scores.get
        )


    # ==========================================
    # CODE STATISTICS
    # ==========================================

    def get_statistics(self, code):

        lines = code.splitlines()

        total_lines = len(lines)

        blank_lines = sum(
            1 for line in lines
            if not line.strip()
        )

        code_lines = total_lines - blank_lines

        comments = sum(
            1
            for line in lines
            if line.strip().startswith("#")
            or line.strip().startswith("//")
            or line.strip().startswith("/*")
        )

        characters = len(code)

        return {
            "total_lines": total_lines,
            "code_lines": code_lines,
            "comments": comments,
            "characters": characters
        }


    # ==========================================
    # EXPLAIN INDIVIDUAL LINE
    # ==========================================

    def explain_line(self, line, language):

        clean = line.strip()


        if not clean:

            return None


        # Comments

        if (
            clean.startswith("#")
            or clean.startswith("//")
            or clean.startswith("/*")
        ):

            return (
                "This is a comment. It is written to help "
                "people understand the code and is not normally "
                "executed by the program."
            )


        # Python function

        if clean.startswith("def "):

            match = re.search(
                r"def\s+(\w+)",
                clean
            )

            if match:

                name = match.group(1)

                return (
                    f"This creates a function called '{name}'. "
                    "A function is a reusable group of instructions."
                )


        # Import

        if (
            clean.startswith("import ")
            or clean.startswith("from ")
        ):

            return (
                "This line imports a library or functionality "
                "so the program can use features provided by it."
            )


        # Print

        if (
            "print(" in clean
            or "console.log(" in clean
            or "System.out.println(" in clean
            or "printf(" in clean
        ):

            return (
                "This line displays information or a result "
                "to the user."
            )


        # If condition

        if clean.startswith("if "):

            return (
                "This line checks a condition. The code inside "
                "this block runs when the condition is true."
            )


        # Else

        if clean.startswith("else"):

            return (
                "This provides an alternative action when the "
                "previous condition is false."
            )


        # Elif

        if clean.startswith("elif "):

            return (
                "This checks another condition when the earlier "
                "condition was not satisfied."
            )


        # For loop

        if clean.startswith("for "):

            return (
                "This starts a loop that repeats an operation "
                "for a collection or sequence of values."
            )


        # While loop

        if clean.startswith("while "):

            return (
                "This starts a loop that continues while a "
                "condition remains true."
            )


        # Return

        if clean.startswith("return "):

            return (
                "This returns a value or result from a function."
            )


        # Class

        if (
            clean.startswith("class ")
            or "class " in clean
        ):

            return (
                "This defines a class, which is a structure "
                "used to organize related data and functions."
            )


        # Variable assignment

        if "=" in clean:

            left_side = clean.split("=")[0].strip()

            if left_side:

                return (
                    f"This line creates or updates the variable "
                    f"'{left_side}'."
                )


        # General

        return (
            f"This line performs an operation in the "
            f"{language} program."
        )


    # ==========================================
    # COMPLETE EXPLANATION
    # ==========================================

    def explain(self, code):

        if not code.strip():

            return {
                "language": "Unknown",
                "statistics": {},
                "summary": "No code was provided.",
                "steps": []
            }


        language = self.detect_language(code)

        statistics = self.get_statistics(code)

        lines = code.splitlines()

        steps = []


        for number, line in enumerate(
            lines,
            start=1
        ):

            explanation = self.explain_line(
                line,
                language
            )

            if explanation:

                steps.append({
                    "line": number,
                    "code": line,
                    "explanation": explanation
                })


        summary = (
            f"The code appears to be written in {language}. "
            f"It contains {statistics['code_lines']} lines of "
            f"actual code. The program contains instructions such "
            f"as variables, conditions, loops, functions, or output "
            f"operations depending on the code provided."
        )


        return {
            "language": language,
            "statistics": statistics,
            "summary": summary,
            "steps": steps
        }
