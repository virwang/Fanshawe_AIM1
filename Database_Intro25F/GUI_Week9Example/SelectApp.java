import java.sql.*;

public class SelectApp {

	public static void insertRow(int ID, String name, Connection conn)
	{
		String SQL = "INSERT INTO Courses (Course_ID, Course_name)"
				+ " VALUES(?, ?)";
		
		try
		{
			PreparedStatement stmt = conn.prepareStatement(SQL);
			
			stmt.setInt(1,  ID);
			stmt.setString(2, name);
			stmt.executeUpdate();
		}
		catch(Exception e)
		{
			System.out.println(e.getMessage());
		}
	}
	
	public static void updateRow(int ID, String name, Connection conn)
	{
		String SQL = "UPDATE Courses SET Course_name = '" + name + "' WHERE "
				+ "Course_ID = " + ID;
		
		try
		{
			Statement stmt = conn.createStatement();
			stmt.executeUpdate(SQL);
		}
		catch(Exception e)
		{
			System.out.println(e.getMessage());
		}
		
	}
	
	public static void deleteRow(int ID, Connection conn)
	{
		String SQL = "DELETE FROM Courses WHERE Course_ID = " + ID;
		
		try
		{
			Statement stmt = conn.createStatement();
			stmt.executeUpdate(SQL);
		}
		catch(Exception e)
		{
			e.printStackTrace();
		}
		
		
	}
	
	public static void main(String[] args)
	{
		String url = "jdbc:sqlite:Many-to-many-example.db";
		
		Connection conn = null;
		
		try
		{
			conn = DriverManager.getConnection(url);
		}
		catch(Exception e)
		{
			System.out.println(e.getMessage());
		}
		
		
		//insertRow(100, "Media Studies", conn);
		//updateRow(100, "Art", conn);
		deleteRow(100, conn);
		String sql = "SELECT Course_name FROM Courses";
		
		try
		{
			Statement stmt = conn.createStatement();
			
			ResultSet rs = stmt.executeQuery(sql);
			
			while(rs.next()) {
				
				System.out.println(rs.getString("Course_name"));
			}
			
		//	rs.close();
		//	stmt.close();
		//	conn.close();
			
		}
		catch(Exception e)
		{
			System.out.println(e.getMessage());
		}
		
	}
	
}
