
public class Student extends Person {

	private double grades;

	public Student(String name, String ID, double grades) {
		super(name, ID);
		System.out.println("Init Grade for student: " + this.grades);
		this.grades = grades;
	}

	public double getGrades() {
		return grades;
	}

	public void setGrades(double grades) {
		if (grades < 0) {
			throw new IllegalArgumentException("Grade should not be negative");
		}
		this.grades = grades;
	}

}
