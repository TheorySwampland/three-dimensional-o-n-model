# 在可达层上的光滑方程及一个法向约束

**研究推导，待复核。** 三维临界自由 XY 的任一伸缩不动磁聚点 $P$。取[完整 Codazzi 形式](codazzi.md#结论)、[三次激发的实际消元](excitation.md#结论)及[四点导数](quartic.md#结论)。为与[位移缩放](../packing/scale.md)配合，本页起用 $E$ 指完整实对称三次层，$A=S_{\rm act}\subset E$ 为磁部分加非磁三次正底部分，$N=E\ominus A$ 为低底荷的三次激发。写 $i:A\to E$ 为自然嵌入，$P_N$ 为正交投影。$D=D_*$ 是 $E$ 上的实对称矩阵。所有转置均按固定实基取，向复表延拓时不取共轭。

## 取正交列

用 $Z=Z_t^0$ 表同一份实际图表。令
$$
       U(Z)=(i+\mathfrak E(Z))
              (1+\mathfrak E(Z)^{\mathsf T}\mathfrak E(Z))^{-1/2},
       \quad Q=1-UU^{\mathsf T}.
$$
$\mathfrak E$ 的值是从 $A$ 到 $N$ 的矩阵。平方根取单位处的级数，$U(Z_P)=i$。以下用
$$
    \begin{aligned}
       Y&=(Z,D),\qquad Y_0=(Z_P,0),\\
       y&=U^{\mathsf T}v,\qquad S=U^{\mathsf T} D U,\qquad
                           K=Q D U,\\
       \mathcal B^0(Y)(u)&=\mathcal T(Z)(u)-\mathcal A(Z)(D,u),\\
       \mathcal W(Y)w&=(\mathcal V(Z)U w,-\mathcal B^0(Y)(U w)).
    \end{aligned}
$$
$y$ 是可达层速度，$S$ 是该层上的实对称矩阵，$K:A\to E$ 保留超出该层的作用。记 $B=4\pi\mathcal C_P$，$B_A=B|_{A^3}$，并用
$$
                   C(f,g)=P_N B(i f)i g
$$
记基点三点数的法向部分，$f,g\in A$。$B(u)$ 视为作用在 $E$ 上的矩阵。则有
$$
 \boxed{\begin{aligned}
       v &= U y + O(a^2),\qquad a\asymp |y|+\sigma,\\
       Y'&=\mathcal W(Y)y+O(a^2),\qquad y'=-S y+O(a^2),\\
       S'&=-\mathcal B(Y)(y)+O(a^2),\qquad
               K'=\mathcal L(Y)(y)+O(a^2),\\
       \mathcal B(Y_0)&=B_A,\qquad
          \mathcal L(Y_0)(w)f=-C(w,f),\\
                     |K y|&\le C_0 a^2 .
 \end{aligned}}                                                       \tag{1}
$$
$\mathcal B,\mathcal L$ 是全纯系数，对每个正交投影 $P_1$ 到 $A$ 的子空间，
$$
 \boxed{\quad
     \|(\mathcal B-\operatorname{Sym}\mathcal B)|_{(P_1 A)^3}\|
          \le C_0(\|S P_1\|+\|K P_1\|).
        \quad}                                                        \tag{2}
$$
$\operatorname{Sym}$ 指三个槽的完全对称化。这里保留 $K$ 是必要的证明步骤。仅由 $S P_1$ 很小不能推断 $D U P_1$ 很小。下文在最小违反尺度使用 (1) 的末项处理额外的 $K$。

## 微分和遗漏的法向量

第一行直接由[激发式 (2)](excitation.md#结论)和 $a\asymp|v|+\sigma$。代入完整方程得第二行，用 $U'=O(a)$。令
$$
       R_w(Y)=D_ZU(Z)[\mathcal V(Z)U(Z)w].
$$
由链式法则，第三行的系数可取为
$$
 \begin{aligned}
   \mathcal B(Y)(w)
       &= U^{\mathsf T}\mathcal B^0(Y)(U w)U
             - R_w^{\mathsf T} D U-U^{\mathsf T}D R_w,\\
   \mathcal L(Y)(w)&=D_Y(QDU)[\mathcal W(Y)w].
 \end{aligned}                                                       \tag{3}
$$
每份 $\mathcal A$ 含 $D$ 直接作用于一个 $U$ 槽，另两项亦然。因 $D U=U S+K$，得 (2)。基点值由 $D=0$ 即知。选择表范数时同[原格变差方程 (1)](../packing/actual.md#取同一张表)，为所有有限输出及一次沿 $\mathcal W$ 的微分预留固定多个正间距。在计变差的 $X_\eta$ 中，$\mathcal W$ 在实表上有任意预定 $\theta<1$ 的 Hölder 界，$\mathcal B,\mathcal L$ 及其沿 $\mathcal W$ 的一次微分均 Lipschitz。输入余量可按所需 $\theta$ 重选。特别 $[\mathcal B(Y)]_{p,I}+[K]_{p,I}\le C[Y]_{p,I}$。

为证 $K y$，不能直接对 $O(a^2)$ 求导。固定 $t$，取 $0\le s\le1$，在末端也可用 $-1\le s\le0$，或保留额外一个单位长度。由 $D'=O(a)$ 及 $a(t+s)\le C a(t)$，冻结完整速度方程得
$$
       v(t+s)=e^{-sD(t)}v(t)+O(a(t)^2).
$$
又 $Q(t+s)-Q(t)=O(a(t))$，$Q(t+s)v(t+s)=O(a(t)^2)$。因此
$$
                \sup_{0\le s\le1}
                 |Q(t)e^{-sD(t)}v(t)|\le C a(t)^2 .
$$
此函数在零点的一阶导数亦有同一上盖。事实上每个分量都满足由 $-D(t)$ 的特征多项式给出的常系数一元微分方程，次数固定、系数有界。解在零点的前 $\dim E$ 个初值由所述区间的上确界共同控制。若不然，把初值向量归一并取收敛的方程系数及初值，矩阵指数连续给出有非零初值的零解。故 $Q D v=O(a^2)$，再用 $v=U y+O(a^2)$ 得 (1) 末式。

## 一次展开的四点项

用 $f,w,g$ 表 $\mathcal B$ 的三个槽，次序为 $\langle g,\mathcal B(w)f\rangle$，$u$ 是微分方向。省略自然嵌入 $i$。记
$$
  T_4(u;f,w,g)
       = D_Y\mathcal B(Y_0)[\mathcal W(Y_0)u]\!(f,w,g),\qquad
                           R_u=R_u(Y_0).
$$
$R_u$ 的值在 $N$，由 $U$ 的公式及 $\mathfrak E(Z_P)=0$。按[四点公式 (2)](quartic.md#结论)，取两点窄窗的加权对数均值为零，则
$$
 \begin{aligned}
    T_4(u;f,w,g)={}&4\pi I_4(u,f,w,g)\\
        &+\sum_{\text{三个槽}}
            B\big((J(u)i+R_u)\cdot,\cdot,\cdot\big)(f,w,g)\\
        &+\langle g,\mathcal A(Z_P)(B(u),w) f\rangle\\
        &+\langle R_w g,B(u) f\rangle+
                          \langle R_w f,B(u)g\rangle .
 \end{aligned}                                                       \tag{4}
$$
第二行指在 $f,w,g$ 每一槽分别代入一次所列矩阵，两份未改变的槽保持原次序。第三行中的 $\mathcal A$ 是[完整的三槽校正](codazzi.md#结论)。确实 (3) 的首项中三枚 $U$ 各有一次导数，$\mathcal T$ 的导数给 $I_4$ 和 $J$，$\mathcal A$ 之前 $D=0$ 故只读它的 $D$ 槽。后两项也只有 $D$ 的导数留下，$D$ 在该方向的导数为 $-B(u)$。这就给出 (4)，一般的 $B_A=0$ 本身不消去法向校正。

有两个无需额外计算的情形：
* 若 $B_A=0$ 且 $C=0$，则 $B(f)g=0$ 对所有 $f,g\in A$ 成立。由 (4) 及 $\mathcal A$ 的三槽结构，$T_4=4\pi I_4|_{A^4}$ 完全对称。
* 对任意 $e\in A$，若 $B_A(e,e,\cdot)=0$ 且 $C(e,e)=0$，则 $T_4(e;e,e,e)=4\pi I_4(e,e,e,e)$，只需完整的 $B(e)e=0$，不必有 $B(e)=0$。

在一个原格内段上令 $r(t)=H+\min(t,T-t)$，$H\to\infty$ 为原段余量，原时间也至少为 $r$。置 $g(t)=|y|^2+r^{-8}$。则 $O(a^2)$ 均为 $O(g)$，因为 $\sigma$ 比 $r$ 的任意固定负幂都小。用 $x' =y,\ k'=r^{-2}$，加上 $Y$ 得到[对应的变差曲线](../packing/scale.md#按位移尺度展开受控方程)，且
$$
       \partial_t\mathcal B(Y(t))=
          \big(D_Y\mathcal B(Y(t))\mathcal W(Y(t))\big)(y)+O(g)
$$
在有限维张量范数上成立。这就是[一次展开](../packing/cube.md#二元非零立方的下一阶限制)的系数。在小段只需用 $|\partial_t S|+|\partial_t K|\le C(|y|+r^{-8})$ 和受控积分估计。若 $A$ 为空，则 $a\lesssim\sigma$，无需计入法向方程。
