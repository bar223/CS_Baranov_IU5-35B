// Импорт внешних библиотек (crates). Они должны быть добавлены в [dependencies] файла Cargo.toml
use chrono::{Datelike, Local, NaiveDate}; // для работы с датами
use serde::{Deserialize, Serialize}; // для сериализации в JSON
use std::fs::{File, OpenOptions};
use std::io::{BufReader, BufWriter};
use std::path::Path;

// Определяем перечисление для типа операции.
// #[derive(...)] - это атрибуты, которые автоматически реализуют для типа трейты.
// Debug - для печати отладки, Serialize/Deserialize - для работы с JSON.
#[derive(Debug, Serialize, Deserialize, Clone)]
pub enum TransactionType { // Сделано публичным
    Income,
    Expense,
}

// Структура для хранения одной финансовой записи.
// В Rust структуры определяют поля, но не поведение (методы выносятся в отдельные блоки `impl`).
#[derive(Debug, Serialize, Deserialize, Clone)]
pub struct Transaction { // Сделано публичным
    id: u32, // 32-битное целое без знака
    date: NaiveDate, // Используем NaiveDate из chrono для хранения даты
    category: String,
    amount: f64,
    transaction_type: TransactionType,
    description: String,
}

// Структура-менеджер, которая будет хранить все записи и состояние.
// `pub` означает, что структура публична (доступна извне модуля).
pub struct FinanceManager {
    transactions: Vec<Transaction>, // Вектор (динамический массив) транзакций.
    next_id: u32, // Счетчик для присвоения уникальных ID.
    file_path: String, // Путь к файлу для сохранения данных.
}

// Реализация методов для FinanceManager.
impl FinanceManager {
    // Конструктор ("ассоциированная функция", так как не принимает `self`).
    pub fn new(file_path: &str) -> Self {
        let mut manager = FinanceManager {
            transactions: Vec::new(),
            next_id: 1,
            file_path: file_path.to_string(),
        };
        manager.load_from_file(); // Пытаемся загрузить данные при создании.
        manager
    }

    // Метод для добавления новой транзакции. Принимает `&mut self`, так как изменяет структуру.
    pub fn add_transaction(
        &mut self,
        date: NaiveDate,
        category: &str,
        amount: f64,
        transaction_type: TransactionType,
        description: &str,
    ) {
        let transaction = Transaction {
            id: self.next_id,
            date: date,
            category: category.to_string(),
            amount,
            transaction_type,
            description: description.to_string(),
        };
        self.transactions.push(transaction);
        self.next_id += 1; // Увеличиваем счетчик ID.
        self.save_to_file(); // Автосохранение после изменения.
        println!("Транзакция успешно добавлена!");
    }

    // Метод для вывода всех транзакций. Принимает `&self` (неизменяемое заимствование).
    pub fn show_all_transactions(&self) {
        if self.transactions.is_empty() {
            println!("Нет записей о транзакциях.");
            return;
        }
        for tx in &self.transactions { // Итерация по ссылкам на элементы вектора.
            let type_str = match tx.transaction_type {
                TransactionType::Income => "Доход",
                TransactionType::Expense => "Расход",
            };
            println!(
                "#{} | {} | {} | {}: {:.2} | {}",
                tx.id, tx.date.format("%Y-%m-%d"), type_str, tx.category, tx.amount, tx.description
            );
        }
    }

    // Метод для расчета текущего баланса.
    pub fn calculate_balance(&self) -> f64 {
        // Используем итераторы и метод `fold` для аккумуляции значения.
        self.transactions.iter().fold(0.0, |acc, tx| {
            match tx.transaction_type {
                TransactionType::Income => acc + tx.amount,
                TransactionType::Expense => acc - tx.amount,
            }
        })
    }

    // Метод для получения транзакций за определенный месяц
    pub fn transactions_by_month(&self, year: i32, month: u32) -> Vec<&Transaction> {
        self.transactions
            .iter()
            .filter(|tx| tx.date.year() == year && tx.date.month() == month)
            .collect()
    }

    // **Приватный метод** (не экспортируется) для сохранения в файл.
    fn save_to_file(&self) {
        // Открываем файл для записи.
        let file = OpenOptions::new()
            .write(true)
            .create(true)
            .truncate(true) // Очищаем файл перед записью.
            .open(&self.file_path);

        match file {
            Ok(f) => {
                let writer = BufWriter::new(f);
                // Сериализуем весь вектор транзакций в JSON и пишем в файл.
                if let Err(e) = serde_json::to_writer_pretty(writer, &self.transactions) {
                    eprintln!("Ошибка при записи в файл: {}", e);
                }
            }
            Err(e) => eprintln!("Не удалось открыть файл для записи: {}", e),
        }
    }

    // **Приватный метод** для загрузки из файла.
    fn load_from_file(&mut self) {
        // Проверяем, существует ли файл.
        if !Path::new(&self.file_path).exists() {
            println!("Файл данных не найден. Начинаем с пустой базы.");
            return;
        }

        let file = File::open(&self.file_path);
        match file {
            Ok(f) => {
                let reader = BufReader::new(f);
                // Десериализуем JSON из файла в вектор транзакций.
                let transactions: Vec<Transaction> =
                    serde_json::from_reader(reader).unwrap_or_else(|e| {
                        eprintln!("Ошибка чтения файла (возможно, поврежден): {}. Загружена пустая база.", e);
                        Vec::new()
                    });

                // Находим максимальный ID, чтобы правильно установить `next_id`.
                self.next_id = transactions.iter().map(|tx| tx.id).max().unwrap_or(0) + 1;
                self.transactions = transactions;
                println!("Данные загружены из файла.");
            }
            Err(e) => eprintln!("Не удалось открыть файл для чтения: {}", e),
        }
    }
}

// Функция для парсинга даты из строки
fn parse_date(date_str: &str) -> Option<NaiveDate> {
    match NaiveDate::parse_from_str(date_str, "%Y-%m-%d") {
        Ok(date) => Some(date),
        Err(_) => {
            println!("Неверный формат даты. Используйте ГГГГ-ММ-ДД (например, 2024-01-15)");
            None
        }
    }
}

// Точка входа в программу.
fn main() {
    println!("=== Менеджер персональных финансов ===");

    // Создаем экземпляр менеджера. Данные будут автоматически загружены из `data.json`.
    let mut manager = FinanceManager::new("data.json");

    // Простой интерактивный цикл. В реальном проекте можно использовать библиотеку для CLI, например, `dialoguer`.
    loop {
        println!("\nВыберите действие:");
        println!("1. Показать все транзакции");
        println!("2. Добавить доход");
        println!("3. Добавить расход");
        println!("4. Показать баланс");
        println!("5. Показать транзакции за месяц");
        println!("6. Выйти");

        let mut choice = String::new();
        std::io::stdin()
            .read_line(&mut choice)
            .expect("Ошибка чтения ввода");
        let choice = choice.trim();

        match choice {
            "1" => manager.show_all_transactions(),
            "2" | "3" => {
                let tx_type = if choice == "2" {
                    TransactionType::Income
                } else {
                    TransactionType::Expense
                };

                // Сбор данных от пользователя.
                let date = loop {
                    println!("Введите дату (ГГГГ-ММ-ДД), или нажмите Enter для сегодняшней даты:");
                    let mut date_input = String::new();
                    std::io::stdin().read_line(&mut date_input).unwrap();
                    let date_input = date_input.trim();

                    if date_input.is_empty() {
                        // Используем сегодняшнюю дату по умолчанию
                        break Local::now().date_naive();
                    }

                    if let Some(date) = parse_date(date_input) {
                        break date;
                    }
                };

                println!("Введите категорию:");
                let mut category = String::new();
                std::io::stdin().read_line(&mut category).unwrap();
                let category = category.trim();

                let amount = loop {
                    println!("Введите сумму:");
                    let mut amount_str = String::new();
                    std::io::stdin().read_line(&mut amount_str).unwrap();
                    match amount_str.trim().parse::<f64>() {
                        Ok(val) if val > 0.0 => break val,
                        _ => println!("Введите положительное число!"),
                    }
                };

                println!("Введите описание:");
                let mut description = String::new();
                std::io::stdin().read_line(&mut description).unwrap();
                let description = description.trim();

                manager.add_transaction(date, category, amount, tx_type, description);
            }
            "4" => {
                let balance = manager.calculate_balance();
                println!("Текущий баланс: {:.2}", balance);
            }
            "5" => {
                println!("Введите год (например, 2024):");
                let mut year_str = String::new();
                std::io::stdin().read_line(&mut year_str).unwrap();
                let year: i32 = year_str.trim().parse().unwrap_or(2024);

                println!("Введите месяц (1-12):");
                let mut month_str = String::new();
                std::io::stdin().read_line(&mut month_str).unwrap();
                let month: u32 = month_str.trim().parse().unwrap_or(1);

                let monthly_transactions = manager.transactions_by_month(year, month);
                if monthly_transactions.is_empty() {
                    println!("Нет транзакций за {}-{}", year, month);
                } else {
                    println!("Транзакции за {}-{}:", year, month);
                    for tx in monthly_transactions {
                        let type_str = match tx.transaction_type {
                            TransactionType::Income => "Доход",
                            TransactionType::Expense => "Расход",
                        };
                        println!(
                            "#{} | {} | {} | {}: {:.2} | {}",
                            tx.id, tx.date.format("%Y-%m-%d"), type_str,
                            tx.category, tx.amount, tx.description
                        );
                    }
                }
            }
            "6" => {
                println!("До свидания! Данные сохранены.");
                break;
            }
            _ => println!("Неверный выбор, попробуйте снова."),
        }
    }
}
