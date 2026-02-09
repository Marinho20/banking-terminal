# Banking CLI

A Python command-line banking system with users, admins, multi-currency support, transaction tracking, and persistent storage.

This project demonstrates **object-oriented design**, separation of concerns, and practical Python programming skills, including JSON persistence, modular architecture, and role-based access control.

---

## Features

- **User & Admin Roles**
  - Users can deposit, withdraw, and transfer money.
  - Admins can modify user balances, view all users, and delete users.
- **Multi-Currency Support**
  - Deposits, withdrawals, and transfers automatically convert between currencies.
- **Transaction Records**
  - All deposits, withdrawals, transfers, and balance modifications are logged.
- **Persistent Storage**
  - Users and transaction records are saved to JSON files.
  - Data is loaded automatically when the program starts.
- **Clean CLI Interface**
  - Menu-driven interaction with role-based options.
- **Modular Code**
  - Clear separation between models, persistence, menu, and utilities.

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/<your-username>/banking-cli.git
cd banking-cli
