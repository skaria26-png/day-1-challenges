#!/usr/bin/env python3
"""
Challenge 5: How many days have you lived?
A program to calculate how many days and seconds you've lived for.
"""

from datetime import datetime, date
import sys

def calculate_days_lived(birth_date):
    """
    Calculate the number of days and seconds lived since birth date.
    
    Args:
        birth_date (date): The date of birth
        
    Returns:
        tuple: (days_lived, seconds_lived)
    """
    today = date.today()
    
    # Calculate the difference in days
    days_lived = (today - birth_date).days
    
    # Calculate the difference in seconds
    # Convert days to seconds (1 day = 24 * 60 * 60 = 86400 seconds)
    seconds_lived = days_lived * 24 * 60 * 60
    
    return days_lived, seconds_lived

def get_birth_date():
    """
    Get birth date from user input.
    
    Returns:
        date: The birth date entered by the user
    """
    while True:
        try:
            print("Enter your date of birth (YYYY-MM-DD format):")
            date_input = input("> ")
            
            # Parse the date string
            birth_date = datetime.strptime(date_input, "%Y-%m-%d").date()
            
            # Check if birth date is not in the future
            if birth_date > date.today():
                print("Error: Birth date cannot be in the future. Please try again.")
                continue
                
            return birth_date
            
        except ValueError:
            print("Error: Invalid date format. Please use YYYY-MM-DD format (e.g., 1990-05-15)")
        except KeyboardInterrupt:
            print("\nProgram interrupted by user.")
            sys.exit(0)

def main():
    """
    Main function to run the days lived calculator.
    """
    print("=" * 50)
    print("Challenge 5: How many days have you lived?")
    print("=" * 50)
    print()
    
    # Get today's date
    today = date.today()
    print(f"Today's date: {today.strftime('%A, %B %d, %Y')}")
    print()
    
    # Get birth date from user
    birth_date = get_birth_date()
    
    # Calculate days and seconds lived
    days_lived, seconds_lived = calculate_days_lived(birth_date)
    
    # Display results
    print()
    print("=" * 50)
    print("RESULTS")
    print("=" * 50)
    print(f"Birth date: {birth_date.strftime('%A, %B %d, %Y')}")
    print(f"Today's date: {today.strftime('%A, %B %d, %Y')}")
    print()
    print(f"You have lived for: {days_lived:,} days")
    print(f"You have lived for: {seconds_lived:,} seconds")
    print()
    
    # Additional fun facts
    years = days_lived / 365.25  # Account for leap years
    print(f"Fun facts:")
    print(f"- That's approximately {years:.1f} years")
    print(f"- That's {days_lived // 7:,} weeks")
    print(f"- That's {days_lived * 24:,} hours")
    print(f"- That's {days_lived * 24 * 60:,} minutes")

if __name__ == "__main__":
    main()