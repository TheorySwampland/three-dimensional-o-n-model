# 一大一小两个窗与两处之间的指定内边

**研究推导，待复核。** 三维零场最近邻铁磁球面，固定有限整数 $N\ge3$，[偶周期磁化率端点](../../continuity/endpoint.md)的周期热力学极限。沿用[逐边逐处界](../returnpath/pair.md#结论)，写
$$
    z=s^1+\mathrm i s^2,\quad G(i,j)=\langle z_i\bar z_j\rangle,
       \quad b_r=\langle z_0^2\bar z_{r e_1}^2\rangle^{1/2},
       \quad a_r=r^{-3}\sum_{i\in Q_r}G(0,i),\quad
         B_r=\max_{1\le l\le r}(l/r)^3 b_l .
$$
用最大模。$\lesssim_*$ 表允许乘任给的 $S$ 小正幂。这里不用 Wick、纪录或上指数条件。给定 $1\le h\le S$，$A=\sqrt{a_S}$，取 $F\ge0$ 支于 $Q_{CS}$ 且高至多 $C/(S^3 A)$，$Y$ 为 $Q_h$ 上均匀概率。令 $j,\ell\in Q_{CS}$ 不同，$|j|>4h$，
$$
         L=|j-\ell|,\qquad D=|j|,\qquad
            r=h\vee|\ell|,\qquad T=D\wedge r .
$$
固定 $n\ge1$，用同一张表读取以下指定普通桥，均含末端停留，按[实际时间](../traceaxis/active.md#普通链的绝对时间)共同扣量。

* $j$ 至 $F$ 两条。
* $j$ 至 $\ell$ 共 $n$ 条。
* $\ell$ 至 $Y$ 共 $2n$ 条。

其质量 $P_n$ 满足
$$
          \boxed{\qquad
                P_n\lesssim_* B_S B_L^n B_T^{2n}.
                       \qquad}                                     \tag{1}
$$
同一接法的实色指定配对仅差依赖条数的常数。尤其 $\ell$ 在小窗内时，右端的 $T$ 仍为 $h$。

## 随距离改变小窗系数

令 $W_0$ 为[三角估计](../returnpath/triangle.md#三个零方向)中覆盖 $F$ 的指数衰减大窗，亦即
$$
       W_0(i)=\frac{C_0}{S^3 A} e^{-|i|/S}
                                      \mathbf1_{\{|i|\le S^2\}}.
$$
在 $W_0$ 上加入
$$
              W=W_0+w Y,\qquad w=B_S/(A B_T).
$$
由[两个尺度的比较 (2)](../returnpath/pair.md#两个尺度的比较)，$w a_T\lesssim_* A$。此处及以下，半径相差固定倍数时 $a,B$ 各自可比，由定义及单调性即可。对 $\{i,k\}=\{j,\ell\}$ 记
$$
       G_i=G(i,W),\quad H_i=\langle z_i^2\bar z_W^2\rangle,\quad
                         U_{ik}=\langle z_i^2\bar z_k\bar z_W\rangle .
$$
有
$$
            A\lesssim G_i\lesssim_* A,\qquad H_i\lesssim_* B_S,
                           \qquad U_{ik}\lesssim_* A B_L.          \tag{2}
$$
在 $W_0$ 上三式均见[原三角 (3)](../returnpath/triangle.md#三个零方向)。下面只核对加入 $Y$ 的项。

写 $t_i=h\vee |i|$。当 $y$ 按 $Y$ 取点，令 $s=1\vee|i-y|$。对 $P=a,B$ 均有
$$
               \mathbb E_y P_s\lesssim_* P_{t_i}.
$$
确实 $|i|\ge 2h$ 时按固定倍率比较，否则按二进档取 $P_s\le (C h/s)^3 P_h$，至多损失一个对数。故 $G(i,Y)\lesssim_* a_{t_i}$。由[一访点值 (4)](../returnpath/pair.md#一个二荷及两个局部偶极)，距 $i$ 分别为 $s,t$ 的两腿计费 $C_* B_{s\wedge t} a_{s\vee t}$。对两枚 $Y$ 分距离先后，得到
$$
           \langle z_i^2\bar z_Y^2\rangle
                             \lesssim_* B_{t_i}a_{t_i}.
$$
对一枚 $Y$、一枚 $W_0$，若大窗较远，则先求大窗，付 $C_* A B_{t_i}$。若大窗较近，固定 $s$，付
$$
     C_*\frac{a_s}{S^3 A}
         \sum_{d\le s,\ d\ {\rm 二进}}d^3 B_d
                                 \lesssim_* A B_s ,
$$
因为 $s^3 a_s\lesssim S^3 A^2$。再对 $s$ 平均即可。乘回 $w,w^2$ 后，共给 $O_*(B_S)$。

同理 $\langle z_i^2\bar z_k\bar z_Y\rangle\lesssim_* B_L a_{t_i}+a_L B_{t_i}$。首项乘 $w$ 后符合 (2)。次项用 $B_{t_i}\lesssim B_T$ 以及 $B_S a_L/A\lesssim_* A B_L$，这仍是[尺度比较](../returnpath/pair.md#两个尺度的比较)。于是 (2) 成立。

## 只移动离小窗较远的一点

沿用[三个零方向](../returnpath/triangle.md#三个零方向)的记号 $M_{abc}$，在 $j,\ell,W$ 依次放 $a,b,c$ 根腿，三方向之间内积为一，处内内积为零。由 (2) 及[固定同号源的负二次型](../spur/mixed.md#同号两腿的双线性型)，仍有
$$
               \max(H_j,H_\ell)\lesssim_* M_{112}.
$$
还需
$$
              M_{222}\lesssim_* B_L \max(H_j,H_\ell).               \tag{3}
$$
这一步不把小窗的原始位置平移 $L$。取两点中离原点较远的 $i$，另一点为 $k$。因 $|i|\ge L/2$ 且 $|i|>4h$，小窗离 $i$ 的距离至少 $3L/8$。将 $M_{222}$ 写为大、小端窗混合后的 $W\to W$ 桥在这两点的时间乘积。对 $i$ 用[一条内边的两次真访问](../returnpath/triangle.md#一条内边的两次真访问)的消矩平均，只把靠近 $i$ 的 $W_0$ 端点与 $i$ 同移。具体地，每次先把两个窗腿分成来自 $W_0$ 或 $Y$ 的项，选取空带和消矩位移时半径小于 $L/4$，所有 $Y$ 腿都不动。$W_0$ 腿的换元和截断误差与原证明相同，总窗权仍有多项式上界。故对任意固定大 $M$，
$$
   M_{222}\lesssim_* L^{-3}
     \limsup_{\rm vol}\int T_k\,T(Q_L(i))\,d\mu_{WW}
                                                    +O(S^{-M}).
$$
用[小盒的时间 (3)](../returnpath/pair.md#一条实桥在任意小盒的时间)付 $O_*(L^3 B_L)$，再用 $\int T_k\,d\mu_{WW}=H_k/2$。误差由 $W_0$ 在 $k$ 点的两条零步腿吸收，得 (3)。

## 换表

由[两窗腿先不动](../returnpath/triangle.md#两窗腿先不动)的证明，若 $c\ge1$ 且全部 $c$ 条外边都从一个点伸出，$n$ 条内边和这些外边合计至多
$$
                    C_* B_L^n H_i^{c-1} A^{2-c}.
$$
这只用 (2) 的三项。两点各一条外边时，写 $T_n=M_{n+1,n+1,2}$。冻结 $T_0$ 的四根腿，得到
$$
            T_n T_0\lesssim_* T_{n-1}T_1+B_L^n H_j H_\ell
                                              \quad (n\ge2).
$$
于是由 (3) 及 $T_0$ 的下界，$T_n\lesssim_* B_L^n\max(H_j,H_\ell)$，$n\ge1$。这里始终只用最大值。按[交换剩余窗腿](../returnpath/triangle.md#交换剩余的窗腿)，每多一根外腿至多付 $C_* B_S/A$。故
$$
           M_{n+2,3n,2+2n}\lesssim_*
                         B_L^n B_S^{1+2n} A^{-2n}.
$$
这三个次数强制 $n$ 条内边、从 $j$ 出发的两条外边以及从 $\ell$ 出发的 $2n$ 条外边。只保留前两条用 $F$、后 $2n$ 条用 $wY$ 的项，归还 $w^{2n}$ 后正是 (1)。
