import java.net.*;
import java.util.*;

public class CurrencyConverterClient {
    public static void main(String[] args) throws Exception {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter INR: ");

        URL url = new URL("http://127.0.0.1:5000/convert?inr=" + sc.nextLine());
        Scanner s = new Scanner(url.openStream());

        while (s.hasNextLine())
            System.out.println(s.nextLine());

        s.close();
        sc.close();
    }
}
