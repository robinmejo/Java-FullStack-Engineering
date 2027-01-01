public class StringCompressionSolution {

    // Brute-force style (O(n^2) due to repeated String concatenation — kept only for contrast)
    public static String compressSlow(String s) {
        if (s == null || s.length() <= 2) return s;
        String result = "";
        int i = 0;
        while (i < s.length()) {
            char ch = s.charAt(i);
            int count = 0;
            while (i < s.length() && s.charAt(i) == ch) {
                count++;
                i++;
            }
            result += ch;
            result += count;
        }
        return result.length() < s.length() ? result : s;
    }

    // Optimized: O(n) time, O(1) extra space if not shorter, O(n) output buffer when shorter
    public static String compress(String s) {
        if (s == null || s.length() <= 2) return s;

        int finalLen = computeCompressedLength(s);
        if (finalLen >= s.length()) {
            return s;
        }

        StringBuilder sb = new StringBuilder(finalLen);
        int i = 0;
        while (i < s.length()) {
            char ch = s.charAt(i);
            int count = 0;
            while (i < s.length() && s.charAt(i) == ch) {
                count++;
                i++;
            }
            sb.append(ch).append(count);
        }
        return sb.toString();
    }

    private static int computeCompressedLength(String s) {
        int len = 0;
        int i = 0;
        while (i < s.length()) {
            char ch = s.charAt(i);
            int count = 0;
            while (i < s.length() && s.charAt(i) == ch) {
                count++;
                i++;
            }
            len += 1 + String.valueOf(count).length();
        }
        return len;
    }

    public static void main(String[] args) {
        assertEq("a2b1c5a3", compress("aabcccccaaa"), "basic");
        assertEq("abcd", compress("abcd"), "not shorter");
        assertEq("", compress(""), "empty");
        assertEq("aa", compress("aa"), "tie length returns original");
        assertEq("a3", compress("aaa"), "strictly shorter");
        assertEq("AAaa", compress("AAaa"), "case sensitive tie returns original");
        assertEq("A2a3", compress("AAaaa"), "case sensitive strictly shorter");
        assertEq("a12", compress("aaaaaaaaaaaa"), "multi-digit count");
        assertEq(compressSlow("aabcccccaaa"), compress("aabcccccaaa"), "matches brute force");
        System.out.println("StringCompressionSolution: ALL TESTS PASSED");
    }

    private static void assertEq(String expected, String actual, String label) {
        if (!expected.equals(actual)) {
            throw new AssertionError(label + ": expected=" + expected + " actual=" + actual);
        }
    }
}
