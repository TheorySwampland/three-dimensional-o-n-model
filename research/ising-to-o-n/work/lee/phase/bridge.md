# 中央场插入与两次触壁

本页在一根平稳柱上放置两道固定平面，再于中央加入一层均匀纵场。两壁之间直接传递的角曲率随中央场下降。其导数给出同一根在两次独立配对中分别选择不同墙壁的概率。对可能的亚临界极大点序列，可以在同一场强上保留三种读数，并限制两次触壁的条件分布。

## 三个角标签

取[平稳柱](stack.md)的记号，横向自由截面面积 $M$，在时间 $-l,l$ 两壁 $L,R$ 上固定角度，$l\ge2$。在时刻 $0$ 的平面 $A$ 每点施场 $w>0$。角度均为零时，将固定壁去掉，得到 $2l-1$ 个内层和紧邻壁的两层上各点强度 $\beta$ 的场。以 $h_L,h_R,h_A$ 标识对应三组场，$h=h_L+h_R+h_A$，$K_{ij}=\langle\sin\theta_i\sin\theta_j\rangle_h$。定义
$$
 T(w)=M^{-1}h_A^{\mathsf T} K h_L=M^{-1}h_A^{\mathsf T}K h_R,\qquad
 B(w)=M^{-1}h_L^{\mathsf T}K h_R.
$$
外侧两半柱只附着一面固定壁，对三角相对偏移的压强没有贡献。以上量恰为三角 Hessian 中两条中央到壁的边权及剩下那条直连边权。分别记 $s_j^M=t_j/M,\ d_j^M=D_j/M$ 为[两道固定平面](../../large-charge/slab.md)的面积归一化曲率及混合压强。连续延拓到两端有
$$
 (T(0),B(0))=(0,s_{2l}^M),\qquad (T(\infty),B(\infty))=(s_l^M,0).
$$
在 $w\to\infty$ 时，中央自旋固定，柱体恰好分裂成两支。此时用只对壁角求一阶、二阶导数读取 $B,T+B$，相关插入有界，取极限后再相减可得 $T$。

采用[双份配对](../partner.md)的标号。$\alpha$ 为 $A$ 上的源端副本，给定重数时 $p_{\alpha\gamma}$ 是一次配对把它接到另一源端副本 $\gamma$ 的概率，记
$$
 P_+(\alpha)=\sum_{\gamma\in R}p_{\alpha\gamma},\qquad
 P_-(\alpha)=\sum_{\gamma\in L}p_{\alpha\gamma}.
$$
用点表示对 $\log w$ 求导。则
$$
 \boxed{\begin{aligned}
 \dot T&=\frac1{4M}\mathbb E\sum_{\alpha\in A}(P_++P_-)^2,\\
 -\dot B&=\frac1{2M}\mathbb E\sum_{\alpha\in A}P_+ P_-,\\
 \dot T+2\dot B&=\frac1{4M}\mathbb E\sum_{\alpha\in A}(P_+-P_-)^2.
 \end{aligned}}                                                       \tag{1}
$$
具体地，任意实角速度 $b$ 的总曲率为
$$
 \mathcal V=\tfrac12\sum_{i,j}h_i h_j K_{ij}(b_i-b_j)^2 .
$$
由[三个标记的公式](../partner.md#两次独立配对)，
$$
 h_i\partial_{h_i}\mathcal V
 =\tfrac12\mathbb E\sum_{x_\alpha=i}
 \left(\sum_\gamma p_{\alpha\gamma}(b_i-b_{x_\gamma})\right)^2.
$$
确实，微分两个显式场因子给括号内随机变量的条件二阶矩，微分 $K$ 则扣掉同一变量的条件方差，后者用两次独立配对的半平方差展开。对 $i\in A$ 求和，分别取 $(b_L,b_A,b_R)=(0,1,0),(1,0,-1)$，相应 $\mathcal V/M$ 是 $2T,2T+4B$，得第一、三行。相减得第二行。

特别地，给 $\log w$ 以 $\dot T/s_l^M$ 的概率密度，再按中央根计数并要求两次配对都触壁，则触及不同墙壁的总概率是 $s_{2l}^M/s_l^M$。这里先固定 $w$ 再作条件化。若只要求第一次配对触壁，第二次触及另一壁的条件概率为 $-\dot B/T$，因为
$$
 \mathbb E\sum_{\alpha\in A}(P_++P_-)=4MT.
$$

## 同一场强的直接曲率与混合压强

仍在完整平稳柱中读增压，令 $D_L(w)$ 为单壁 $L$ 与中央场的混合增压除以 $M$，$D_{LR}(w)$ 为同时固定的两壁所成一组与中央场的混合增压除以 $M$。写 $F(w)$ 为中央场背景下两壁的混合增压除以 $M$。归一化固定壁的常数均会消去。由定义、Ginibre 和[背景场中的混合压强](../../ising-ii/weak.md)式 (14) 有
$$
 0\le F(w)=d_{2l}^M+D_{LR}(w)-2D_L(w)\le 2\log(2)B(w),\qquad
 D_{LR}(w)\ge D_L(w) .
$$
可先在有限柱中取有限壁场，再用有界内侧场表示读极限的角导数。由此有
$$
 D_L(w)\ge d_{2l}^M-2\log(2) B(w),\qquad
 T(w)\ge 2(s_{2l}^M-B(w)).                                           \tag{2}
$$
第二项直接对 (1) 末行积分。

设 $W=W^+_{l-1}$ 是半边长 $l-1$ 立方体里的正边界中心磁化，边界约定只须使壁在该固定边界或其外。则
$$
 T(w)\le\min(s_l^M,w W),\qquad
 B(w)\le C_\beta W T(w)/w\quad(0<w\le1).                             \tag{3}
$$
第一项用 (1) 及 $K_h\le K_{h_L}$ 的逐项比较，再用 Ward。删去其它场后，中央点的磁化由延拓盒子并钉住其边界控制。第二项对 $L$ 出发的开迹使用[横向首击](stop.md)。到达中央时，右壁的余下响应至多为 $W$，对中央场则只取就地终止贡献，至少为 $w\exp(-6\beta-1)/2$。这些界对每条首击历史成立。

## 极大尺度的后果

假定出现[亚临界极大尺度](../../large-charge/force.md)序列，$n\in\operatorname*{arg\,max}_j j^2s_j$，$n^2s_n\to\infty$，$ns_n\to0$，且
$$
 d_{\lfloor n/2\rfloor}-d_n\ge c_0s_n .
$$
取 $l=\lfloor n/4\rfloor$。$X_n$ 表示半边长 $n$ 立方体的零场点积和，$J_n=\log(2+X_n/n)$。沿此列，当 $n$ 充分大，每个充分大的有限横截面都存在一个 $w$，可依赖截面，满足
$$
 \boxed{\begin{gathered}
 c\sqrt{n s_n/X_n}\le w\le C\sqrt{s_n X_n/n},\\
 T(w),\ B(w),\ D_L(w)\ \asymp s_n,\qquad
 -\dot B(w)\ge c s_n/J_n,\qquad -\dot B(w)\ge c\dot T(w).
 \end{gathered}}                                                      \tag{4}
$$
换言之，按中央根计数抽样，条件于第一次触壁时第二次触及另一壁的概率至少为 $c/J_n$。条件于两次都触壁时异壁概率至少为 $c$。不要求对无限截面的配对或导数作任何先验选择。

证明如下。由压强关于距离递减、$d_j\le 2\log(2)s_j$、极大性和有限截面收敛，存在固定 $b,C>0$ 使得
$$
 s_l^M\le C s_n,\qquad d_{2l}^M\ge b s_n,\qquad s_{2l}^M\ge b s_n .
$$
由[单臂与扭角的比较](../../os/vector/twist.md)、平板与标准柱比较及极大性，$W^2\le C s_n X_n/n=o(1)$，最后一步用红外上界 $X_n\lesssim n^2$。固定 $\eta>0$ 足够小，取 $B(w)$ 由 $2\eta s_n$ 下降到 $\eta s_n$ 的区间 $I$。由 (3) 在 $w=1$ 的上界，整个区间可取在 $(0,1)$ 内。由 (2) 与 (3)，在整个 $I$ 上有
$$
 T,D_L\ge c s_n,\qquad c s_n/W\le w\le C W .
$$
相应的上界来自 $T\le s_l^M$，$D_L\le d_l^M\le 2\log(2)s_l^M$。于是 $I$ 的对数长度不超过 $C J_n$。又
$$
 \int_I(-\dot B)\,d\log w=\eta s_n,\qquad
 \int_I\dot T\,d\log w\le C s_n.
$$
取常数 $c_1>0$ 充分小，先排除 $-\dot B<c_1\dot T$ 的部分，再排除 $-\dot B<c_1s_n/J_n$ 的部分，余下的 $-\dot B$ 积分仍为正，即得 (4)。

这个结论同时约束了直接穿过中央场的传递和被中央场截获的传递。仅有两壁间的平均横向核尚未排除 (4)。若要据此排除曲率纪录，需要在上述窗口内控制同一根在两个角层选择异壁的概率，或者证明保持 $D_L(w)$ 的场已将 $B(w)$ 压到更小量级。
