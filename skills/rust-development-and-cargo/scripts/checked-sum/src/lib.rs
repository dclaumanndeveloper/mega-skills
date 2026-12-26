#![forbid(unsafe_code)]

use std::{error::Error, fmt};

#[derive(Debug, PartialEq, Eq)]
pub enum SumError {
    Empty,
    InvalidInteger { position: usize },
    Overflow { position: usize },
}

impl fmt::Display for SumError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            Self::Empty => f.write_str("expected at least one integer"),
            Self::InvalidInteger { position } => {
                write!(f, "invalid i64 at argument {position}")
            }
            Self::Overflow { position } => write!(f, "i64 overflow at argument {position}"),
        }
    }
}

impl Error for SumError {}

/// Parses signed decimal integers and checks each addition, in input order.
pub fn checked_sum<'a>(values: impl IntoIterator<Item = &'a str>) -> Result<i64, SumError> {
    let mut total = 0_i64;
    let mut count = 0;
    for (index, value) in values.into_iter().enumerate() {
        let position = index + 1;
        let number = value
            .parse::<i64>()
            .map_err(|_| SumError::InvalidInteger { position })?;
        total = total
            .checked_add(number)
            .ok_or(SumError::Overflow { position })?;
        count = position;
    }
    if count == 0 {
        Err(SumError::Empty)
    } else {
        Ok(total)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn signed_values_and_boundaries() {
        assert_eq!(checked_sum(["2", "-3", "10"]), Ok(9));
        assert_eq!(checked_sum(["0"]), Ok(0));
        assert_eq!(checked_sum(["9223372036854775807"]), Ok(i64::MAX));
        assert_eq!(checked_sum(["-9223372036854775808"]), Ok(i64::MIN));
    }

    #[test]
    fn rejects_empty_and_invalid() {
        assert_eq!(checked_sum([]), Err(SumError::Empty));
        assert_eq!(
            checked_sum(["2", "bad"]),
            Err(SumError::InvalidInteger { position: 2 })
        );
        assert_eq!(
            checked_sum(["9223372036854775808"]),
            Err(SumError::InvalidInteger { position: 1 })
        );
    }

    #[test]
    fn checks_each_step_even_if_later_values_cancel() {
        assert_eq!(
            checked_sum(["9223372036854775807", "1", "-1"]),
            Err(SumError::Overflow { position: 2 })
        );
        assert_eq!(
            checked_sum(["-9223372036854775808", "-1"]),
            Err(SumError::Overflow { position: 2 })
        );
    }
}
