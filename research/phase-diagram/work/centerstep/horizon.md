# 两张条件圆周图的外部预测与高谱尾

**研究推导，待复核。** 取三维最近邻偶周期零场图，固定有限 $N\ge5$，$m_*(\beta)=0$。沿用[条件相位预测](../oneaxis/free.md)的普通律 $\mu$、体积 $n$、模长记录 $\mathcal R=(D,x)$，以及
$$
    b=2(2a+e)/3>0.50482 .
$$
给定记录，普通律下有两张独立铁磁圆周图 $A,B$，角分别记作 $\theta,\phi$。允许先按另外的记录律 $\lambda$ 取样，
$$
       \limsup_n n^{-1}D(\lambda\Vert\mu_{\mathcal R})\le d,
            \qquad 0\le d\le1 .
$$
下文条件角律仍为普通的。记 $U_i=e^{\mathrm i(\theta_i-\phi_i)}$，
$H=\mathbb E_\mu[UU^*\mid\mathcal R]$，也就是[加权合成](../oneaxis/rank.md#真实模长下的二次迹)中的两张条件角关联逐项乘积。

## 同时钉扎各个壳面

固定 $R\ge1$，各周期充分大。把全图分成边长在 $R$ 至 $2R$ 的长方块 $Q$，将各块向外扩大 $3R$ 格，外界面记作 $F_Q$。将原块分成有界多类，每一类内的扩块既不相交也不相邻。每一方向先均分，随后按扩块冲突图贪婪着色即可。

记 $m_{Qi}^A$ 为给定记录后第一张圆周图钉住 $F_Q$ 全部角为零时的 $\mathbb E e^{\mathrm i\theta_i}$，$i\in Q$，第二张同理。给定 $\mathcal R$ 及两张图在扩块外的任意真角，或只给出后者的一部分，普通条件预测 $|\mathbb E[U_i\mid\cdots]|$ 均不超过 $m^A_{Qi}m^B_{Qi}$。事实上固定整个 $F_Q$ 的角后，由[任意角度与全对齐比较 (3)](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意角度与全对齐比较)，分别对两张图取上界即可。这里还有
$$
 \boxed{\quad
    \limsup_n n^{-1}\mathbb E_\lambda
        \sum_Q\sum_{i\in Q}(m^A_{Qi}m^B_{Qi})^2
        \le C(d+R^{-2})^{b/2}.
        \quad}                                                       \tag{1}
$$
这一式不需要单层圆周的加权预测猜想。

固定一类，写 $S=\bigcup Q$，$F=\bigcup F_Q$，并集只取该类。给定记录，在一张圆周图上以 $p$ 记普通密度。置 $p^+_S=p_S(\cdot\mid \theta_F=0)$，则
$$
   \frac{p^+_S(\xi)}{p_S(\xi)}
       \le \frac{p^+_S(0)}{p_S(0)}
       \le \frac{p_{S,F}(0,0)}{p_{S,F}(0,\pi/2)}
       \le \exp(Cn/R^2).                                           \tag{2}
$$
第一步在 $F$ 各点同时加零向外场，由零加至无穷。对数密度比的导数是 $F$ 上余弦和的两个均值之差，只有第一个条件于 $\xi$。该项在 $\xi=0$ 最大，仍由全对齐比较。极限由有限图连续性。第二步由[正交钉扎的负比较 (7)](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#正交钉扎的负比较)。最后在 $S$ 取零，向外线性升至在 $F$ 取一，其余外侧也取一，逐边差至多 $1/R$，应用[扭转的几何代价 (8)](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#扭转角与几何代价)即可。此处参考是全图普通边缘。

两张图条件独立，各用一次 (2)。新律先按 $\lambda$ 抽记录，再按两张 $p^+_S$ 的乘积抽核心，最后按普通律给定记录和核心的条件分布补齐其余角。没有保留任何确定取值的界面角。相对于 $\mu$ 的熵至多为 $D(\lambda\Vert\mu_{\mathcal R})+Cn/R^2$。在核心上，新律给定记录后的 $\Re U_i$ 预测恰为 $m^A_{Qi}m^B_{Qi}$。由[任意小熵律的平方预测 (1)](../oneaxis/free.md#任意小熵律下给定半径后的相位预测)，再加遍所有类即得 (1)。预算大于一时直接用有界性。

## 高谱尾

取 $H_Q$ 为 $H$ 的主子阵，$k\ge1$。则
$$
 \limsup_n n^{-1}\mathbb E_\lambda
      \operatorname{Tr}(H\mathbf1_{H>k})
   \le \frac C k\limsup_n n^{-1}\mathbb E_\lambda
           \sum_Q \operatorname{Tr}(H_Q^2)
             +C(d+R^{-2})^{b/2}.                                   \tag{3}
$$
特别地，对真正普通的 $\lambda=\mu_{\mathcal R}$，
$$
 \boxed{\quad
    \limsup_n n^{-1}\mathbb E_\mu\operatorname{Tr}(H\mathbf1_{H>k})
                \le C k^{-b/(b+1/3)} .
           \quad}                                                     \tag{4}
$$
指数大于 $0.602$。

为证明 (3)，按[条件谱尾的分块](../oneaxis/rank.md#条件谱尾结论)，固定记录。令 $P=\mathbf1_{H>k}$，$T=\operatorname{Tr}(PH)$。按块的类别 $c$，$H\preceq C\bigoplus_c H_c$，因为将 $U$ 的线性组合分成有界多项后可用 Cauchy。对第 $c$ 类读出全部 $F_Q$ 的角，写 $H_c=D_c+M_c$，分别为条件协方差的平均及条件均值的 Gram 矩阵。给定界面后各核心独立，所以 $D_c$ 分块对角，每块介于零与相应 $H_Q$ 之间。$M_c$ 的迹由各点的全对齐预测平方和控制。因此
$$
      T\le C\sqrt{(T/k)\sum_Q\operatorname{Tr}(H_Q^2)}
              +C\sum_Q\sum_{i\in Q}(m^A_{Qi}m^B_{Qi})^2 ,
$$
其中用到 $\operatorname{rank}P\le T/k$。吸收 $T/2$ 后取平均，由 (1) 得 (3)。普通记录律下[真实模长下的二次迹 (6)](../oneaxis/rank.md#真实模长下的二次迹)使第一项至多 $C R^{1/3}/k$。取 $R=\lceil k^{1/(b+1/3)}\rceil$ 得 (4)。

改变记录律时，仍需为 (3) 的第一项另证适用的近程估计。此处也没有把普通关联的谱尾直接当成任意倾斜条件均值的平方界。
