import { useState, useEffect, ChangeEvent, FC } from 'react';

// Define the props interface for this component
interface ParsingDurationInputProps {
  /**
   * Callback function that is called when any field changes.
   * It passes the total duration in seconds to the parent.
   */
  onDurationChange: (duration: number) => void;
}

const ParsingDurationInput: FC<ParsingDurationInputProps> = ({ onDurationChange }) => {
  // Explicitly type the state as string (since inputs can be empty)
  const [hours, setHours] = useState<string>('0');
  const [minutes, setMinutes] = useState<string>('0');
  const [seconds, setSeconds] = useState<string>('0');

  // This effect monitors changes in the input fields,
  // calculates the total seconds, and passes it up
  // to the parent component (the modal).
  useEffect(() => {
    // Safely parse values, treating empty strings as 0
    const h = parseInt(hours, 10) || 0;
    const m = parseInt(minutes, 10) || 0;
    const s = parseInt(seconds, 10) || 0;

    const totalSeconds = (h * 3600) + (m * 60) + s;
    console.log("ParsingDurationComponent: useEffect: totalSeconds:", totalSeconds);
    
    // Pass the final value to the parent component
    onDurationChange(totalSeconds);

  }, [hours, minutes, seconds, onDurationChange]);

  // --- NEW (TypeScript) ---
  // Type the event 'e' as a ChangeEvent on an HTMLInputElement
  const handleMinutesChange = (e: ChangeEvent<HTMLInputElement>) => {
    const value = e.target.value;
    // Limit minutes (0-59)
    if (value === '' || (parseInt(value, 10) >= 0 && parseInt(value, 10) <= 59)) {
      setMinutes(value);
    }
  };

  const handleSecondsChange = (e: ChangeEvent<HTMLInputElement>) => {
    const value = e.target.value;
    // Limit seconds (0-59)
    if (value === '' || (parseInt(value, 10) >= 0 && parseInt(value, 10) <= 59)) {
      setSeconds(value);
    }
  };
  
  const handleHoursChange = (e: ChangeEvent<HTMLInputElement>) => {
    const value = e.target.value;
     // Limit hours (>= 0)
    if (value === '' || parseInt(value, 10) >= 0) {
      setHours(value);
    }
  };

  return (
    <div style={{ marginTop: '15px' }}>
      <label style={{ display: 'block', marginBottom: '5px' }}>
        Максимальна тривалість збору даних:
      </label>
      <div style={{ display: 'flex', justifyContent: 'space-between' }}>
        {/* Hours Field */}
        <input
          type="number"
          value={hours}
          onChange={handleHoursChange}
          placeholder="Hours"
          min="0"
          style={{padding: '8px' }}
        />
        {/* Minutes Field */}
        <input
          type="number"
          value={minutes}
          onChange={handleMinutesChange}
          placeholder="Min"
          min="0"
          max="59"
          style={{ padding: '8px' }}
        />
        {/* Seconds Field */}
        <input
          type="number"
          value={seconds}
          onChange={handleSecondsChange}
          placeholder="Sec"
          min="0"
          max="59"
          style={{ padding: '8px' }}
        />
      </div>
    </div>
  );
}

export default ParsingDurationInput;