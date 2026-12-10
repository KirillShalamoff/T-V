import java.lang.reflect.InvocationTargetException;
import java.lang.reflect.Method;
import java.lang.reflect.Modifier;
import java.util.ArrayList;
import java.util.List;

public final class FunnyRunner {
    private FunnyRunner() {}

    public static void main(String[] args) {
        if (args.length < 2) {
            System.err.println("usage: FunnyRunner <ClassName> <MethodName> [arg1 arg2 ...]");
            System.exit(1);
        }
        try {
            Class<?> owner = Class.forName(args[0]);
            Method method = null;
            for (Method candidate : owner.getDeclaredMethods()) {
                if (candidate.getName().equals("main")
                        && candidate.getParameterCount() == 1
                        && candidate.getParameterTypes()[0] == String[].class) {
                    continue;
                }
                if (candidate.getName().equals(args[1])
                        && Modifier.isPublic(candidate.getModifiers())
                        && Modifier.isStatic(candidate.getModifiers())
                        && candidate.getParameterCount() == args.length - 2) {
                    if (method != null) {
                        throw new IllegalArgumentException("ambiguous method " + args[1]);
                    }
                    method = candidate;
                }
            }
            if (method == null) {
                throw new NoSuchMethodException(args[1] + " with " + (args.length - 2) + " arguments");
            }
            Class<?>[] types = method.getParameterTypes();
            Object[] values = new Object[types.length];
            for (int i = 0; i < types.length; i++) {
                values[i] = parse(args[i + 2], types[i]);
            }
            Object result = method.invoke(null, values);
            System.out.println(format(result));
        } catch (InvocationTargetException exception) {
            Throwable cause = exception.getCause();
            System.err.println("EXCEPTION:" + cause.getClass().getSimpleName() + ":"
                    + (cause.getMessage() == null ? "" : cause.getMessage()));
            System.exit(2);
        } catch (Exception exception) {
            System.err.println("ERROR:" + exception.getClass().getSimpleName() + ":"
                    + (exception.getMessage() == null ? "" : exception.getMessage()));
            System.exit(1);
        }
    }

    private static Object parse(String text, Class<?> type) {
        if (type == int.class) {
            return Integer.parseInt(text);
        }
        if (type == boolean.class) {
            if (text.equals("1")) return true;
            if (text.equals("0")) return false;
            if (text.equalsIgnoreCase("true") || text.equalsIgnoreCase("false")) {
                return Boolean.parseBoolean(text);
            }
            throw new IllegalArgumentException("invalid boolean: " + text);
        }
        if (type == ImmutableIntArray.class) {
            String trimmed = text.trim();
            if (!trimmed.startsWith("[") || !trimmed.endsWith("]")) {
                throw new IllegalArgumentException("invalid int array: " + text);
            }
            String body = trimmed.substring(1, trimmed.length() - 1).trim();
            if (body.isEmpty()) return ImmutableIntArray.of();
            String[] parts = body.split(",");
            int[] values = new int[parts.length];
            for (int i = 0; i < parts.length; i++) {
                values[i] = Integer.parseInt(parts[i].trim());
            }
            return ImmutableIntArray.copyOf(values);
        }
        if (type == String.class) {
            return text;
        }
        throw new IllegalArgumentException("unsupported parameter type: " + type.getTypeName());
    }

    private static String format(Object result) {
        if (result instanceof int[]) {
            int[] values = (int[]) result;
            List<String> parts = new ArrayList<>();
            for (int value : values) parts.add(Integer.toString(value));
            return "(" + String.join(", ", parts) + ")";
        }
        if (result instanceof ImmutableIntArray) {
            ImmutableIntArray values = (ImmutableIntArray) result;
            List<String> parts = new ArrayList<>();
            for (int i = 0; i < values.length(); i++) parts.add(Integer.toString(values.get(i)));
            return "[" + String.join(", ", parts) + "]";
        }
        if (result instanceof Boolean) return result.toString().toLowerCase();
        return String.valueOf(result);
    }
}
