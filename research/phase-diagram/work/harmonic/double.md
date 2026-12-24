# 任意荷数的变温和倍荷

研究推导，待复核。三维最近邻铁磁 XY，取零场自由极限。点名也表示单位荷，$c_s(P)=\langle e^{\mathrm i P\cdot\theta}\rangle_s$，$s$ 是逆温度，记
$$
          k_{m,s}(r)=c_s(m(0-r e_1))\qquad(m,r\ge1).
$$
本页把[荷二的全尺度下界](../../../ising-to-o-n/work/infrared/harmonic.md)推广到任意两个相差一倍的荷数。在假想的开温带内，可以逐次使用而不丢失所提取的距离幂。

## 结论

固定 $a>0$。有 $C_a<\infty$ 使任意 $a\le\beta<\gamma\le\beta_c$ 及正整数 $m,r$ 都满足
$$
  \boxed{\qquad
  \sqrt{k_{2m,\gamma}(r)}
       \ \ge\  e^{-C_a m^2}(\gamma-\beta)
                    \sup_{n\ge128r} n\, k_{m,\beta}(n)^2 .
  \qquad}                                                           \tag{1}
$$
所用输入均为已有或本单元的研究稿。特别地，若 $\beta_\chi<\gamma\le\beta_c$，则对 $q=1,2,4,\ldots$，
$$
  \boxed{\qquad
     \sum_{j\ge0}
       \frac{1}{2^{(5/3+4/(3q^2))j}\ k_{q,\gamma}(2^j)^{\,2/q^2}}
                                              \le C_\gamma q^C .
  \qquad}                                                           \tag{2}
$$
于是每个固定的这类 $q$ 都有
$r^{(5q^2+4)/6}k_{q,\gamma}(r)\to\infty$。对未必为二次幂的 $q$，还会给出一致的二次主项。这里不假定临界有磁化率间隙，只在 (2) 的应用中用到了这样的温度。

## 逐单位移动一个重荷

先取任意有限连通图。省略 $s$。设 $x,y$ 是两端，$u,v$ 是正强度邻边，$d=u-v,\ P=m(x-y)$。把从 $u$ 到 $v$ 的 $m$ 次移动分开，令
$$
 U_l=m(x-u)+ld,\quad V_l=m(y-u)+ld,\qquad
 X_l=c(U_l),\quad Y_l=c(V_l)\qquad(0\le l\le m).
$$
写 $H=\partial_{J_{uv}} c(P)$。对 $0\le l<m$ 有
$$
   (X_lY_{l+1}-X_{l+1}Y_l)^2
                 \le 2H\,c(U_l+V_l+d).                              \tag{3}
$$
事实上在[双定向内积 (1)](../../../ising-to-o-n/work/switch/identity.md#定向数)中，$N_{P-d}-N_{P+d}$ 的范数平方是 $2H$。和 $N_{U_l+V_l+d}$ 作内积即得左侧括号，应用 Cauchy 即可。

普通键强在给定正紧区间，若 $D$ 中正电荷总量至多 $2m+2$，则
$$
             c(D\pm d)\le C(1+m)c(D).
$$
这里 $D$ 是中性整数表。可在[局部换位 (3)–(4)](../../../ising-to-o-n/work/embedding/energy.md#有界电荷的局部换位)中保留阶数。该文净流量概率 $p_k/p_{k-2}$ 在 $k>2m+2$ 时至多 $C/(k-2m-2)$，负尾同样，所以 $\sum |k|p_k\le C(1+m)$。沿边导数上界及两个方向和给出所述结论。

将 (3) 开根后除以 $Y_lY_{l+1}$，望远镜求和 $X_l/Y_l$，再乘 $Y_0Y_m$。换位至多 $O(m)$ 步把各个 $Y$ 比及 $c(U_l+V_l+d)$ 换回 $u$，总损失不超过 $\exp(Cm\log(2m))$。从而
$$
      (X_0Y_m-X_mY_0)^2
         \le e^{Cm\log(2m)} H\, c(m(x+y-2u)).                       \tag{4}
$$
这里 $X_0,X_m,Y_0,Y_m$ 都是**同一个荷数 $m$** 的两点，不含拆开的端头。

## 反射和积分

现在取全格 $x=0,\ y=4R e_1$，$R\ge16r$。取横坐标 $z=(0,z_2,z_3)$，$R/4\le z_2\le R/3,\ |z_3|\le R/16$。令 $u=t e_1+z,\ v=u+e_1,\ 0\le t<2R$，记
$$
       A_t=c(m(x-u)),\qquad B_t=c(m(y-u)),\qquad D=|z|_1 .
$$
在第二坐标 $z_2-r/2$ 的面上作反射。$2mu$ 和 $mx+my$ 的反射平方范数分别为 $k_{2m,s}(r)$ 及至多 $2^{m^2} k_{m,s}(2z_2-r)^2$，后者由[反射偶极子同号上界 (3)](../../../ising-to-o-n/work/embedding/association/harmonic-fold.md#结论)成立。故由[全部谐波的位置比较](../../../ising-to-o-n/work/embedding/association/harmonic-array.md#全部谐波的同侧比较)及 $2z_2-r\ge D$，
$$
      c_s(m(x+y-2u))
         \le 2^{m^2/2}\sqrt{k_{2m,s}(r)}\,k_{m,s}(D)
         \le 2^{m^2/2}\sqrt{k_{2m,s}(r)}\,A_0 .
$$
$A_t$ 不增、$B_t$ 不减，故沿这一条线对 (4) 求和，有
$$
   \sum_{0\le t<2R} H_{uv}
       \ge e^{-C_a m^2}
          \frac{B_0^2(A_0-A_{2R})^2}{R A_0\sqrt{k_{2m,s}(r)}} .
                                                                    \tag{5}
$$
$H_{uv}$ 指全格的相应协方差。对任意有限边组先在有限自由盒积分温度导数，丢掉未选边的非负项，再过极限。故对几乎所有 $s$，对 $k_{m,s}(4R)$ 的温度导数有此组各 $H_{uv}$ 之和作为下界。

若 $k_{m,s}(8R)\le2^{-1/2} k_{m,s}(4R)$，由轴向对数凸，$A_{2R}\le k_{m,s}(2R)\le 2^{-3/16}k_{m,s}(R/2)\le 2^{-3/16}A_0$。非整数半径作对数线性内插。这种对数凸性由两相邻反射面的 Cauchy 直接得到，对任意 $m$ 都成立。又
$$
 B_0\ge k_{m,s}(4R+D)
   \ge k_{m,s}(4R)
       \left(\frac{k_{m,s}(4R)}{k_{m,s}(D)}\right)^{D/(4R-D)} ,
$$
故 $B_0^2 A_0\ge k_{m,s}(4R)^3$。对 $cR^2$ 条不同的线求和即得
$$
    \partial_s k_{m,s}(4R)
          \ge e^{-C_a m^2} R k_{m,s}(4R)^3/\sqrt{k_{2m,s}(r)} .
$$

取 $M(s)=\max_{R\ge16r}\sqrt R\, k_{m,s}(4R)$。由[荷数对数凹](../../../ising-to-o-n/work/os/terminal.md#两个方向的比较)，$k_{m,s}\le k_{1,s}^m$，用零磁化红外界即可把最大值限于有限多项。每个最大位置都满足上面的倍距下降条件。在所有相关递增函数共同可微处，
$$
       (-M^{-2})'(s)\ge 2e^{-C_a m^2}/\sqrt{k_{2m,\gamma}(r)}
                                      \qquad(\beta<s<\gamma).
$$
积分并取 $R=\lfloor n/4\rfloor$ 得 (1)。

## 在温带内迭代

令 $\delta=\gamma-\beta_\chi>0$，$s_l=\gamma-2^{-l-1}\delta$。写 $q=2^l$，
$$
     T_l(j)=
       \frac{1}{2^{(5/3+4/(3q^2))j}\, k_{q,s_l}(2^j)^{\,2/q^2}} .
$$
在 (1) 取 $m=q,\ r=2^j,\ n=2^{j+7}$，有
$$
       T_{l+1}(j)\le C (2^{l+2}/\delta)^{1/q^2}\,T_l(j+7).
$$
系数 $C$ 一致于 $l,j$。确实将 (1) 升到负的 $1/q^2$ 次幂，$2^j$ 的指数恰因
$5/3+4/(3(2q)^2)+1/q^2=5/3+4/(3q^2)$ 而对齐。[净流倒数和](../../../ising-to-o-n/work/infrared/inverse.md#结论)给 $\sum_j T_0(j)<\infty$。由于 $\sum_l(l+2)4^{-l}<\infty$，再用温度单调性，得到 (2)。在二进半径间用距离单调性即可。

## 大荷的一致下界

对每个固定的上述 $\gamma$，统一于所有 $r\ge2,\ m\ge1$，有
$$
 \boxed{\quad
      -\frac{\log k_{m,\gamma}(r)}{m^2}
          \le \left(\frac56+\frac C m\right)\log r
                                  +C_\gamma\log\log(e^e+r).
 \quad}                                                              \tag{6}
$$
为此写 $L_j=-\log k_{j,\gamma}(r)$。由[双定向内积](../../../ising-to-o-n/work/switch/identity.md#定向数)中 $N_{(i+j)e},N_{(i-j)e}$ 的 Cauchy，$e=0-r e_1$，有
$$
               L_{i+j}+L_{i-j}\le2L_i+2L_j .
$$
从 $L_0=0$ 逐步归纳得到 $L_{a q}\le a^2 L_q$。取二次幂 $q$ 满足
$$
        q^2\le\min(m,1+\log r)<4q^2 .
$$
在 $q\lfloor m/q\rfloor$ 与下一倍之间用 $L$ 的凸性，即得
$L_m\le((m/q)^2+1/4)L_q$。另一方面由 (2)，用不小于 $r$ 的最小二进半径，
$$
        L_q/q^2\le (5/6+2/(3q^2))\log r+C_\gamma\log(2q).
$$
两者合起来即为 (6)。允许 $m$ 远大于 $r$。

(6) 改进了只把一次下界升到 $m^2$ 次幂所得的系数 $3/2$。尚无相反的下界能排除 (6)。在同一对温度上，若 $k_{m,\beta}(r)=r^{-p_m+o(1)}$ 且 $k_{2m,\gamma}(r)=r^{-P_{2m}+o(1)}$，(1) 要求 $P_{2m}\le4p_m-2$。
