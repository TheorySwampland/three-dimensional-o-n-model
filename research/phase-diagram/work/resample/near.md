# 喷洒图上两大簇的接触须隔开一个幂次

研究推导，待复核。沿用[条件符号喷洒](spray.md)，三维最近邻，$N=2,3$，取 $\beta\in\mathcal D_N$、$m_*(\beta)=0$。在真零场平移不变态的记录上，以原温条件符号 FK 图为起点，按速率 $r_i r_j$ 独立喷洒到参数 $s$。写 $C_x=C_x^s$，给每一簇作大小标记
$$
        w_h(C)=1-e^{-h|C|},\qquad q_s(h)=\mathbb E w_h(C_0).
$$
无穷簇取标记率一。以下结果讨论喷洒图本身，改变到同一半径的更强 FK 图可能使不同簇合并，不把两图的分离事件当作有序。

## 结论

存在 $\delta>0$ 使对几乎每个 $0<s<1$，
$$
 \boxed{\quad
   \mathbb E\!\!\!\sum_{\substack{C\ne C'\\
          C\cap Q_{n^\delta},\,C'\cap Q_{n^\delta}\ne\varnothing}}
                   w_{1/n}(C)w_{1/n}(C')
                         =o(q_s(1/n)^2).
 \quad}                                                             \tag{1}
$$
求和取不同簇的有序对。特别，同一小盒碰到两条大小至少 $n$ 的不同簇的概率为 $o(q_s(1/n)^2)$。此处 $q_s(1/n)\ge c s n^{-\eta_N}$，$\eta_2=1/3,\eta_3=5/11$，见[随机钉扎式 (4)](pin.md#每个无磁化发散点)。又对任意两点 $x,y\in Q_{n^\delta}$，
$$
             \mathbb E[w_{1/n}(C_x)w_{1/n}(C_y)]\ge q_s(1/n)^2
$$
由正关联。因而当两点的簇各被一份独立颜色标记时，条件于两者都中标，属于同一簇的概率趋一。并未证明单点属于无穷簇的概率为正。

## 局部割的下界

先在充分大的偶周期盒做计算。独立标记每个点，概率 $1-e^{-h}$，以 $A$ 表示含标记的簇的并，$S=A^c$，记 $\partial S$ 为从 $S$ 指向 $A$ 的边。给定 $S$ 及外半径后，$S$ 内的半径及图按[揭示公式 (5)](spray.md#从外向内揭示)取。条件半径律满足 FKG，内部自由 FK 加独立喷洒，故内部半径与图的联合律正关联。下文的 $\operatorname{dist}$ 取最大范数。

存在 $c>0$ 和 $k<\infty$。给定任意 $d\ge1$，取 $L=\lceil C_0 d^k\rceil$。若 $x\in S$ 且 $\operatorname{dist}(x,A)\le d$，则对所有给定的外半径，
$$
 \mathbb E\left[
     \sum_{\substack{ij\in\partial S\\ i\in x+Q_L}}
         r_i\mathbf1_{\{i\leftrightarrow x\ \text{于 }S\}}
                          \ \middle|\ S,r_A \right]\ge c d^{-6}.
                                                                         \tag{2}
$$
右侧连通可以只用内部未喷洒的原 FK 边。

为证此式，取 $U=S\cap(x+Q_L)$。压低 $U$ 外的活动半径，用[喷洒的比较律 (6)](spray.md#从外向内揭示)给 $U$ 的下界。具体在 $U$ 的每个外边放 $Y+$ 场，并放 $-(\beta+s)|X|$ 的额外单点项。给定 $S\setminus U$ 半径时，$S$ 内原活动配分相对 $U$ 内自由配分的比随 $U$ 内半径非降，正交配分同样可以用全齐向外界下估半径。真割上的负项不强于所放的单点项，人工边再加负项只继续压低。故所取下界确实适用。

记此下界中的期望为 $\widehat\mu_U$，$m_x(U)$ 为去掉负项、只用 $Y+$ 的中心均值。由[同一转动式 (9)](spray.md#把任意多枚起点放进同一次转动)，直接取测试 $X_x$，有
$$
          m_x(U)\le C
                  \sum_{ij\in\partial U}\widehat\mu_U(X_x X_i).
$$
这里符号项 $\widehat\mu_U(X_x\operatorname{sgn}(X_i)Y_i)$ 按符号簇求和取绝对值，再由单点有界能量补回 $r_i$，仍由 $C\widehat\mu_U(X_x X_i)$ 控制。若 $i=x$ 则用同一单点界即可。

分开真割和人工外边。人工外边上的二点和至多为
$$
       \sum_{ij\in\partial(x+Q_L)}
                 \mu_{x+Q_L}^{Y+}(X_x X_i)
               = \beta^{-1} m_x(x+Q_L)\le C L^{-\kappa}.            \tag{3}
$$
不等式是因为去掉负项、把内部的 $Y+$ 钉点全部放开只增大活动半径，且在条件符号图中添回键只增大二点。等式是无额外负项的同一转动。某个 $\kappa>0$ 的幂界见 [XY 齐向边界](../interface/stiffness.md#结论) 和[三分量正边界 (2)](../sign/rate.md#正边界与实际方向)。

另一方面，$A$ 中距 $x$ 不超过 $d$ 的一点 $y$ 若单独钉到 $Y+$，则 $x$ 处均值等于原周期图点积 $G(x,y)$。再增加钉点只会增大均值，故 $m_x(U)\ge G(x,y)$。无限体积轴向读数在距离 $l$ 至少为 $c(1+l)^{-2}$，由[近线性计数 (2)](../../../ising-to-o-n/work/periodic-threshold/chord.md#结论)。任意方向沿三根轴逐段相乘给 $c d^{-6}$ 下界。此处用固定中间点后的非负纵向协方差及非负横向二点，参见[固定原点](../../../ising-to-o-n/work/phase-diagram/window.md#固定原点)，XY 同理。对固定 $d$ 的有限个位移，充分大的周期盒仍保留一半下界。取 $k>6/\kappa$，再取 $C_0$ 足够大，(3) 的费用可吸收。真割上 $\widehat\mu_U(X_x X_i)$ 至多为所求条件律下 $r_i$ 乘连接指标的均值，即证 (2)。

## 从接触处移到多项式距离

记有限周期盒体积为 $V$，置
$$
  D_s(h)=\frac1V\sum_{ij\ {\rm 无向}}\mathbb E\!
        \left[r_i r_j\mathbf1_{C_i\ne C_j}w_h(C_i)w_h(C_j)\right].
$$
对任意 $x$，
$$
 \boxed{\quad
 \Pr(x\in S,\ \operatorname{dist}(x,A)\le d,\
                     C_x\text{ 中第二色标记})
                \le C d^{6+3k}D_s(h).
 \quad}                                                             \tag{4}
$$
第二色的点标记独立再抽一次。给定 $S,r_A$ 后，将 (2) 的左侧与 $w_h(C_x)$ 用正关联，后者在 $S$ 内图上非降。连通成立时 $C_x=C_i$，故乘积期望的上界可删去连接指标而保留 $w_h(C_i)$。平均后得
$$
   c d^{-6}\mathbb E[
       \mathbf1_{\{x\in S,\operatorname{dist}(x,A)\le d\}} w_h(C_x)]
      \le \sum_{ij:\ i\in x+Q_L}
              \mathbb E[\mathbf1_{\{i\in S,j\in A\}} r_i w_h(C_i)] .
$$
在每项内可以按固定常数补上 $r_j$。这是[揭示后的单点下界](spray.md#从外向内揭示)，给定 $S$ 和外部图状态后，内部图只用内部半径。去掉标记后，每项至多为相应边的接触代价。由平移不变性，右边至多 $C L^3 D_s(h)$，故得 (4)。

因此对 $|x-y|_\infty\le d$ 有
$$
 E_s(x,y;h):=
 \mathbb E[\mathbf1_{C_x\ne C_y}w_h(C_x)w_h(C_y)]
          \le C d^{6+3k}\sum_{l\ge0}D_s(2^{-l}h).                   \tag{5}
$$
若两簇较小者的大小 $m\le1/h$，把较小者作为 (4) 的起点，要求第一色浸到较大者而未浸到较小者，此额外失败因子 $e^{-hm}$ 至少为 $e^{-1}$。若 $2^{l-1}/h<m\le2^l/h$，改用参数 $2^{-l}h$，较小者的中标率至少为 $1-e^{-1/2}$，较大者也如此。分段求和并允许两种次序即得 (5)。

## 并簇和温度积分

令
$$
         F_s(h)=h-\frac1V\mathbb E\sum_C (1-e^{-h|C|}).
$$
每次合并两个不同簇时，和式减少两簇标记率的乘积。故
$$
           \partial_s F_s(h)=D_s(h),\qquad
           c h q_s(h)\le F_s(h)\le h q_s(h).
$$
后两界直接将每簇的 $h|C|-(1-e^{-h|C|})$ 与 $h|C|(1-e^{-h|C|})$ 比较。因此
$$
       \int_a^1 \frac{D_s(h)}{h q_s(h)}\,ds
                \le C\log(1+1/h),\qquad 0\le a\le1,\quad 0<h\le1.
                                                                         \tag{6}
$$
这里仅用 $q_0(h)\ge1-e^{-h}$。把 (5) 除以 $h q_s(h)$，利用 $q_s(2^{-l}h)\le q_s(h)$，由 (6) 得
$$
       \int_a^1 \frac{E_s(x,y;h)}{h q_s(h)}\,ds
                  \le C d^{6+3k}\log(1+1/h).
                                                                         \tag{7}
$$

对固定 $h,d$ 先送周期盒趋于无穷。$q_s(h)$ 由簇探索截断收敛，见[根簇截断](pin.md#每个无磁化发散点)。不同簇事件可先限较小簇的大小至多 $M$，再令 $M$ 趋于无穷，因局部探索已能判定该有限簇及另一点是否在其中，(7) 对较小簇有限的事件遂仍成立。两簇不可能同时无穷而不同。事实上整张图平稳，按[单边条件开闭界](../../../ising-to-o-n/work/ising-ii/mixing.md#从块平均到一臂消失)有有限能量，加入独立喷洒也如此，因半径几乎处处正、各强度有限。因此可用 [Burton–Keane 唯一性](https://www.statslab.cam.ac.uk/~grg1000/papers/USkeane.pdf#page=1)。

在 (7) 中取 $h=2^{-j}$ 和 $d=2\lceil h^{-\delta}\rceil$，对 $Q_{\lceil h^{-\delta}\rceil}$ 内所有点对求和。簇对和不超过点对和。对固定 $a>0$ 再用 (4) 所引的 $q_s(h)\ge c a h^{\eta_N}$，从而在 $[a,1]$ 上 (1) 的左边除以 $q_s(h)^2$ 后积分，至多为
$$
                C_a h^{1-\eta_N-\delta(12+3k)}(1+j).
$$
固定 $0<\delta<(1-\eta_N)/(12+3k)$，右端对 $j$ 可和，故对几乎每个 $s$ 所求比值趋零。任意 $n$ 夹在二进整数间，标记率和 $q_s$ 至多相差固定倍，盒长也可向相邻大一级取整。最后取可数个 $a\downarrow0$ 即证结论。
