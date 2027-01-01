import java.util.HashMap;
import java.util.Map;

public class LruCacheSolution {

    private static final class Node {
        final int key;
        int value;
        Node prev;
        Node next;
        Node(int key, int value) {
            this.key = key;
            this.value = value;
        }
    }

    private final int capacity;
    private final Map<Integer, Node> map;
    private final Node head = new Node(-1, -1); // dummy MRU sentinel
    private final Node tail = new Node(-1, -1); // dummy LRU sentinel

    public LruCacheSolution(int capacity) {
        if (capacity <= 0) throw new IllegalArgumentException("capacity must be > 0");
        this.capacity = capacity;
        this.map = HashMap.newHashMap(capacity);
        head.next = tail;
        tail.prev = head;
    }

    public int get(int key) {
        Node node = map.get(key);
        if (node == null) return -1;
        moveToFront(node);
        return node.value;
    }

    public void put(int key, int value) {
        Node existing = map.get(key);
        if (existing != null) {
            existing.value = value;
            moveToFront(existing);
            return;
        }
        if (map.size() == capacity) {
            Node lru = tail.prev;
            removeNode(lru);
            map.remove(lru.key);
        }
        Node created = new Node(key, value);
        addToFront(created);
        map.put(key, created);
    }

    private void moveToFront(Node node) {
        removeNode(node);
        addToFront(node);
    }

    private void removeNode(Node node) {
        node.prev.next = node.next;
        node.next.prev = node.prev;
    }

    private void addToFront(Node node) {
        node.next = head.next;
        node.prev = head;
        head.next.prev = node;
        head.next = node;
    }

    public static void main(String[] args) {
        LruCacheSolution cache = new LruCacheSolution(2);
        cache.put(1, 10);
        cache.put(2, 20);
        assertEq(10, cache.get(1), "get 1 refreshes 1");
        cache.put(3, 30); // evicts 2
        assertEq(-1, cache.get(2), "2 evicted");
        assertEq(30, cache.get(3), "3 present");
        cache.put(1, 100); // update existing refreshes 1
        cache.put(4, 40); // evicts 3
        assertEq(-1, cache.get(3), "3 evicted");
        assertEq(100, cache.get(1), "1 updated");
        assertEq(40, cache.get(4), "4 present");
        System.out.println("LruCacheSolution: ALL TESTS PASSED");
    }

    private static void assertEq(int expected, int actual, String label) {
        if (expected != actual) throw new AssertionError(label + ": expected=" + expected + " actual=" + actual);
    }
}
