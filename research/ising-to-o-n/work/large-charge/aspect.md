# 任意横向权的分离层矩界

三维最近邻零场铁磁 XY 取 $\beta=\beta_\chi$。记 $z_x=e^{i\theta_x}$，
$$
 G(x)=\langle z_x\bar z_0\rangle,\qquad K(x)=\langle z_x^2\bar z_0^2\rangle,
 \qquad g(r)=G(re_1),\quad k(r)=K(re_1),
$$
二点函数取全空间自由态。假设[磁谱](projectionlimit.md)沿全部二进半径平坦，即 $S(2R)/S(R)\to1$。任取 $0<\epsilon\le 1/4$，以下常数可依赖 $\epsilon$。令
$$
 w_j=2^{3j} k(2^j),\qquad
 W(s)=\sup_{j\ge0} 2^{-\epsilon|j-\log_2 s|}w_j,\qquad
 b_*(s)=s^{-3/2}\sqrt{W(s)},\qquad A(s)=s b_*(s),\quad s\ge1 .
$$
这些量有限且正，因为平坦分支的[荷二慢变化](whitenoise.md)给 $w_j\lesssim Y_{2^j}=2^{o(j)}$，其中 $Y_R=\sum_{|x|_\infty\le R}K(x)$。特别地，对 $1\le u\le s$，
$$
 A(u)/A(s)\le(s/u)^{(1+\epsilon)/2}.                                  \tag{1}
$$

在任意有限自由子图上或其自由穷竭极限，取两份独立自旋。记
$$
 Q_x=\cos(2\theta_x)+\cos(2\theta'_x),\qquad
 q_f(t)=\sum_{v\in\mathbb Z^2} f(v)Q_{(t,v)} ,
$$
权为任意有限支撑实权，图外取零。给定 $n\ge2$，若各时间层整数 $t_1,\ldots,t_n$ 两两相距至少 $\delta s$，其中 $0<\delta\le1$，则
$$
 \boxed{\qquad
 \left|\mathbb E\prod_{i=1}^{n}q_{f_i}(t_i)\right|
 \le C_{n,\delta,\epsilon}\, A(s)^n\prod_{i=1}^{n}\|f_i\|_{\ell^2(\mathbb Z^2)}.
 \qquad}                                                             \tag{2}
$$
常数与横向权的支撑宽度、层间最大距离和有限图无关。例如在边长 $R$ 的正方形上取均匀概率权，单腿的代价为 $A(s)/R=(s/R)b_*(s)$。可令 $R/s$ 任意大。

## 逐点权的可和性

采用[按普通二点选择辅助偶极 (1)](hardycharge.md)的权
$$
 J(d)=\frac{\sqrt{g(\lfloor d/2\rfloor)}}{X_d}
           \sum_{u=0}^{d}(1+u)^2
           \sqrt{g(u)\,k(\lfloor u/8\rfloor)},\qquad
 X_d=\sum_{|x|_\infty\le d}G(x).
$$
在全列平坦分支，[平坦磁谱的尺度比较](projectionlimit.md)和相邻二进比值给
$$
 X_d\asymp d^3 g(d),\qquad
 g(u)\le C g(d)\big(d/(1+u)\big)^{9/8}\quad(0\le u\le d).
$$
这里在临界点使用了红外比较和普通磁谱估计。由 $W(d)$ 定义与轴向荷二单调性，
$$
 k(\lfloor u/8\rfloor)\le C b_*(d)^2\big(d/(1+u)\big)^{3+\epsilon}.
$$
对 $u\ge8$ 取不超过 $u/8$ 的最大二次幂即可。小 $u$ 用 $W(d)\ge d^{-\epsilon}k(1)$。两只平方根的指数和至多为 $9/16+13/8<3$，故求和得到
$$
 J(d)\le C b_*(d).
$$
对 $d\ge\delta s$，$b_*(d)/b_*(s)$ 至多为
$C_\delta(1+d/s)^{-(3-\epsilon)/2}$。于是定义横向核
$$
 L_s(v)= b_*(s)(1+|v|_\infty/s)^{-(3-\epsilon)/2},
 \qquad \|L_s\|_{\ell^2(\mathbb Z^2)}\le C A(s).                       \tag{3}
$$
最后一式用 $3-\epsilon>2$。

对固定横向点列 $v_i$，令 $x_i=(t_i,v_i)$，$d_i=\min_{l\ne i}|x_i-x_l|_\infty$。展开 $Q$ 的副本和正负荷后，有限子图每个非零项可由 Ginibre 逐边单调放大到全空间，分别在两份上应用所引逐点界。每份中的最近距离可能大于 $d_i$，但上节给出的幂上界随距离不增。因此
$$
 \left|\mathbb E\prod_i Q_{x_i}\right|
 \le C_{n,\delta,\epsilon}
       \prod_i b_*(s)(1+d_i/s)^{-(3-\epsilon)/2}.                    \tag{4}
$$

## 横向求和

每个标签连一条有向边到最近的其他标签。等距时按无序点对的同一固定全序破平局。沿有向路连续两条边，若无序点对不同，则由距离和全序组成的二元组严格递减。因此每个连通分支有一个二环，其余都是指向二环的树。固定一张可能的有向图，记 $i$ 所指的点为 $\sigma(i)$。由 (3)、(4)，这一类的绝对和至多是常数乘
$$
 \sum_{v_1,\ldots,v_n}\prod_i |f_i(v_i)| L_s(v_i-v_{\sigma(i)}).
$$
这里已放宽产生该有向图的限制，利用了横向距离不超过实际距离。

每次删除一片指向父点的叶，Cauchy–Schwarz 使代价至多为 $\|f_i\|_2\|L_s\|_2$。剩下每个二环 $i,l$ 的代价由 Young 不等式至多为
$\|f_i\|_2\|f_l\|_2\|L_s^2\|_1$。因 $\|L_s^2\|_1=\|L_s\|_2^2$，每个点恰付一次 (3) 的二范数。至多 $n^n$ 张图，得到 (2)。

## 平稳界面条件

设 $P$ 是与上述 $Q$ 的各层物理矩一致的可逆平稳 Markov 算子，$q_f$ 是单层读数。即在对应平稳链上按时刻读 $q_f$ 时，联合矩等于上面的自旋矩。这样的应用只需平稳性、可逆性和这一矩恒等式。对整数 $t,u\ge\delta s$，
$$
 \boxed{\quad
 \|P^t q_f\|_2\le C_{\delta,\epsilon} A(s)\|f\|_2,\qquad
 \|P^t(q_f\,P^u q_h)\|_2\le C_{\delta,\epsilon} A(s)^2\|f\|_2\|h\|_2 .
 \quad}                                                             \tag{5}
$$
确实，平方后第一式取时刻 $-t,t$。第二式用可逆性把两个 $P^t$ 合并，得到
$$
 \mathbb E[q_h(-t-u)q_f(-t)q_f(t)q_h(t+u)] .
$$
逐项用 (2) 即得。因而四点估计中的两个短间隔可以比另外的间隔小任意多倍。若最短间隔为 $u\le s$，直接在 (5) 中改用尺度 $u$ 并按 (1) 比较即可。
