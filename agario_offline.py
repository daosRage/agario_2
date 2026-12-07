
def eat_food(eaten, food_items):
    global player_radius
    eaten = []

    for food in food_items:
        if food.is_touching(player_x, player_y, player_radius):
           eaten.append(food)

    for food in eaten:
        food_items.remove(food)


def draw_everything():
    window.fill("#ffffff")

    camera_scale = calculate_camera_scale()
    food_scale = calculate_food_scale()

    for food in food_items:
        sx, sy = world_to_screen(food.x, food.y, camera_scale)
        scaled_radius =max(1, int(food.radius * food_scale))
        pygame.draw.circle(window, food.color, (sx, sy), scaled_radius) 
    scaled_player_radius = int(player_radius * camera_scale)
    pygame.draw.circle(window, player_color, (WIDTH // 2, HEIGHT // 2), scaled_player_radius)


def calculate_camera_scale():
    comfortable_scale = 1.0
    threshold_radius = 100
    zoom_out_speed = 0.8
    if player_radius <= threshold_radius:
        return comfortable_scale
    scale = comfortable_scale * (threshold_radius / player_radius) ** zoom_out_speed

    return scale 

def calculate_food_scales():
    comfortable_scale = 1.0
    threshold_radius = 100
    zoom_out_speed = 0.3
    if player_radius <= threshold_radius:
            return comfortable_scale
    food_scale = comfortable_scale * (threshold_radius / player_radius) ** zoom_out_speed
    
    return food_scale 

    

def move_player(keys):
    global player_x, player_y

    if keys[pygame.K_w]:
        player_y -= PLAYER_SPEED
    if keys[pygame.K_s]:
        player_y += PLAYER_SPEED
    if keys[pygame.K_a]:
        player_x -= PLAYER_SPEED
    if keys[pygame.K_d]:
        player_x += PLAYER_SPEED
