export default function Filters({

    categories,

    selected,

    onChange

}) {

    return (

        <div>

            <label>

                Event Category

            </label>

            <select

                value={selected}

                onChange={(e)=>onChange(e.target.value)}

            >

                <option value="">

                    All

                </option>

                {

                    categories.map(category=>(

                        <option

                            key={category}

                            value={category}

                        >

                            {category}

                        </option>

                    ))

                }

            </select>

        </div>

    );

}