"""Generate Batch 2 Core Java SVG diagrams (10 verified SVGs)."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from svg_builder import SvgCanvas

OUT = ROOT / "Java-Full-Stack-Product-Engineering" / "assets" / "java"


def gen_compilation_execution() -> None:
    c = SvgCanvas(1040, 340, "Java Compilation and Execution Pipeline",
                  "Flow from Java source file through javac compiler, bytecode, JVM ClassLoader, interpreter and JIT compiler to native machine code.")
    c.header("Java Compilation & Execution Pipeline", "Write Once, Run Anywhere — separating platform-independent bytecode from JVM execution", y=34)

    c.panel(28, 76, 310, 178, "Compile Time (JDK)", fill="#F8FAFC", stroke="#CBD5E1")
    c.box(48, 108, 120, 62, "Source Code", ["Employee.java"], tone="blue", mono_lines=True)
    c.box(198, 108, 120, 62, "javac", ["Syntax · Types", "Generics Erasure"], tone="amber")
    c.arrow(168, 139, 198, 139)
    c.text(183, 210, "Produces platform-independent", size=10.5, color="#475569", anchor="middle")
    c.text(183, 226, "JVM bytecode (.class / .jar)", size=10.5, color="#475569", anchor="middle")

    c.box(368, 108, 130, 62, "Bytecode", ["Employee.class", "(Stack-based ISA)"], tone="teal", mono_lines=True)
    c.arrow(318, 139, 368, 139)

    c.panel(528, 76, 484, 178, "Runtime (JVM — HotSpot)", fill="#F8FAFC", stroke="#CBD5E1")
    c.box(548, 108, 120, 62, "ClassLoader", ["Load · Link", "Initialize"], tone="purple")
    c.box(694, 108, 136, 62, "Execution Engine", ["Interpreter +", "JIT (C1 / C2)"], tone="green")
    c.box(856, 108, 136, 62, "Native Code", ["CPU Instructions", "(x64 / ARM64)"], tone="slate")
    c.arrow(498, 139, 548, 139)
    c.arrow(668, 139, 694, 139)
    c.arrow(830, 139, 856, 139)
    c.text(770, 210, "Hot loops compiled to optimized native code;", size=10.5, color="#475569", anchor="middle")
    c.text(770, 226, "Deoptimization reverts safely if assumptions break", size=10.5, color="#475569", anchor="middle")

    c.badge(48, 272, "JDK = javac + tools + JRE", tone="blue", w=210)
    c.badge(276, 272, "JRE (legacy term) = JVM + core libs", tone="purple", w=250)
    c.badge(544, 272, "JVM = spec; HotSpot = Oracle/Adoptium impl", tone="teal", w=300)
    c.footer("Java 21 LTS · JLS guarantees language semantics; HotSpot defines JIT/GC implementation details")
    c.save(OUT / "java-compilation-execution.svg")


def gen_jvm_architecture() -> None:
    c = SvgCanvas(1080, 520, "JVM Architecture (HotSpot Overview)",
                  "Class Loader Subsystem, Runtime Data Areas (Metaspace, Heap, Java Stacks, PC Registers, Native Method Stacks), Execution Engine, and Native Interface.")
    c.header("JVM Architecture — HotSpot Overview", "Clear separation between shared memory areas (all threads) and per-thread runtime areas", y=34)

    # Classloader Subsystem
    c.panel(28, 74, 210, 290, "1 · ClassLoader Subsystem", fill="#F5F3FF", stroke="#8B5CF6")
    c.box(46, 108, 174, 58, "Loading", ["Bootstrap · Platform", "Application Loader"], tone="purple")
    c.box(46, 184, 174, 72, "Linking", ["Verify · Prepare", "Resolve (symbolic refs)"], tone="purple")
    c.box(46, 274, 174, 58, "Initialization", ["static fields & blocks", "run once per class"], tone="purple")
    c.arrow(133, 166, 133, 184)
    c.arrow(133, 256, 133, 274)

    # Runtime Data Areas
    c.panel(264, 74, 536, 290, "2 · Runtime Data Areas", fill="#F8FAFC", stroke="#64748B")
    c.panel(282, 106, 240, 240, "Shared (All Threads)", fill="#EFF6FF", stroke="#3B82F6", dashed=True)
    c.box(298, 136, 208, 92, "Heap (GC Managed)", ["Objects & Arrays", "String Pool · TLABs", "Young (Eden/S0/S1) · Old"], tone="blue")
    c.box(298, 244, 208, 82, "Metaspace (Native Mem)", ["Class metadata · Methods", "Constant pool · Bytecode"], tone="teal")

    c.panel(540, 106, 242, 240, "Per-Thread (Private)", fill="#FFFBEB", stroke="#D97706", dashed=True)
    c.box(556, 136, 210, 58, "JVM Stack (Frames)", ["Local vars · Operand stack", "Return addr (StackOverflow)"], tone="amber")
    c.box(556, 206, 210, 52, "PC Register", ["Current bytecode instruction"], tone="amber")
    c.box(556, 270, 210, 56, "Native Method Stack", ["JNI / C / C++ call frames"], tone="slate")

    # Execution Engine
    c.panel(826, 74, 226, 290, "3 · Execution Engine", fill="#F0FDF4", stroke="#16A34A")
    c.box(844, 108, 190, 56, "Interpreter", ["Fast startup, slow loops"], tone="green")
    c.box(844, 178, 190, 68, "JIT Compiler", ["C1 (tiered) + C2 (opt)", "Inlining · Escape analysis"], tone="green")
    c.box(844, 260, 190, 82, "Garbage Collector", ["G1GC (default JDK 21)", "ZGC · Parallel · Serial"], tone="red")

    c.arrow(238, 218, 264, 218)
    c.arrow(800, 218, 826, 218)

    # Bottom JNI & OS
    c.box(264, 392, 536, 52, "Native Method Interface (JNI) & Native Libraries", ["OS syscalls · File/Network I/O · Thread scheduling · Direct ByteBuffers"], tone="slate")
    c.arrow(532, 364, 532, 392, both=True)
    c.arrow(939, 364, 800, 418, dashed=True)

    c.legend([("Shared Memory (OOM Risk)", "blue"), ("Per-Thread (StackOverflow Risk)", "amber"), ("Execution / JIT", "green"), ("GC Subsystem", "red")], y=482, x=210)
    c.footer("Note: Metaspace replaced PermGen in Java 8 and resides in native OS memory (bounded by -XX:MaxMetaspaceSize).")
    c.save(OUT / "jvm-architecture.svg")


def gen_classloader_hierarchy() -> None:
    c = SvgCanvas(900, 410, "JVM ClassLoader Parent Delegation Hierarchy",
                  "Bootstrap ClassLoader at root, Platform ClassLoader below it, Application ClassLoader below that, and custom loaders delegating upward first.")
    c.header("ClassLoader Hierarchy & Parent Delegation", "Requests delegate UP first; classes load only if no parent finds them", y=34)

    c.box(290, 78, 320, 64, "Bootstrap ClassLoader (Native)", ["java.base, java.sql, java.lang.*", "(returns null in getClassLoader())"], tone="red")
    c.box(290, 174, 320, 64, "Platform ClassLoader", ["Standard JDK extension modules", "(java.xml, java.net.http, etc.)"], tone="amber")
    c.box(290, 270, 320, 64, "Application / System ClassLoader", ["Your app classpath & Maven JARs", "(com.example.*, Spring Boot)"], tone="blue")

    c.arrow(450, 270, 450, 238, label="1. delegate up", label_dx=58, marker="arrow-blue")
    c.arrow(450, 174, 450, 142, label="2. delegate up", label_dx=58, marker="arrow-blue")

    c.box(670, 270, 196, 64, "Custom ClassLoader", ["Tomcat · Plugins · OSGi", "(may break delegation!)"], tone="purple")
    c.arrow(670, 302, 610, 302, label="parent", label_dy=-10)

    c.panel(44, 102, 200, 190, "Why Delegation Exists", fill="#F8FAFC", stroke="#CBD5E1")
    c.text(58, 138, "• Prevents spoofing", size=11, color="#0F172A", weight="600")
    c.text(68, 155, "java.lang.String", size=10.5, color="#475569", mono=True)
    c.text(58, 185, "• Avoids duplicate", size=11, color="#0F172A", weight="600")
    c.text(68, 202, "loads of core types", size=10.5, color="#475569")
    c.text(58, 232, "• Uniqueness = ", size=11, color="#0F172A", weight="600")
    c.text(68, 249, "(className, loader)", size=10.5, color="#475569", mono=True)
    c.text(68, 266, "pair at runtime!", size=10.5, color="#DC2626", weight="600")

    c.footer("Java 9+ replaced Extension ClassLoader with Platform ClassLoader (JPMS modules).")
    c.save(OUT / "classloader-hierarchy.svg")


def gen_heap_stack_string_pool() -> None:
    c = SvgCanvas(1020, 440, "Stack, Heap, and String Pool References",
                  "Shows stack frame local variables pointing to heap objects, String literals interned in the String Pool, and new String creating a separate heap object.")
    c.header("Stack Frame, Heap & String Pool", "Primitives & references live in Stack frames; objects & String Pool live in the Heap", y=34)

    c.panel(30, 74, 300, 310, "Thread Stack (main frame)", fill="#FFFBEB", stroke="#D97706")
    c.box(52, 114, 256, 46, "int age = 29", ["(primitive value inline)"], tone="amber", mono_lines=False)
    c.box(52, 174, 256, 46, "String a = \"java\"", ["ref → pool@0x104"], tone="blue", mono_lines=True)
    c.box(52, 234, 256, 46, "String b = \"java\"", ["ref → pool@0x104"], tone="blue", mono_lines=True)
    c.box(52, 294, 256, 46, "String c = new String(\"java\")", ["ref → heap@0x882"], tone="red", mono_lines=True)

    c.panel(370, 74, 620, 310, "Heap Memory (Shared)", fill="#EFF6FF", stroke="#2563EB")
    c.panel(394, 108, 300, 140, "String Pool (Intern Table)", fill="#CCFBF1", stroke="#0D9488", dashed=True)
    c.box(418, 142, 252, 78, "pool@0x104 · \"java\"", ["byte[] {'j','a','v','a'} (LATIN1)", "Immutable · shared safely"], tone="teal", mono_lines=True)

    c.box(418, 272, 252, 82, "heap@0x882 · new String()", ["Separate String wrapper object", "Shares backing concept / copy"], tone="red", mono_lines=True)

    c.box(720, 142, 246, 106, "Employee@0x510", ["id = 101L", "name → pool@0x218", "salary = BigDecimal(...)"], tone="green", mono_lines=True)
    c.box(720, 272, 246, 82, "Comparison Rules", ["a == b       → true", "a == c       → false", "a.equals(c)  → true"], tone="slate", mono_lines=True)

    c.polyline_arrow([(308, 197), (350, 197), (350, 172), (418, 172)], color="#2563EB", marker="arrow-blue")
    c.polyline_arrow([(308, 257), (356, 257), (356, 194), (418, 194)], color="#2563EB", marker="arrow-blue")
    c.arrow(308, 317, 418, 317, color="#DC2626", marker="arrow-red")

    c.footer("JDK 9+ Compact Strings store ASCII/Latin-1 chars as 1 byte/char (LATIN1) instead of 2 bytes/char (UTF-16).")
    c.save(OUT / "heap-stack-string-pool.svg")


def gen_gc_g1_flow() -> None:
    c = SvgCanvas(1040, 420, "G1 Garbage Collector Region Layout and Cycle",
                  "Shows G1GC equal-sized heap regions labeled Eden, Survivor, Old, Humongous, and Free, plus Young GC evacuation and Mixed GC cycle.")
    c.header("G1GC (Default in JDK 21) — Regions & Collection Cycle", "Divides the heap into uniform regions (1–32 MB) to meet pause-time goals (-XX:MaxGCPauseMillis)", y=34)

    c.panel(30, 74, 590, 286, "Heap Divided Into Uniform Regions", fill="#F8FAFC", stroke="#64748B")
    # 5x4 grid of regions
    labels = [
        ("E", "green"), ("E", "green"), ("O", "blue"), ("F", "slate"), ("H", "red"),
        ("S", "amber"), ("E", "green"), ("O", "blue"), ("O", "blue"), ("H", "red"),
        ("F", "slate"), ("E", "green"), ("S", "amber"), ("O", "blue"), ("F", "slate"),
        ("E", "green"), ("F", "slate"), ("O", "blue"), ("F", "slate"), ("E", "green"),
    ]
    start_x, start_y = 66, 114
    rw, rh, gap = 98, 48, 8
    for idx, (tag, tone) in enumerate(labels):
        r, col = divmod(idx, 5)
        rx = start_x + col * (rw + gap)
        ry = start_y + r * (rh + gap)
        full = {"E": "Eden", "S": "Survivor", "O": "Old", "H": "Humongous", "F": "Free"}[tag]
        c.box(rx, ry, rw, rh, full, [], tone=tone, rx=6, title_size=11, shadow=False)

    # Right column: cycle
    c.panel(650, 74, 360, 286, "Typical G1 Collection Steps", fill="#F8FAFC", stroke="#CBD5E1")
    c.box(672, 108, 316, 46, "1. Young GC (STW)", ["Evacuate live E/S → new S or O"], tone="green")
    c.box(672, 170, 316, 46, "2. Concurrent Marking", ["Find garbage ratio in Old regions"], tone="purple")
    c.box(672, 232, 316, 46, "3. Mixed GC (STW)", ["Reclaim Young + highest-garbage Old"], tone="blue")
    c.box(672, 294, 316, 46, "4. Full GC (Fallback Only!)", ["Avoid via sizing & allocation control"], tone="red")
    c.arrow(830, 154, 830, 170)
    c.arrow(830, 216, 830, 232)
    c.arrow(830, 278, 830, 294)

    c.legend([("Eden (new objs)", "green"), ("Survivor (aged)", "amber"), ("Old (tenured)", "blue"), ("Humongous (>50% region)", "red"), ("Free", "slate")], y=386, x=110)
    c.footer("Most objects die young (weak generational hypothesis). ZGC targets sub-millisecond pauses for very large heaps.")
    c.save(OUT / "gc-g1-generational-flow.svg")


def gen_collections_hierarchy() -> None:
    c = SvgCanvas(1080, 480, "Java Collections Framework Hierarchy",
                  "Interface and concrete class hierarchy for Iterable, Collection, List, Set, Queue, Deque, and the separate Map hierarchy.")
    c.header("Java Collections Framework — Core Hierarchy", "Solid arrows = extends (interface/class) · Dashed arrows = implements · Map is separate from Collection", y=34)

    # Collection branch
    c.box(310, 74, 150, 38, "Iterable<T>", [], tone="purple", title_size=12)
    c.box(300, 134, 170, 38, "Collection<E>", [], tone="purple", title_size=12)
    c.arrow(385, 134, 385, 112)

    c.box(60, 210, 150, 38, "List<E>", [], tone="blue")
    c.box(250, 210, 150, 38, "Set<E>", [], tone="green")
    c.box(440, 210, 150, 38, "Queue<E>", [], tone="amber")
    c.box(610, 210, 140, 38, "Deque<E>", [], tone="amber")

    c.polyline_arrow([(135, 210), (135, 190), (385, 190), (385, 172)])
    c.polyline_arrow([(325, 210), (325, 190), (385, 190)])
    c.polyline_arrow([(515, 210), (515, 190), (385, 190)])
    c.arrow(610, 229, 590, 229)

    c.box(30, 286, 130, 38, "ArrayList", ["O(1) get"], tone="slate", title_size=11.5, line_size=9.5)
    c.box(30, 338, 130, 38, "LinkedList", ["O(1) ends"], tone="slate", title_size=11.5, line_size=9.5)
    c.box(30, 390, 130, 38, "Vector / Stack", ["legacy sync"], tone="red", title_size=11.5, line_size=9.5)
    c.arrow(95, 286, 125, 248, dashed=True)
    c.arrow(130, 338, 135, 248, dashed=True)

    c.box(210, 286, 145, 38, "HashSet", ["backed by HashMap"], tone="slate", title_size=11.5, line_size=9.5)
    c.box(210, 338, 145, 38, "LinkedHashSet", ["insertion order"], tone="slate", title_size=11.5, line_size=9.5)
    c.box(210, 390, 145, 38, "TreeSet", ["sorted O(log n)"], tone="slate", title_size=11.5, line_size=9.5)
    c.arrow(282, 286, 315, 248, dashed=True)

    c.box(410, 286, 150, 38, "PriorityQueue", ["binary heap"], tone="slate", title_size=11.5, line_size=9.5)
    c.box(585, 286, 155, 38, "ArrayDeque", ["preferred Stack/Q"], tone="teal", title_size=11.5, line_size=9.5)
    c.arrow(485, 286, 515, 248, dashed=True)
    c.arrow(662, 286, 680, 248, dashed=True)

    # Map branch (separate!)
    c.panel(780, 74, 272, 366, "Separate Map Hierarchy", fill="#F8FAFC", stroke="#94A3B8", dashed=True)
    c.box(826, 114, 180, 42, "Map<K, V>", [], tone="purple")
    c.box(816, 184, 200, 38, "HashMap", ["O(1) avg"], tone="blue", title_size=11.5, line_size=9.5)
    c.box(816, 236, 200, 38, "LinkedHashMap", ["order / LRU"], tone="blue", title_size=11.5, line_size=9.5)
    c.box(816, 288, 200, 38, "TreeMap (Navigable)", ["sorted O(log n)"], tone="blue", title_size=11.5, line_size=9.5)
    c.box(816, 340, 200, 38, "ConcurrentHashMap", ["lock-striped + CAS"], tone="green", title_size=11.5, line_size=9.5)
    c.box(816, 392, 200, 34, "Hashtable (legacy)", [], tone="red", title_size=11)
    c.arrow(916, 184, 916, 156, dashed=True)

    c.footer("Prefer ArrayDeque over legacy Stack, and ConcurrentHashMap over synchronized Hashtable. Java 21 adds SequencedCollection/SequencedMap.")
    c.save(OUT / "collections-hierarchy.svg")


def gen_hashmap_internals() -> None:
    c = SvgCanvas(1080, 460, "HashMap Internals in Java 8 to Java 21",
                  "Shows hash perturbation, bucket index formula (n-1) & hash, collision linked list, and treeification into a Red-Black Tree at threshold 8 when capacity >= 64.")
    c.header("HashMap Internal Working (JDK 8–21)", "Bucket array + collision linked list → Red-Black Tree when chain ≥ 8 AND capacity ≥ 64", y=34)

    # Top key -> index flow
    c.box(34, 78, 175, 56, "1. key.hashCode()", ["raw 32-bit int h"], tone="blue", mono_lines=True)
    c.box(248, 78, 220, 56, "2. Perturbation", ["h ^ (h >>> 16) (mix high bits)"], tone="purple", mono_lines=True)
    c.box(508, 78, 210, 56, "3. Bucket Index", ["(table.length - 1) & hash"], tone="teal", mono_lines=True)
    c.box(758, 78, 286, 56, "4. Resize Rule", ["size > capacity * 0.75 → 2× cap", "Default cap=16 · lazy alloc on 1st put"], tone="amber")
    c.arrow(209, 106, 248, 106)
    c.arrow(468, 106, 508, 106)
    c.arrow(718, 106, 758, 106, dashed=True)

    # Bucket array
    c.panel(34, 166, 1010, 240, "Node<K,V>[] table  (power-of-two capacity: 16, 32, 64, ...)", fill="#F8FAFC", stroke="#64748B")
    for idx in range(7):
        by = 202 + idx * 27
        tone = "slate" if idx in (0, 2, 4, 6) else ("blue" if idx == 1 else ("green" if idx == 3 else "amber"))
        label = f"bucket[{idx}]"
        c.box(56, by, 108, 22, label, [], tone=tone, rx=4, title_size=10, shadow=False)

    # Bucket 1 single node
    c.box(220, 224, 195, 36, "Node: (\"EMP-1\", val)", ["equals() matches → update"], tone="blue", rx=5, title_size=10, line_size=9)
    c.arrow(164, 240, 220, 240, marker="arrow-blue")

    # Bucket 3 collision linked list
    c.box(220, 276, 165, 34, "Node K1 → hash=X", ["next"], tone="green", rx=5, title_size=10, line_size=9)
    c.box(418, 276, 165, 34, "Node K2 → hash=Y", ["next"], tone="green", rx=5, title_size=10, line_size=9)
    c.box(616, 276, 165, 34, "Node K3 → hash=Z", ["next = null"], tone="green", rx=5, title_size=10, line_size=9)
    c.arrow(164, 293, 220, 293, marker="arrow-green")
    c.arrow(385, 293, 418, 293, marker="arrow-green")
    c.arrow(583, 293, 616, 293, marker="arrow-green")
    c.text(802, 297, "O(k) linear scan in chain", size=10.5, color="#14532D", weight="600")

    # Bucket 5 treeified Red-Black tree
    c.box(220, 326, 260, 44, "TreeNode (Red-Black Tree)", ["Chain ≥ 8 & cap ≥ 64 → O(log k)"], tone="amber", rx=5, title_size=10.5, line_size=9.5)
    c.arrow(164, 347, 220, 347, marker="arrow-amber")
    c.box(530, 326, 220, 44, "Untreeify Threshold = 6", ["Reverts back to list on shrink"], tone="slate", rx=5, title_size=10.5, line_size=9.5)
    c.arrow(480, 348, 530, 348, dashed=True)
    c.box(786, 326, 236, 44, "Critical Contract", ["If a.equals(b), then", "a.hashCode() == b.hashCode()"], tone="red", rx=5, title_size=10, line_size=9.5)

    c.footer("If bucket chain ≥ 8 while capacity < 64, HashMap RESIZES instead of treeifying. Not thread-safe — use ConcurrentHashMap for concurrency.")
    c.save(OUT / "hashmap-internals.svg")


def gen_thread_lifecycle() -> None:
    c = SvgCanvas(1020, 390, "Java Thread States (java.lang.Thread.State)",
                  "State transitions among NEW, RUNNABLE, BLOCKED, WAITING, TIMED_WAITING, and TERMINATED.")
    c.header("Java Thread Lifecycle — Thread.State", "Transitions across all 6 states defined by java.lang.Thread.State", y=34)

    c.box(38, 155, 130, 62, "NEW", ["new Thread(r)", "not started"], tone="slate")
    c.box(236, 155, 180, 62, "RUNNABLE", ["Ready or Running", "(OS schedules CPU)"], tone="green")
    c.box(508, 72, 195, 60, "BLOCKED", ["Waiting to acquire", "synchronized monitor"], tone="red")
    c.box(508, 156, 195, 60, "WAITING", ["wait() · join()", "LockSupport.park()"], tone="amber")
    c.box(508, 240, 195, 60, "TIMED_WAITING", ["sleep(t) · wait(t)", "join(t) · parkNanos()"], tone="purple")
    c.box(804, 155, 174, 62, "TERMINATED", ["run() completed", "or uncaught error"], tone="slate")

    c.arrow(168, 186, 236, 186, label="start()")
    c.arrow(416, 168, 508, 102, label="enter sync", label_dy=-8, marker="arrow-red")
    c.arrow(508, 118, 416, 180, label="lock acquired", label_dy=12, marker="arrow-green")
    c.arrow(416, 186, 508, 186, label="wait/join", label_dy=-8, marker="arrow-amber")
    c.arrow(508, 200, 416, 200, label="notify / unpark", label_dy=14, marker="arrow-green")
    c.arrow(416, 204, 508, 266, label="sleep(ms)", label_dy=12, marker="arrow-blue")
    c.arrow(703, 102, 804, 172, dashed=True, color="#94A3B8")
    c.arrow(703, 186, 804, 186, dashed=True, color="#94A3B8")
    c.polyline_arrow([(326, 217), (326, 326), (891, 326), (891, 217)], label="run() finishes / throws", label_pos=(608, 326))

    c.footer("Note: JVM does not distinguish 'Ready' from 'Running' — both are reported as RUNNABLE.")
    c.save(OUT / "thread-lifecycle.svg")


def gen_jmm_happens_before() -> None:
    c = SvgCanvas(1020, 390, "Java Memory Model — Happens-Before Visibility",
                  "Illustrates Thread 1 writing fields before a volatile write or lock unlock, establishing a happens-before edge so Thread 2 observes all prior writes after volatile read or lock acquisition.")
    c.header("Java Memory Model — Happens-Before Guarantee", "Without a happens-before edge, CPU caches, store buffers, and compiler reordering hide writes", y=34)

    c.panel(36, 76, 420, 240, "Thread 1 (Writer)", fill="#EFF6FF", stroke="#2563EB")
    c.box(64, 114, 364, 48, "1. data = 42;  (normal write)", ["May sit in CPU store buffer"], tone="slate", mono_lines=False)
    c.box(64, 184, 364, 48, "2. ready = true;  (volatile write)", ["Release barrier: flushes prior writes"], tone="blue", mono_lines=False)
    c.box(64, 250, 364, 44, "Or: monitor unlock / task.submit() / Future.complete", [], tone="teal", title_size=10.5)
    c.arrow(246, 162, 246, 184)

    c.panel(564, 76, 420, 240, "Thread 2 (Reader)", fill="#F0FDF4", stroke="#16A34A")
    c.box(592, 114, 364, 48, "3. if (ready)  (volatile read sees true)", ["Acquire barrier: invalidates stale cache"], tone="green", mono_lines=False)
    c.box(592, 184, 364, 48, "4. assert data == 42;  ✓ GUARANTEED", ["Visibility + prevents reordering across edge"], tone="green", mono_lines=False)
    c.box(592, 250, 364, 44, "Or: same monitor lock / Thread.join() / Future.get", [], tone="teal", title_size=10.5)
    c.arrow(774, 162, 774, 184)

    c.arrow(428, 208, 592, 138, label="happens-before edge", color="#7C3AED", marker="arrow", stroke_width=2.2, label_dy=-10)

    c.badge(180, 332, "volatile gives VISIBILITY + ORDERING, NOT compound atomicity (count++ still races!)", tone="red", w=660)
    c.footer("JSR-133 / JLS §17.4 defines happens-before rules independent of CPU architecture (x86 vs ARM).")
    c.save(OUT / "jmm-happens-before.svg")


def gen_virtual_threads() -> None:
    c = SvgCanvas(1040, 410, "Platform Threads vs Virtual Threads (JDK 21)",
                  "Comparison of 1:1 OS-backed platform threads vs M:N lightweight virtual threads mounted onto a small ForkJoinPool of carrier threads.")
    c.header("Platform Threads vs. Virtual Threads (JDK 21)", "Virtual threads scale blocking I/O concurrency (NOT CPU-bound computation)", y=34)

    # Left: Platform Threads
    c.panel(30, 74, 460, 276, "Platform Threads (1:1 with OS Threads)", fill="#FFFBEB", stroke="#D97706")
    for i in range(4):
        tx = 54 + i * 106
        c.box(tx, 120, 92, 54, f"Req {i+1}", ["~1 MB stack"], tone="amber", title_size=11.5, line_size=9.5)
        c.box(tx, 214, 92, 54, f"OS T{i+1}", ["blocked I/O"], tone="red", title_size=11.5, line_size=9.5)
        c.arrow(tx + 46, 174, tx + 46, 214)
    c.text(260, 306, "Waiting on DB/HTTP pins an expensive OS thread.", size=11, color="#78350F", weight="600", anchor="middle")
    c.text(260, 326, "Typically capped at hundreds–few thousand threads.", size=10.5, color="#475569", anchor="middle")

    # Right: Virtual Threads
    c.panel(522, 74, 488, 276, "Virtual Threads (M:N Scheduled by JVM)", fill="#F0FDF4", stroke="#16A34A")
    for i in range(6):
        vx = 544 + i * 74
        tone = "teal" if i < 3 else "slate"
        sub = "active" if i < 3 else "parked"
        c.box(vx, 114, 64, 48, f"VT {i+1}", [sub], tone=tone, title_size=10.5, line_size=9, shadow=False)

    c.box(556, 206, 420, 46, "Carrier Threads (ForkJoinPool ≈ CPU cores)", ["Mounted only while running CPU instructions"], tone="green")
    c.arrow(576, 162, 630, 206, marker="arrow-green")
    c.arrow(650, 162, 740, 206, marker="arrow-green")
    c.arrow(724, 162, 850, 206, marker="arrow-green")

    c.text(766, 290, "On blocking I/O → VT unmounts & stores tiny stack chunk in Heap!", size=10.8, color="#14532D", weight="600", anchor="middle")
    c.text(766, 310, "Watch out in JDK 21: synchronized + blocking I/O pins carrier thread", size=10.3, color="#DC2626", weight="600", anchor="middle")
    c.text(766, 328, "(prefer ReentrantLock; fixed later in JDK 24 JEP 491).", size=10, color="#475569", anchor="middle")

    c.footer("Never pool virtual threads — create one per task via Executors.newVirtualThreadPerTaskExecutor().")
    c.save(OUT / "virtual-threads-vs-platform.svg")


if __name__ == "__main__":
    gen_compilation_execution()
    gen_jvm_architecture()
    gen_classloader_hierarchy()
    gen_heap_stack_string_pool()
    gen_gc_g1_flow()
    gen_collections_hierarchy()
    gen_hashmap_internals()
    gen_thread_lifecycle()
    gen_jmm_happens_before()
    gen_virtual_threads()
    print(f"Generated 10 SVGs in {OUT}")
