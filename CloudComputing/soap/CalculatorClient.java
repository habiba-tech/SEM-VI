
package soap;

import javax.xml.namespace.QName;
import javax.xml.ws.Service;
import java.net.URL;

public class CalculatorClient {

    public static void main(String[] args) throws Exception {

        URL url = new URL(
                "http://localhost:8080/calculator?wsdl"
        );

        QName qName = new QName(
                "http://soap/",
                "CalculatorServiceImp1Service"
        );

        Service service = Service.create(url, qName);

        CalculatorService calculator =
                service.getPort(CalculatorService.class);

        int result = calculator.add(10, 20);

        System.out.println("Result: " + result);
    }
}
