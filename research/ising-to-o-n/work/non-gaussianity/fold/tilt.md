# 任意整数背景下只按净荷取常数的磁窗下界

**研究稿，待复核。** 在任意有限零场铁磁 XY 图上，令 $z_x=e^{\mathrm i\theta_x}$，$M=\sum_x f_x z_x$，$f_x\ge0$，$\langle |M|^2\rangle=1$。记
$$
 d=1-\tfrac12\langle|M|^4\rangle,\qquad
 h_j(P)=\frac{\langle M^{D+j}\bar M^j\bar z^P\rangle}{(D+j)!},
 \qquad D=\sum_x P_x\ge0.
$$
$P$ 为任意整数表，$z^P=\prod_xz_x^{P_x}$。背景可以有任意多相反符号的荷，也可以在磁窗内部。若净荷负，整体共轭即可。

## 结论

对任意 $1\le k\le j$，
$$
 \boxed{\qquad
 h_k(P)\ \ge\ h_0(P)
 \left(\frac{h_j(0)}{\binom{D+j}j}\right)^{k/j}
 \ \ge\ h_0(P)
 \left(\frac{(1-\binom j2 d)_+}{\binom{D+j}j}\right)^{k/j}.
 \qquad}                                                          \tag{1}
$$
特别地，当 $D$ 和 $k$ 固定，$d\downarrow0$ 时，
$$
        h_k(P)\ge h_0(P)\big(1-O_{k,D}(\sqrt d\log(2/d))\big).       \tag{2}
$$
[固定荷磁窗估计 (1)](../../large-charge/uniformtilt.md)按总正荷数计费，在总正荷固定时可给更小误差。本页只按净荷计费。这使旧资料所在区域即使带有很多个电流切口，仍可使用同一个乘性下界。

## 中性化与对数凹性

把 $M^D\bar z^P$ 逐项展开，取实部，得到非负系数的中性余弦和。$|M|^{2j}$ 也是如此。圆周 Ginibre 不等式给
$$
 \langle M^D\bar z^P |M|^{2j}\rangle
         \ge \langle M^D\bar z^P\rangle\langle |M|^{2j}\rangle.
$$
这里角度同时变号使关系两端的虚部为零。因而
$$
                h_j(P)\ge h_0(P)\frac{h_j(0)}{\binom{D+j}j}.
$$
若 $h_0(P)>0$，用[带荷实根表示及对数凹性](../../large-charge/uniformtilt.md#外腿配对的正余项)，
$$
          \frac{h_k(P)}{h_0(P)}
            \ge\left(\frac{h_j(P)}{h_0(P)}\right)^{k/j}.
$$
也可直接对该文的实根多项式用 Newton 不等式，取极限得到 $(h_j(P))$ 对数凹。其证明先对给定图和给定有限荷表作多项式逼近，所以不需要荷表长度的一致界。零权、零边强可由连续性处理，$h_0(P)=0$ 时结论平凡。至此得到 (1) 第一条不等式。第二条由所引文中零荷下的重复抽样界给出。取 $j=\lfloor d^{-1/2}\rfloor$，当 $d$ 足够小时 $j\ge k$ 且 $1-\binom j2 d\ge1/2$，即得 (2)。

## 另一种误差及增大的净荷

还有绝对常数 $c,C>0$，使 $1\le k\le j\le c/d$ 时
$$
        h_k(P)\ \ge\
        h_0(P)\exp\left(-Ckjd-\frac{k}{j}\log\binom{D+j}j\right).    \tag{3}
$$
事实上给零荷的实根近似参数 $\lambda_i\ge0$ 除以其和，使 $\sum_i\lambda_i=1$，记 $d_*=\sum_i\lambda_i^2\to d$。$j$ 次独立抽样无重复的概率为 $j! e_j(\lambda)$，趋于 $h_j(0)$。在前 $s$ 次无重复的条件下，下一次撞到前 $s$ 枚的概率为
$$
         \sum_i\lambda_i^2\frac{e_{s-1}(\lambda_{\ne i})}{e_s(\lambda)}
           \le s d_*\frac{(s-1)!e_{s-1}(\lambda)}{s!e_s(\lambda)}.
$$
从 $s=1$ 归纳，$s\le1/(4d_*)$ 时碰撞概率至多 $2s d_*$。故 $j\le1/(4d_*)$ 时无重复概率至少 $\exp(-Cj^2d_*)$。取 $c=1/8$，先固定 $j$ 通过多项式极限，再代入 (1) 即得 (3)。

若 $D\ge1$ 且 $Dd$ 充分小，取 $j$ 为 $\sqrt{(D/d)\log(2/(Dd))}$ 的整数部分，使用 $\log\binom{D+j}j\le D\log(e(1+j/D))$，可将 (3) 的损失指数取为 $C k\sqrt{Dd\log(2/(Dd))}$。这特别允许 $D=o(1/d)$ 及固定 $k$。$D=0$ 时可直接用 (1) 取 $j=k$。

## 电流读数的用法

给定若干未删边上的有向重数，取走这些边后，所留任意切口只把背景改成相应的整数荷。若余图确定，$M$ 仍在余图上按其二矩归一，则 (1) 可对每张重数表应用，再按任意共同非负权相加。给定一条配对轨迹的若干前缀时，若余图边强改为 $p_xp_yJ_{xy}$，对这个余图及带端头因子的磁窗也逐份成立。此时 $d$ 是余图磁窗自身的亏损。若要代入全格的亏损，需另证比较。

有一类应用不必先控制给定资料后的图。若读数只在磁窗外，选包含磁窗的确定性内图，完整展开跨越内外图的所有边。对每张跨边表在内图使用 (1)，内图净荷由内端标签数固定。以固定次数多项式的系数比较时，只保留能与该净荷相配的跨边表。各表外部权非负，允许再依赖外部电流和外部配对。故只需内图自身在相应磁窗上接近 Wick。此种操作并未给出不同窗之间的逐点配对公式，亦不允许把内图的净荷任意指定给全图。
