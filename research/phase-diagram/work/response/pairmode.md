# 同一层观测下全部真实跨层键的单侧比较

研究推导，待复核。沿用[单层高斯表示](pairseam.md)的无限柱、竖键强度 $\beta$、横截面积 $A$ 及两层 $X,Y\in\mathbb R^{NA}$。在同一组加噪观测上得到**所有跨层矩阵元**的比较。余项半正定，其迹积分只付每步相对熵。普通竖键及其与横移长键之差可以直接作为测试，不要求知道真实非零场的后验函数。

## 结论

取 $t>\beta$。令
$$
       \Sigma_t=\begin{pmatrix}tI&\beta I\\\beta I&tI\end{pmatrix},
 \qquad
       \binom{P}{Q}=\Sigma_t\binom XY+\binom{\xi}{\eta},
 \qquad
       \binom{\widetilde P}{\widetilde Q}=\Sigma_t^{-1}\binom PQ ,
$$
其中噪声独立于自旋，是协方差为 $\Sigma_t$ 的中心高斯。在 [两侧传递因子](pairseam.md#两侧传递因子)的记号中定义
$$
     B_h(p)=\int F_h(x)e^{p\cdot x}\,d\sigma(x),\qquad
                 m_h(p)=\nabla\log B_h(p).
$$
这里的 $m_h$ 是整层向量。对实对称层矩阵 $C$，只用零场函数取
$$
    V_{t,C}(P,Q)=m_0(P)^{\mathsf T}C\widetilde Q
                  +\widetilde P^{\mathsf T}C m_0(Q)
                  -m_0(P)^{\mathsf T} C m_0(Q).
$$
以 $\Delta_h$ 表示 $h$ 场期望减去零场期望。存在同一族实对称阵 $\mathcal E_{t,h}$，使
$$
 \boxed{\begin{aligned}
     \Delta_h(X^{\mathsf T}CY)
        &=\Delta_h V_{t,C}+\operatorname{tr}(C\mathcal E_{t,h}),\\
     \mathcal E_{t,h}&\succeq0,\qquad
           \int_\beta^\infty\operatorname{tr}\mathcal E_{t,h}\,dt
                                \le 2 A[hM_B(h)-P_B(h)] .
 \end{aligned}}                                                       \tag{1}
$$
因此 $C\succeq0$ 时，**每个** $t$ 都给出下界。把 $t$ 在任意长度 $T$ 的区间上平均，所得下界与原读数之差至多 $2\|C\|_{\mathrm{op}} A[hM_B-P_B]/T$，不必按各波数分别付费。

## 条件独立与正定核

设 $\gamma_{\Sigma_t}$ 是上述噪声律。因 $|X|^2=|Y|^2=A$，高斯密度中交叉项 $-\beta X\cdot Y$ 正好消掉竖键。于是
$$
 \begin{gathered}
     d\mathbb P_h(P,Q)=e^{-t A}B_h(P) B_h(Q)\,d\gamma_{\Sigma_t}(P,Q),\\
     X\perp Y\mid(P,Q),\qquad
      \mathbb E_h[X\mid P,Q]=m_h(P),\qquad
      \mathbb E_h[Y\mid P,Q]=m_h(Q).
 \end{gathered}                                                       \tag{2}
$$
这里 $m_h$ 不显含 $t$。$\widetilde Q-Y$ 是与 $(X,Y,\xi)$ 独立的中心高斯，因为其与 $\xi$ 的协方差为零。故在 $\mathbb E_h V_{t,C}$ 中可直接把 $\widetilde Q$ 换成 $Y$，再由 (2) 换成 $m_h(Q)$。另一端同理。置 $g=m_h-m_0$，第一式的余项恰为
$$
                        \mathcal E_{t,h}
                      =\mathbb E_h[g(P)g(Q)^{\mathsf T}] .            \tag{3}
$$
其半正定性来自 (2)。在 $\gamma_{\Sigma_t}$ 下，$P,Q$ 可写成同一份协方差 $\beta I$ 的高斯加上两份独立的协方差 $(t-\beta)I$ 的高斯。给定公共部分，$B_h(P)g(P)$ 与 $B_h(Q)g(Q)$ 独立同律，故 (3) 是向量外积的正平均。

用 Cauchy 得 $\operatorname{tr}\mathcal E_{t,h}\le\mathbb E_h|g(P)|^2$。$P=tX+\beta Y+\xi$ 恰有[单层公式 (1)](pairseam.md#结论)的 $a Z$ 的分布，取 $a^2=t$。该式后验均值差为 $a g(P)$，$|du|=dt/(2t)$。因此
$$
                \int_0^\infty\mathbb E_h|g(tX+\beta Y+\sqrt t\,\zeta)|^2\,dt
                          =2A[hM_B(h)-P_B(h)]                         \tag{4}
$$
其中 $\zeta$ 为独立标准高斯。只用 $t>\beta$ 部分即证 (1)。

## 合并观测的端点

$t=\beta$ 时取 $P=Q=\beta(X+Y)+\sqrt\beta\,\zeta$。改用一个变量的零场读数
$$
    V_{\beta,C}(P)=\frac1\beta P^{\mathsf T} C m_0(P)
                    -\mathbb E_0[X^{\mathsf T} C X\mid P] .
$$
仍有 (1) 首式，且 $\mathcal E_{\beta,h}=\mathbb E_h[g(P)g(P)^{\mathsf T}]\succeq0$。事实上，条件独立仍成立，$P$ 相对于协方差 $\beta I$ 的高斯密度正比于 $B_h(P)^2$。分部积分给
$$
 \frac1\beta\mathbb E_h[P^{\mathsf T} C m_0(P)]
      =\mathbb E_h\!\left[
         \operatorname{tr}(C\nabla m_0(P))+2m_0(P)^{\mathsf T}C m_h(P)\right].
$$
利用 $\nabla m_0=\operatorname{Cov}_0(X\mid P)$ 即得。特别是 $C=I$ 时第二项是常数 $A$，故
$$
        \boxed{\qquad
          \beta A d_B(h)=\Delta_h(P\cdot m_0(P))+
                                  \beta\mathbb E_h|g(P)|^2 .
        \qquad}                                                      \tag{5}
$$
积分界 (4) 没有逐点控制 $t=\beta$ 的余项。

## 对短键和长键同时使用

横截面取两个周期方向 $\mathbf e_2,\mathbf e_3$。令 $S_r$ 为沿第二轴平移 $r$ 的置换，内轴不变。取
$$
             C=I-\frac{\epsilon}2(S_r+S_r^{\mathsf T}),
                       \qquad 0\le\epsilon\le1 .
$$
此时 $0\preceq C\preceq2I$。对任意 $T>0$，
$$
  0\le d_B(h)-\epsilon D_{B,r}(h)-
              \frac1{AT}\int_\beta^{\beta+T}\Delta_h V_{t,C}\,dt
            \le \frac4T[hM_B(h)-P_B(h)],                             \tag{6}
$$
其中 $D_{B,r}$ 是位移 $\mathbf e_1+r\mathbf e_2$ 上真实点积二点的场增量，$\mathbf e_1$ 为竖直方向。这里 $t=\beta$ 附近 $V_{t,C}$ 中逆阵可产生奇性，期望中的两项已按 (2) 消去逆阵，均有统一界。

在各向同性点先固定 $h>0$ 和 $r$ 再送横截面极限，左边的两个真实读数都收敛，右边至多 $4P_\beta(h)/T$。取[共同检验](criterion.md)中的整数 $R$ 及 $r=R$，则 $D_{\beta}(\mathbf e_1+R\mathbf e_2,h)\ge Y_\beta(h)$。所以若对 $\epsilon=c/R$、固定 $c,T>0$、$Y_\beta(h)>0$ 时能证 (6) 中那个零场读数的位移平均在大截面下极限至少为 $-C_0(\beta)P_\beta(h)$，$C_0$ 局部可积，就得到所需短键下界。还未证此符号。仅用 $\epsilon=0$ 时，(5) 的同类下界已经足以控制最近邻响应负部。
