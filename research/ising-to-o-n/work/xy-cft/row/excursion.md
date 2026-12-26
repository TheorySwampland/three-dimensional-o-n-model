# 根处各次往返和命中量的径向双边界

**有限图推导，待复核。** 沿用[端点半径](radius.md)，除根 $b$ 外可以同时硬避开 $S$ 及按任意速率作时间衰减。令 $t_b=0$，
$$
          D_b=G_{bb}-M_{bb}=r-M_{bb}.
$$
在 $m_b\le1$ 时，
$$
 \boxed{\qquad
              (2-m_b)D_b\ \le\ r\,\partial_r D_b\ \le\ 2D_b.
 \qquad}                                                            \tag{1}
$$
这次不含外点的行和。它控制原真空下从一个点出发再回来的普通桥命中。取三维最近邻临界自由子图，任意删时或削边后，再在 $b$ 单独改变平方半径到 $r\in(0,1]$，有
$$
             r^2 D_b(1)\le D_b(r)\le r^{7/5}D_b(1).
$$

## 真实场路

固定 $b$ 的角为零，在去掉 $b$ 的图上产生纵场
$h_j=2\sqrt r\, T_{bj}$，作用为 $\sum_j h_j\sqrt{q_j}\cos\theta_j$。
对其正场腿和内边作配对，$N$ 为场腿之间的路径总数。给每条路径 $\pi$ 分配实际时间 $\ell^\pi$。一条路径若触及 $S$ 就标红，未触及则以概率 $1-e^{-t\cdot\ell^\pi}$ 独立标红。以 $L$ 记红路条数，$0\le L\le N$。这是[场路计数](../arm/wire.md#从原图到缩点)的同一图。也可用有向展开，场腿正负相配，路径方向求和后为同一权。真空配分中 $r$ 的显式因子为 $r^N$。于是
$$
       \mathbb E N=m_b=\tfrac12\sum_j h_j
                     \langle\sqrt{q_j}\cos\theta_j\rangle_h,\qquad
               \mathbb E[L(N-1)]\le m_b\,\mathbb E L .             \tag{2}
$$
第二式按[先抽一条标记路](../arm/distinct.md#有限图)，只抽一条红路，保留其时间及标红概率。其余路径恰在减小半径的图上以同一场重新计算。余图的 $N$ 均值至多原值，由场磁化的 Ginibre 和场端半径因子得出。第一条路的时间只记其自身配对份额，故即使另有时间衰减条件，这一步也不需改动其余路径的权。

在 $b$ 闭合这些路径并加一对根腿。给定根时间比例 $U=u$ 时，各条路径以概率 $u$ **独立**属于根闭迹。这也是[插回线时的分配](../../non-gaussianity/fock/splice.md#挪动范围)在一条桥、两个分量时的情形。直接验证，在 $N$ 根有编号回线中指定恰有一批 $k$ 根属于根闭迹，概率是 $k!(N-k)!/(N+1)!$。此时 $U$ 是 $\operatorname{Beta}(k+1,N-k+1)$。相乘就是密度 $u^k(1-u)^{N-k}$。根外配对及每个接合的时间在插回以前已可给定。故令
$$
          p_l(u)=1-(1-u)^l,\qquad P(r,u)=\mathbb E p_L(u) ,
$$
则 $P$ 正是[根闭迹的条件删去概率](radius.md#根闭迹)。特别地
$$
    D_b/r=\int_0^1 P(r,u)\,du=\mathbb E\frac{L}{1+L},\qquad
   \left(\tfrac12-\tfrac{m_b}6\right)\mathbb E L
        \le D_b/r\le\tfrac12\mathbb E L .                           \tag{3}
$$
最后一式由
$0\le l/2-l/(1+l)\le l(l-1)/6$
及 (2) 得到。

## 以红路均值作一次扣除

逐个 $u\in[0,1]$，
$$
    (1-m_b)P(r,u)\le r\partial_r P(r,u)
      \le P(r,u)-(1-m_b)\big[u\mathbb E L-P(r,u)\big].             \tag{4}
$$
事实上导数是 $\mathbb E[(N-m_b)p_L(u)]$。非零项要求 $N\ge1$，得下界。按 (2)，
$$
    u\mathbb E[(N-m_b)L]\le u\mathbb E L .
$$
但 $uL-p_L(u)$ 非负，非零项要求 $N\ge L\ge2$。故上式减去 $(2-m_b)\mathbb E[uL-p_L(u)]$ 仍为导数的上界，得到 (4)。用 (3) 积分即证 (1)，上界还可扣
$$
                  r(1-m_b)\mathbb E\,\frac{L(L-1)}{2(1+L)} .
$$
若 $m_b>1$，本计算仍给出 (2) 至 (4)，最后的扣项可能为负。

以上只比较固定一枚根的径向变化。若换成两枚不同端点的命中，不能把所有经过 $S$ 的部分都当作在其中一枚根上插回的闭迹。
