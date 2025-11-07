
public class Cat_Sub {
	public static void main(String[] args) {
		Cats week8_En = new Cats("Cat name", 17);
		
//		week8_En.name ="Kiki";
		week8_En.setName("Kiki");
		System.out.println(week8_En.getName());
		
		week8_En.meow();
		
		week8_En.printInfo();
	}
}
