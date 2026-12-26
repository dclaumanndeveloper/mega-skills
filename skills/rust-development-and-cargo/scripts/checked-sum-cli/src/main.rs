#![forbid(unsafe_code)]

use std::{env, process::ExitCode};

fn main() -> ExitCode {
    let values = match env::args_os()
        .skip(1)
        .map(|arg| arg.into_string())
        .collect::<Result<Vec<_>, _>>()
    {
        Ok(values) => values,
        Err(_) => {
            eprintln!("arguments must be valid Unicode");
            return ExitCode::from(2);
        }
    };

    match checked_sum::checked_sum(values.iter().map(String::as_str)) {
        Ok(total) => {
            println!("{total}");
            ExitCode::SUCCESS
        }
        Err(error) => {
            eprintln!("{error}");
            ExitCode::from(2)
        }
    }
}
