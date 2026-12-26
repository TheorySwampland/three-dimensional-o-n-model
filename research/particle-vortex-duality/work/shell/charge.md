# 给定任意外角时的整数荷传输

**原格定理，研究推导待复核。** 对一份带整数荷的任意内区读数，给出相对角的指数损失。中间每段可分别选厚度。特别在[标准柱曲率](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)有界的三维 XY 中，宽度为半径固定比例的环带给出 $\exp(-c |q|^{3/2})$，一致于全部外角和内区读数。这里只在这一特殊结论中要求全尺度曲率界。

## 固定两端的内部形状

在有限铁磁 XY 图上，取两个不交端组 $A,B$。只在 $A$ 内部给定相对角表 $\xi$，余一枚共同转角 $\phi$。在 $B$ 给定全部角 $\eta$。图上没有其它固定角。记 $T=T(A,B)$ 为两端分别全对齐时的相对转角曲率。给定 $\xi,\eta$ 后有
$$
 \boxed{\quad
   \big|\mathbb E[e^{\mathrm i q\phi}\mid \xi,\eta]\big|
             \le \exp\{-u|q|+\tfrac12 T(\cosh(2u)-1)\}
        \quad (q\in\mathbb Z,\ u\ge0).
 \quad}                                                                  \tag{1}
$$
两组内部形状可以完全任意。$A$ 可有很多点，或者包含全部内区。

取 $A$ 的一枚根，$\phi$ 为其角。给定 $\xi,\eta$ 时 $\phi$ 的密度正比于将其余自由点积分得到的 $Z_{\xi,\eta}(\phi)$。这是正的周期整函数的实限制。将 $\phi$ 沿 $q$ 的符号移动虚量 $\mathrm i u$，在 Fourier 积分中得到 $e^{-u|q|}$。由[虚偏移平方比较 (1)](gram.md#虚偏移的平方比较)，
$$
      |Z_{\xi,\eta}(\phi\pm\mathrm i u)|
           \le Z_{\xi,\eta}(\phi)\,
                 \frac{\sqrt{M(2u)}}{M(u)},\qquad
         M(u)=\frac{Z_{0,0}(\mathrm i u)}{Z_{0,0}(0)} .
$$
这里取实相位表为全部已给的外角及实际 $\phi$，而虚相位只在 $A$ 的共同转角上。故 $M$ 的零背景恰是两端全对齐。由[相对角零点乘积](../../../ising-to-o-n/work/lee/phase/angle.md#相对转角的零点)的正场逼近与硬端极限，
$$
                       1\le M(v)\le\exp\{T(\cosh v-1)\}.
$$
实际上角因子 $1+p(\cosh v-1)$ 的对数至多为 $p(\cosh v-1)$，各 $p$ 之和趋于 $T$。这证明 (1)。直接优化或取 $u=c\min(1,|q|/T)$ 即有
$$
       \big|\mathbb E[e^{\mathrm i q\phi}\mid \xi,\eta]\big|
           \le \exp[-c_0\min(|q|,q^2/T)]\qquad(q\ne0).                     \tag{2}
$$
$T=0$ 时 (1) 还给出所有非零系数消失。

## 逐层相乘

称 $F$ 有荷 $q$，指全体自旋共同转角 $\alpha$ 时它乘上 $e^{\mathrm i q\alpha}$。若 $F$ 只读 $A$，给定相对角后它是常数乘 $e^{\mathrm i q\phi}$。记 $P_B$ 为给定 $B$ 后的条件平均。由 (1) 有
$$
           |P_B F|\le e^{-u|q|+T(\cosh(2u)-1)/2}\,P_B|F|.                 \tag{3}
$$
允许任意可积的 $F$，按荷协变取代表，或先在有限图用连续有荷函数。$B$ 为分隔层时，右侧和左侧给定全部外角也不变。

考虑一串嵌套分隔层，$F$ 在最内区。每次只使用截至下一层的图，先前已预测的函数只读当前层，仍有荷 $q$，因为条件核满足共同转角协变。于是 (3) 的因子逐次相乘，右端最后只余最外部的 $P_{\rm out}|F|$。这也直接给出所有 $1\le p\le\infty$ 的 $L^p$ 预测算子范数上界。中间各层可以是折角立方壳，外部读数不必是乘积，未要求投影后仍为磁多项式。

## 三维的一枚薄壳

在三维最近邻格上取 $0\le J_e\le\beta_*=\beta_\chi$，允许删边，取内外立方壳半径 $r, r+l$，$1\le l\le r$。记 $T_i=\mathcal T_{2^i}(\beta_*)$。若 $a=2^i\le l/16$，
$$
             T(\partial Q_r,\partial Q_{r+l})
                   \le C(r/a)^2 T_i .                                  \tag{4}
$$
确实把内面分成 $O((r/a)^2)$ 张半径 $a$ 的贴片。按[端组分片](../../../ising-to-o-n/work/lee/series.md#串联与分片)及 Rayleigh 比较，对每片将内 $a$ 盒与外 $4a$ 盒之外分别接到两端即可。内面换成整个内盒也适用，因全钉时给出其最外层后内部消去。

给 $k=|q|\ge1$，置 $m=\lceil\sqrt{k}\rceil$。取 $r=32 m a$，把 $[r,2r]$ 分成 $m$ 段，每段宽 $32a$。若 $T_i\le K$，每段 $T\le C k K$，由 (2)–(4) 得
$$
       \boxed{\quad
               |P_{2r} F|\le \exp[-c_K k^{3/2}]\,P_{2r}|F|,
                 \qquad \operatorname{supp} F\subset Q_r .
       \quad}                                                           \tag{5}
$$
这里和下文 $P_t$ 给定半径 $t$ 的立方壳及外部全部自旋。$k$ 可随格距增长。若从一开始只取一个这样的好步，便已得到它对应的单个环带结论。

设 $F$ 支在 $Q_b$，$R>b$。各二进好步的 $[32m2^i,64m2^i]$ 互不交叠其内部。因而有
$$
               |P_R F|\le
                e^{-c_K k^{3/2} N_K(b,R;k)}\,P_R|F|,\qquad
       N_K=\#\{i:T_i\le K,\ b\le32m2^i,\ 64m2^i\le R\}.                    \tag{6}
$$
其余间距用普通条件 Jensen。若 $\sup_i T_i\le K$，则 $b\ge C\sqrt{k}$ 且 $R\ge4b$ 时 (6) 至少积累固定正倍数的 $\log(R/b)$ 个环带。因此任意 $1\le p\le\infty$ 均有
$$
               \|P_R F\|_p\le (b/R)^{c'_K k^{3/2}}\|F\|_p .              \tag{7}
$$
这些有限层的条件核约束在无限体积自由态也原样成立。共同电荷为零时，(3) 的因子不能由这个证明换成严格小于一的常数。
