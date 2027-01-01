import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.Comparator;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import java.util.stream.Collectors;

public class EmployeeAnalyticsSolution {

    public record Employee(long id, String name, String department, BigDecimal salary, boolean active) {}

    public static List<String> activeNamesSorted(List<Employee> staff) {
        return staff.stream()
                .filter(Employee::active)
                .map(Employee::name)
                .sorted()
                .toList();
    }

    public static Map<String, BigDecimal> avgActiveSalaryByDept(List<Employee> staff) {
        return staff.stream()
                .filter(Employee::active)
                .collect(Collectors.groupingBy(
                        Employee::department,
                        Collectors.collectingAndThen(Collectors.toList(), list -> {
                            BigDecimal sum = list.stream()
                                    .map(Employee::salary)
                                    .reduce(BigDecimal.ZERO, BigDecimal::add);
                            return sum.divide(BigDecimal.valueOf(list.size()), 2, RoundingMode.HALF_EVEN);
                        })));
    }

    public static Map<String, Employee> highestPaidActiveByDept(List<Employee> staff) {
        Comparator<Employee> highestThenSmallestId =
                Comparator.comparing(Employee::salary)
                        .thenComparing(Comparator.comparingLong(Employee::id).reversed());
        return staff.stream()
                .filter(Employee::active)
                .collect(Collectors.groupingBy(
                        Employee::department,
                        Collectors.collectingAndThen(
                                Collectors.maxBy(highestThenSmallestId),
                                Optional::orElseThrow)));
    }

    public static List<Employee> topKActive(List<Employee> staff, int k) {
        if (k <= 0) return List.of();
        return staff.stream()
                .filter(Employee::active)
                .sorted(Comparator.comparing(Employee::salary).reversed().thenComparing(Employee::name))
                .limit(k)
                .toList();
    }

    public static void main(String[] args) {
        List<Employee> staff = List.of(
                new Employee(1, "Arun", "ENG", new BigDecimal("100000"), true),
                new Employee(2, "Priya", "ENG", new BigDecimal("120000"), true),
                new Employee(3, "Kiran", "ENG", new BigDecimal("120000"), true),
                new Employee(4, "Old", "ENG", new BigDecimal("999999"), false),
                new Employee(5, "Rahul", "HR", new BigDecimal("65000"), true),
                new Employee(6, "Meera", "HR", new BigDecimal("70000"), true)
        );
        if (!List.of("Arun", "Kiran", "Meera", "Priya", "Rahul").equals(activeNamesSorted(staff))) {
            throw new AssertionError("activeNamesSorted failed");
        }
        Map<String, BigDecimal> avg = avgActiveSalaryByDept(staff);
        if (!new BigDecimal("113333.33").equals(avg.get("ENG")) || !new BigDecimal("67500.00").equals(avg.get("HR"))) {
            throw new AssertionError("avg failed: " + avg);
        }
        if (highestPaidActiveByDept(staff).get("ENG").id() != 2L) {
            throw new AssertionError("tie-break by smallest id failed");
        }
        if (!List.of("Kiran", "Priya").equals(topKActive(staff, 2).stream().map(Employee::name).toList())) {
            throw new AssertionError("topK failed");
        }
        System.out.println("EmployeeAnalyticsSolution: ALL TESTS PASSED");
    }
}
