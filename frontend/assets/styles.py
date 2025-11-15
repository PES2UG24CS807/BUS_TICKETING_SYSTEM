class Styles:
    # Color scheme
    PRIMARY = '#007bff'
    SECONDARY = '#6c757d'
    SUCCESS = '#28a745'
    DANGER = '#dc3545'
    WARNING = '#ffc107'
    INFO = '#17a2b8'
    LIGHT = '#f8f9fa'
    DARK = '#343a40'
    
    # Fonts
    FONT_FAMILY = 'Arial'
    HEADING_FONT = ('Arial', 24, 'bold')
    SUBHEADING_FONT = ('Arial', 16, 'bold')
    NORMAL_FONT = ('Arial', 11)
    
    @staticmethod
    def configure_styles():
        import tkinter.ttk as ttk
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure styles
        style.configure('Modern.TFrame', background=Styles.LIGHT)
        style.configure('Card.TFrame', background='white', relief='raised', borderwidth=1)
        style.configure('Modern.TNotebook', background=Styles.LIGHT)
        style.configure('Modern.TNotebook.Tab', font=('Arial', 10, 'bold'), padding=[15, 5])
        
        # Button styles
        style.configure('Primary.TButton', background=Styles.PRIMARY, foreground='white', font=('Arial', 10, 'bold'))
        style.configure('Success.TButton', background=Styles.SUCCESS, foreground='white', font=('Arial', 10, 'bold'))
        style.configure('Danger.TButton', background=Styles.DANGER, foreground='white', font=('Arial', 10, 'bold'))
        style.configure('Warning.TButton', background=Styles.WARNING, foreground='black', font=('Arial', 10, 'bold'))
        
        return style