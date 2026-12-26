# 把真正跨线与接到场端的腿分开

研究推导，待复核。取任意有限铁磁圆周图，角变量 $\omega_i=e^{\mathrm i\theta_i}$，作用
$$
 \sum_{ij} J_{ij}r_i r_j\cos(\theta_i-\theta_j)
                 +\sum_i h_i r_i\cos\theta_i ,
       \qquad J_{ij},h_i\ge0,\quad 0<r_i\le1 .
$$
下文 $i\ne j$。使用[指定跨线](../pressure/interval.md#指定跨线数)的实配对。写 $C(p,q)=\langle\omega_i^p\omega_j^q\rangle$，$p,q\ge0$ 时用 $R_{p,q}^{[d]}$ 表示 $C(p,-q)$ 中恰有 $d$ 条 $i,j$ 标签间的线的质量，余下标签全部接场端。外标签不乘半径。置
$$
   C^-(p,q)=C(p,-q)-C(p,q)=\sum_{d\ge1}R_{p,q}^{[d]},
       \quad T_{ij}= r_i r_j \langle\sin\theta_i\sin\theta_j\rangle .
$$
等号因同号两腿的双线性收缩为零，异号为二，接场时两者均为一。

## 完全接通的部分

对每个整数 $k\ge1$，
$$
 \boxed{\qquad
       R_{k,k}^{[k]}\ \ge\
       (R_{1,1}^{[1]})^{k^2}
                       =\left(\frac{2T_{ij}}{r_i r_j}\right)^{k^2}.
       \qquad}                                                       \tag{1}
$$
抽去所有场到场的路，保留无场余图。具体地，按无外标签的真实配对律抽全部场路及其访问数 $n_b$，积分掉闭圈。在每个点把 $r_b$ 乘 $\sqrt{t_b}$，给定全部场路时，先取独立先验，$n_b>0$ 时用 $\operatorname{Beta}(1,n_b)$，$n_b=0$ 时取一，再以余图零场配分作联合改权。等价地，先给定场路的未归一权及各 Beta 先验，再乘余图配分，最后全体归一。令 $G^{(k)}(t)$ 为相应削弱角图的**零场** $k$ 荷两点。则
$$
             R_{k,k}^{[k]}
                   =\mathbb E[(t_i t_j)^{k/2}G^{(k)}(t)] .
$$
确实指定外腿全部互接时，场路的抽取及其编号数一如无外标签时。在点 $b$ 支付这 $n_b$ 次访问，再遇到余图的 $m$ 对端头，配对分母多出的比例正是 $\mathbb E_{\rm prior} t_b^m=m! n_b!/(m+n_b)!$。余图边已乘相应平方根，尚须给每枚外腿乘所在点的平方根。以上分母计算也涵盖零步场路，见[给定轨迹后的 Beta 积分](strand.md)。由[整数荷下界](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)，
$G^{(k)}(t)\ge G^{(1)}(t)^{k^2}$。用 $0<t_i,t_j\le1$ 和 Jensen 即得 (1)。
## 单处调半径

再设最大度、每处入射强度和及场强有固定上界。记 $x_i=r_i\langle\omega_i\rangle$，$a_j=r_j^2$，$\partial_j=\partial_{a_j}$，$W=C(1,-2)$。则
$$
 \boxed{\qquad
       0\le a_j\partial_j x_i
            \le C r_i\sqrt{W R_{1,2}^{[1]}} .
       \qquad}                                                       \tag{2}
$$
用[一枚同号荷经过指定点 (2)](strand.md)的圆周计算，$a_j\partial_j x_i$ 至多为 $i$ 至场端的开路在 $j$ 的访问数乘该路权再求和。该步只用一个角图，要求 $i\ne j$。在选中的一次访问切开配对，给两段各补一枚单位的 $\bar\omega_j$。前段从 $i$ 到 $j$ 收缩为二，后段从 $j$ 到场端仍收缩为一。旧图在 $j$ 有 $n$ 对时，新图有 $n+1$ 对，多付的分母为 $2(n+1)$，故旧权恰为新权乘 $r_i(n+1)$。新的两枚腿使用固定编号，保留了前段确实跨到 $j$ 的条件，反向合并即可读回。由 Cauchy，只须在整个 $W$ 的配对权中把 $j$ 处配对数的二阶矩从上估到 $C W$。给所有触及 $j$ 的作用及本点场加固定倍率，以非负幂系数吸收该多项式。场接到共同鬼点后，按[固定余荷下的占用矩](../../../ising-to-o-n/work/switch/visit/mark.md#余荷固定时的边占用矩)沿此倍率积分，未归一带荷配分只增有界倍数。这里用到了有界度，但允许正边强趋零。

与[反号超模](../pressure/cross.md#两处的反号比较)合用，有
$$
       \frac{C^-(1,1)}{C(1,-1)}
          \le \frac{R_{1,2}^{[1]}}{W}
          \le \frac{C^-(2,2)}{C(2,-2)} .                             \tag{3}
$$
分母要求正。不把 (3) 中最后的分子直接换成 $R_{2,2}^{[2]}$，那里还含单条跨线的贡献。
