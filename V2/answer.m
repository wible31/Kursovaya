add_block('simulink/Discrete/Unit Delay', [modelName '/State Feedback'], ...
    'InitialCondition', 'zeros(6,1)', ...
    'SampleTime',       '0.001');

% Замыкание выхода S-Function на вход через задержку
add_line(modelName, 'Cart S-Function/1', 'State Feedback/1');
add_line(modelName, 'State Feedback/1',  'Cart S-Function/1', 'autorouting', 'on');
