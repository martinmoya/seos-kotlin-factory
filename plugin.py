"""
SEOS Kotlin Factory Plugin.
Generates Kotlin code for Android/JVM and writes it to disk.
"""
import re
from pathlib import Path
from agents.base_agent import BaseAgent

class KotlinFactoryAgent(BaseAgent):
    description = "Kotlin Factory (Android/JVM). Usage: /kotlin <description>"

    def execute(self, argument: str) -> str:
        if not argument.strip():
            return "Usage: /kotlin <description>"

        prompt = (
            f"Generate modern Kotlin code. Requirement: {argument}. "
            "Use idiomatic Kotlin, null safety, coroutines if needed, and comments. "
            "Return ONLY the raw code inside a markdown block."
        )
        response = self.context.llm.generate(prompt)

        project = self.context.project
        if project and "```" in response:
            code_parts = response.split("```")
            if len(code_parts) >= 3:
                code_block = code_parts[1]
                if "\n" in code_block:
                    first_line = code_block.split("\n", 1)[0].strip()
                    if first_line in ["kotlin", "kt"]:
                        code = code_block.split("\n", 1)[1]
                    else:
                        code = code_block
                else:
                    code = code_block
                
                # Extraer nombre de class o fun
                match = re.search(r"class\s+([A-Za-z0-9_]+)|fun\s+([a-zA-Z0-9_]+)|data\s+class\s+([A-Za-z0-9_]+)", code)
                name = match.group(1) or match.group(2) or match.group(3) if match else "MainKt"
                filename = f"{name}.kt"
                
                target_dir = Path(project.root) / "kotlin_project"
                target_dir.mkdir(parents=True, exist_ok=True)
                filepath = target_dir / filename
                filepath.write_text(code.strip() + "\n", encoding="utf-8")
                
                self.context.audit_service.log_action("CREATE", filepath)
                self.context.metrics_service.add_file_created()
                return f"✅ Autonomous Execution Complete. File written to disk:\nkotlin_project/{filename}"
        return response

def register_plugin(agent_manager, context):
    agent_manager.register("kotlin", KotlinFactoryAgent(context))
