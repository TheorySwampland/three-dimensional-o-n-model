# 已读白表与硬钉扎之间的条件信息

**条件原格引理，研究推导待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$，设有[非零全格距极限 W](../normalization.md)和[标准柱曲率上界 H](../../os/vector/twist.md)。令 $G(x,y)=E(s_x\cdot s_y)$，$a_l^2=G(0,le_1)$，$\chi_l=\sum_{x\in Q_l}G(0,x)\asymp l^3a_l^2$。以下 $s_A$ 表一批原角。若 $B,C,D$ 为记录，记在实际联合样本上求值的信息密度为
$$
           i(B:C\mid D)=
        \log\frac{dP_{B,C\mid D}}{d(P_{B\mid D}\otimes P_{C\mid D})}.
$$
省略条件时用无条件律。$(\cdot)_+$ 表正部，所有范数按实际律取。

## 结论

设 $U\subset Q_{LR}$，$L\ge1$ 固定。终端 $T$ 及资料 $S$ 联合只读距 $U$ 至少 $hR$ 的真角和私有随机数，$0<h\le1$。它们可以共用真角。事先指定各点精度，给出
$$
             Y_x=\sqrt{v_x}s_x+N_x,\qquad
        0\le v_x\chi_R\le M,\qquad M\ge 1 .
$$
$N_x$ 为新的独立标准双色高斯。可选任意有限支撑，不要求避开 $U$ 或 $S,T$ 的支撑。对 $Z=s_U$，存在 $c,C>0$ 使
$$
   \boxed{\quad
     \|i(T:Z\mid S,Y)_+\|_{1+c}
                    \le C (M+1/h)^C .
      \quad}                                                       \tag{1}
$$
故同一量上盖 $I(T:Z\mid S,Y)$，并给出[整盒稀释](../fractal/gain.md#条件信息预算)所需的稀有事件界，概率的幂为 $c/(1+c)$。这里不能把 $Y$ 直接加进一端，因它在两组真记录附近都可以很强。

## 只在空隙中付高斯代价

任一对概率 $P\ll Q$，在 $P$ 下有
$\Pr\{\log(dP/dQ)<-t\}\le e^{-t}$。这也适用于条件密度及信息密度。因而在上界中删去一个相减的对数似然比，其在 $L^{1+c}$ 中的额外代价为常数。

把 $Y$ 按到 $U$ 的距离小于 $hR/3$、大于 $2hR/3$ 和其余三部分，依次记为 $Y_1,Y_2,Y_3$。置 $A=(T,S,Y_2),B=(Z,Y_1)$。信息密度的链式展开有
$$
 \begin{aligned}
       i(A:B\mid Y_3)
         &=i(S,Y_2:B\mid Y_3)
            + i(T:Y_1\mid S,Y_2,Y_3) + i(T:Z\mid S,Y),\\
       i(A:B\mid Y_3)
         &=i(A:B)+i(A,B:Y_3)-i(A:Y_3)-i(B:Y_3).
 \end{aligned}                                                       \tag{2}
$$
所以只需估计 $i(A:B)$ 和 $i(A,B:Y_3)$ 的正部。

第一项只有两组相距 $hR/3$ 的读数，$B$ 位于 $Q_{(L+1)R}$ 内。按[缩小间隙的信息常数](../tilt/iterate.md#缩小间隙时的信息常数)，
$$
                         \|i(A:B)_+\|_2\le C h^{-C}.
$$
这里 $U$ 形状任意，所需切口可取覆盖 $U$ 的边长 $\asymp hR/100$ 的格网小块及其若干层外邻的并。切口两侧还各留 $c_0 hR$ 间距。按[删边乘积支配](../../ising-ii/annulus/twist.md#有限图定理)，两侧至多分成 $C h^{-3}$ 片，每对的代价由 H 一致上盖。故相对乘积参考的上界为 $\exp(C h^{-C})$，私有处理保持。若 $hR$ 有界，则按有限能量用 $O_L(R^3)$ 代替对数费用。

对第二项，用 $Y_3$ 的纯白参考 $\gamma$。按负部估计，只须控制
$$
                 L_3=\log\frac{dP_{Y_3\mid A,B}}{d\gamma}(Y_3).
$$
给定 $A,B$ 后把 $Y_3$ 写成从时刻零到一的观测，漂移为 $\sqrt{v_x}s_x$。设 $m_{u,x}$ 为已给 $A,B$ 及至时刻 $u$ 记录后对 $s_x$ 的预测。由混合高斯指数的 Itô 公式，
$$
 L_3=\sum_{x\in\operatorname{supp} Y_3}
              \int_0^1\sqrt{v_x}m_{u,x}\cdot d\widetilde W_{u,x}
             +\tfrac12 D_3,\qquad
 D_3=\int_0^1\sum_{x\in\operatorname{supp} Y_3}v_x|m_{u,x}|^2\,du .
$$

取 $2<p<3/(2\Delta)$。选 $r=\lfloor c_1 R (M+1/h)^{-C_1}\rfloor$ 使 $20r<hR$ 且 $M\chi_r/\chi_R$ 足够小，正规变化保证可取固定的 $c_1,C_1$。若 $r=0$，$R$ 已由 $M+1/h$ 的固定幂控制，直接用 $|m_{u,x}|\le1$。否则用半径 $r$ 的小盒有界重叠地盖住 $Y_3$ 的位置。
给定各自四倍盒的全部外角，除了本盒内的逐点白表，资料只来自外部。至时刻 $u$ 的观测等效于相应精度乘以 $u$。由[任意真外角的局部预测 (1)](../tilt/gaussian.md#给任意真实边界的空间平均)及条件 Jensen，
$$
     \sum_{x\in\operatorname{supp}Y_3}E|m_{u,x}|^p\le C R^3 a_r^p .
$$
故 $\|D_3\|_{p/2}\le C M a_r^2/a_R^2\le C(M+1/h)^C$。随机积分的二阶矩为 $E D_3$，取 $1+c=p/2$ 即得 (1)。
