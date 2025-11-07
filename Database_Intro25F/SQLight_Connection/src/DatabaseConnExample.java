import java.sql.*;


public class DatabaseConnExample {

	public static void main(String[] args) {
		System.out.println("Hello World");
		
//			queryRow("Select * from Courses;");
			
//			insertRow(4,"DataBase");
			
//			updateRow(1,"AIM");
			deleteRow(11);

	}
	
	private static Connection databaseConn() {
		  String url = "jdbc:sqlite:/C:/Users/virginia/Desktop/Database_Intro25F/SQLight_Connection/lib/Many-to-many-example.db"; //Change this path to wherever you put your many-to-many-example.db file on your computer
	       
		  Connection conn = null;
	        try {
	        	conn = DriverManager.getConnection(url);
	            System.out.println("Connected");
            
	        } catch (SQLException e) {
	            System.out.println(e.getMessage());  
	            e.printStackTrace();
	            
	        }
	        
		return conn;
	}

	
 //Insert the parameters into the Courses table. This method also shows you how to use a prepared statement
public static void insertRow(int ID, String name)
{
	String SQL = "INSERT INTO Courses (Course_ID, Course_name) VALUES (?, ?)"; //Note that I use ? marks here and set the values in lines 41 & 42 just to demonstrate how a prepared statement works. I could've done this using createStatement and hardcoding the values here if I wanted instead
	System.out.println("ID: "+ID+" | name: "+name);
	
	try
	{
		Connection conn = databaseConn();	
		PreparedStatement stmt = conn.prepareStatement(SQL); 	
//		stmt.setInt(1, ID);
		stmt.setString(2, name);
		stmt.executeUpdate();
		
//		conn.commit();
	
		
	}
	catch(Exception ex)
	{
		ex.printStackTrace();
		return;
	}
	
	System.out.println("Inserted");
}

public static void insertRow(String tableName, String columns, String values)
{
	String SQL = "INSERT INTO"+ tableName+ "(" + columns + ") VALUES (" + values + ");"; //Note that I use ? marks here and set the values in lines 41 & 42 just to demonstrate how a prepared statement works. I could've done this using createStatement and hardcoding the values here if I wanted instead
	
	
	try
	{
		Connection conn = databaseConn();	
		PreparedStatement stmt = conn.prepareStatement(SQL);
		stmt.setInt(1, 0);
	
	}
	catch(Exception ex)
	{
		ex.printStackTrace();
	}
}

public static void updateRow(int ID,String name) {
	
	try {
		Connection conn = databaseConn();
		Statement stmt = conn.createStatement();
		
		String SQL = "update Courses set Course_name = '"+name+"' where Course_ID= "+ID+" ;";
		
		System.out.println("Update SQL: "+SQL);
		
		stmt.executeUpdate(SQL);
		
		
		
	}catch(Exception e) {
		e.printStackTrace();
	}
	
}



public static ResultSet queryRow(String sql) {
	Connection conn = databaseConn();
	
	Statement stmt;
	ResultSet rs = null;
	try {
		stmt = conn.createStatement();
		rs = stmt.executeQuery(sql);
		
		while(rs.next()) {
			System.out.println(rs.getString("Course_ID")+" | "+ rs.getString("Course_name"));
		}
		
		conn.close();
	} catch (SQLException e) {
		
		// TODO Auto-generated catch block
		e.printStackTrace();
		
	}

	return rs;
}


public static void deleteRow(int ID) {
	String SQL = "delete Courses where Courses_ID = "+ID+";";

	

	try {
		Connection conn = databaseConn();
		Statement stmt = conn.createStatement();
		
		stmt.executeUpdate(SQL);
	}catch(SQLException e) {
		e.printStackTrace();
		return;
	}
	
	System.out.println("Deleted");
}

}
