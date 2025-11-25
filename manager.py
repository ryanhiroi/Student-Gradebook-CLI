def find_course(data, code):
    for index, course in enumerate(data):
        if course['code'] == code:
            return index
    return -1

def calculate_gpa(data, semester=None):
    total_points = 0
    total_credits = 0
    
    for course in data:
        if semester and course['semester'] != semester:
            continue
            
        credits = course['credits']
        score = course['score']
        
        total_points += score * credits
        total_credits += credits
        
    if total_credits == 0:
        return 0.0
    
    return round(total_points / total_credits, 2)

def display_courses(data):
    print("\n" + "="*65)
    print(f"{'Ma MH':<10} {'Ten Mon Hoc':<20} {'TC':<5} {'Hoc Ky':<10} {'Diem':<5}")
    print("-" * 65)
    for course in data:
        print(f"{course['code']:<10} {course['name']:<20} {course['credits']:<5} {course['semester']:<10} {course['score']:<5}")
    print("="*65 + "\n")