class Settings():
    """A class to store all settings for alien invasion"""

    def __init__(self):
        """Initialize the games settings."""
        #Screen settings
        self.screen_width = 1000
        self.screen_height = 600
        self.bg_color = (230,230,230)

        #Alien settings
        self.alien_speed_factor = 0.1
        self.fleet_drop_speed = 10
        self.fleet_direction = 1


        #ship settings
        self.ship_speed_factor = 1.5
        self.ship_limit = 3

        #bullet setting
        self.bullet_speed_factor = 10
        self.bullet_width = 8
        self.bullet_height = 15
        self.bullet_color = (0 , 0, 0)
        self.bullets_allowed = 3

        # How quickly the game speeds up
        self.speedup_scale = 1

        self.initialize_dynamic_settings()
       

    def initialize_dynamic_settings(self):
        """Initialize settings that change throughout the game."""
        self.ship_speed_factor = 1.5
        self.bullet_speed_factor = 1
        self.alien_speed_factor = 0.5

        # fleet_direction of 1 represents right; -1 represents left.
        self.fleet_direction = 1
    
         # Scoring
        self.alien_points = 50


    def increase_speed(self):
        """Increase speed settings."""
        self.ship_speed_factor *= self.speedup_scale
        self.bullet_speed_factor *= self.speedup_scale
        self.alien_speed_factor *= self.speedup_scale
        print(self.alien_points)
