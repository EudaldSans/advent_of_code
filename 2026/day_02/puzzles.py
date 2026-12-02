

soil = 'roygbv'


def get_distance_from_tile(curr_tile: str, tgt_tile) -> int:
    distance = soil.find(tgt_tile) - soil.find(curr_tile)

    if distance <= 0:
        distance += len(soil)

    return distance


def run_program(program: str) -> int:
    distance = 0
    curr_tile = 'r'

    for tgt_tile in program:
        distance += get_distance_from_tile(curr_tile, tgt_tile)
        curr_tile = tgt_tile

    print(f'The {program[:6]} robot moved {distance} tiles')


def optimize_program(program: str) -> str:
    remaining_tiles = list(soil)

    for tile in soil:
        if tile not in program:
            remaining_tiles.remove(tile)

    eval_tile = soil[0]
    optimized_program = ''

    while True:
        optimized_program += eval_tile * program.count(eval_tile)
        remaining_tiles.remove(eval_tile)

        if len(remaining_tiles) == 0:
            break

        tile_score = [get_distance_from_tile(eval_tile, tile) for tile in remaining_tiles]
        best_tile_idx = tile_score.index(max(tile_score))
        eval_tile = remaining_tiles[best_tile_idx]

    return optimized_program


def main(program: str):
    run_program(program)
    optimized = optimize_program(program)
    run_program(optimized)


if __name__ == '__main__':
    main(
        'oroyoooyooroooryoyyrryryyoyoyovvrroooggogyygvooyyvgogoyvrogogooryvygyvoovogoygorogoggoovyyvgryryvovroooyvyoorv'
        'gyogryyyoyyvvogvgyoyyoogvgroyoyogyroogovyoogooyrvoggyrgyrgygyyrgogovggyovoooovrgvooogovoooyyvyovvyoroyygvroror'
        'rvoovovyryovoooyygoyvgggyyrvyoyvyoogovyyryrvgyyoovovoroooyovoyrovryyvoogooyggyvgryyvoyrgoyogvoovvgygryvyoyvoyo'
        'ogygvryoogyoryyygoygvyvvoyyoyooryyovorvorooyoyoyooorvooogooryygygoooyvogovyovyooygrroyorvryvooyroyvgoyovyvygor'
        'rrvvgooygyyyyvvoogovyyyoyyrvvyyvyoyroorgyoyovyoovyvvogyyyyoyogvovrvgyryvooyvyyovgoroyvyooovoyvyyorvrroyryvyyoo'
        'oovogyvvvoggyorovooyyovyrgyvyvyyvyyyoovoovrgooooovorvyyyooorroogggyyygoyoygyyvgyygyrovygyvorroovvooooooyyvyvoy'
        'gryrogvoyvvoovgoyoyovvorooyovoyoyovyvyovrogogrooyvvgyvoyyyrgyrovrovgooyorygvoyooyoovygyroryvyovrooyvooyyrvrorv'
        'ogyyoorgyvvyyyoryyrrygvrvovyvvroyoggvyrrovggggyyoogooggovyooyoroyyrvroyoovoyorogvyvyoryyroooogogyogyovogryygov'
        'royvgoorryyvgygyoygoog'
    )


