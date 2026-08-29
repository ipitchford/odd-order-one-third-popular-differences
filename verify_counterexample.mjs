#!/usr/bin/env node
// Same claim, different representation: transport C3 x C7 to the cyclic group C21.

function fail(message) {
  throw new Error(message);
}

function requireCondition(condition, message) {
  if (!condition) fail(message);
}

function crt(x, y) {
  const matches = [...Array(21).keys()].filter((n) => n % 3 === x && n % 7 === y);
  requireCondition(matches.length === 1, `CRT match failure for (${x},${y})`);
  return matches[0];
}

const pairElements = [
  [0, 0], [1, 0], [2, 0],
  [0, 1], [1, 1],
  [0, 2], [1, 2], [2, 2],
];
const A = new Set(pairElements.map(([x, y]) => crt(x, y)));

const counts = new Map();
for (const left of A) {
  for (const right of A) {
    const difference = (left - right + 21) % 21;
    counts.set(difference, (counts.get(difference) || 0) + 1);
  }
}
const D = new Set(counts.keys());

function divisors(n) {
  return [...Array(n).keys()].map((value) => value + 1).filter((value) => n % value === 0);
}

function subgroup(subgroupOrder) {
  const step = 21 / subgroupOrder;
  return new Set([...Array(subgroupOrder).keys()].map((index) => (step * index) % 21));
}

function cosets(baseSubgroup) {
  const remaining = new Set([...Array(21).keys()]);
  const result = [];
  while (remaining.size) {
    const representative = Math.min(...remaining);
    const coset = new Set([...baseSubgroup].map((value) => (representative + value) % 21));
    result.push(coset);
    for (const value of coset) remaining.delete(value);
  }
  return result;
}

function sameSet(left, right) {
  return left.size === right.size && [...left].every((value) => right.has(value));
}

function combinations(values, count, start = 0, prefix = []) {
  if (prefix.length === count) return [prefix];
  const result = [];
  for (let index = start; index < values.length; index += 1) {
    result.push(...combinations(values, count, index + 1, [...prefix, values[index]]));
  }
  return result;
}

function isAtMostThreeCosets(target) {
  for (const subgroupOrder of divisors(21)) {
    const available = cosets(subgroup(subgroupOrder));
    for (let count = 1; count <= Math.min(3, available.length); count += 1) {
      for (const selection of combinations(available, count)) {
        const union = new Set(selection.flatMap((coset) => [...coset]));
        if (sameSet(target, union)) return true;
      }
    }
  }
  return false;
}

const values = [...counts.values()];
const spectrum = [...new Set(values)].sort((a, b) => a - b).map((count) => ({
  count,
  numberOfDifferences: values.filter((value) => value === count).length,
}));
const subgroupClosure = [...D].every((left) => [...D].every((right) => D.has((left - right + 21) % 21)));
const threeCosets = isAtMostThreeCosets(D);

requireCondition(A.size === 8, "candidate set size changed");
requireCondition(D.size === 15, "candidate difference-set size changed");
requireCondition(Math.min(...values) === 3, "minimum representation count changed");
requireCondition(3 * 3 > A.size, "strict one-third inequality failed");
requireCondition(!subgroupClosure, "difference set is a subgroup");
requireCondition(!threeCosets, "difference set is a union of at most three common-subgroup cosets");
requireCondition(JSON.stringify(spectrum) === JSON.stringify([
  { count: 3, numberOfDifferences: 6 },
  { count: 4, numberOfDifferences: 6 },
  { count: 7, numberOfDifferences: 2 },
  { count: 8, numberOfDifferences: 1 },
]), "representation spectrum changed");

process.stdout.write(`${JSON.stringify({
  status: "PASS",
  representation: "C_21 via CRT from C_3 x C_7",
  groupOrder: 21,
  setSize: A.size,
  differenceSetSize: D.size,
  minimumRepresentationCount: Math.min(...values),
  differenceSetIsSubgroup: subgroupClosure,
  differenceSetIsAtMostThreeCosets: threeCosets,
  representationSpectrum: spectrum,
}, null, 2)}\n`);
