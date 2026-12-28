# Live network

    sudo apt install frr python3
    sudo python3 netlab.py 3          starts the network of Lab 3
    sudo python3 netlab.py 3 check    tests it and prints the CODE

Each router and PC is a network namespace of Linux. OSPF and BGP run in FRRouting (frrouting.org, GPL, installed by you).
`ios.py` reads the configurations, `engine.py` is the cables, switches, access lists, NAT, DHCP, GRE and queues, `labs.py` has the networks and tests.
Everything stays inside your computer. The page listens only on localhost, and needs the key in its address.

voice.ul: John F. Kennedy, inaugural address, 20 January 1961 (public domain, recording from github.com/openai/whisper).
