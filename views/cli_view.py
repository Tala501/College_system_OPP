from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt
from rich import print as rprint

class CLIView:
    def __init__(self, controller):
        self.controller = controller
        self.console = Console()

    def display_header(self):
        rprint(Panel.fit(
            "[bold white]🎓  למנהל המכללה 🎓[/bold white]", 
            border_style="bold cyan",
            subtitle="[dim sky_blue2]System V1.0[/dim sky_blue2]"
        ))

    def display_menu(self):
        self.display_header()
        rprint("\n[bold cyan][1][/bold cyan] [sky_blue2]➕  Add New Student[/sky_blue2]")
        rprint("[bold cyan][2][/bold cyan] [sky_blue2]➕  Add New Lecturer[/sky_blue2]")
        rprint("[bold cyan][3][/bold cyan] [sky_blue2]📋  Show All Students[/sky_blue2]")
        rprint("[bold cyan][4][/bold cyan] [sky_blue2]📋  Show All Lecturers[/sky_blue2]")
        rprint("[bold cyan][5][/bold cyan] [dodger_blue1]🤖  Ask AI Assistant[/dodger_blue1]")
        rprint("[bold cyan][6][/bold cyan] [bold red]🗑️   Delete Student[/bold red]")
        
        rprint("[bold cyan][0][/bold cyan] [dim white]🚪  Exit[/dim white]")
        rprint("[blue]" + "-" * 40 + "[/blue]")

    def get_safe_input(self, text):
        user_input = Prompt.ask(f"{text} [dim](type 'b' to back)[/dim]")
        if user_input.lower() == 'b':
            rprint("[yellow]↩️  Action cancelled. Returning to menu...[/yellow]")
            return None
        return user_input

    def start(self):
        while True:
            self.display_menu()
            
            choice = Prompt.ask(
                "👉 [bold white]Please select an option[/bold white] [bold cyan][1/2/3/4/5/6/0][/bold cyan]", 
                choices=["1", "2", "3", "4", "5", "6", "0"], 
                show_choices=False
            )

            if choice == '1':
                self.add_student_menu()
            elif choice == '2':
                self.add_lecturer_menu()
            elif choice == '3':
                self.show_students()
            elif choice == '4':
                self.show_lecturers()
            elif choice == '5':
                self.ask_ai_menu()
            elif choice == '6':
                self.delete_student_menu() 
            elif choice == '0':
                rprint("[bold deep_sky_blue1]Goodbye! See you soon. 👋[/bold deep_sky_blue1]")
                break

    def add_student_menu(self):
        rprint("\n[bold cyan]--- Add New Student ---[/bold cyan]")
        
        id_number = self.get_safe_input("[sky_blue2]Enter ID Number[/sky_blue2]")
        if not id_number: return

        full_name = self.get_safe_input("[sky_blue2]Enter Full Name[/sky_blue2]")
        if not full_name: return

        address = self.get_safe_input("[sky_blue2]Enter Address[/sky_blue2]")
        if not address: return

        student_id = self.get_safe_input("[sky_blue2]Enter Student ID[/sky_blue2]")
        if not student_id: return
        
        result = self.controller.create_student(id_number, full_name, address, student_id)
        
        if "Success" in result:
            rprint(f"[bold turquoise2]✅ {result}[/bold turquoise2]")
        else:
            rprint(f"[bold red]❌ {result}[/bold red]")

    def add_lecturer_menu(self):
        rprint("\n[bold cyan]--- Add New Lecturer ---[/bold cyan]")
        
        id_number = self.get_safe_input("[sky_blue2]Enter ID Number[/sky_blue2]")
        if not id_number: return

        full_name = self.get_safe_input("[sky_blue2]Enter Full Name[/sky_blue2]")
        if not full_name: return

        address = self.get_safe_input("[sky_blue2]Enter Address[/sky_blue2]")
        if not address: return

        employee_id = self.get_safe_input("[sky_blue2]Enter Employee ID[/sky_blue2]")
        if not employee_id: return

        salary_str = self.get_safe_input("[sky_blue2]Enter Salary[/sky_blue2]")
        if not salary_str: return

        try:
            salary = float(salary_str)
            result = self.controller.create_lecturer(id_number, full_name, address, employee_id, salary)
            if "Success" in result:
                rprint(f"[bold turquoise2]✅ {result}[/bold turquoise2]")
            else:
                rprint(f"[bold red]❌ {result}[/bold red]")
        except ValueError:
            rprint("[bold red]❌ Error: Salary must be a number.[/bold red]")

    def delete_student_menu(self):
        rprint("\n[bold red]--- Delete Student ---[/bold red]")
        id_number = self.get_safe_input("[sky_blue2]Enter ID Number to delete[/sky_blue2]")
        if not id_number: return

        confirm = Prompt.ask(f"[bold red]Are you sure you want to delete ID {id_number}?[/bold red]", choices=["y", "n"], default="n")
        if confirm == 'n':
            rprint("[yellow]Action cancelled.[/yellow]")
            return

        result = self.controller.delete_student(id_number)
        if "Success" in result:
            rprint(f"[bold turquoise2]✅ {result}[/bold turquoise2]")
        else:
            rprint(f"[bold red]❌ {result}[/bold red]")

    def show_students(self):
        students = self.controller.get_all_students()
        if not students:
            rprint("[dim cyan]⚠️ No students found in database.[/dim cyan]")
            return

        table = Table(title="Student List", show_header=True, header_style="bold deep_sky_blue1", border_style="blue")
        table.add_column("ID Number", style="cyan")
        table.add_column("Name", style="bold white")
        table.add_column("Address", style="sky_blue2")
        table.add_column("Student ID", style="dodger_blue2")
        table.add_column("Grades", style="dim white")

        for student in students:
            table.add_row(str(student[0]), str(student[1]), str(student[2]), str(student[3]), str(student[4]))

        self.console.print(table)
        input("\nPress Enter to return to menu...")

    def show_lecturers(self):
        lecturers = self.controller.get_all_lecturers()
        if not lecturers:
            rprint("[dim cyan]⚠️ No lecturers found in database.[/dim cyan]")
            return

        table = Table(title="Lecturer List", show_header=True, header_style="bold deep_sky_blue1", border_style="blue")
        table.add_column("ID Number", style="cyan")
        table.add_column("Name", style="bold white")
        table.add_column("Address", style="sky_blue2")
        table.add_column("Emp ID", style="dodger_blue2")
        table.add_column("Salary", justify="right", style="turquoise2")

        for lecturer in lecturers:
            table.add_row(str(lecturer[0]), str(lecturer[1]), str(lecturer[2]), str(lecturer[3]), f"${lecturer[4]}")

        self.console.print(table)
        input("\nPress Enter to return to menu...")

    def ask_ai_menu(self):
        rprint("\n[bold dodger_blue1]🤖 AI Assistant[/bold dodger_blue1]")
        question = self.get_safe_input("[sky_blue2]What would you like to ask about the data?[/sky_blue2]")
        if not question: return
        
        with self.console.status("[bold cyan]Thinking... (Asking Llama3)[/bold cyan]", spinner="dots", spinner_style="blue"):
            answer = self.controller.ask_ai_assistant(question)
        
        rprint(Panel(answer, title="[bold cyan]AI Answer[/bold cyan]", border_style="dodger_blue1"))
        input("\nPress Enter to return to menu...")