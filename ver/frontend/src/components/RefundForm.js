
import React, {useState} from 'react';
import axios from 'axios';
export default function RefundForm(){
  const [name,setName]=useState('');
  const [explanation,setExplanation]=useState('');
  const [image,setImage]=useState(null);
  const [resp,setResp]=useState(null);
  const submit = async (e)=>{
    e.preventDefault();
    const fd = new FormData();
    fd.append('customer_name', name);
    fd.append('explanation', explanation);
    if(image) fd.append('image', image);
    try{
      const res = await axios.post('http://localhost:8000/api/refunds/', fd, { headers: {'Content-Type':'multipart/form-data'}});
      setResp(JSON.stringify(res.data, null, 2));
    }catch(err){
      setResp('Error: '+err.message + (err.response? '\n'+JSON.stringify(err.response.data):''));
    }
  }
  return (
    <div>
      <form onSubmit={submit}>
        <div><label>Name: </label><input value={name} onChange={e=>setName(e.target.value)} required /></div>
        <div><label>Explanation: </label><textarea value={explanation} onChange={e=>setExplanation(e.target.value)} /></div>
        <div><label>Image: </label><input type="file" onChange={e=>setImage(e.target.files[0])} /></div>
        <button type="submit">Submit</button>
      </form>
      <pre style={{whiteSpace:'pre-wrap',marginTop:20}}>{resp}</pre>
    </div>
  );
}
