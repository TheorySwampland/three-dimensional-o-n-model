# 记录点有真实强场时的平方测试

研究推导，待复核。沿用[单根强轴](slot.md)，在非空 $S$ 上读
$$
      r_i=U_i+\xi_i,\qquad U_i=u_i\cdot V_i,\quad |u_i|\le1 ,
$$
$\xi_i$ 独立标准实高斯。$S$ 上各 $h_i\ge a>0$，允许 $S$ 外的正场任意小。任给常数 $|c|\le1$，置
$$
           F=\sum_{i\in S}(U_i^2/2-cU_i).
$$
对于每个 $i\in S$，以下尖括号都只给定 $r_{S\setminus i}$，写
$$
  m_i^-=\langle T_i\rangle,\qquad b_i^-=m_i^-+a,\qquad
  B_i^-=M_{ii}^-+2a m_i^-+a^2,\qquad
  d_i^-=\langle(T_i+a)(U_i-c)\rangle .
$$
有绝对常数使
$$
  \boxed{\qquad
        \operatorname{Var} F
             \le C\sum_{i\in S} E\left[
                   \frac{(b_i^-)^2}{B_i^-}
                           +\frac{(d_i^-)^2}{a b_i^-}\right] .
          \qquad}                                                     \tag{1}
$$
特别 $B_i^-\ge a b_i^-$，$|d_i^-|\le2 b_i^-$。不必先证明有场 Ising 的两条通场路在每一张原始绝对值记录上有磁化的四次幂下界。

## 记录上的两项费用

在全记录 $r_S$ 上用[补齐噪声 (2)](mass.md#记录上的平方)，$k_i=a$ 于 $S$。在该式外还有
$$
           E(\mathcal L\psi)^2\ge a E\sum_i b_i(\partial_i\psi)^2 .    \tag{2}
$$
事实上先给定自旋，将独立标准高斯 Poincaré 用于噪声部分。对自旋上的条件均值，使用原单元[正场下只隐去一根轴 (4)](../../../ising-to-o-n/work/uniform-phase-diagram/center/ghost.md#有实际场的单符号投影)，可见单点势为凹二次加线性，且 $\|L_{ij}\|\le J_{ij}$。这给
$$
  \operatorname{Var}\psi(r_S)
      \le E\sum_{i\in S}\big(1+m_i/h_i\big)(\partial_i\psi)^2
      \le a^{-1} E\sum_{i\in S} b_i(\partial_i\psi)^2.
$$
确实原分部中的 $m_i$ 是给定全部可见自旋后的条件均值。对噪声用 Jensen 后再给定 $r_S$，即改成这里的 $m_i$。最后一个加权平方和是 $E(\psi\mathcal L\psi)$，由 Cauchy 得 (2)。

## 只撤一点

换成 $F^\#=\sum_{i\in S}(r_i^2/2-c r_i)$，方差不减。一次分部给
$$
                E(F^\#\mathcal L\psi)=E\sum_i (r_i-c)b_i w_i,
                          \qquad w_i=\partial_i\psi .
$$
在 $i$ 只固定其余记录，令 $q$ 为 $r_i$ 的条件密度。$b_i q/b_i^-$ 和 $B_{ii}q/B_i^-$ 都是均值在 $[-1,1]$ 间的标准方差高斯混合。确实固定全部 $V$ 时，一次均值及两腿各到场的权都非负，且记录似然只乘在 $V$ 上。特别 $\int (r_i-c)b_i q=d_i^-$。写 $\bar w_i=\int w_i b_i q/b_i^-$。常数部分给
$$
     |d_i^- \bar w_i|^2
                 \le \frac{|d_i^-|^2}{a b_i^-}\int a b_i w_i^2 q .
$$
剩余部分按[单点混合的一维积分](../center/leave.md#固定其余记录)有
$$
 \left|\int(r_i-c)(w_i-\bar w_i)b_i q\right|^2
       \le C\frac{(b_i^-)^2}{B_i^-}\int B_{ii}|\partial_i w_i|^2 q .
$$
具体地在第一份混合中扣除 $w_i(0)$，对 $0$ 至 $r_i$ 的导数积分用第二份混合作权作 Cauchy。第二份密度至少 $c_0 e^{-r_i^2/2-|r_i|}$，第一份至多 $C e^{-r_i^2/2+|r_i|}$，故余因子在乘 $1+|r_i|$ 后仍可积。各点求和用 (2)、[补齐噪声 (2)](mass.md#记录上的平方)和像稠密，证得 (1)。
