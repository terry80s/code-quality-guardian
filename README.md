# Code Quality Guardian 🛡️

[![SkillsMP](https://img.shields.io/badge/SkillsMP-v1.0.0-blue)](https://skillsmp.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Coverage](https://img.shields.io/badge/Coverage-92%25-brightgreen)](https://codecov.io)

An intelligent Claude Agent Skill that automatically analyzes code quality, collaborates on improvement strategies, generates missing tests, and validates improvements through comprehensive testing.

## 🚀 Quick Start

```bash
git clone https://github.com/terry80s/code-quality-guardian.git
cd code-quality-guardian
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python scripts/demo.py
```

## ✨ Features

### 🔍 Dual-Dimension Analysis
- **White-box Testing**: Code coverage analysis (line, branch, function)
- **Black-box Testing**: Requirement traceability verification
- **Multi-language Support**: Python, JavaScript, TypeScript, Java, Go, C#

### 🤝 Interactive Collaboration
- Smart gap identification and prioritization
- Collaborative strategy selection with pros/cons analysis
- Risk-based approach to test generation

### 🤖 Automated Test Generation
- Generates missing test cases automatically
- Creates requirement-linked tests for traceability
- Follows industry best practices and coding standards

### 📊 Comprehensive Reporting
- Before/after coverage metrics
- Detailed quality improvement summaries
- HTML reports with actionable insights

## 📋 Requirements

- Python 3.8 or higher
- Git
- Supported project with existing tests

## 🛠️ Installation

### As Claude Agent Skill

1. Download this skill from [SkillsMP](https://skillsmp.com/skills/code-quality-guardian)
2. Extract to your Claude skills directory
3. Start using with: `"Analyze code quality for this project"`

### As Standalone Tool

```bash
git clone https://github.com/terry80s/code-quality-guardian.git
cd code-quality-guardian
pip install -r requirements.txt
```

## 📖 Usage Guide

### Basic Workflow

1. **Detection Phase**
   ```
   User: Analyze code quality for my Python project
   ```

2. **Interactive Diagnosis**
   - Automatic coverage analysis
   - Requirement traceability check
   - Gap identification and prioritization

3. **Strategy Selection**
   - Choose from comprehensive, quick, or risk-based approaches
   - Review pros/cons for each strategy

4. **Automated Fixing**
   - Generate missing tests
   - Run validation tests
   - Verify improvements

5. **Reporting**
   - Detailed before/after metrics
   - Actionable improvement recommendations

### Configuration

Create `.quality-guardian.json` in your project root:

```json
{
  "coverage": {
    "thresholds": {
      "line": 80,
      "branch": 75,
      "function": 90
    }
  },
  "requirements": {
    "source": "docs/requirements.md",
    "tagFormat": "@req\\(\"([A-Z]+-\\d+)\"\\)"
  },
  "autoFix": {
    "maxTestsPerFile": 10,
    "generateMocks": true
  }
}
```

## 🎯 Demo

Run the interactive demo to see the skill in action:

```bash
python scripts/demo.py
```
<img width="741" height="602" alt="Screenshot 2026-01-25 at 10 57 05" src="https://github.com/user-attachments/assets/43465b71-09a0-4f73-999a-999dd780994c" />

The demo showcases:
- Real-world todo API with quality gaps
- Interactive user collaboration
- Automated test generation
- Comprehensive reporting

## 📊 Supported Languages

| Language | Coverage Tool | Test Framework | Status |
|----------|--------------|----------------|--------|
| Python | pytest-cov | pytest | ✅ Full Support |
| JavaScript | Istanbul/c8 | Jest/Mocha | ✅ Full Support |
| TypeScript | Istanbul | Jest/Vitest | ✅ Full Support |
| Java | JaCoCo | JUnit | ✅ Full Support |
| Go | go test | testing | 🚧 In Progress |
| C# | Coverlet | xUnit/NUnit | 🚧 In Progress |

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 Changelog

### v1.0.0 (2025-01-22)
- Initial release
- Support for Python, JavaScript, TypeScript, Java
- Interactive workflow with user collaboration
- Comprehensive demo project
- Full documentation and examples

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [SkillsMP](https://skillsmp.com) for the agent skills platform
- The open-source testing community for excellent tools
- Claude AI for intelligent automation capabilities

## 📞 Support

- 📧 Email: chenrukun80s@gmail.com
- 🐛 Issues: [GitHub Issues](https://github.com/terry80s/code-quality-guardian/issues)
- 💬 Discussions: [GitHub Discussions](https://github.com/terry80s/code-quality-guardian/discussions)

---

⭐ If this skill helps you improve your code quality, please give it a star on GitHub!
