from controllers.main_controller import MainController
from views.cli_view import CLIView

def main():
    controller = MainController()
    
    view = CLIView(controller)
    
    view.start()

if __name__ == "__main__":
    main()