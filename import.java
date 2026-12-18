import java.util.Scanner;

public class UnitConversion {

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        System.out.print("Enter temperature in Celsius: ");
        double celsius = sc.nextDouble();

        double fahrenheit = (celsius * 9.0 / 5.0) + 32;

        System.out.println("Fahrenheit = " + fahrenheit);

        System.out.print("Enter distance in Kilometers: ");
        double km = sc.nextDouble();

        double meters = km * 1000;

        System.out.println("Meters = " + meters);

        sc.close();
    }
}