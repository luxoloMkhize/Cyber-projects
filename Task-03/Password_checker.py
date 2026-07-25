import re
import getpass

def check_password_strength(password):
    score = 0
    feedback = []
    
    if len(password) >= 12:
        score += 2
        feedback.append("✅ Excellent length (12+ characters)")
    elif len(password) >= 8:
        score += 1
        feedback.append("✅ Good length (8-11 characters)")
    elif len(password) >= 6:
        score += 0
        feedback.append("⚠️ Minimum length met (6-7 characters)")
    else:
        feedback.append("❌ Too short (minimum 6 characters required)")
    
    if re.search(r'[A-Z]', password):
        score += 1
        feedback.append("✅ Contains uppercase letters")
    else:
        feedback.append("❌ Missing uppercase letters")
    
    if re.search(r'[a-z]', password):
        score += 1
        feedback.append("✅ Contains lowercase letters")
    else:
        feedback.append("❌ Missing lowercase letters")
    
    if re.search(r'[0-9]', password):
        score += 1
        feedback.append("✅ Contains numbers")
    else:
        feedback.append("❌ Missing numbers")
    
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        score += 1
        feedback.append("✅ Contains special characters")
    else:
        feedback.append("❌ Missing special characters")
    
    common_patterns = ['123', 'abc', 'password', 'qwerty', 'admin', 'letmein']
    password_lower = password.lower()
    
    pattern_found = False
    for pattern in common_patterns:
        if pattern in password_lower:
            pattern_found = True
            feedback.append(f"❌ Contains common pattern: '{pattern}'")
            break
    
    if pattern_found:
        score -= 1
    else:
        feedback.append("✅ No common patterns detected")
    
    if score >= 7:
        strength = "VERY STRONG 🔒🔒"
        color = "🟢"
    elif score >= 5:
        strength = "STRONG 🔒"
        color = "🔵"
    elif score >= 3:
        strength = "MODERATE ⚠️"
        color = "🟡"
    elif score >= 1:
        strength = "WEAK ⚠️"
        color = "🟠"
    else:
        strength = "VERY WEAK ❌"
        color = "🔴"
    
    return {
        'score': score,
        'max_score': 7,
        'strength': strength,
        'color': color,
        'feedback': feedback
    }

def print_results(result):
    print("\n" + "=" * 60)
    print("PASSWORD STRENGTH ASSESSMENT")
    print("=" * 60)
    
    print(f"\nStrength: {result['color']} {result['strength']}")
    print(f"Score: {result['score']}/{result['max_score']}")
    
    print("\n" + "-" * 60)
    print("DETAILED FEEDBACK")
    print("-" * 60)
    
    for item in result['feedback']:
        print(f"  {item}")
    
    print("\n" + "=" * 60)
    
    if result['score'] < 5:
        print("RECOMMENDATIONS:")
        if result['score'] < 3:
            print("• Use at least 8 characters (12+ is best)")
            print("• Mix uppercase and lowercase letters")
            print("• Include numbers and special characters")
            print("• Avoid common words like 'password' or '123'")
        else:
            print("• Your password is okay but could be stronger")
            print("• Consider adding more characters or special symbols")
    else:
        print("✓ Your password meets security standards!")
        print("• Remember to keep it safe and not reuse it elsewhere")

def main():
    print("=" * 60)
    print("🔐 PASSWORD COMPLEXITY CHECKER")
    print("=" * 60)
    print("\nThis tool evaluates password strength based on:")
    print("• Length • Uppercase • Lowercase • Numbers • Special chars • Common patterns")
    
    while True:
        print("\n" + "-" * 60)
        print("Options:")
        print("1. Check a password")
        print("2. View password tips")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            hide = input("Hide password while typing? (y/n): ").strip().lower()
            
            if hide == 'y':
                try:
                    password = getpass.getpass("Enter password: ")
                except:
                    password = input("Enter password: ")
            else:
                password = input("Enter password: ")
            
            if len(password) == 0:
                print("❌ Password cannot be empty!")
                continue
            
            result = check_password_strength(password)
            print_results(result)
            
        elif choice == '2':
            print("\n" + "=" * 60)
            print("PASSWORD TIPS")
            print("=" * 60)
            print("\n✅ DO:")
            print("  • Use at least 12 characters")
            print("  • Mix uppercase and lowercase")
            print("  • Include numbers (0-9)")
            print("  • Add special characters (!@#$% etc.)")
            print("  • Use passphrases (multiple words)")
            
            print("\n❌ DON'T:")
            print("  • Use common words (password, admin)")
            print("  • Use sequential patterns (123, abc)")
            print("  • Use personal info (name, birthday)")
            print("  • Repeat characters (aaa, 111)")
            
            print("\n💡 GOOD EXAMPLES:")
            print("  • 'MyD0g!Loves#Tennis'")
            print("  • 'C0ffee&Ch0c0late$'")
            print("  • 'Sunset-Beach-2024!'")
            
        elif choice == '3':
            print("\n👋 Stay secure! Goodbye!")
            break
        
        else:
            print("❌ Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()