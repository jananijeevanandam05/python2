?php
class Shape {
    public function area(...$arguments) {
        switch (count($arguments)) {
            case 1: // Circle area (πr²)
                return 3.14 * $arguments[0] * $arguments[0];
            case 2: // Rectangle area (length × width)
                return $arguments[0] * $arguments[1];
            default:
                return "Invalid number of arguments";
        }
    }
}

$s = new Shape;
echo $s->area(2) . "<br>";      // Circle with radius 2
echo $s->area(4, 2) . "<br>";   // Rectangle 4 × 2

class P {
    public function ride() {
        echo "<br>parent";
    }
}

$c = new P;
$c->ride();
