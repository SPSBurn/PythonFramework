from core.console.base_command import BaseCommand
from app.Models.user import Users
from config.database import SessionLocal

class TestmodalCommand(BaseCommand):
    def __init__(self):
        super().__init__("testModal", "Create new user interactively")
    
    def handle(self, *args):
        db = SessionLocal()
        
        try:
            # Get user input
            name = input("Enter name: ")
            email = input("Enter email: ")
            password = input("Enter password: ")
            phone = input("Enter phone (optional): ") or None
            age = input("Enter age (optional): ")
            age = int(age) if age else None
            is_active = input("Is active? (y/n): ").lower() == 'y'
            
            # Create user
            user = Users(
                name=name,
                email=email,
                password=password,
                phone=phone,
                age=age,
                is_active=is_active
            )
            
            db.add(user)
            db.commit()
            db.refresh(user)
            
            print("\033[92m✓ User created successfully!\033[0m")
            
            # Show last record
            last_user = db.query(Users).order_by(Users.id.desc()).first()
            
            print("\n\033[94mLast user record:\033[0m")
            print(f"┌─────┬─────────────┬─────────────────────┬─────────┬─────┬───────────┬─────────────────────┐")
            print(f"│ ID  │ Name        │ Email               │ Phone   │ Age │ Active    │ Created At          │")
            print(f"├─────┼─────────────┼─────────────────────┼─────────┼─────┼───────────┼─────────────────────┤")
            print(f"│ {last_user.id:<3} │ {last_user.name:<11} │ {last_user.email:<19} │ {(last_user.phone or ''):<7} │ {(last_user.age or ''):<3} │ {('Yes' if last_user.is_active else 'No'):<9} │ {last_user.created_at.strftime('%Y-%m-%d %H:%M:%S'):<19} │")
            print(f"└─────┴─────────────┴─────────────────────┴─────────┴─────┴───────────┴─────────────────────┘")
            
        except Exception as e:
            db.rollback()
            print(f"\033[91m✗ Error creating user: {e}\033[0m")
        finally:
            db.close()
