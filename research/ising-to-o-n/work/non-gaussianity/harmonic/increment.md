# 用真实三荷作单位时末图磁响应的一项下界

**研究推导，待复核。** 先取有限零场铁磁球面图，允许任意给定的平方半径 $q$ 和实际长度的 $z_i=s_i^1+\mathrm i s_i^2$，$N\ge3$。在固定格点 $i$，$f$ 是一根非负窗腿，$V_q(i,f)>0$。记
$$
    A_{k,i}(f)=\frac{\langle z_i^k\bar z_f^k\rangle_q}{k!},
       \qquad A_{0,i}=1,\qquad
    \gamma_{k,i}(f)=A_{k,i}(f)/A_{k-1,i}(f).
$$
多元形式 $A_{k,i}(f_1,\ldots,f_k)$ 取对称极化。因此 $A_{1,i}(f)=V_q(i,f)$，$A_{2,i}(W,f)=B_i^q(W,f)$，分母的正性由保留同一条有效路的多次复制得到。

## 增加一根外腿

对任意非负窗腿 $W$ 和 $k\ge2$，都有精确的
$$
 \begin{split}
 kA_{k,i}(W,f^{k-1})
     &=(k-1)\gamma_{k,i}(f) A_{k-1,i}(W,f^{k-2})\\
     &\quad + A_{k-1,i}(f)\,D_W\gamma_{k,i}(f),\\
                       &\hspace{8mm} D_W\gamma_{k,i}(f)\ge0 .
 \end{split}                                                        \tag{1}
$$
这里 $f^{k-1}$ 表 $k-1$ 枚同窗，不表示取逐点幂。首式是乘积微分，末式是[反号腿相邻商 (4)](../blocktilt/derivative.md#增加一枚负腿)在同一真点重复 $k$ 次。具体地，将负腿 $\bar z_i$ 固定 $k-1$ 份后再添一枚，正源用 $f+tW$。按平面稳定性和总荷取系数，
$\gamma_{k,i}(f+tW)$ 把开上半平面映入闭上半平面。故在零点的实导数非负。它在 $t\ge0$ 还凹，因为作为有理函数只有负实简单极点、留数非正，余项仿射。特别
$$
     \gamma_{k,i}(W)\le D_W\gamma_{k,i}(f),\qquad
     \gamma_{k,i}(f+W)\le\gamma_{k,i}(f)+D_W\gamma_{k,i}(f)
$$
（第一式在 $V_q(i,W)>0$ 时）。第一式用无穷远处的斜率。由一次齐次性
$$
         \ell_{k,i}^f(W)=D_W\log \gamma_{k,i}(f)
        \quad\text{是一根非负行，}\qquad
                         \ell_{k,i}^f(f)=1 .
$$
因此[三荷的游动腿](../blocktilt/native.md#一枚游动腿)在一份给定的窗上总有这一条显式的非负余行，并可用真实二荷的边缘保留等号。

在[真实桥](../traceaxis/active.md#普通链的绝对时间) $\nu=\mu^q_{W,f}$ 上，$p$ 是整条桥的末图，$T_i$ 是原始时间。由一次切口、每种标号指定配法的质量相同，对 $k\ge2$ 有
$$
 \int T_i A_{k-2,i}^{p}(f)\,d\nu
                 = A_{k,i}(W,f^{k-1}).
$$
其中 $A^p$ 用 $p$ 的半径和磁矩。故取 $\gamma_i=\gamma_{3,i}(f)$ 得
$$
 \boxed{\quad
   \int T_i\,\frac{V_p(i,f)}{\gamma_i}\,d\nu
       =\frac23 \int T_i\,d\nu
                   +\frac13 B_i^q(f,f)\,\ell_{3,i}^f(W).
       \quad}                                                       \tag{2}
$$
任意非负弱端都保留前面的 $2/3$。更一般地，把 $A^p_{k-2,i}(f)$ 除以 $A_{k,i}(f)/A_{2,i}(f)$，同一公式右边换成
$$
             \frac2k\int T_i\,d\nu
                  +\frac1k B_i^q(f,f)
                            \sum_{j=3}^k \ell_{j,i}^f(W).
$$
这些界可在任一真实停法以后对当前图和活动端再用，但此时 $\gamma_i$ 也须换作**该时刻**的单位。并不因此得到在给定历史后仍以初始 $\gamma_i$ 计的下界。

## 三维有效图上的余行

在[旧图后一访](../frame/restart.md#结论)的三维最近邻零场三四分量、偶周期磁化率端点同温周期热力学极限、W、宽二荷纪录 $3/2<\rho<2$、严格向外幂及有效尺度上，取 $V_q(W,f)=1$，$W$ 为任意非负弱端，$f$ 为固定光滑非负磁窗。记 $m=s^3 b_s$，$dt$ 为除以 $m$ 的时间，$I_t$ 为格点，$L$ 为此时间的空间占时。置
$$
              d\mathcal R^\circ(x)=
                \int \frac{V_p(I_t,f)}{\gamma_{I_t}}
                                         \delta_{I_t/s}(dx)\,dt .
$$
在 $K\Subset\{f>0\}$ 以非负连续 $\chi$ 测试，则
$$
    \boxed{\qquad
       \liminf_s\mathbb E_\nu\mathcal R^\circ(\chi)
                 \ge\frac23\lim_s\mathbb E_\nu L(\chi)
                  =\frac{\sqrt 2}3\int \chi\,h\,p_f .
          \qquad}                                                   \tag{3}
$$
$t$ 只取 $I_t/s\in K$，$h$ 是弱行极限，$p_f=G*f$。右边假定 $\chi$ 紧支于 $K$ 内或盒边界零体积。由 (2) 逐点求和即得，允许 $\gamma_i/(b_s/\sqrt{g_s})$ 趋零。普通起窗 $W=f$ 时，(2) 中的两份时间均值对任一格点恰好相同。对任意 $W$，如能证明 $\mathcal R^\circ-L\to0$ 于一次均值，(2) 还会把余行 $\ell^f_{3,i}(W)$ 在 $B_i^q(f,f)$ 加权下定出。单有 (3) 没有排除响应集中在少数路径上。
