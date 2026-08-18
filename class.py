interface Father {
void showFather();
}
interface Mother {
void showMother();
}
class Child implements Father,Mother {
public void showFather() {
System.out.println("Child inherits qualities from Father");
}
public void showMother() {
System.out.println("Child inherits qualities from Mother");
}
}
public class MultipleInheritanceDemo {
public static void main(String[] args) {
Child c = new Child();
c.showFather();
c.showMother();
}