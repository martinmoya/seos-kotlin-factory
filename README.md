# SEOS Kotlin Factory Plugin

A SEOS plugin that acts as your autonomous Android/JVM Developer. It generates modern Kotlin code for Android apps and backend systems, writing it directly to your disk.

## 🚀 Features

- **Autonomous Execution:** Generates Kotlin code based on your description and writes it directly to disk. No copy-pasting required.
- **Smart File Naming:** Automatically parses the generated code to find `class xxx`, `data class xxx`, or `fun xxx` and uses that name for the file (e.g., `UserRepository.kt`).
- **Idiomatic Kotlin:** Instructs the LLM to use null safety, coroutines, and Kotlin standard library features.
- **Project Structure:** Automatically creates a `kotlin_project/` directory in your active workspace.
- **Audit & Metrics:** Integrates natively with SEOS's `AuditService` and `MetricsService` to track file creation.

## 📦 Installation

Inside your SEOS console, run:

```text
/install https://github.com/martinmoya/seos-kotlin-factory.git
```

## 💻 Usage

Use the `/kotlin` command followed by a description of what you need.

### Syntax

```text
/kotlin <description>
```

## 📝 Examples

### 1. Generate a Data Class

```text
/kotlin A data class for a Product with id, name, and price, including a method to apply discount
```

**Result:** Creates `kotlin_project/Product.kt`.

### 2. Generate a ViewModel

```text
/kotlin An Android ViewModel that fetches a list of users from a repository using Kotlin Coroutines
```

**Result:** Creates `kotlin_project/UserViewModel.kt`.

## ⚙️ How It Works

1. The agent receives your command and constructs a prompt asking for modern Kotlin code.
2. The LLM generates the code inside a Markdown block.
3. The agent extracts the code and uses a regular expression to find `class`, `data class`, or `fun` definitions.
4. It saves the file in `kotlin_project/` with the `.kt` extension.
5. SEOS logs the action to the immutable audit trail.

## 🔧 Requirements

- SEOS v3.0.0 or higher.
- An active LLM provider configured in SEOS (LM Studio, Ollama, OpenAI, etc.).
