import java.io.File;
import java.io.InputStream;
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;
import java.util.Properties;

public class DatabaseConnection {

    protected static Connection getConnection() throws SQLException {
        try {
            Properties props = new Properties();
            try (InputStream input = DatabaseConnection.class.getClassLoader()
                    .getResourceAsStream("dbconfig.properties")) {
                if (input == null) throw new RuntimeException("dbconfig.properties not found!");
                props.load(input);
            }

            String url = props.getProperty("db.url");

            //Check if database exits
            File dbFile = new File("resources/sakila.db");
            if (!dbFile.exists()) {
            	System.err.println("Error: Database file not found");
            	throw new SQLException("Error: Database file not found");
            }

            return DriverManager.getConnection(url);

        } catch (Exception e) {
            throw new SQLException("Failed to connect to database", e);
        }
    }
}
