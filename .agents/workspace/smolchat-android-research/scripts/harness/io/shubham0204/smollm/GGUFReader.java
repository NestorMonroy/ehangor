package io.shubham0204.smollm;

/** Arnés de experimento propio: declara métodos nativos con los nombres y firmas JNI que exporta libggufreader. */
public class GGUFReader {
    public native long getGGUFContextNativeHandle(String modelPath);
    public native long getContextSize(long nativeHandle);
    public native String getChatTemplate(long nativeHandle);

    public static void main(String[] args) {
        System.load(args[0]);
        GGUFReader r = new GGUFReader();
        String mode = args.length > 2 ? args[2] : "read";
        long h = r.getGGUFContextNativeHandle(args[1]);
        System.out.println("handle_nonzero=" + (h != 0));
        System.out.flush();
        if (mode.equals("read") && h == 0) { System.out.println("skip: null handle"); return; }
        long ctx = r.getContextSize(h);
        System.out.println("context_size=" + ctx);
        System.out.flush();
        String tpl = r.getChatTemplate(h);
        StringBuilder hx = new StringBuilder(); for (int i = 0; i < Math.min(4, tpl.length()); i++) hx.append(String.format("U+%04X ", (int) tpl.charAt(i))); System.out.println("chat_template_len=" + tpl.length() + " codepoints=" + tpl.codePointCount(0, tpl.length()) + " first_chars=" + hx);
    }
}
