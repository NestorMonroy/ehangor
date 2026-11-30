package io.shubham0204.smollm;

/** Arnés de experimento propio: comprueba la resolución JNI de getCPUFeatures y el acceso con puntero nulo. */
public class SmolLM {
    public static native String getCPUFeatures();
    private native int getContextSizeUsed(long modelPtr);

    public static void main(String[] args) {
        System.load(args[0]);
        if (args[1].equals("features")) {
            System.out.println("features=" + getCPUFeatures());
        } else {
            System.load(args[2]);
            System.out.println("calling getContextSizeUsed(0)"); System.out.flush();
            System.out.println("result=" + new SmolLM().getContextSizeUsed(0L));
        }
    }
}
