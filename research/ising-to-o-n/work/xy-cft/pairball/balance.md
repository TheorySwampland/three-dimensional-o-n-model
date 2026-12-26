# 真实应力的两种螺旋度在线段上的配平

**条件定理，研究推导待复核。** 同[三维初级的螺旋度二](polar.md)，尤其取 $B=0$，$Q=2q/\pi,\ 1<q=2\Delta<3/2$。用[轴上 Poisson 方程](../pairsector/slope.md)的记号
$$
 \begin{gathered}
     x=ac,\qquad r=\sqrt{S T_0},\qquad
     S=a^2-1,\quad T_0=1-c^2,\quad D_0=a^2-c^2,\\
       W=\frac{F}{D_0 S^2},\qquad
       F=\sum_{d,j}w_{dj}\,S^2 L_d''(a)P_j''(c),\qquad
       h(c)=T_0 F(1,c),\\
        F(1,c)=4\sum_{j\ge2}W_j P_j''(c),\qquad
             W_j=\sum_d w_{dj}C_d,\quad U_j=\sum_{\ell\ge j}W_\ell .
 \end{gathered}
$$
$P$ 表真实旋度势，$P_j$ 表 Legendre 多项式，$j,\ell$ 均为偶数。角变量 $c$ 的权 $T_0$ 与应力 $T$ 分开书写。以下使用分隔配对时，第二、第三坐标分别沿径向与圆周正向，源在第一轴 $\pm1$，点对用 $(2^q/2)\Phi(-1)\cdot\Phi(1)$ 归一。

## 结论

在物理谱中将 $\operatorname{tr}T$ 除以 $-2m^2$，$m$ 为物理质量，得到标量虚拟插入 $\mathcal U$。其与磁点对的分隔配对为
$$
    \boxed{\qquad
        \mathcal U(x,r)=\frac{G(a,c)}{D_0},\qquad
         G(a,c)=\sum_{d,\,j\ge0}u_{dj} L_d(a)P_j(c) .
       \qquad}                                                      \tag{1}
$$
$G$ 包括三维标量初级的贡献。这里 $\mathcal U$ 是逆 Laplace 量，只要求其半空间配对，不宣称它本身是真实的局部标量。

记 $f$ 为 $T-\tfrac12 I\operatorname{tr}T$ 的圆周、圆周分量与该磁对的配对。则在 $r>0$，
$$
   \boxed{\quad
       f=\frac{P}{8r^2}
                  -\frac1{32}(r\partial_r+4)W
                     +\frac{\partial_r\mathcal U}r .
       \quad}                                                       \tag{2}
$$
前两项来自物理螺旋度二，末项来自物理螺旋度零。每项在内线段可有单独的奇性。由真实 $f$ 的光滑性，当 $a\downarrow1$，
$$
   \boxed{\quad
           S G_a\ \longrightarrow\,
                    T_0\left(\frac{h''}{64}-\frac Q{16}\right) .
        \quad}                                                      \tag{3}
$$
式 (3) 可对 $[-1,1]$ 上任意固定光滑函数 $\varphi$ 积分，$\langle T_0 h'',\varphi\rangle$ 指 $\int h(T_0\varphi)''\,dc$。尤其是只取 $j=0$ 的 $G_0=\sum_d u_{d,0}L_d$，得到
$$
            \lim_{a\downarrow1} S G_0'(a)=-Q/24-U_2/4 .             \tag{4}
$$
因此[仅指定自旋二的抽象谱例](../pairsector/example.md)中 $U_2=0$ 时，若要得到真实完整应力，必须再有非零的三维标量初级与物理螺旋度零配对。

## 标量虚拟插入

用[带迹应力的二点分解 (3)](../separated/curl.md#精确伸缩的情形)及[静止密度](polar.md#静止系的对角常数)。物理开锥上的标量 $\operatorname{tr}T$ 的密度正比于 $m^3$，没有锥面原子。故 $\mathcal U$ 的反射平方密度为 $\mathfrak S/m$，$\mathfrak S\ge0$，在每个严格热隙下可积。欧氏 Laplace 算子 $\nabla^2$ 在该谱上乘 $m^2$，所以
$$
    \operatorname{tr} T=-2\nabla^2\mathcal U,\qquad
         T^\circ=T-(\partial_i\partial_j-\delta_{ij}\nabla^2)
                                                        \mathcal U
$$
给出守恒无迹的 $T^\circ$。其旋度仍为[原来的 $B'$](polar.md#一份家族的首项)。这些等式起初都在固定反射平面的物理谱读出。

在三维初级 $O(v)$ 的[单位轴向归一](polar.md#一份家族的首项)下，$\mathcal U$ 与 $b_{d,j}O(v)$ 的配对必为
$$
        u_{dj}|X|^{-d-1} P_j(v\cdot X/|X|).
$$
一种确定它的方法是先取与 $\operatorname{tr}T$ 的配对。由真实旋转及伸缩，其形状为同一球谐乘 $|X|^{-d-3}$。而
$\nabla^2(|X|^{-d-1}P_j)=(d(d+1)-j(j+1))|X|^{-d-3}P_j$，系数严格正。取这份原函数的谱，允许乘 $m^2$，且不含锥面原子。具体用[张量谱的微分](helicity.md#同一份物理谱)，每项由次数 $l\le j$ 的坐标多项式乘 $|X|^{-d-1-l}$ 得到，动量微分后最低幂为 $(d-l-2)/2>-1/2$，无边界项。开锥内 $m^2$ 非零，故此形状给出原来选取的虚拟插入。这个说明也使配对与分隔面的选择无关，普通平移后裔只需再微分。

首项的精确常数如下。令 $h_+=(d+j)/2,\ h_-=(d-j)/2$，有实数 $r^0_{dj}$ 且
$$
 \begin{gathered}
     \sum_{d,j}|r^0_{dj}|^2\le\mathfrak S ,\\
    u_{dj}=b_{d,j} r^0_{dj}\,
       \frac{2^{d-2}\Gamma(h_-)\Gamma(h_++1/2)\Gamma(d-1)}
            {\pi\sqrt{\Gamma(d+j)\Gamma(d-j-1)\Gamma(2d-2)}} .
 \end{gathered}                                                       \tag{5}
$$
事实上[螺旋度权重](helicity.md#在静止系计算权重)在频率零时，单位轴向态的静止密度为
$$
             M_{dj}^0 E^{2d-3},\qquad M_{dj}^0=
           \frac{\pi\Gamma(d-1)^2}
                  {\Gamma(d+j)\Gamma(d-j-1)\Gamma(2d-2)} .
$$
与[二频的计算 (5)](polar.md#静止系的对角常数)相同，包括 $j=0$ 的情形。交叉密度记为 $r^0_{dj}\sqrt{M_{dj}^0}E^{d-2}$，取任一有限表的 Gram 即给平方和界。令 $x=1$ 并在另外两个坐标积分，空间积分与热谱分别给
$$
    \frac{2\pi u_{dj}}{b_{d,j}} \int_0^1 v^{d-2}P_j(v)\,dv
                     =r^0_{dj}\sqrt{M_{dj}^0}\,\Gamma(d-1).
$$
由 Rodrigues 公式作 $j$ 次分部积分，再用 Beta 积分，所写积分等于
$\sqrt\pi\Gamma(d-1)/(2^{d-1}\Gamma(h_-)\Gamma(h_++1/2))$，得 (5)。

在家族内部，对[两腿 Casimir (1)](../pairsector/casimir.md#一份家族的插入)取 $\mathcal U$ 的配对。标量本身按维数一伸缩，故在 $x,r$ 上得到算子
$$
   (x^2-r^2-1)(\partial_x^2-\partial_r^2)
       +4xr\partial_x\partial_r+8x\partial_x+
                          (7r+(1-x^2)/r)\partial_r+4 .
$$
将插入写成 $G/D_0$，以 $\partial_x=(cS\partial_a+aT_0\partial_c)/D_0$ 和 $\partial_r=r(a\partial_a-c\partial_c)/D_0$ 换元，所得对 $G$ 的作用为
$$
              S\partial_a^2+2a\partial_a
                      -T_0\partial_c^2+2c\partial_c-2 .
$$
所以 $L_d(a)P_j(c)$ 的本征值正是 $d(d-3)+j(j+1)$，在无穷远有要求的首项。唯一性同[无穷远的递推](../pairsector/casimir.md#从无穷远递推)。这里各级取 $P_l(c)$ 而非二次导数，$l\ge0,\ |l-j|\le n$，$n$ 为偶数。递推对角元为 $(d+n)(d+n-3)+l(l+1)-d(d-3)-j(j+1)$，$n\ge2$ 时由 $d>j+1$ 严格正。因而只留 $u_{dj}L_d(a)P_j(c)$。收敛可先在无穷远用两腿小球及反射 Gram，随后用 (5) 与[径向积分](axis.md#固定自旋)在 $a>1$ 的紧片绝对延拓，包括任意固定阶导数。得到 (1)。

## 无迹部分的圆周分量

先在一份家族中记 $f^\circ=T^\circ_{\varphi\varphi}$，以 $\varphi$ 表圆周方向。由[旋度的两条一阶等式](../pairsector/casimir.md#从旋度取势)，
$$
    T^\circ_{xr}=r\partial_x f^\circ-P_x/(8r),\qquad
    T^\circ_{rr}=f^\circ+r\partial_r f^\circ-P_r/(8r).
$$
将这两式代入径向守恒，写
$\Delta_m=\partial_x^2+\partial_r^2+(m-2)\partial_r/r$，得到
$$
                    \Delta_5 f^\circ=\frac{\Delta_2 P}{8r^2}.
                                                                    \tag{6}
$$
按[七维方程 (4)](../pairsector/slope.md#满足的方程)，$P=-r^4\Delta_7 W/4$。有微分恒等式
$$
    \Delta_5\big(r^2\Delta_7 W+(r\partial_r+4)W\big)
                                =r^{-2}\Delta_2(r^4\Delta_7W) .
$$
确实 $\Delta_5(r^2 H)=r^2\Delta_9 H+8H$，而
$\Delta_5((r\partial_r+4)W)=(r\partial_r+4)\Delta_7W$。
于是 (2) 的前两项满足 (6)。

二者之差不能留下五维调和解。令 $\rho^2=x^2+r^2,\ v=x/\rho$。在无穷远，真实家族的 $f^\circ$ 及上述特解都是 $\rho^{-d-3-n}$ 乘次数不超过 $j+n$ 的 $v$ 多项式之和，$n$ 取非负偶数。对真实家族，能量 $d+n$ 的自旋至多 $j+n$，圆周分量只见径向球谐 $P_l(v)$ 和切向无迹的 $(1-v^2)P_l''(v)$。对特解，按[球坐标下的势级数](../pairsector/casimir.md#从无穷远递推)可直接用于 $P/r^2$。另有 $W=w_{dj} L_d''(a)P_j''(c)/D_0$，首项角次数 $j-2$，每升两级至多多两次，$r\partial_r$ 至多再多两次。标量家族没有无迹部分，因为静止系二频为零。五维衰减调和项在 $\rho^{-d-3-n}$ 这一幂须有角次数恰为 $d+n$，这是由角算子的本征值 $l(l+3)$ 直接比较。因此无此项。两者先在无穷远相同，再解析延拓并按家族相加。最后标量部分对 $f$ 给出的正是 $\partial_{\varphi\varphi}^{\rm Cartesian}\mathcal U=(\partial_r\mathcal U)/r$，得 (2)，此方向是在所测点取圆周切向的直角坐标二阶导数。

## 含角端的弱极限

以下令 $a=\cosh t\downarrow1$。先给两个范数上界。以 $E\le d<E+1$、$L=1+E-j$ 作单位窗，由 (5)、Gamma 倍角式及[全自旋初级上界](belt.md)，
$$
 \sum_{E\le d<E+1} C_d|u_{dj}|
       \lesssim (1+j)^{1/2} E^{\Delta-1/2}L^{\Delta-1}
                 \left(\sum_{E\le d<E+1}|r^0_{dj}|^2\right)^{1/2}.
                                                                    \tag{7}
$$
$E=1$ 时吸收进固定常数即可。由 $|S L_d'|\lesssim C_d e^{-c_0 dt}$，
$|L_d|\lesssim C_d(1+|\log t|) e^{-c_0dt}$，见[轴上界 (5)](../pairsector/slope.md#到轴的两个估计)的积分证明，普通 Legendre 正交性给
$$
        \|S G_a\|_{L^2(dc)}
           +(1+|\log t|)^{-1}\|G\|_{L^2(dc)}
                                      \lesssim t^{1-q}.
                                                                    \tag{8}
$$
确实在每个 $j$ 先对 $E$ 作 Cauchy，需
$\sum_{E\ge\max(j,1)} E^{q-1}L^{q-2}e^{-c_0 Et}\lesssim t^{2-2q}$，在 $E\le2j$ 和 $E>2j$ 分别求和即可。随后利用 $r^0$ 的平方和。

同时 $F(a,\cdot)\to F(1,\cdot)$ 在普通一阶范数 $L^1(dc)$ 中成立。由[小角帽的证明](cap.md#小角帽)，$\|P_j''\|_\infty\lesssim j^4$ 且 $\|T_0 P_j''\|_2\lesssim j^{3/2}$。将角端宽 $j^{-2}$ 的帽用上确界，其余用 Cauchy，得 $\|P_j''\|_1\lesssim j^{5/2}$。再由[轴上界 (5)–(6)](../pairsector/slope.md#到轴的两个估计)逐项求和，费用为 $\sum_j j^{q-2}\mathcal R_j$，$q<3/2$ 保证可和。这里 $\mathcal R_j$ 是该文的二频平方和开根。

还需将[轴上的一阶导数 (8)](../pairsector/slope.md#一侧导数的存在)从内部延到 $T_0\varphi$ 测试。直接在该文式 (3) 中解出
$$
 (S\partial_a^2-2a\partial_a)F
    =-\frac{4D_0^2P}{T_0^2}-T_0 F_{cc}+6cF_c+6F
        +\frac{4aS}{D_0} F_a-\frac{4cT_0}{D_0}F_c
        +\frac{8c^2-12a^2+4}{D_0}F .
$$
乘 $T_0\varphi$ 积分。第一项有统一可积上盖。事实上 $T_0\gtrsim S$ 时用[角端的真实单腿融合](../pairsector/legendre.md#消去全部大自旋)给 $|P|\lesssim D_0^{-1}$。若 $T_0\le S/4$，则 $|x|-1\gtrsim S$，从外轴 $r=0$ 积分到 $\sqrt{S T_0}$，由 $P_r=8r^2 B'_{x\varphi}$ 及同一融合的一阶导数界 $|B'|\lesssim S^{-4}$，得 $|P|\lesssim T_0^{3/2}S^{-5/2}$。因此 $D_0^2|P|/T_0$ 确实一致有界。$F_a$ 项的积分为 $O(t^{2-q})$，由 $\|T_0 F_a\|_2\lesssim t^{1-q}$ 与 $\|S/D_0\|_2\lesssim t$。角微分项将导数移至测试上，$T_0^2/D_0$ 的一阶导数一致有界，其余系数亦然，边项皆为零。故以 $F$ 的一阶范数极限可取值。沿用该文的普通微分方程积分，即得
$$
       F_a(1+,\cdot)=2Q+F(1,\cdot)
                           +\tfrac12\partial_c(T_0\partial_c F(1,\cdot))
$$
在 $T_0\varphi$ 测试下成立，导数均移到测试上。

将 (2) 乘 $D_0r^2$。由单腿融合，
$D_0r^2 |f|\lesssim ST_0/D_0^2\lesssim1$，并在开段趋零，所以左侧弱趋零。第一项给 $QT_0/8$。第二项使用
$$
 D_0r^2(r\partial_r+4)W
    =\frac{T_0^2}{D_0}(aF_a-cF_c)
          +\left(\frac{4c^2 T_0}{D_0}
              -\frac{2T_0^2(a^2+c^2)}{D_0^2}\right)F .
$$
按上段，$F_a$ 的测试 $T_0^2/D_0$ 可换成 $T_0$，误差仍为 $O(t^{2-q})$。角导数分部积分，其余项用 $F$ 的一阶范数极限。因此该式趋于
$$
          T_0(F_a(1+)-cF_c(1)-2F(1))=T_0(2Q+h''/2).
$$
对最后一项，
$$
 D_0r\partial_r\mathcal U
     =\frac{S T_0}{D_0}(aG_a-cG_c)
                           -\frac{2S T_0(a^2+c^2)}{D_0^2}G .
$$
将第一项内 $aT_0/D_0$ 换成一，用 (8) 及 $\|S/D_0\|_2\lesssim t$。$G_c$ 移给测试，$S T_0/D_0$ 的导数至多为 $C S/D_0$，故误差为 $O(t^{2-q}(1+|\log t|))$，零阶项同样。合并便得 (3)。

最后以常数测试 (3)，$\int h T_0''=-2\int h$，而 $\int T_0 P_j''=4$ 对所有正偶数 $j$ 成立。故 $\int h=16U_2$。使用 $\int T_0=4/3$ 及 $G_0=\tfrac12\int G$ 得 (4)。
