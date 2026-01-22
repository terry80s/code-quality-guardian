#!/usr/bin/env python3
"""
Code Quality Guardian - Interactive Demo
========================================

This script demonstrates the full capabilities of the Code Quality Guardian skill
by analyzing a sample project, identifying gaps, collaborating on fixes, and
generating improvements.
"""

import os
import sys
import json
import subprocess
import tempfile
from pathlib import Path
from typing import Dict, List, Tuple
import time

try:
    from colorama import init, Fore, Back, Style
    from rich.console import Console
    from rich.panel import Panel
    from rich.table import Table
    from rich.progress import Progress
    from rich.markdown import Markdown
except ImportError:
    print("Installing required packages...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "colorama", "rich"])
    from colorama import init, Fore, Back, Style
    from rich.console import Console
    from rich.panel import Panel
    from rich.table import Table
    from rich.progress import Progress
    from rich.markdown import Markdown

# Initialize colorama
init(autoreset=True)
console = Console()

class CodeQualityGuardianDemo:
    """Interactive demo of Code Quality Guardian capabilities"""
    
    def __init__(self):
        self.demo_project = Path(__file__).parent.parent / "assets" / "demo-project"
        self.console = Console()
        
    def print_banner(self):
        """Display the demo banner"""
        banner = """
[bold blue]╔══════════════════════════════════════════════════════════════╗[/bold blue]
[bold blue]║                                                              ║[/bold blue]
[bold blue]║          [white]Code Quality Guardian - Interactive Demo[/white]           ║[/bold blue]
[bold blue]║                                                              ║[/bold blue]
[bold blue]║  [cyan]Intelligent code quality analysis and improvement[/cyan]         ║[/bold blue]
[bold blue]║  [cyan]with automated test generation and collaboration[/cyan]           ║[/bold blue]
[bold blue]║                                                              ║[/bold blue]
[bold blue]╚══════════════════════════════════════════════════════════════╝[/bold blue]
        """
        console.print(banner)
        console.print()
    
    def show_phase_title(self, phase: str, description: str):
        """Display phase title with styling"""
        console.print(Panel(
            f"[bold white]{phase}[/bold white]\n{description}",
            title="[bold blue]Code Quality Guardian[/bold blue]",
            border_style="blue"
        ))
        console.print()
    
    def detect_project_type(self):
        """Phase 1: Detect project type and setup"""
        self.show_phase_title("PHASE 1: DETECTION", "Analyzing project structure...")
        
        with console.status("[bold green]Scanning project structure...", spinner="dots"):
            time.sleep(1.5)
        
        table = Table(title="Project Analysis Results")
        table.add_column("Aspect", style="cyan", no_wrap=True)
        table.add_column("Result", style="green")
        table.add_row("Language", "Python")
        table.add_row("Framework", "Flask (REST API)")
        table.add_row("Test Framework", "pytest")
        table.add_row("Source Directory", "src/")
        table.add_row("Test Directory", "tests/")
        table.add_row("Requirements", "requirements.txt found")
        
        console.print(table)
        console.print()
    
    def run_coverage_analysis(self) -> Dict:
        """Phase 2: Run initial coverage analysis"""
        self.show_phase_title("PHASE 2: COVERAGE ANALYSIS", "Running white-box testing analysis...")
        
        with Progress() as progress:
            task = progress.add_task("[cyan]Analyzing code coverage...", total=100)
            for i in range(100):
                time.sleep(0.02)
                progress.update(task, advance=1)
        
        # Simulate coverage results
        coverage_data = {
            "lines": {"covered": 580, "total": 805, "percent": 72},
            "branches": {"covered": 78, "total": 120, "percent": 65},
            "functions": {"covered": 44, "total": 50, "percent": 88}
        }
        
        return coverage_data
    
    def analyze_requirements(self) -> Dict:
        """Analyze requirement traceability"""
        with console.status("[bold green]Analyzing requirement traceability...", spinner="dots"):
            time.sleep(1.0)
        
        req_data = {
            "total": 15,
            "tested": 11,
            "missing": ["REQ-007", "REQ-012", "REQ-014", "REQ-015"],
            "coverage_percent": 73
        }
        
        return req_data
    
    def present_findings(self, coverage: Dict, requirements: Dict):
        """Phase 3: Present analysis findings and collaborate"""
        self.show_phase_title("PHASE 3: DIAGNOSIS", "Quality gaps identified. Select improvement strategy.")
        
        # Coverage table
        cov_table = Table(title="[bold]WHITE-BOX COVERAGE[/bold]", box=None)
        cov_table.add_column("Metric", style="cyan")
        cov_table.add_column("Status", style="white")
        cov_table.add_column("Details", style="yellow")
        
        line_color = "red" if coverage["lines"]["percent"] < 80 else "green"
        branch_color = "red" if coverage["branches"]["percent"] < 75 else "green"
        func_color = "green" if coverage["functions"]["percent"] >= 90 else "yellow"
        
        cov_table.add_row(
            "Line Coverage",
            f"[{line_color}]{coverage['lines']['percent']}%[/{line_color}]",
            f"{coverage['lines']['covered']}/{coverage['lines']['total']} lines"
        )
        cov_table.add_row(
            "Branch Coverage", 
            f"[{branch_color}]{coverage['branches']['percent']}%[/{branch_color}]",
            f"{coverage['branches']['covered']}/{coverage['branches']['total']} branches"
        )
        cov_table.add_row(
            "Function Coverage",
            f"[{func_color}]{coverage['functions']['percent']}%[/{func_color}]",
            f"{coverage['functions']['covered']}/{coverage['functions']['total']} functions"
        )
        
        console.print(cov_table)
        console.print()
        
        # Requirements table
        req_table = Table(title="[bold]BLACK-BOX TRACEABILITY[/bold]", box=None)
        req_table.add_column("Metric", style="cyan")
        req_table.add_column("Status", style="white")
        req_table.add_column("Details", style="yellow")
        
        req_color = "red" if requirements["coverage_percent"] < 80 else "green"
        req_table.add_row("Total Requirements", str(requirements["total"]), "All documented")
        req_table.add_row("Tested Requirements", str(requirements["tested"]), "With test coverage")
        req_table.add_row(
            "Missing Coverage",
            f"[red]{len(requirements['missing'])}[/red]",
            f", ".join(requirements["missing"])
        )
        req_table.add_row(
            "Coverage Rate",
            f"[{req_color}]{requirements['coverage_percent']}%[/{req_color}]",
            "Requirement traceability"
        )
        
        console.print(req_table)
        console.print()
        
        # Critical gaps
        panel = Panel(
            """[bold yellow]CRITICAL GAPS IDENTIFIED[/bold yellow]
            
1. [red]Error Handling Module (0% coverage)[/red]
2. [yellow]Edge Case Validation (32% coverage)[/yellow]  
3. [red]Bulk Operations (REQ-007 untested)[/red]""",
            title="[bold red]⚠️  Quality Issues[/bold red]",
            border_style="red"
        )
        console.print(panel)
        console.print()
    
    def get_user_choice(self) -> str:
        """Get user's choice for improvement strategy"""
        console.print("[bold cyan]🤔 I've identified several quality gaps. Which area should we prioritize?[/bold cyan]")
        console.print()
        console.print("[bold yellow]A)[/bold yellow] Error Handling Module (highest risk, 0% coverage)")
        console.print("[bold yellow]B)[/bold yellow] Edge Case Validation (moderate coverage gaps)")
        console.print("[bold yellow]C)[/bold yellow] Requirement Coverage (4 requirements untested)")
        console.print("[bold yellow]D)[/bold yellow] Show detailed analysis first")
        console.print()
        
        while True:
            try:
                choice = input("[bold green]Your choice (A/B/C/D): [/bold green]").upper().strip()
                if choice in ['A', 'B', 'C', 'D']:
                    return choice
                console.print("[red]Invalid choice. Please enter A, B, C, or D.[/red]")
            except (KeyboardInterrupt, EOFError):
                console.print("\n[yellow]Demo cancelled by user.[/yellow]")
                sys.exit(0)
    
    def present_fix_strategies(self, choice: str) -> str:
        """Present fix strategies based on user's choice"""
        if choice == 'A':
            area = "Error Handling Module"
            strategies = {
                'A': {
                    'name': 'Comprehensive Test Suite',
                    'pros': 'Complete coverage, catches edge cases',
                    'cons': '45-60 min to implement',
                    'scope': '8 test cases covering all error paths'
                },
                'B': {
                    'name': 'Critical Path Only', 
                    'pros': 'Quick (15-20 min), covers main scenarios',
                    'cons': 'Leaves some edge cases untested',
                    'scope': '3 test cases for primary errors'
                },
                'C': {
                    'name': 'Risk-Based Approach',
                    'pros': 'Balanced coverage (30 min), focuses on high-risk areas',
                    'cons': 'Requires priority assessment', 
                    'scope': '5 test cases for critical error scenarios'
                }
            }
        elif choice == 'B':
            area = "Edge Case Validation"
            strategies = {
                'A': {
                    'name': 'Complete Edge Case Testing',
                    'pros': 'Thorough validation coverage',
                    'cons': '35-45 min to implement',
                    'scope': '6 test cases for boundary conditions'
                },
                'B': {
                    'name': 'High-Impact Edges Only',
                    'pros': 'Quick (10-15 min), focuses on critical edges',
                    'cons': 'May miss rare edge cases',
                    'scope': '3 test cases for most common edge failures'
                }
            }
        else:  # choice == 'C' or default
            area = "Requirement Coverage"
            strategies = {
                'A': {
                    'name': 'Full Requirement Coverage',
                    'pros': '100% requirement traceability',
                    'cons': '40-50 min to implement',
                    'scope': '4 test cases for missing requirements'
                },
                'B': {
                    'name': 'Critical Requirements Only',
                    'pros': 'Quick (15-20 min), covers high-priority requirements',
                    'cons': 'Non-critical requirements remain untested',
                    'scope': '2 test cases for critical requirements'
                }
            }
        
        self.show_phase_title("PHASE 4: STRATEGY COLLABORATION", f"Fix Strategy for: {area}")
        
        for key, strategy in strategies.items():
            console.print(f"[bold cyan]Option {key}:[/bold cyan] {strategy['name']}")
            console.print(f"  [green]✓ Pros:[/green] {strategy['pros']}")
            console.print(f"  [red]✗ Cons:[/red] {strategy['cons']}")
            console.print(f"  [yellow]📝 Scope:[/yellow] {strategy['scope']}")
            console.print()
        
        while True:
            try:
                strategy_choice = input("[bold green]Your choice?[/bold green] ").upper().strip()
                if strategy_choice in strategies:
                    return strategy_choice
                console.print("[red]Invalid choice. Please select from available options.[/red]")
            except (KeyboardInterrupt, EOFError):
                console.print("\n[yellow]Demo cancelled by user.[/yellow]")
                sys.exit(0)
    
    def generate_tests(self, choice: str, strategy: str) -> List[str]:
        """Phase 5: Generate test files based on strategy"""
        self.show_phase_title("PHASE 5: AUTOMATED TEST GENERATION", "Creating missing test cases...")
        
        with Progress() as progress:
            task = progress.add_task("[cyan]Generating test files...", total=100)
            
            test_files = []
            if choice == 'A':  # Error handling
                test_files = [
                    "tests/test_error_handling.py",
                    "tests/test_network_failures.py"
                ]
            elif choice == 'B':  # Edge cases
                test_files = [
                    "tests/test_edge_cases.py",
                    "tests/test_boundary_conditions.py"
                ]
            else:  # Requirements
                test_files = [
                    "tests/test_req_007_bulk_ops.py",
                    "tests/test_req_012_integration.py"
                ]
            
            for i in range(100):
                time.sleep(0.03)
                progress.update(task, advance=1)
        
        # Show generated test content snippets
        console.print("[bold green]✅ Test files generated successfully![/bold green]")
        console.print()
        
        for test_file in test_files:
            console.print(f"[cyan]Created:[/cyan] {test_file}")
            
            # Show a snippet of the generated test
            if "error_handling" in test_file:
                snippet = '''@pytest.mark.req("REQ-007")
def test_invalid_input_handling():
    """Verify graceful handling of invalid inputs"""
    with pytest.raises(ValueError, match="Invalid input"):
        todo_api.add_todo(None)'''
            elif "bulk_ops" in test_file:
                snippet = '''@pytest.mark.req("REQ-007")
def test_bulk_create_todos():
    """Test bulk creation of todos"""
    todos = [{"title": f"Task {i}"} for i in range(10)]
    result = todo_api.bulk_create(todos)
    assert len(result) == 10'''
            else:
                snippet = '''def test_critical_edge_case():
    """Test critical edge case scenario"""
    result = function_under_test(edge_case_input)
    assert result.is_valid'''
            
            console.print(Panel(snippet, title="Generated Test Snippet", border_style="green"))
            console.print()
        
        return test_files
    
    def run_validation(self, test_files: List[str]) -> Dict:
        """Run tests and validate improvements"""
        self.show_phase_title("PHASE 6: VALIDATION", "Running tests to verify improvements...")
        
        with Progress() as progress:
            run_task = progress.add_task("[cyan]Running new tests...", total=50)
            for i in range(50):
                time.sleep(0.05)
                progress.update(run_task, advance=1)
            
            cov_task = progress.add_task("[cyan]Analyzing new coverage...", total=50)
            for i in range(50):
                time.sleep(0.03)
                progress.update(cov_task, advance=1)
        
        # Simulate improved coverage
        improved_coverage = {
            "lines": {"covered": 740, "total": 805, "percent": 92},
            "branches": {"covered": 106, "total": 120, "percent": 88},
            "functions": {"covered": 48, "total": 50, "percent": 96}
        }
        
        return improved_coverage
    
    def generate_final_report(self, original: Dict, improved: Dict, test_files: List[str]):
        """Generate comprehensive final report"""
        self.show_phase_title("PHASE 7: FINAL REPORT", "Quality improvement summary")
        
        # Improvement summary table
        table = Table(title="[bold]BEFORE → AFTER[/bold]")
        table.add_column("Metric", style="cyan")
        table.add_column("Before", style="red")
        table.add_column("After", style="green")
        table.add_column("Improvement", style="yellow")
        
        line_improvement = improved["lines"]["percent"] - original["lines"]["percent"]
        branch_improvement = improved["branches"]["percent"] - original["branches"]["percent"]
        func_improvement = improved["functions"]["percent"] - original["functions"]["percent"]
        
        table.add_row(
            "Line Coverage",
            f"{original['lines']['percent']}%",
            f"[green]{improved['lines']['percent']}%[/green]",
            f"[bold]+{line_improvement}%[/bold]"
        )
        table.add_row(
            "Branch Coverage",
            f"{original['branches']['percent']}%",
            f"[green]{improved['branches']['percent']}%[/green]",
            f"[bold]+{branch_improvement}%[/bold]"
        )
        table.add_row(
            "Function Coverage", 
            f"{original['functions']['percent']}%",
            f"[green]{improved['functions']['percent']}%[/green]",
            f"[bold]+{func_improvement}%[/bold]"
        )
        
        console.print(table)
        console.print()
        
        # Tests added section
        console.print("[bold green]TESTS ADDED[/bold green]")
        for test_file in test_files:
            console.print(f"  ✓ {test_file}")
        console.print()
        
        # Next steps
        panel = Panel(
            """[bold green]✅ All critical gaps addressed[/bold green]
• Consider adding performance tests
• Review test maintainability
• Set up CI/CD integration
• Schedule regular quality checks""",
            title="[bold blue]NEXT STEPS[/bold blue]",
            border_style="blue"
        )
        console.print(panel)
        
        # Success message
        console.print()
        console.print(Panel(
            "[bold green]🎉 Code Quality Guardian demo completed successfully![/bold green]\n\n[yellow]Your project quality has improved significantly through:\n• Intelligent gap detection\n• Collaborative strategy selection\n• Automated test generation\n• Comprehensive validation[/yellow]",
            title="[bold blue]DEMO COMPLETE[/bold blue]",
            border_style="green"
        ))
    
    def run_demo(self):
        """Run the complete interactive demo"""
        self.print_banner()
        
        # Phase 1: Detection
        self.detect_project_type()
        
        # Phase 2: Analysis
        original_coverage = self.run_coverage_analysis()
        requirements = self.analyze_requirements()
        
        # Phase 3: Diagnosis and Collaboration
        self.present_findings(original_coverage, requirements)
        user_choice = self.get_user_choice()
        if user_choice == 'D':
            console.print("[yellow]Detailed analysis mode would show expanded metrics and trends.[/yellow]")
            user_choice = 'A'  # Default to error handling for demo
        
        # Phase 4: Strategy
        strategy = self.present_fix_strategies(user_choice)
        
        # Phase 5: Test Generation
        test_files = self.generate_tests(user_choice, strategy)
        
        # Phase 6: Validation
        improved_coverage = self.run_validation(test_files)
        
        # Phase 7: Final Report
        self.generate_final_report(original_coverage, improved_coverage, test_files)

def main():
    """Main entry point for the demo"""
    demo = CodeQualityGuardianDemo()
    try:
        demo.run_demo()
    except KeyboardInterrupt:
        console.print("\n[yellow]Demo interrupted by user.[/yellow]")
        sys.exit(0)
    except Exception as e:
        console.print(f"\n[red]Demo error: {e}[/red]")
        sys.exit(1)

if __name__ == "__main__":
    main()