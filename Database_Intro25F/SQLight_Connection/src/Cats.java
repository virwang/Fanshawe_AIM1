
public class Cats  extends Animal{
	//Attributes
	private String name;
	private int age;
	
	
	
	public Cats(String name, int age) {
		super();
		this.name = name;
		this.age = age;
		
		species = "Cat";
		habitat = "Land";
	}
	

	public String getName() {
		return name;
	}

	public void setName(String name) {
		this.name = name;
	}

	public int getAge() {
		return age;
	}

	public void setAge(int age) {
		this.age = age;
	}

	void meow() {
		System.out.println(this.name);
		System.out.println(this.age);
	}
	
	@Override
	public void printInfo() {
		super.printInfo();
	}
}
