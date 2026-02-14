# Screen Time Control Application

A Python-based screen time monitoring and control system that tracks daily computer usage and automatically locks the screen when daily limits are exceeded.

## Features

- **Daily Usage Tracking**: Monitors active screen time and maintains persistent usage data
- **Automatic Screen Lock**: Locks the computer when daily usage limit is reached
- **Session Logging**: Records detailed session information with timestamps
- **Daily Reset**: Automatically resets usage counter every 24 hours
- **Persistent Storage**: Saves usage data and session logs to JSON files

## Requirements

### System Requirements
- Windows operating system
- Python 3.6 or higher

### Dependencies
```
pywin32
```

## Installation

1. Clone or download the project files
2. Install required dependencies:
   ```bash
   pip install pywin32
   ```
3. Run the application:
   ```bash
   python Main.py
   ```

## Configuration

### Daily Usage Limit
The default daily limit is set to **1 minute** (60 seconds). To modify this:

```python
MAX_DAILY_USAGE = 3 * 60 * 60  # 3 hours in seconds
```

### File Locations
- `usage_data.json` - Stores daily usage statistics
- `usage_log.json` - Contains detailed session logs

## How It Works

1. **Screen Lock Detection**: Uses Windows API to detect when the screen is locked/unlocked
2. **Session Tracking**: Records start/end times for each active session
3. **Usage Accumulation**: Increments usage counter every second when screen is active
4. **Limit Enforcement**: Automatically locks screen when daily limit is exceeded
5. **Data Persistence**: Saves usage data and session logs to JSON files

## Usage Data Structure

### usage_data.json
```json
{
  "daily_usage": 3600,
  "last_reset": "2024-01-15"
}
```

### usage_log.json
```json
[
  {
    "start_time": "2024-01-15 09:00:00",
    "end_time": "2024-01-15 10:30:00",
    "duration_seconds": 5400.0
  }
]
```

## Running the Application

1. Start the application by running `Main.py`
2. The application runs continuously in the background
3. Usage tracking begins automatically when the screen is unlocked
4. When the daily limit is reached, the screen will lock automatically
5. Usage resets at midnight each day

## Important Notes

- The application must run with appropriate permissions to lock the screen
- Usage data persists between application restarts
- Sessions are logged only when the screen becomes locked
- The application uses a 1-second polling interval for monitoring

## Troubleshooting

### Common Issues
1. **Permission Errors**: Run as administrator if screen locking fails
2. **Missing Dependencies**: Ensure `pywin32` is properly installed
3. **File Access**: Check write permissions for JSON files

### Error Handling
The application includes basic error handling for:
- Missing configuration files (creates defaults)
- File read/write operations
- JSON parsing errors

## Security Considerations

- The application requires system-level permissions to lock the screen
- Usage data is stored locally in plain text JSON files
- No network connectivity or external data transmission

## Limitations

- Windows-specific implementation
- Requires continuous background execution
- Basic error handling (see Code Issues panel for improvements)
- No GUI interface (command-line only)

## Future Enhancements

- Cross-platform support (macOS, Linux)
- GUI interface for configuration
- Advanced scheduling options
- Usage analytics and reporting
- Multiple user profiles
- Remote monitoring capabilities