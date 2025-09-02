# Simple Calculator with History

## Description
This is a Python-based console calculator that performs basic arithmetic operations (addition, subtraction, multiplication, division) and saves the calculation history to a file. Users can view past calculations, clear the history, or exit the program. The project is designed to be simple yet robust, with error handling and a user-friendly interface.

### Features
- Perform calculations using `+`, `-`, `*`, and `/` operators
- Save calculation history to `History.txt` with timestamps
- View calculation history in reverse order (most recent first)
- Clear history to reset the file
- Input validation for invalid formats, numbers, and division by zero
- Clear instructions for users

## Requirements
- Python 3.x
- No external libraries required

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/calculator-with-history.git
   ```
2. Navigate to the project directory:
   ```bash
   cd calculator-with-history
   ```

## Usage
Run the calculator:
```bash
python Calculator_with_History.py
```
Follow the prompts to:
- Enter a calculation (e.g., `5 + 3`)
- Type `history` to view past calculations
- Type `clear` to reset the history
- Type `exit` to quit

## Example Output
```
Welcome to Simple Calculator with History!
Enter calculations like '5 + 3', or use 'history', 'clear', or 'exit'.
Enter calculation (+ - * /), 'history', 'clear', or 'exit': 5 + 3
Result: 8
Enter calculation (+ - * /), 'history', 'clear', or 'exit': history
[2025-09-02 18:20:45] 5 + 3 = 8
Enter calculation (+ - * /), 'history', 'clear', or 'exit': clear
History cleared.
Enter calculation (+ - * /), 'history', 'clear', or 'exit': exit
Goodbye
```

## Project Structure
```
calculator-with-history/
├── Calculator_with_History.py  # Main calculator script
├── History.txt                 # File to store calculation history
├── README.md                  # Project documentation
├── requirements.txt           # Empty (no external dependencies)
```

## Contributing
Contributions are welcome! Fork the repository, make improvements, and submit pull requests. Suggestions for new features, such as a GUI or advanced operations, are appreciated.

## License
This project is licensed under the MIT License.