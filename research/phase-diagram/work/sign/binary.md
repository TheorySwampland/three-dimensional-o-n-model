# 在一张稀疏表上只换两种端场

**研究推导，待复核。** 三维普通自由立方盒 $Q_L$，固定 $N\ge4$，$m_*(\beta)=0$。假设沿一列盒长出现[精确中心异常](../oneaxis/reverse.md#必要条件)。取三根正交单位轴 $A,Y,Z$，以同一字母记自旋分量。把[非负两轴检验](../centerstep/quadrant.md)放到[独立标记表](../oneaxis/sample.md)上。在本页中第二轴只开或关。除限制其响应份额外，还限制实际开了第二轴的点数。

## 同一张表上的必要条件

取 $S=Q_{\lfloor L/8\rfloor}$，$h_*=A_0(\log L/L)^{3/2}$，$A_0$ 充分大。按[强制空间分离](../oneaxis/sample.md#强制空间分离)以强度 $4h_*$ 抽独立 Poisson 标记，再同时删除距其它标记至多 $\lfloor L^{1/2-\xi}\rfloor$ 的标记，$0<\xi<1/2$ 固定。剩余点集记为 $D$，$m=|D|$。取该文 (1) 允许的误差指数 $c>0$，再取
$$
      0<9d<c,\qquad R=L^d,\qquad
      0<\varepsilon<1,\qquad \tau=R^{1-\varepsilon}.
$$
取所引中心异常对应的固定根 $x$。有趋于一的概率，$m\asymp L^{3/2}\log^{3/2}L$，且在 $L^{-2}\le s\le R^{-6}$ 中有一组 $ds/s$ 长度至少 $c_1\log L$ 的参数，满足以下结论。

每个这样的 $s$ 可选 $B\subset D$，在原零场图上只乘
$$
                  W=\prod_{j\in D}(1+sA_j+s v_jY_j),
               \qquad v_j=R\mathbf1_{\{j\in B\}} .
$$
用归一后的期望写
$$
  a=\langle A_x\rangle,\quad b=\langle Y_x\rangle,\quad t=b/a,
  \quad n_j=\frac{s}{a}\left\langle\frac{Z_xZ_j}{1+sA_j+sv_jY_j}\right\rangle .
$$
对第 $j$ 处标记的一般系数 $u_j^A,u_j^Y$，该因子写成 $1+u_j^A A_j+u_j^Y Y_j$。在当前表上记
$$
       c_j=-\frac{s}{a}\partial_{u_j^A}b,\qquad
       q_j=\frac{s}{a}\partial_{u_j^Y}b .
$$
例如 $a q_j/s$ 是 $Y_x$ 与 $Y_j/(1+sA_j+sv_jY_j)$ 的协方差。则 $n$ 是概率，存在只依赖固定参数的 $\delta>0$ 使
$$
 \boxed{\begin{aligned}
    & R^{-2}\le b\le C R^{-1},\qquad 1-o(1)\le t\le 2/\delta,
              \qquad s\,\frac{d}{ds} b\le-\delta b,\\
    & c_2 R^3\le |B|\le C m R^{-1+\varepsilon},
                 \qquad n(B)=t/R,\qquad \max_j n_j\le C R^{-4},\\
    & \sum_{j\in B} q_j\le C/R,\qquad
              q_j\ge c_2 R^{-\varepsilon}/m\quad (j\in B),\\
    & q_j\le C R^{-\varepsilon}/m\quad(j\in D\setminus B),\qquad
            \sum_{j\in D\setminus B}c_j\ge\delta/2 .
 \end{aligned}}                                                     \tag{1}
$$
第一行的导数中固定 $B$。最后一项至少要有 $c_2R^4$ 处正贡献，因为 $|c_j|\le(1+o(1))n_j$。于是大部分反向的混合响应可在仍只施加 $A$ 权的点上读到。全部参数共用一张 $D$，选择 $B$ 可以依赖参数。这里只得到了异常的必要条件。

## 对单个仿射因子微分

先允许 $0\le v_j\le R$ 连续变化，仍取 $s\le R^{-6}$。令 $u_j=s(A+v_jY)$，$\langle\cdot\rangle_{-j}$ 去掉该处的一枚因子，记 $m_j^-=\langle s_j\rangle_{-j}$，这里 $s_j$ 是单位自旋。则
$$
       d_j=1+u_j\cdot m_j^-\ge1,\qquad
       n_j=s\langle Z_x Z_j\rangle_{-j}/(a d_j).
$$
$d_j$ 的下界由各轴的符号正展开得到。所有 $Z$ 二点非负，因为给定其余坐标后为零场铁磁符号图。旋转 $Z,A$ 和 $Z,Y$ 分别给出
$$
                 \sum n_j=1,\qquad \sum v_j n_j=t .                \tag{2}
$$
有标记且图连通时 $a>0$。令 $l_j=\operatorname{Cov}_{-j}(Y_x,s_j)$，则
$$
        \nabla_{u_j} b=\frac{l_j}{d_j}
                     -\frac{(l_j\cdot u_j)m_j^-}{d_j^2}.
$$
按[有仿射因子的协方差比较](../../../ising-to-o-n/work/continuity/last-axis.md#两个比较)，$|l_j|\le\langle Z_xZ_j\rangle_{-j}$，故
$$
          (c_j^2+q_j^2)^{1/2}\le (1+C R^{-5}) n_j .                \tag{3}
$$
同样适用于 $b$ 换成 $a$ 的导数。把所有系数同时按 $A\mapsto Y,\ Y\mapsto-A$ 旋转，或同时放大，得到
$$
           1=\sum_j(q_j+v_j c_j),\qquad
       s\,\frac{d}{ds} b=a\left(\sum_j v_j q_j-\sum_j c_j\right).  \tag{4}
$$

记 $M(s)$ 为所有 $v_j=0$ 时的 $a$。有
$$
                     b\le C R M(s).                                \tag{5}
$$
确实，把 $v$ 换成 $zv$，$0\le z\le1$。在 $[0,1/R]$ 用 (2)、(3) 得 $|da/dz|\le 2Ra$，终点 $b\le a\le e^2 M(s)$。在 $[1/R,1]$ 用 $|db/dz|\le(1+C R^{-5})b/z$，积分即得。各点 $v_j=1$ 时，$b=M(\sqrt2 s)/\sqrt2\ge M(s)/2$，由共同旋转及[单轴标记微分](../oneaxis/marks.md#固定标记时的微分)的 $|s M'|\le M$。

## 在顶点上对开点计费

令
$$
       F(s)=\max_{B\subset D} b(s,B)\exp(-\tau |B|/m).
$$
下文使用 $m\gg R$。有一致比较
$$
                         c_3 M(s)\le F(s)\le C R M(s).             \tag{6}
$$
上界即 (5)。下界先把每点独立按 $1/R$ 选进 $B$，再以对应配分重权。此时各 $b(s,B)$ 的平均正是 $v_j=1$ 的 $b$，因每个因子对自己的 $v_j$ 仿射。给定自旋时，重权后的各选择仍独立，概率至多 $C/R$，因为所有因子都在 $[1/2,3/2]$ 内。因此 $\mathbb E\exp(\tau |B|/m)\le \exp(C\tau/R)$。结合 $b(s,B)\le F(s)\exp(\tau |B|/m)$ 即得下界。

固定一份极大表。只把第 $j$ 个 $v_j$ 换成另一端，增量为 $\Delta=\pm R$。记翻转后的读数和局部归一因子为 $b',d_j'$。分子分母的仿射性给出精确等式
$$
                          b'-b=a q_j \Delta\,d_j/d_j'.
$$
两种 $d_j$ 的比均在固定正常数之间。若 $j\notin B$，则 $b'\le b e^{\tau/m}$。若 $j\in B$，则 $b'\le b e^{-\tau/m}$。于是
$$
    q_j\le C t\tau/(mR)\quad(j\notin B),\qquad
    q_j\ge c_4 t\tau/(mR)\quad(j\in B).                            \tag{7}
$$
写 $P=R\sum_{j\in B}q_j$，则
$$
     c_4 t\tau |B|/m\le P\le(1+C R^{-5})t .
$$
上界用 (2)、(3)。特别地，$\tau |B|/m\le C$，即使不取负斜率也有 $F\le b\le C F$。用 (4)、(7)，
$$
        1\le P/R+C t\tau/R+(1+C R^{-5})t ,
$$
故 $t\ge1-O(R^{-\varepsilon})$。

## 选择参数

在固定表上 $F$ 是有限个光滑函数的最大值。在可导点，任一极大表的对数斜率都等于 $sF'/F$。由 (3)、(4) 及 $P\ge0$，该斜率至少为 $-2$。若它至多为 $-\delta$，则
$$
           P+\delta t\le\sum c_j\le1+C R^{-5},\qquad
           \sum_{j\notin B}c_j\ge \delta t-(1+C R^{-5})t/R .
$$
所以在 $R^{-2}\le F(s)\le R^{-1}$ 内，除最后的点数下界外已得 (1)。在这些参数上 $a=b/t\ge c_\delta R^{-2}$，故 $\max n_j\le s/a\le C_\delta R^{-4}$。由 (2)、(3) 得两组点数的下界。

最后用[独立表上的整段比较及峰值](../oneaxis/sample.md#反向段)。有趋于一的概率，
$$
          M(1/4)\le C L^{-c},\qquad
          M(s_p)\ge c_x/\log L,\qquad
          s_p=h_p/(4h_*),\quad L^{-3}\le h_p\le h_* .
$$
数目 $m$ 的上下界由原 Poisson 总数集中及删除比例的期望 $O(L^{-3\xi+o(1)})$ 得到。由 $|sM'|\le M$ 可知 $L^{-2}\le s_p\le C L^{-c}\log L<R^{-6}$，而 $F(R^{-6})\le C R^7 L^{-c}=o(R^{-2})$。在 $[s_p,R^{-6}]$ 将 $\log F$ 截在 $-2\log R$ 与 $-\log R$ 间，由 (6) 得净下降 $\log R$。整段对数长度至多 $2\log L$，斜率至少为 $-2$，取 $0<\delta<d/4$ 即得 (1) 所需的对数时长。
