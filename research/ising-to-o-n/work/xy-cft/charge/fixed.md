# 固定反向缝的过零处必须有小能隙

采用[割面净荷](flow.md)的记号和临界全格距假设，$R$ 是无界曲率纪录，$T=\mathcal T_R$，实际纵场 $h>0$。令
$$
       t=h R^3 a_R,\qquad D=t T^\theta,\qquad
       L_*=\left(\frac{D+D^{3/2}}{T}\right)^{2/5}.
$$
以下要求 $D=o(T^{2/3})$。给定固定 $U>0$，在同一个平均荷与 $T$ 可比的区间 $I_R\subset[0,b/R]$ 上，**每一个** $|u|\le U$ 均有
$$
 \boxed{\qquad
     \int_{I_R}\mathbf1_{\{R m_1(v)\le C_U L_*\}}\,d_v n(v,u)
                                     \ge c T.
      \qquad}                                                       \tag{1}
$$
特别可指定 $u=0$，即时间割面的奇偶概率正好相等。若同一 $v$ 有多重根，仍有
$$
  \boxed{\quad
    \sum_{\substack{v\in I_R:\ F_v(-e^u)=0}}
       \#\{k\ge1:R m_k(v)\le C'_U L_*\}
                       \ge c_U\frac{T}{1+D/L_*}.
     \quad}                                                         \tag{2}
$$
取自然磁场 $t=1$ 时，$L_*\asymp T^{-(2-3\theta)/5}=o(T^{-1/10})$，(2) 右端至少为 $c_U T^{(3-2\theta)/5}$。这里后一个指数严格大于 $2/5$。若允许舍去小比例的缝幅，仍可用[更小的能隙阈值](flow.md#结论)。

## 从平均绕数到给定半径

取 $m=m_1$，记
$$
       S=h\partial_h W(v,h),\quad
       M=\min(1,Rm),\qquad f=M^{5/2}.
$$
在 $[0,b/R]$ 由[倾斜磁矩](tilt.md)和[净荷谱矩](flow.md#读回压强)有
$$
     S\le C D/R,\qquad m^2 J'\le S,\qquad
                     V^2\le S J',\qquad m V\le S .                 \tag{3}
$$
$J$ 是平均净荷，$V$ 是单面方差。于是 $M V\le C D$。对固定 $u$，由[根计数与均荷之差](flow.md#绕数的有限图比较)有 $|n-J|\le C_U V$，在过零处左右极限均满足此式。由[次能级斜率](slope.md#结论)，$f$ 绝对连续，且几乎处处
$$
                |f'|\le C R M^{3/2}(1+\sqrt V).
$$
对区间 $I_R$ 作 Stieltjes 分部积分，有
$$
 \begin{aligned}
  \int_{I_R} f\,d_v n
   &\le \int_{I_R} f J'\,dv
             +C_U\sup_{I_R} f V+C_U\int_{I_R}|f'|V\,dv\\
   &\le C_U(D+D^{3/2}).
 \end{aligned}                                                       \tag{4}
$$
确实，$f J'\le R^2 S$，$fV\le MV$。最后一项的被积函数至多为 $C R[(M V)+(M V)^{3/2}]$，区间长度至多 $b/R$。幂次 $5/2$ 正好吸收斜率中的方差平方根。

在[两端均荷相差至少 $T$ 的区间](flow.md#读回压强)，总跃升至少为 $c_0 T$。因 $L_*\to0$，(4) 及 Markov 给 (1)。每个被计的 $v$ 必有 $F_v(-e^u)=0$，其跃升为相应根重数 $d_0$。

## 同一位置的重数

由[割面根的方差代价 (7)](flow.md#绕数的有限图比较)有 $V(v)\ge c_U d_0$。令 $B=1+D/L_*$。若 $d_0\le C_1 B$，式 (1) 已给该处一个低能级。其余情形，对 $1\le k\le c_U' d_0/B$，由[整段能级上界](../../large-charge/grid.md#结论)有
$$
          1-e^{-m_k}\le C k S/V\le C_U D/(B R)\le C_U L_*/R .
$$
常数 $C_1$ 充分大时，整数部分保留固定比例。各处相加得到 (2)。

因而要排除无界曲率，只须在原截面、正场 $1/(R^3a_R)$ 上证明这种密集的奇偶等权与同时微小的能隙不能并存。这里没有声称奇偶等权本身不可能。
