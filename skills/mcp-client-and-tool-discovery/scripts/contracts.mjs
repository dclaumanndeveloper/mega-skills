// Local reviewed policy, not derived from remote tool annotations.
export const emptyInput = { type: 'object', properties: {}, additionalProperties: false };
export const doubleInput = {
  type: 'object',
  properties: { value: { type: 'integer', minimum: 0, maximum: 100 } },
  required: ['value'],
  additionalProperties: false,
};

export function objectWithKeys(value, keys) {
  return value !== null && typeof value === 'object' &&
    [Object.prototype, null].includes(Object.getPrototypeOf(value)) &&
    Object.keys(value).length === keys.length &&
    keys.every((key) => Object.hasOwn(value, key));
}

export function validDouble(value) {
  return objectWithKeys(value, ['value']) && Number.isInteger(value.value) &&
    value.value >= 0 && value.value <= 100;
}

export function validEmpty(value) {
  return objectWithKeys(value, []);
}
