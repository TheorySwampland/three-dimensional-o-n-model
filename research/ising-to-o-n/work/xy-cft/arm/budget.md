# 从二荷增压到实磁窗的大偏差下界

**研究推导，待复核。** 采用[稀疏体窗](coarse.md)的三维自由 XY 全格距假设及记号。此处不需要柱曲率估计。$f_R$ 是 $Q_R$ 的均匀概率。对任意
$$
                  2<q<D_2/\Delta
$$
都有一致界
$$
       \boxed{\quad
         \left\langle\exp(c_q |F_R|^q)\right\rangle\le C_q,
            \qquad F_R=a_R^{-1}\sum_x f_R(x) X_x .
       \quad}                                                       \tag{1}
$$
亦即
$$
   \log\langle e^{t F_R}\rangle
        \le C_q\min\{|t|^2,|t|^{q/(q-1)}\},\qquad
             \|F_R\|_p\le C_q p^{1/q}\quad(p\ge2).
$$
把 $X_x$ 换成任意确定单位球内向量和自旋的点积仍成立，允许各点取不同向量。有限自由子图和任意内边削弱也有这些上界。这里把[严格次二次增压](power.md)中体窗的阶乘指数推进到任意大于 $\Delta/D_2$ 的数，不改写那里的逐端折扣。

## 外加正场的熵

固定半径 $R$，全格零场自由律为 $\mathbb P$。取任意有界支撑非负实场 $h$，只沿第一轴，记倾斜律为 $\mathbb P_h$。置
$$
    w=\mathbb E_h\sum_x f_R(x)X_x,\qquad
           L=\operatorname{Ent}(\mathbb P_h\mid\mathbb P).
$$
则
$$
                    (w/a_R)^q\le C_q(1+L).                        \tag{2}
$$
其实只需目标律的各点纵向均值非负，且对每个体窗 $Q_s(x)$，归一平均横向分量的二次矩至多 $C a_s^2$，纵向平均的方差无须假设。正场的这一横向输入由撤场直接得到。

取 $2\Delta<\rho<D_2$，$\delta>0$，使 $q(\Delta+\delta)<\rho$。选最小二进 $s$ 满足 $a_s\le\epsilon w$，其中 $\epsilon>0$ 是充分小的固定数，$w=0$ 无须讨论。若 $L_0s>R$，$L_0$ 为[体窗间距的固定整数](coarse.md#结论)，则 $w\lesssim a_R$。

令 $n=\lceil 2R/(L_0s)\rceil$。取粗格 $Q_n$ 上的窗，整体平移向量等概率遍历 $\{0,\ldots,L_0s-1\}^3$。每个 $x\in Q_R$ 被覆盖的平均次数是 $|Q_s|/(L_0s)^3$，因为相应的所有窗心都在平移后所遍历的区域。由于所有纵向均值非负，故存在一次平移使
$$
             |Q_n|^{-1}\sum_{i\in Q_n}\mathbb E_h \Re Z_i
                              \ge c_0 w/a_s .
$$
取这次平移。Jensen 与横向输入给出
$$
             |Q_n|^{-1}\sum_{i\in Q_n}\mathbb E_h\Re Z_i^2
                     \ge c_0^2(w/a_s)^2-C\ge 1 .
$$
用 $\mathbb E_h V\le L+\log\mathbb E e^V$，在
$V=c_\rho n^{\rho-3}\sum_i\Re Z_i^2$
上应用[稀疏体窗 (2)](coarse.md#结论)，得 $n^\rho\le C(1+L)$。而 $w/a_R\lesssim (R/s)^{\Delta+\delta}$，即得 (2)。

## 实磁倾斜

置 $h=t f_R/a_R$，$P(t)=\log\langle e^{tF_R}\rangle$，$t\ge0$。则 $u=w/a_R=P'(t)$，$L=tu-P(t)\le tu$。所以
$$
                          u^q\le C_q(1+tu).
$$
$t\ge1$ 时得到 $u\lesssim_q t^{1/(q-1)}$，小 $t$ 用正场横核和 Ward 的 $u\lesssim t$。积分再作指数 Markov 优化，即有
$\Pr(|F_R|>v)\le C_q e^{-c_q v^q}$，缩小 $c_q$ 得 (1) 及矩界。

任意实向量窗都可以先将指数中的每个线性项展开为正负一荷，系数逐项取绝对值，继而把普通耦合增至原全格。所得各项由同向全格自由态支配，故压力上界仍成立，再次优化即可。
