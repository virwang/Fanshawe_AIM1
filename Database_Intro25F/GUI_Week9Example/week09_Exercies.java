import javafx.application.*;
import javafx.event.ActionEvent;
import javafx.event.EventHandler;
import javafx.geometry.Pos;
import javafx.scene.*;
import javafx.scene.layout.*;
import javafx.scene.text.Text;
import javafx.scene.control.*;//must add this to get access to the controls
import javafx.stage.*;

/**
 * Write a description of class week09_Exercies here.
 *
 * @author (your name)
 * @version (a version number or a date)
 */
public class week09_Exercies extends Application
{
    ToggleGroup group;
    TextField idistance, iresult;
    Button convertBtn, clearBtn;
    
    public void start(Stage stage) 
    {
        stage.setTitle("Bill Pullings' Nautical miles Converter");
        GridPane layout = new GridPane();
        
        layout.setHgap(12);
        layout.setVgap(12);
        
        layout.setAlignment(Pos.CENTER);
        
        Scene scene = new Scene(layout,500,500);
        
        stage.setScene(scene);
        stage.show();
        
        Text sceneTitle = new Text("Bill Pullings' Nautical miles Converter");
        sceneTitle.setId("title");
        
        Label distance = new Label("Enter distance in nautical miles:");
        idistance = new TextField("2000");
        
        Label result = new Label("Result:");
        iresult = new TextField("4000");
        iresult.setEditable(false);
        
        convertBtn = new Button("Convert");
        clearBtn = new Button("Clear");
        
        
        layout.add(distance,0,0);
        layout.add(idistance,1,0);
        layout.add(result,1,0);
        layout.add(iresult,1,1);
        
        
        
        
        
    }
    
    
    public static void main (String[] args)
    {
        launch(args);
    }
}