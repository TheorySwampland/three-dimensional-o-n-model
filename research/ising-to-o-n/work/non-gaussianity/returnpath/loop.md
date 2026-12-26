# 一张初始角表同时排除远游后回到起点附近的大质量

**研究推导，待复核。** 三维零场最近邻铁磁单位球面，固定有限整数 $N\ge3$，[偶周期磁化率端点](../../continuity/endpoint.md)的[周期极限态](../../continuity/sphere.md)。沿用[树上净荷](transit.md)的 $p$ 和 $B(d)$。只用 $p$ 的上界，未用 W。

## 结论

固定大盒 $Q_{CR}$ 和 $0<\delta<1$，$D=\lfloor R^\delta\rfloor$。在充分大偶周期图按原图取第一平面平方振幅表 $a$。给定 $M>0$，存在 $\sigma,e_0>0$，当 $p<1+e_0$ 时，除去 $O(R^{-M})$ 的振幅概率，在所有 $0\le b\le a$ 的角图、所有大盒内的 $k,y$ 且 $|k-y|_\infty\le D/8$ 同时有
$$
   \boxed{\quad
        \mu^b_{ky}\{\text{到达距 }k\text{ 至少 }D\text{ 处}\}
                              \le R^{-\sigma} .
    \quad}                                                         \tag{1}
$$
其中 $\mu^b_{ky}$ 是[普通角桥](../continuation/shift/angle.md#一张角图上从首达到平方)，含真实停留，以普通角二点 $g_b(k,y)$ 为质量。允许 $k=y$，无需将路限制在大盒内。这是一条未归一的桥质量上界。分母很小时不提供条件概率上界。

## 环带内的删步

对整数带 $I\subset[D/4,D/2]$，记
$$
      V_I=\frac1D \sum_{x\sim x',\, |x-k|_\infty\in I} z_x z_{x'},
         \qquad F=\bar z_k\bar z_y .
$$
求和取有向步，$z$ 含所在角图的真实半径，$\widehat{\ \ }$ 表**初始**表 $a$ 的角平均。选定 $mL$ 个半径带依次排列，各带长度及间隔均 $\gtrsim_{m,L}D$。每条到达 $D$ 处的路在每个半径带至少有 $c_{m,L}D$ 个出步。在 $b$ 图上每次删去其中一步，完整保留各次停留，开出的两条路在 $x,x'$ 处各取正荷，$k,y$ 处各取负荷。按[指定步的删边](../continuation/velocity.md#指定步的删边)放开配对，再用 XY 余弦 Ginibre 把每个带实际振幅的荷矩从 $b$ 放大到 $a$，得到
$$
    \mu^b_{ky}\{\text{到达距 }k\text{ 至少 }D\text{ 处}\}
                     \le C_{m,L}\widehat{F V_I}
$$
对全部所选带成立。这里没有使用受限路径质量本身关于振幅的单调性。

## 选一组保留两根的同号方向

把所选带分成 $L$ 组，每组 $m$ 个。组内用 $V_j$ 表对应 $V_I$，写
$$
       U_j=\widehat{F^j V_1\cdots V_j},\qquad
       W_j=\widehat{F^{j-2} V_1\cdots V_{j-1}\bar V_j}
                                      \quad(2\le j\le m).
$$
$U_1=\widehat{F V_1}$。各项非负。按[角图的和差式](../continuation/budget/response.md#同一张角图上的递推)，因 $|F|^2=a_k a_y\le1$，有
$$
          U_{j-1}^2\big(\widehat{F V_j}\big)^2 \le U_j W_j .         \tag{2}
$$
给定 $e>p-1$，在原始振幅上有
$$
          \mathbb E_a U_m\lesssim_{m,L} D^{-m+em},\qquad
          \mathbb E_a\prod_{\ell=1}^L W_{j_\ell}^{[\ell]}
                                 \lesssim_{m,L} D^{emL}.            \tag{3}
$$
后式在每组任选一个下标 $2\le j_\ell\le m$，方括号表示组号。

首式先展开步表、按原图平均。把每步的同号两腿移到同一点，按[有界次移腿](../continuation/velocity.md#指定步的删边)只花常数。所有环带中心远离 $k,y$，互距亦 $\gtrsim_{m,L} D$。用[树上净荷 (1)](transit.md#一棵树上的净荷)，每个二荷中心付 $B(c_{m,L}D)\lesssim_{m,L}D^{-2+e}$，另有 $O(D^3/D)$ 的位置费用。把 $k,y$ 处的 $2m$ 枚腿各按普通端算，全部挂在尺度为一的同一子树上。该子树和各二荷叶子直接挂到尺度 $c_{m,L}D$ 的总根。子树内部不要求 $k,y$ 相邻，因为该定理只给子树尺度**上界**。这棵子树的净荷为 $-2m$，向外另付 $C_{m,L}D^{-m}$，即首式。

后式先在同一角图用 Ginibre 开成 $2^L$ 个各组可分别共轭的单表荷矩的平均，见[角桥同访 (4)](cell.md#五条角桥共同进入一批小格胞)。各组使用的环带仍全部分离。积分回原图时 $k,y$ 的净荷不再有保证，只给原始普通腿付常数，并照旧给各环带中心付二荷价。得 (3)。两次应用都先固定 $R,m,L$，再在充分大偶周期图使用热力学界。

## 选取参数

先取 $m\ge2$ 使 $m\delta>M+20$。再取 $\gamma>0$ 足够小使 $4\cdot 2^m\gamma<1$，取 $L$ 使 $L\gamma/2>M+20$。规定 $0<e_0<\gamma/(2m)$，在反设时取 $p-1<e<e_0$。若每组都有一个 $W_j>R^\gamma$，(3) 后式和 Markov 给出概率至多 $C_{m,L}R^{-L\gamma/2}$。否则有一组全部 $W_j\le R^\gamma$。若该组每个 $\widehat{F V_j}\ge R^{-\gamma}$，(2) 给
$$
      U_m\ge R^{-(4\cdot2^{m-1}-3)\gamma}
$$
因为所用指数从一开始、每次乘二再加三。由 (3) 首式及对组号求并，该事件概率至多 $C_{m,L}R^{1-\delta m+em}$。对大盒内一切 $k,y$ 再求并，便可取 $\sigma=\gamma/2$ 得到 (1)。

在[远游返回的首交问题](../continuation/weight/arrival.md#近处的第一接触)中，可以分别取一条路首次碰到穿越桥整迹及其首达前缀的两点。如果前一点靠近真到点而后一点很远，(1) 就作用在**探测路**的剩余部分。此时穿越桥首达以后的整段仍留在原来那条桥上。
