module.exports = grammar({
  name: "sprig",
  extras: $ => [/\s/, $.comment],
  rules: {
    source_file: $ => repeat($.statement),
    statement: $ => choice($.binding, $.block),
    block: $ => seq("{", repeat($.statement), "}"),
    binding: $ => seq("let", $.identifier, "=", choice($.number, $.string), ";"),
    identifier: () => /[a-zA-Z_][a-zA-Z_0-9]*/,
    number: () => /[0-9]+/,
    string: () => /"([^"\\\r\n]|\\[^\r\n])*"/,
    comment: () => /#[^\r\n]*/,
  },
});
