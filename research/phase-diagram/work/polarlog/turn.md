# 任意有限分量的同强场转动与稀少例外

研究推导，待复核。三维最近邻，任意固定 $N\ge3$，$m_*(\beta)=0$。取任意非平凡正交分解 $P\oplus P^\perp$，$r_i=|\Pi_P s_i|$，$v_i=|\Pi_{P^\perp}s_i|$。固定 $0<h\le1$，在两种方向 $e,f$ 上分别加齐次真场 $he,hf$。先在充分大的偶周期上工作，结论传至固定场下的热力极限。

## 同强度

有两份表的耦合使每个点及 $0<\delta\le1$ 都满足
$$
   \boxed{\quad
    \mathbb E\left[\max(|\log(r_i/r_i')|,|\log(v_i/v_i')|)-\delta\right]_+
        \le C\exp\left(-\frac{c\log^2(1/h)}{1+\log(1/\delta)}\right).
       \quad}                                                       \tag{1}
$$
周期下界可依赖 $h$。若 $|\Pi_P e|\ge|\Pi_P f|$，还可要求 $r_i\ge r_i'$，$v_i\le v_i'$。与[两端倾斜](../allowance/turn.md)不同，这里没有比较同一方向上场强的改变。两端均为实际的非零场，互补块可以有任意多根轴。

内部转动后只须比较 $X\in P$ 至 $Y\in P^\perp$ 的场角子区间，其中 $X,Y$ 是单位轴。用正向次序转过 $H(\phi)=h(\cos\phi\,X+\sin\phi\,Y)$。在含有至少两根轴的一块中取一张包含其场轴的二维圆周，另块只取其场轴的一维。把余下坐标全部固定。此时每点剩余总长 $d_i$ 恒定，两个所选小块的长度记为 $a_i,b_i$，满足 $a_i^2+b_i^2=d_i^2$，并以 $a_i$ 表示 $X$ 所在的块。余坐标的联合律不随 $\phi$ 变化。

按[条件转动的速度](../allowance/turn.md#两个方向的场)，
$$
             -\frac{d}{d\phi}a_i^2
                     =2\langle X_i\rangle\langle Y_i\rangle\ge0 .
$$
在开区间内，对 $\log a_i$ 和 $\log b_i$ 的速度取绝对值，均至多为
$$
           \frac{\langle X_i\rangle}{a_i^2}
                      \frac{\langle Y_i\rangle}{b_i^2}.
$$
只用了 $a_i,b_i\le1$，不除以总长 $d_i$。两个因子都由单步估计一致控制，其中圆周的一项还至多为 $h+\beta\sum_{j\sim i} m_j^{\rm circ}$，以该圆周长度最大的端点的条件单位余弦均值计算。这里还可延长转动至场全部在圆周内的一端，因其场和各处长度一同增加。给定正的 $d_i$ 后用同一个连续流即可。补回每块其它固定长度只会减小对数位移。

在上述整段极端场下，给定圆周以外坐标的单位读数只依赖圆周长度表。故按[条件角高矩 (1)](../anisotropy/clock.md#结论)及 $A_i\le M_i^2$，有
$$
      \mathbb E(m_i^{\rm circ})^{k^2}
          \le C k^{(N-2)/2}(C\sqrt k\,h^\alpha)^k
$$
对所有二的幂 $k$，其中 $\alpha>0$ 来自[小场压强](../sampling/sparse.md#任意点集上的全自旋输运)。按[转动的末步](../allowance/turn.md#费用)选 $k$ 即证 (1)。当分解有多个未读轴时，该论证仍可以保留它们在选定基中的共同取值。

## 两端再用事件改权

对各端分别给定任意概率至少 $e^{-D}$ 的事件，$D\ge1$。对有限位置集 $S$ 可在各自事件中找到两份表，使
$$
   \#\left\{i\in S:\max(|\log(r_i/r_i')|,|\log(v_i/v_i')|)>3\delta\right\}
       \le C\left[\frac{D^2}{h\delta^2}
            +\delta^{-1}|S|\exp\left(-\frac{c\log^2(1/h)}{1+\log(1/\delta)}\right)
            \right].                                                 \tag{2}
$$
各端取一套正交基，使至少一根轴的场分量不小于 $h/\sqrt2$，并保持 $P,P^\perp$ 都是坐标块。用[对数坐标事件界 (1)](event.md#正场的相对熵)分别把事件条件律与其未取条件前的基准律耦合，两个端部可各以 $7/8$ 的概率将所付的距离平方和控制到 $C D^2/h$。在中间用 (1) 的余量 $\delta/2$，求和后除以 $\delta/2$ 再取 Markov，与两端计划粘合即可。若只要求从上到下的超额，可保留相应单向版本。

固定 $\delta$，选 $h=\exp(-C_\delta\sqrt{\log(e+|S|)})$，$D$ 为 $|S|$ 的对数的任意固定幂，则 (2) 为 $\exp(O_\delta(\sqrt{\log(e+|S|)}))$。这与[给定外半径的稀少改键](../tree/table.md)有相同的例外点数量级。但此处未把场撤到零。如果直接按[辅助场 (3)](event.md#零场中的辅助场)从零加场，会额外支付整份场的增压。
