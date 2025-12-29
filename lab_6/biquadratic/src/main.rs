use std::env;
use std::f64;

// Макрос для безопасного чтения числа с клавиатуры
// Повторяет ввод до тех пор, пока не будет введено корректное число
macro_rules! read_number {
    ($prompt:expr) => {{
        use std::io::{self, Write};

        loop {
            print!("{}", $prompt);
            io::stdout().flush().unwrap();

            let mut input = String::new();
            io::stdin().read_line(&mut input).unwrap();

            match input.trim().parse::<f64>() {
                Ok(num) => break num,
                Err(_) => {
                    println!("Ошибка: введите действительное число!");
                    continue;
                }
            }
        }
    }};
}

// Макрос для безопасного чтения числа из аргументов командной строки
// Если преобразование не удалось, возвращает None
macro_rules! try_parse_arg {
    ($arg:expr) => {
        $arg.parse::<f64>().ok()
    };
}

// Функция для чтения коэффициента из аргументов командной строки или с клавиатуры
fn get_coefficient(arg_index: usize, prompt: &str) -> f64 {
    let args: Vec<String> = env::args().collect();

    // Пытаемся прочитать из аргументов командной строки
    if arg_index < args.len() {
        if let Some(coeff) = try_parse_arg!(&args[arg_index]) {
            return coeff;
        } else {
            println!("Некорректный коэффициент в командной строке. Введите его с клавиатуры.");
        }
    }

    // Вводим с клавиатуры
    read_number!(prompt)
}

// Функция для решения биквадратного уравнения
// Возвращает вектор действительных корней
fn solve_biquadratic(a: f64, b: f64, c: f64) -> Vec<f64> {
    let mut roots = Vec::new();

    // Проверяем специальные случаи
    if a == 0.0 {
        // Уравнение становится квадратным: b*x^2 + c = 0
        if b == 0.0 {
            // Уравнение вырождается в константу: c = 0
            if c == 0.0 {
                println!("Уравнение имеет бесконечное множество решений (любое x)");
            }
            return roots;
        }

        // Решаем квадратное уравнение b*x^2 + c = 0
        let t = -c / b;

        if t > 0.0 {
        // Два корня: +√t и -√t
        let sqrt_t = t.sqrt();
        roots.push(-sqrt_t); // <- ОБЯЗАТЕЛЬНО сначала отрицательный
        roots.push(sqrt_t);  //    для корректной сортировки
    } else if t == 0.0 {
        // Один корень: x = 0
        roots.push(0.0);
    }

        return roots;
    }

    // Решаем квадратное уравнение относительно t = x^2
    // Уравнение: a*t^2 + b*t + c = 0
    let discriminant = b * b - 4.0 * a * c;

    if discriminant < 0.0 {
        return roots; // Нет действительных корней
    }

    if discriminant == 0.0 {
        // Один корень для t
        let t = -b / (2.0 * a);

        if t >= 0.0 {
            let sqrt_t = t.sqrt();
            roots.push(sqrt_t);
            if t > 0.0 {
                roots.push(-sqrt_t);
            }
        }
    } else {
        // Два корня для t
        let sqrt_discriminant = discriminant.sqrt();
        let t1 = (-b + sqrt_discriminant) / (2.0 * a);
        let t2 = (-b - sqrt_discriminant) / (2.0 * a);

        // Для каждого неотрицательного t находим корни x = ±√t
        if t1 >= 0.0 {
            let sqrt_t1 = t1.sqrt();
            roots.push(sqrt_t1);
            if t1 > 0.0 {
                roots.push(-sqrt_t1);
            }
        }

        if t2 >= 0.0 {
            let sqrt_t2 = t2.sqrt();
            // Проверяем, чтобы не добавлять повторяющиеся корни
            if !roots.contains(&sqrt_t2) {
                roots.push(sqrt_t2);
            }
            if t2 > 0.0 && !roots.contains(&(-sqrt_t2)) {
                roots.push(-sqrt_t2);
            }
        }
    }

    roots.sort_by(|a, b| a.partial_cmp(b).unwrap());
    roots
}

// Функция для вывода корней уравнения
fn print_roots(roots: &[f64]) {
    match roots.len() {
        0 => println!("Уравнение не имеет действительных корней."),
        1 => println!("Уравнение имеет один действительный корень: x = {:.6}", roots[0]),
        2 => println!("Уравнение имеет два действительных корня: x₁ = {:.6}, x₂ = {:.6}",
                     roots[0], roots[1]),
        3 => println!("Уравнение имеет три действительных корня: x₁ = {:.6}, x₂ = {:.6}, x₃ = {:.6}",
                     roots[0], roots[1], roots[2]),
        4 => println!("Уравнение имеет четыре действительных корня: x₁ = {:.6}, x₂ = {:.6}, x₃ = {:.6}, x₄ = {:.6}",
                     roots[0], roots[1], roots[2], roots[3]),
        _ => println!("Уравнение имеет {} действительных корней: {:?}", roots.len(), roots),
    }
}

fn main() {
    println!("=== Решение биквадратного уравнения ===");
    println!("Биквадратное уравнение имеет вид: a*x⁴ + b*x² + c = 0");
    println!("Введите коэффициенты a, b, c (a ≠ 0)");

    // Получаем коэффициенты
    let a = get_coefficient(1, "Введите коэффициент a: ");

    // Проверяем, что a ≠ 0
    if a == 0.0 {
        println!("Внимание: коэффициент a равен 0. Уравнение будет решаться как квадратное относительно x².");
    }

    let b = get_coefficient(2, "Введите коэффициент b: ");
    let c = get_coefficient(3, "Введите коэффициент c: ");

    println!("\nУравнение: {:.2}*x⁴ + {:.2}*x² + {:.2} = 0", a, b, c);

    // Решаем уравнение
    let roots = solve_biquadratic(a, b, c);

    // Выводим результаты
    print_roots(&roots);
}

// Модульные тесты
#[cfg(test)]
mod tests {
    use super::*;
    use std::f64;

    // Тест 1: Уравнение с четырьмя действительными корнями
    #[test]
    fn test_four_real_roots() {
        // x⁴ - 5x² + 4 = 0
        // Корни: x = ±1, x = ±2
        let roots = solve_biquadratic(1.0, -5.0, 4.0);
        let expected = vec![-2.0, -1.0, 1.0, 2.0];

        assert_eq!(roots.len(), 4);
        for (i, &root) in roots.iter().enumerate() {
            assert!((root - expected[i]).abs() < 1e-10,
                   "Ожидался корень {}, получен {}", expected[i], root);
        }
    }

// Тест 2: Уравнение с двумя действительными корнями
#[test]
fn test_two_real_roots() {
    // Уравнение: x⁴ - 3x² - 4 = 0
    // Замена t = x²: t² - 3t - 4 = 0
    // Дискриминант: D = 9 + 16 = 25
    // Корни для t: t₁ = (3 + 5)/2 = 4, t₂ = (3 - 5)/2 = -1
    // t₂ отрицательный -> действительных корней для x не даёт
    // Из t₁ = 4 получаем x = ±√4 = ±2
    let roots = solve_biquadratic(1.0, -3.0, -4.0);
    let expected = vec![-2.0, 2.0];

    assert_eq!(roots.len(), expected.len(), "Должно быть ровно 2 корня");
    for (i, &root) in roots.iter().enumerate() {
        assert!(
            (root - expected[i]).abs() < 1e-10,
            "Ожидался корень {}, получен {}",
            expected[i],
            root
        );
    }
}

    // Тест 3: Уравнение без действительных корней
    #[test]
    fn test_no_real_roots() {
        // x⁴ + x² + 1 = 0
        // Дискриминант отрицательный
        let roots = solve_biquadratic(1.0, 1.0, 1.0);
        assert!(roots.is_empty(), "Ожидалось отсутствие корней, получено {:?}", roots);
    }

    // Тест 4: Уравнение с одним действительным корнем (x=0)
    #[test]
    fn test_one_real_root_zero() {
        // x⁴ + 2x² = 0
        // x²(x² + 2) = 0
        // Корень: x = 0
        let roots = solve_biquadratic(1.0, 2.0, 0.0);
        assert_eq!(roots.len(), 1);
        assert!((roots[0] - 0.0).abs() < 1e-10,
               "Ожидался корень 0, получен {}", roots[0]);
    }

    // Тест 5: Уравнение с двумя корнями, один из которых 0
    #[test]
    fn test_two_roots_with_zero() {
        // x⁴ - 4x² = 0
        // x²(x² - 4) = 0
        // Корни: x = 0, x = ±2
        let roots = solve_biquadratic(1.0, -4.0, 0.0);
        let expected = vec![-2.0, 0.0, 2.0];

        assert_eq!(roots.len(), 3);
        for (i, &root) in roots.iter().enumerate() {
            assert!((root - expected[i]).abs() < 1e-10,
                   "Ожидался корень {}, получен {}", expected[i], root);
        }
    }

    // Тест 6: Проверка макроса try_parse_arg
    #[test]
    fn test_try_parse_arg_macro() {
        assert_eq!(try_parse_arg!("3.14"), Some(3.14));
        assert_eq!(try_parse_arg!("-2.5"), Some(-2.5));
        assert_eq!(try_parse_arg!("abc"), None);
        assert_eq!(try_parse_arg!(""), None);
    }

    // Тест 7: Проверка специального случая a=0
    #[test]
    fn test_a_is_zero() {
        // 0*x⁴ + 2x² - 8 = 0 => 2x² - 8 = 0
        // Корни: x = ±2
        let roots = solve_biquadratic(0.0, 2.0, -8.0);
        let expected = vec![-2.0, 2.0];

        assert_eq!(roots.len(), 2);
        for (i, &root) in roots.iter().enumerate() {
            assert!((root - expected[i]).abs() < 1e-10,
                   "Ожидался корень {}, получен {}", expected[i], root);
        }
    }

    // Тест 8: Проверка сортировки корней
    #[test]
    fn test_roots_sorted() {
        // x⁴ - 10x² + 9 = 0
        // Корни: x = ±1, x = ±3
        let roots = solve_biquadratic(1.0, -10.0, 9.0);

        // Проверяем, что корни отсортированы
        for i in 0..roots.len() - 1 {
            assert!(roots[i] <= roots[i + 1],
                   "Корни не отсортированы: {} > {}", roots[i], roots[i + 1]);
        }
    }
}
