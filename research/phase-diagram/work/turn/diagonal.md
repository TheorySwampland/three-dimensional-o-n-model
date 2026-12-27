# 斜轴记录的对角下界与温和场的积分

研究推导，待复核。沿用[随机记录点](sprinkle.md)中的三维齐次图及 $\mu,\mu_S$，记
$$
     M=\mu X_i,\qquad A=\mu(X_i^2-Y_i^2),\qquad
                        M^4\le A\le M^2 .
$$
下界按给定被动表的[整数荷下界](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)再用 Jensen，上界由实际纵横比较。以下在正场上作有限体积推导。取两种 $(T,U)$。

1. 斜轴取 $T=(X-Y)/\sqrt2,\ U=(X+Y)/\sqrt2$。
2. 被动轴取 $T=X,\ U=Q^{(j)}$，只在 $H=0$、$\kappa$ 有正底时用。

令
$$
  m_0=\mu T_i,\quad A_0=\mu(T_i^2-Y_i^2),\quad
  c=\frac{\mu(T_i U_i)}{m_0}.
$$
两种选取的 $(m_0,A_0,c)$ 依次为
$$
           (M/\sqrt2,A/2,A/(\sqrt2 M)),\qquad (M,A,0).
$$
这里 $Y$ 始终是原空轴，尤须注意在第一种选取中 $Y$ 与 $T$ 不垂直。对 $s\le t\le 2s\le1$，记 $M_s$ 为同一有限图下的场 $s$ 均值，$c(t)$ 各取当时的值。有
$$
  \boxed{\quad
     \left|\int_s^l
        \left[\partial_t\mu(U_i^2/2)-c(t)\partial_t\mu U_i\right]dt\right|
              \le C M_s^{-4}\left(s^{1/8}+(sV)^{-1/2}\right)
                   \qquad (s\le l\le2s).
       \quad}                                                        \tag{1}
$$
第一种选取包括 $N=2$。

## 能看见的空轴与不能直接看见的路

设 $s$ 充分小，$p=s^{3/4}$，$b=s/(2p)$，在整段积分中固定这两个数。记 $v=p^{1/3}+b+1/(sV)$。指定 $i\in S$，按 $\mu_S$ 抽样，只读 $S\setminus\{i\}$ 的 $U$ 加独立标准噪声。以下均值包括其余位置是否入选的随机性。用[真实强场 (1)](leave.md)的负号上标，$a=b/2$，因两种选取的 $T$ 场在 $S$ 上均至少为 $a$。把原单点势改写成常数减 $u|Q|^2$，故均满足[一根强轴](slot.md)的假设。

有
$$
  \begin{aligned}
   E\big(|m_i^--m_0|^2+|d_i^-|^2\big)&\le C v,\\
   \Pr\{M_{ii}^-< A_0/2\}&\le C v M^{-8}.                           \tag{2}
  \end{aligned}
$$
第一式直接用[单点预测 (2)](sprinkle.md#在记录中预测单点量)，$T U$ 在第一种选取中是 $(X^2-Y^2)/2$，且 $a^2\le C v$。

为证第二式，给定 $S$。由后验的[实场标记路比较](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)，
$$
        Z_i=K_{ii}^{\circ,-}-\langle Y_i^2\rangle
                                     +\langle Y_i\rangle^2\ge0 .
$$
此处尖括号指上述只读其余位置的后验。平均掉记录，
$$
                    E[K_{ii}^{\circ,-}\mid S]=\mu_S Y_i^2.            \tag{3}
$$
确实定 $T$ 以外的整表时，$T$ 只剩有正场的符号，真实记录只改整表的权。互连标记读数先按该符号图计算，故平均掉记录恢复原来的标记路。也可直接在[逐路升维式](../track/first.md)对每一项的高斯密度积分，仍只读取原坐标。未作记录的 $\mu_S$ 有真实空轴 $Y$，故恢复的正是 (3)。由此 $E Z_i=E\langle Y_i\rangle^2\le C v$，因 $\mu Y_i=0$。现在
$$
     M_{ii}^-=\langle T_i^2-Y_i^2\rangle+\langle Y_i\rangle^2-Z_i .
$$
第一项减去 $A_0$ 的平方均值至多 $C v$，对 $Z_i$ 用一次 Markov，合 $A_0\ge M^4/2$ 即证 (2)。从未把真实有斜轴记录的图当作仍有空轴。

## 回到给定随机场的方差

写 $G_S=\sum_{i\in S}(U_i^2/2-c U_i)$，有
$$
          \frac{t}{p^2 V} E_S\operatorname{Var}_{\mu_S} G_S
                             \le C v M^{-8}.                         \tag{4}
$$
给定 $S$ 后使用[真实强场 (1)](leave.md)，再对 $S$ 平均。按平移对称和 $t/p\asymp a$，只需上估
$$
                E\left[a\frac{(b_i^-)^2}{B_i^-}
                              +\frac{(d_i^-)^2}{b_i^-}\right]
$$
于要求 $i\in S$ 的实验。第一项在 (2) 的异常事件上至多 $b_i^-\le2$，其它时候至多 $C a M^{-4}$。第二项在 $m_i^-\ge m_0/2$ 时的贡献至多 $C v/M$，其余概率至多 $C v/M^2$，用 $|d_i^-|\le2 b_i^-$。得 (4)。这里增加记录处真实场使得即使在异常事件上，也没有 $1/p$ 的损失。

## 撤去场的随机部分

对 $D=U^2/2,U$ 定义
$$
           R_D(t)=(p V)^{-1}E_S\mu_S \sum_{i\in S}D_i .
$$
[固定测试 (1)](sprinkle.md)及强制一点的版本给 $|R_D(t)-\mu D_i|\le C b$。又
$$
    \operatorname{Var}_{\mu_S}\sum_i X_i\le 2 V/t
$$
由纵横比较和空轴行和，逐份 $S$ 适用。因随机移量不随 $t$ 改动，(4) 和 Cauchy 得
$$
          t|R_{U^2/2}'(t)-c(t)R_U'(t)|\le C\sqrt v\, M^{-4}.
$$
在原图上对任何有界单点读数，场导数绝对值至多 $C/t$ 乘上确界范数，仍由[两窗比较](../track/first.md)及行和。因此 $|c|\le1$ 且 $|c'|\le C/(t M)$。对误差 $R_U(t)-\mu U_i$ 分部支付 $C b/M_s$，第一种读数的两个端点另付 $C b$，即得 (1)。$s$ 有正底时直接用原图的导数界。
