# 两场等权混合时从条件片以外新增的信息

**有限矩阵定理，研究推导待复核。** 给同一三槽上的两个矩阵态 $\rho,\sigma$，写三槽为 $A,B,D$，$T=ABD$。用公平标号 $J$ 选择其中一态，在联合的经典量子态上读
$$
     \lambda=I(J:T)-I(J:D)=I(J:AB\mid D),\qquad
     \gamma=\sup_{E\ge0}
         \frac{|\operatorname{Tr}(\rho-\sigma)E|}
              {\operatorname{Tr}(\rho+\sigma)E}.
$$
零分母不计，$0\le\gamma\le1$。$J$ 是两份实际态之间的标号。令 $C_\rho=I_\rho(A:B\mid D)$ 同理定义 $C_\sigma$。若 $C_\rho,C_\sigma\le t$，则有绝对常数 $C$ 使
$$
       \boxed{\qquad
         |C_\sigma-C_\rho|
                \le C\big[\sqrt{t\lambda}
                                     +(t^{3/4}+t)\gamma\big] .
               \qquad}                                             \tag{1}
$$
没有输出阶数的因子。两态可以有核，$D$ 可为空。相比[只看相对序的上盖 (1)](weight.md#不计阶数的一块估计)，现在 $\sqrt t$ 这一档只乘从公开 $D$ 到公开 $T$ 的新增信息的平方根。余下的 $\gamma$ 乘更高的幂。

## 一个偶函数

设 $\gamma>0$，否则两态相等。置
$$
       m=\tfrac12(\sigma+\rho),\qquad
       v=(\sigma-\rho)/(2\gamma),\qquad
       m_s=m+s v,\quad -1\le s\le1 .
$$
于是 $-m\le v\le m$ 且 $\sigma=m_\gamma,\ \rho=m_{-\gamma}$。

对各个槽组 $U$ 记 $R_U(s)=D((m_s)_U\Vert m_U)$，并置
$$
   R(s)=R_T(s)-R_D(s)\ge0,\qquad
                     F(s)=\tfrac12[R(s)+R(-s)] .
$$
等权标号的互信息熵式给出 $F(\gamma)=\lambda$。按边缘相对熵在混合态上的精确公式，存在 $g$ 使
$$
       |C_{m_s}-C_m-sg|\le R(s).
$$
确实余项为 $(R_T-R_{DB})-(R_{DA}-R_D)$，两括号均在 $[0,R(s)]$。故 $0\le C_m\le t+\lambda$，并且
$$
       |C_\sigma-C_\rho|\le 2\gamma |g|+2\lambda,\qquad
          s|g|\le t+\lambda+2F(s)\quad(0<s<1),                     \tag{2}
$$
最后一式由两个符号条件信息的非负性得到。

在 $|s|\le1/2$，$|F^{(4)}(s)|\le C$。具体在各边缘的共同支撑上，省去下标 $U$，令
$$
          Z_r=(m_s+r)^{-1/2}v(m_s+r)^{-1/2}.
$$
则 $\|Z_r\|\le2$。按[相对熵预解积分](filter.md#补片相对熵的对称估计)及再求两次导数，
$$
       R_U''(s)=\int_0^\infty\operatorname{Tr} Z_r^2\,dr\le2,\qquad
       R_U^{(4)}(s)=6\int_0^\infty\operatorname{Tr} Z_r^4\,dr\le48 .
$$
第一项的上盖用 $m_s\ge m/2$ 和 $\operatorname{Tr}(v m^{-1}v)\le1$。有限矩阵下可以先在支撑上求导，无需统一最小特征值。

利用 $F$ 的偶性及 $F(0)=0$，当 $\gamma\le s\le1/2$ 时，
$$
                       F(s)\le(s/\gamma)^2\lambda+C s^4 .           \tag{3}
$$
这是在 $s,\gamma$ 各自展开到二阶并消去同一二阶系数。特别不要求单独的 $R_T(\gamma),R_D(\gamma)$ 都很小。

## 选择读数幅度

$t=0$ 时不用估计。若 $\lambda\ge t/4$ 或 $\gamma\ge\min(1,t^{1/4})/2$，直接由 $|C_\sigma-C_\rho|\le t$ 即得 (1)。否则取
$$
                 s=\tfrac12\min(1,t^{1/4},
                                     \gamma\sqrt{t/\lambda}),
$$
$\lambda=0$ 时略去末项。则 $\gamma\le s\le1/2$，且 (3) 给 $F(s)\le C t$。代入 (2) 有
$$
       |C_\sigma-C_\rho|\le C t\gamma/s+2\lambda
              \le C'\big[\sqrt{t\lambda}+(t^{3/4}+t)\gamma\big] .
$$
注意 (3) 的第四次幂只来自消去奇次项，没有使用任何关于不动场之间存在光滑路径的假设。

## 逐级检测中允许的条件片

在[真正三槽的逐级差 (3)](tower.md#四个小量)取 $t=4\varepsilon_{\ell,n-1}$，两场各自的四个条件信息均至多 $t$。对每一份小条件信息的 $\lambda$，都可用
$$
       I(J:X_nY_n Z_n)-I(J:Z_{n-1})
$$
上盖，因为各个条件槽组都包含 $Z_{n-1}$。因此可将第一次幂的费用从为整个大条件片分别配准，换成在上一档条件片以外新增的两场信息。
