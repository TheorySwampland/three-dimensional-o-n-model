# 近线性场响应时最近邻能量的平方积分

**研究推导，待复核。** 三维各向同性最近邻单位球面，任意固定有限 $N\ge2$，$J$ 为正紧逆温区间。分别在给定小场 $h$ 及给定小增压 $t$ 上使用以下记号。前者令 $t=P_\beta(h)$，后者令 $h=b_\beta(t)$。写
$$
    W=|d(\beta,h)|/\sqrt t,\qquad
    \chi=M/h,\qquad R=(hM)^{-1/3},\qquad
    \delta=1-h M'/M,\qquad Q=hM\xi^3 ,
$$
其中 $M'=\partial_h M$。横向二点记为 $T_h$，$\xi$ 为其[二阶矩长度](../response/scale.md)，令
$$
    A=\frac1\chi\sum_x\min\{1,|x|_\infty^2/R^2\}T_h(x).
$$
这里 $A$ 是[截断矩](../secondaxis/plate.md)中的 $R B_h(R)$，与压强的 $hM-P$ 区别。

## 结论

对每个 $0<q\le1$，两种给定方式分别有
$$
       \boxed{\qquad
          \int_{J\cap\{A\le q\}} W^2\,d\beta\lesssim q^{3/7},
             \qquad
          \int_{J\cap\{Q\le q\}} W^2\,d\beta\lesssim q^{2/7}.
               \qquad}                                           \tag{1}
$$
还可只用给定场上的磁化导数，
$$
       \boxed{\qquad
            \int_{J\cap\{\delta\le q\}} W^2\,d\beta
                                  \lesssim q^{1/2} .
                 \qquad}                                         \tag{2}
$$
这些界无需沿一列场作平均，无需先在温度上排除异常集，也不要求 $m=0$。$A\lesssim Q^{2/3}$，因此只需证明 (1) 第一项。与[位移逃逸](escape.md)的用途不同，那里允许 $Q$ 有界而不趋零，这里在量小的温度上得到幂次。

例如给定小场，在发散集上用 $\rho=hM\xi^2$ 表示刚度。对每个固定有限 $K$，
$$
     \boxed{\quad
       \int_{J\cap\mathcal D_N\cap\{\rho\le K\sqrt h\}}
                        W^2\,d\beta\lesssim_K h^{1/154},
      \qquad
       \int_{J\cap\mathcal D_N\cap\{\rho\le K\sqrt h\}}
                     \frac{[-d]_+}P\,d\beta\lesssim_K h^{-8/11+1/308}.
             \quad}                                               \tag{3}
$$
确实[弱场下界](../disorder/average.md)给 $hM\gtrsim h^{16/11}$，故 $Q=\rho^{3/2}/\sqrt{hM}\lesssim_K h^{1/44}$。第二项用 Cauchy 即可。这里没有假定给定温区的刚度上界，(3) 只对满足所列条件的温度积分。

## 场强放大后的磁化率

温度暂时固定，把所有场相关量加下标 $s$ 表示在场 $s$ 读取。由[同号两腿与截断矩](../secondaxis/plate.md#低频的实场微分)，
$$
            0\le\delta_s=-\partial_{\log s}\log\chi_s
                                \lesssim A_s^{3/5}.                 \tag{4}
$$
对 $s\ge h$，由[横向角度二次型](../../../ising-to-o-n/work/dimer-hit/cubic/phase-form.md#定理)，
$$
               \chi_s-\widehat T_s(k)\le
                        \chi_h-\widehat T_h(k).
$$
确实对有限周期频率的正余弦表分别应用该文 (1)，相加后取体极限。对一根格轴的频率在 $[0,1/r]$ 平均并累加三根轴，用 $1-\sin x/x\asymp\min(1,x^2)$，对每个 $r\ge1$ 得
$$
        \sum_x \min(1,|x|_\infty^2/r^2) T_s(x)
          \lesssim \sum_x \min(1,|x|_\infty^2/r^2)T_h(x).
$$
在 $r=R_s\le R_h$，由 $R_h/R_s=(s^2\chi_s/(h^2\chi_h))^{1/3}$，
$$
      A_s\lesssim A_h (s/h)^{4/3}(\chi_h/\chi_s)^{1/3}.
$$
用 (4) 积分 $(\chi_s/\chi_h)^{1/5}$ 的对数时间导数，就有
$$
     1-(\chi_{\lambda h}/\chi_h)^{1/5}
         \lesssim A_h^{3/5}(\lambda^{4/5}-1),\qquad
                       1\le\lambda\le 1/h .                        \tag{5}
$$

对任意同一温度的小场 $h$ 还有
$$
 0\le \frac{2P(h)}{h^2\chi_h}-1
           \lesssim \delta_h\log(2/\delta_h),\qquad
 0\le 1-\chi_{\lambda h}/\chi_h\le\tfrac12\lambda^2\delta_h .
                                                                    \tag{6}
$$
由[Lee–Yang 表示](../rootwave/window.md#零频的大小)，在 $0<s<h$ 有
$\chi_s/\chi_h-1\le(h/s)^2\delta_h/2$，在 $s=\lambda h$ 直接得第二式。都可先在周期图上逐个正测度核 $1/(u+s^2)$ 计算，固定正场后再取体极限。第一式在 $[\delta_h h,h]$ 用上述比较积分 $s(\chi_s-\chi_h)$，低于下端改用 $M(s)\le M(h)$。$\delta_h=0$ 时用极限。

现取以下两种参数，均只考虑 $q$ 足够小。
$$
   \begin{array}{c|cc}
       \text{温度限制}&\lambda&\epsilon \\
           \hline
          A_h\le q      & q^{-3/14} &q^{3/7}\\
          \delta_h\le q & q^{-1/4} &q^{1/2}
   \end{array}
$$
在相应的温度上
$$
        0\le 1-\frac{P(\lambda h)}{\lambda^2P(h)}
                                         \lesssim\epsilon .        \tag{7}
$$
下界因 $P(h)/h^2$ 不增。上界将分子中的 $P(\lambda h)$ 下估为 $(\lambda h)^2\chi_{\lambda h}/2$，第一行使用 (4)–(6)，第二行用 (6)。第一行所需 $\lambda h\le1$ 在所考察集合非空时自动满足。确实 $A_h\gtrsim R^{-2}\gtrsim h^{4/3}$，用 $T_h(e_1)$ 一致离零及 $\chi_h\gtrsim1$。第二行的 (6) 对任意放大倍数适用。

## 给定场时的截断积分

现在恢复温度变化，撇号只在本节及下节表示 $\partial_\beta$。写
$$
         U(\beta)=P_\beta(h),\quad
         V(\beta)=\lambda^{-2}P_\beta(\lambda h),\quad D=U-V\ge0 .
$$
在 $J$ 略作固定扩张的 $J'$ 上，由压强凸性及每点键能有界，$U'',D''$ 的总变差至多为常数。由[固定场平方积分 (5)](budget.md#温度窗内实际负部的上界)还有
$$
            \int_{J'} U'^2/U\lesssim1,\qquad
            \int_{J'} V'^2/V\lesssim\lambda^{-2}.                  \tag{8}
$$
这两项对任意正场都成立。

用截断 $F=\min(D/U,2b)$，$b>0$。在 $J$ 上分部积分，$D'$ 一致有界，故
$$
       \int_J D'F'\,d\beta\lesssim b .
$$
在 $D/U<2b$ 上 $F'=D'/U-DU'/U^2$，其余几乎处处取零。展开后对交叉项作 Cauchy，得到
$$
          \int_{J\cap\{D/U\le b\}}\frac{D'^2}{U}\lesssim b+b^2 .
                                                                    \tag{9}
$$
这里用到了整个 $D/U<2b$ 上的非负平方项来吸收交叉项。因 $V\le U$，由 (8) 可知将左端 $D'$ 换为 $U'$，右端只需再加 $C\lambda^{-2}$。由 (7) 取 $b=C\epsilon$，注意 $\lambda^{-2}=\epsilon$，得到 (1)–(2)。当 $q$ 不小时用 (8)。

## 给定增压时的截断积分

置 $t'=\lambda^2t$，$x=\log b_\beta(t)$，$y=\log b_\beta(t')$。因 $P(h)/h^2$ 不增，
$$
              D=y-x-\log\lambda\ge0 .
$$
又因 $P(h)/h$ 不减，(7) 所适用的温度上有 $D\lesssim\epsilon$。事实上其上 $b_\beta(t')/(\lambda h)\le t'/P(\lambda h)$。

由[等增压线 (6)–(8)](strip.md#等增压线的导数平方)，
$$
       t\int_{J'} x'^2\lesssim1,\qquad
       t\|x''\|_{\rm TV}(J')\lesssim1 .
$$
第二项亦可由 $x''\le\mu/t$ 及带紧支截断的分部直接得到，先在略大的区间使用第一项。$y$ 用 $t'$ 有同样估计，包含 $t'>1$。确实在大增压时，由 $|y'|=3|d|/(b_\beta(t')M)\le C/t'$ 已有第一项，分布不等式 $y''\le\mu/t'$ 仍由同一压强支撑面得到。故
$$
      t\int_{J'} y'^2\lesssim\lambda^{-2},\qquad
      t\|D''\|_{\rm TV}(J')\lesssim1.
$$
用 $\min(D,2b)$ 乘以支于 $J'$ 且在 $J$ 上为一的非负光滑函数，再与 $D''$ 分部，交叉项由 $t\int_{J'} |D'|\lesssim1$ 吸收，即
$$
              t\int_{J\cap\{D\le b\}} D'^2\lesssim b .
$$
同前一节取 $b=C\epsilon$ 即可，因为 $W^2\asymp t x'^2$。

## 截断矩给出的双侧场区间

同一条横向射线比较也给反方向的信息。不预设所在温度发散。记 $C(u)=\chi_{h(u)}$，其中 $h(u)$ 由 $h(u)M(h(u))=u^{-3}$ 确定，
$$
       B_h(l)=h^2\sum_x\min(l^2,|x|_\infty^2)T_h(x),\qquad
           R=R_h .
$$
取 $l\ge R$。则
$$
       \boxed{\quad
      1-\left(\frac{\chi_h}{C(l)}\right)^{3/5}
          \lesssim
        \left[\frac{l^4}{R^3} B_h(l)\right]^{3/5}
                  [1-(R/l)^{12/5}] .
                  \quad}                                          \tag{10}
$$
这一步所有 $N$ 都只用单场 $h$ 的截断矩。对 $N=2,3,4$ 还可用[逐腿相位不减](../secondaxis/plate.md#加强纵场时保持相位速度)消去 $(l/R)^3$。

事实上在 $s\le h$ 时，[二阶 Stieltjes 表示](../rootwave/window.md#从零频到场决定的格频)给
$$
       \chi_s-\widehat T_s(k)
              \le (h/s)^4 (\chi_h-\widehat T_h(k)).
$$
和 (5) 一样平均频率，在 $R\le u\le l$、$s=h(u)$，
$$
      B_s(u)\lesssim (h/s)^2 B_h(l)
                     =(u/R)^3\frac{C(u)}{\chi_h} B_h(l).
$$
由 (4) 和 $d\log C/d\log u=3\delta_s/(2-\delta_s)$，得到
$$
      -\partial_{\log u}(\chi_h/C(u))^{3/5}
          \lesssim
           [u^4 B_h(l)/R^3]^{3/5}.
$$
积分得到 (10)。

若 $\beta\in\mathcal D_N$，则 $C(l)\gtrsim l^{9/8}$，见[实场下幂](../neutrality/plateau.md#两个场端的估计)。取 $l=C_0\chi_h^{8/9}$ 且 $C_0$ 充分大，使 $l\ge R$、$C(l)\ge2\chi_h$，由 (10) 即有
$$
     \boxed{\qquad
        \rho(h)\gtrsim B_h(C_0\chi_h^{8/9})
                      \gtrsim h^{-2}\chi_h^{-41/9}.
          \qquad}                                                   \tag{11}
$$
所以在 $\rho(h)\le K\sqrt h$ 的发散点，
$$
              \chi_h\gtrsim_K h^{-45/82},\qquad
              P(h)\gtrsim_K h^{119/82}.
$$
这里 $45/82>6/11$。因此 $Q\lesssim_K h^{1/41}$。代回 (1) 和 (3)，平方积分上界可改为 $C_K h^{2/287}$，负部积分上界可改为 $C_K h^{-119/164+1/287}$。本页没有确定最近邻能量响应的符号。
