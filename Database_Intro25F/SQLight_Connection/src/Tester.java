
public class Tester {

	public static void main(String[] args) {

//		Teacher teacher = new Teacher("Snuffles", "1000");
//		Student student = new Student("Madhavi", "100", 99.9);
//		
//		System.out.println("\n======== Teacher ========\n");
//
//		System.out.println("Teacher: \n Name: " + teacher.getName() + "\n ID: " + teacher.getID());
//
//		System.out.println("\n======== Student ========\n");
//
//		System.out.println("Student: \n Name: " + student.getName() + "\n ID: " + student.getID() + "\n Grade: "
//				+ student.getGrades());
//		
//		Student student2 = new Student("Kelly", "1001", -1.2);
//		
//		System.out.println("Student2: \n Name:"+student2.getName());

		AdditionOperator additionOperator = new AdditionOperator();

		MultiplicationOperator multiplicationOperator = new MultiplicationOperator();

		int outputAdd = additionOperator.outputValue(2, 3);
		System.out.println("AdditionOperator : " + outputAdd);

		int outputMulti = multiplicationOperator.outputValue(2, 3);
		System.out.println("MultiplicationOperator: " + outputMulti);
	}

}
