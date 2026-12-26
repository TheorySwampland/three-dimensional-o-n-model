# 大的活动响应需要同点的被动行和也大

研究推导，待复核。沿用[自环和次数表](diagonal.md)的记号，取固定 $3\beta<t_0<t_1$，整段平均记作
$$
            \mathcal E F=\frac1{t_1-t_0}\int_{t_0}^{t_1}\mathbb E_t F\,dt.
$$
固定位置 $i$。仍记 $r_i=\langle1-a_i\rangle_n$，并写
$$
         U_i=h\operatorname{Cov}_n(S,a_i)=r_i\kappa_i,\qquad
         H_{ij}=\operatorname{Cov}_n(a_i,a_j) .
$$
这些量逐项非负。$r_i$ 一致离零。$s_i$ 是给定次数后的高斯读数，$m_i,A_i,D_i$ 是活动平面的三个谐波。

## 在同一张表上

取[原幂同阶](shell.md#从热力学弱场取样)的情形，$M=u^5$，$h\asymp u^{11}$，$h(M-hM')\gtrsim u^{16}$。置
$$
               \mathcal E_* F=
            \frac{\mathcal E[s_i m_i U_i F]}{\mathcal E[s_i m_i U_i]}.
$$
则分母与 $u^{16}$ 同阶。对任给 $\epsilon>0$，除去该概率下至多 $\epsilon$ 的部分，有
$$
 \boxed{\begin{gathered}
       m_i\asymp u,\qquad A_i\asymp U_i\asymp u^4,\qquad
       D_i\asymp u^9,\qquad s_i\gtrsim u^3,\\
       \sum_l\left[
          \frac{(\Delta_l m_i)^2}{u^2}
           +\frac{(\Delta_l A_i)^2+(\Delta_l U_i)^2}{u^8}
           +\frac{H_{il}U_l}{u^4}\right]\le C.
        \end{gathered}}                                               \tag{1}
$$
常数可依赖 $\epsilon$。特别，$s_i$ 须比[通常均值 (4)](diagonal.md#同一张表的两个读数)的 $O(u^5)$ 高至少 $u^{-2}$ 的常数倍。这里给定 $n$ 后没有指定任何路径，四个局部量和三种损失都相对同一份原始次数律。

确实分母下界见[前缀恢复 (3)](diagonal.md#同一张表的两个读数)。由 $U_i\le C A_i$，$D_i\ge m_i A_i^2\ge m_i^5 A_i$，以及
$$
            \mathcal E s_i A_i\le C u^{15},\qquad
            \mathcal E s_i D_i\le C u^{20},
$$
如[软前缀截断 (6)](binary.md#原幂同阶时的必要分离)，即得上界和首行前面三组比较。该部分的 $\mathcal E$ 概率至多为 $C_\epsilon u^8$，由[原表的平方和 (5)](diagonal.md#逐点的-poisson-记录)给出的 $\mathcal E U_i^2\le C u^{16}$ 即可。因此再限制 $s_i<\delta u^3$ 后，带标记质量至多为 $C_\epsilon\delta$，取 $\delta$ 小即可。第二行前两项由[带被动读数的行和 (7)](diagonal.md#带被动行和的同一份估计)直接得到。

## 局部场响应的漂移

在 Poisson 过程上写
$$
     \mathcal L F=\partial_t F-\sum_l r_l\Delta_l F .
$$
给定记录的任意固定自旋读数之条件均值都是 $\mathcal L$ 调和函数。特别
$$
   \boxed{\qquad
       \mathcal L U_i=-\sum_l\frac{U_l}{r_l} H_{il},\qquad
       \mathcal E\left[s_i\sum_l U_l H_{il}\right]\le C M^3 .
             \qquad}                                               \tag{2}
$$
第一式只须对 $U_i=h(\langle S a_i\rangle_n-B\langle a_i\rangle_n)$ 用乘积公式，两个均值的下降量为 $\kappa_l/h$ 和 $H_{il}/r_l$。因 $0\le U_i\le C A_i$，可取 $W_i=C A_i-U_i\ge0$。由[加权前向方程 (8)](diagonal.md#带被动行和的同一份估计)，
$$
     \frac{d}{dt}\mathbb E_t(s_i W_i)
             \ge \mathbb E_t[s_i\mathcal L W_i]
             \ge \mathbb E_t\left[s_i\sum_l U_l H_{il}\right] .
$$
终值由 $C\mathbb E_{t_1}s_i A_i$ 控制，即得 (2)。在 (1) 首行的保留部分，(2) 给出第二行末项的积分上界。

## 在高磁化处控制响应的所有单点变化

对任意 $v>0$ 有
$$
     \boxed{\quad
       \mathcal E\left[s_i\mathbf1_{m_i\ge v}
                                \sum_l(\Delta_l U_i)^2\right]
                           \le C M^4/v .
              \quad}                                                \tag{3}
$$
说明一个停时论证。将 $p_t(n)s_i(n)$ 看成非负质量，按[加权前向方程 (8)](diagonal.md#带被动行和的同一份估计)，它从 $t_0$ 的初始质量及各时刻的非负补充质量出发，按通常的 $\mathcal L$ 过程演化。确实固定有限图上，跳速率的总和至多为 $V$，在可数状态上按跳次数展开即可解无源前向方程，叠加源项积分给出同一解。以下从每一批出发质量分别做，再按该表示相加。

从该批的起始时间到 $t_1$ 取 $m_i$ 首次不小于 $v$ 的时刻 $\tau$，如未达到就不作计算。路径分段光滑，只发生有限次跳跃，跳跃只降低 $m_i$。不影响时间积分的孤立端点可由 $v$ 从下方逼近。$W_i$ 非负且 $\mathcal L W_i\ge0$。故
$$
          \mathcal L(W_i^2)\ge\sum_l r_l(\Delta_l W_i)^2,
             \qquad
          \mathcal L(A_i^2)=\sum_l r_l(\Delta_l A_i)^2.
$$
于是给定到 $\tau$ 为止的资料，之后 $\sum_l(\Delta_l U_i)^2$ 的期望时间积分至多为 $C\mathbb E[A_i(t_1)^2\mid\mathcal F_\tau]$。另一方面
$$
      \mathbb E[m_i(t_1)A_i(t_1)^2\mid\mathcal F_\tau]
                     \ge m_i(\tau)\,\mathbb E[A_i(t_1)^2\mid\mathcal F_\tau].
$$
给定 $\tau$ 的表后，可先按该表抽取活动平方半径，再在余下时段按速率 $1-a_l$ 独立抽各点的 Poisson 增量。其增量表正关联，因为给定半径时独立，随半径表同时反序，且半径有 FKG。终值 $m_i,A_i^2$ 都随增量不增，故协方差非负。然后用 $m_i$ 的鞅性质即可。该计算对任一出发次数表都成立。

乘回达到阈值的指示函数并叠加各批，只须在终点付
$$
       C v^{-1}\mathbb E_{t_1}[s_i m_i A_i^2]
          \le C v^{-1}\mathbb E_{t_1}[s_i D_i]\le C v^{-1}M^4 .
$$
这证明 (3)。在 (1) 取 $v$ 为 $u$ 的小常数倍，保留首行的部分即得到剩余的平方和界。

这些条件仍允许原始表中很少一部分同时有大的 $U_i$ 和 $s_i$。例如要仅用截断排除同阶，对每个固定 $c>0$ 证明
$$
        \mathcal E[s_i\mathbf1_{m_i\ge cu,\ U_i\ge c u^4}]
                                    =o(u^{11})
$$
就已足够。
