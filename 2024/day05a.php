<?php

$data = file(__DIR__ . '/day05_input.txt');
//$data = file(__DIR__ . '/day05_input_example.txt');
$total = 0;

// Filter the input
foreach ($data as $line) {
    if(str_contains($line, '|')) {
        $rules[] = array_map('intval', explode('|', trim($line)));
    } elseif (str_contains($line, ',')) {
        $updates[] = array_map('intval', explode(',', trim($line)));
    }
}

//print_r($rules);
//print_r($updates);

function isValidUpdate($rules, $update) {
    $positions = array_flip($update); // Map page number to its position in the update

    foreach ($rules as [$before, $after]) {
        if (isset($positions[$before]) && isset($positions[$after])) {
            if ($positions[$before] > $positions[$after]) {
                return false; // Rule violated
            }
        }
    }

    return true;
}

function findMiddlePage($update) {
    $middleIndex = intdiv(count($update), 2);
    return $update[$middleIndex];
}

$sumOfMiddlePages = 0;

foreach ($updates as $update) {
    if (isValidUpdate($rules, $update)) {
        $sumOfMiddlePages += findMiddlePage($update);
    }
}

print($sumOfMiddlePages . PHP_EOL);