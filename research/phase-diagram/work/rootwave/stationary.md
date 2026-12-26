# 以相邻零点之间的驻点计算首根温度速度

研究推导，待复核。固定有限整数 $N\ge2$，先在任一连通有限零场铁磁球面图上，后用三维立方环面上的平移对称。$V$ 是点数，$S=\sum_i X_i$ 为同一分量之和，
$$
       F(r)=\left\langle e^{\mathrm i r S}\right\rangle_0,\qquad
       Z(x)=F(-\mathrm i\sqrt x)=\prod_{i\ge1}(1+x/s_i).
$$
写 $r_i=\sqrt{s_i}$ 为从小到大的正零点。根全简单，见[连通图单根](../../../ising-to-o-n/work/phase-diagram/simple.md)。用点表示沿给定实键强变动微分，只改原有正键。记
$$
    K(x)=Z'(x)/Z(x)=\sum_i\frac1{x+s_i},\qquad
    b_i=\dot s_i/s_i .
$$
每个 $(r_j,r_{j+1})$ 中存在唯一 $u_j$ 使 $F'(u_j)=0$。确实每个 $(s_j,s_{j+1})$ 上 $\sum_i(s_i-a)^{-1}$ 严格递增且从负无穷到正无穷。置
$$
       a_j=u_j^2,\qquad
       D_j=\sum_i (s_i-a_j)^{-2},\qquad
       H_j=\frac d{dt}\log|F(u_j)|,
$$
$t$ 是上述键变动参数。因为取在驻点，用总导数或保持 $u_j$ 固定所得的值相同。

## 同一套正权

对 $x\ge-s_1$，令
$$
      w_j(x)=\frac1{a_j D_j(a_j+x)},\qquad
      W(x)=\sum_j w_j(x).
$$
则
$$
  \boxed{\begin{aligned}
      -\partial_t\log s_1
           &=\sum_j w_j(-s_1) H_j,&
         W(-s_1)&=\frac{1}{s_1 K(0)}\le1,\\
      \frac{\partial_t\log Z(x)}{xK(x)}
           &=\sum_j w_j(x) H_j,&
         W(x)&=\frac{1/K(x)-1/K(0)}x\quad(x>0).
  \end{aligned}}                                                     \tag{1}
$$
全部级数绝对收敛。第二行在 $x=0$ 取连续延拓，左边给出 $\partial_t\log K(0)$。两行只读相同的一列虚场驻点，首根和真实正场使用的每个权都严格正。另有平方和式
$$
 \boxed{\begin{aligned}
      \sum_j \frac{H_j^2}{a_j^2 D_j}
          &=\sum_i b_i^2,\\
      \sum_j w_j(-s_1) H_j^2
          &=\sum_i b_i^2+
                 s_1\sum_{i\ge2}\frac{(b_i-b_1)^2}{s_i-s_1}.
 \end{aligned}}                                                     \tag{2}
$$

这给首根速度的另一个充分目标。对实际环面上的整体 $\beta$ 变化，只需从下控制 (1) 的第一行。若有 $H_j$ 为负，允许各自不同，尚缺的是相应带权和的单侧积分控制。下文把这些量写成真实格边的读数。

## 反演一张秩一修正的对角阵

在 $\ell^2(\mathbb N)$ 写 $d_i=1/s_i$，$d=(d_i)_i$，$g_a=((s_i-a)^{-1})_i$。$d=g_0$，$\sum d_i<\infty$ 由[Lee–Yang 乘积](../../../ising-to-o-n/work/dimer-hit/cubic/charge-pole.md#结论)。考虑紧正算子
$$
           B=\operatorname{diag}(d)-\frac{d\otimes d}{K(0)}.
$$
正性是带权 Cauchy。取等要求序列为常数，所以核空间为零。对每个 $a_j$ 有 $B g_{a_j}=a_j^{-1}g_{a_j}$，因为
$$
         \langle d,g_{a_j}\rangle=-K(0)/a_j.
$$
反过来，若 $B f=\lambda f$，$\lambda>0$，则 $\langle d,f\rangle$ 不能为零，否则 $f$ 只支在一个坐标且与 $d$ 正交。故 $\lambda\ne d_i$，逐坐标得 $f$ 是 $g_{1/\lambda}$ 的倍数。代回得 $\sum_i(s_i-1/\lambda)^{-1}=0$。于是 $g_{a_j}/\sqrt{D_j}$ 构成完备正交基。

按[实际各根速度](../disorder/velocity.md#结论)，在给定有限图的变动区间上可取 $|\dot r_i|\le C$，故 $b\in\ell^2$。在 $Z$ 的乘积中可逐项微分，尾部受 $C_x r_i^{-3}$ 控制，邻近温度的远根还保持在原值的固定比例内。得到
$$
       H_j=a_j\langle b,g_{a_j}\rangle,\qquad
       \partial_t\log Z(x)=-x\langle b,g_{-x}\rangle .
$$
展开 $b$ 的第一坐标及其与 $g_{-x}$ 的内积，用
$$
            \langle g_{-x},g_{a_j}\rangle=-K(x)/(x+a_j)
$$
即得 (1) 的速度两式，收敛用 Cauchy。展开 $d$ 的第一坐标得 $W(-s_1)$，再比较
$$
         \langle d,g_{-x}\rangle
               =\frac{K(0)-K(x)}x=K(0)K(x) W(x)
$$
得其它 $W$。

Parseval 直接给 (2) 首式。并且对 $x>-s_1$，
$$
 \begin{aligned}
    \sum_j w_j(x)H_j^2
     &=\langle b,(I+xB)^{-1}b\rangle\\
     &=\sum_i\frac{s_i b_i^2}{s_i+x}
                 + \frac{x}{K(x)}
                       \left(\sum_i\frac{b_i}{s_i+x}\right)^2 .
 \end{aligned}                                                       \tag{3}
$$
第二行由秩一反演，分母简化用 $K(0)-x\sum_i[s_i(s_i+x)]^{-1}=K(x)$。把右边改写成
$$
       \sum_i b_i^2-x\left[
             \sum_i\frac{(b_i-b_1)^2}{s_i+x}
                 -\frac1{K(x)}\left(\sum_i\frac{b_i-b_1}{s_i+x}\right)^2
                                                \right].
$$
取 $x\downarrow-s_1$，括号中涉及 $i=1$ 的分子为零且 $1/K(x)\to0$，得 (2) 末式。

## 立方环面的纵向二点

对实际场 $h=\mathrm i u_j$，把归一化读数记作 $\langle\,\cdot\,\rangle_j$。这是复权，未视为 Gibbs 概率。沿 $X$ 的每点均值为零，由平移对称和 $F'(u_j)=0$。写 $Y$ 为一根横轴，
$$
          L_j(x)=\langle X_0 X_x\rangle_j,\qquad
          T_j(x)=\langle Y_0 Y_x\rangle_j,\qquad
          G_j=L_j+(N-1)T_j.
$$
这些量为实数，且
$$
    \boxed{\quad
        L_j(x)\ge |T_j(x)|,\qquad
        \sum_x T_j(x)=0,\qquad
        A_j:=\sum_x L_j(x)=4a_j D_j/V .
    \quad}                                                         \tag{4}
$$
第一项用[实锥的二阶符号](../../../ising-to-o-n/work/continuity/last-axis.md#锥方向的实-rayleigh-比较)，在实坐标 $(-\mathrm i X\text{ 场},Y\text{ 场})$ 上分别取两点的 $(1,\pm1)$。本处纵场为纯虚数，横场为零，故确实在实轴。两个符号选取给 $L_j\pm T_j\ge0$，没有使用正场概率下方向相反的协方差支配。第二项用全局旋转，$\mathrm i u_j\sum_x T_j(x)=\langle X_0\rangle_j$。末项为 $-F''(u_j)/(V F(u_j))$，由 $F(r)=Z(-r^2)$ 求导。

记 $G_0$ 为同一有限图的零场点积。按[周期约定](../../ENTRY.md)，
$$
 \boxed{\qquad
      -\partial_\beta\log r_1
              =6\sum_{j\ge1}
                  \frac{G_j(e_1)-G_0(e_1)}{(a_j-s_1) A_j}.
       \qquad}                                                      \tag{5}
$$
事实上 $H_j=3V(G_j(e_1)-G_0(e_1))$，且 $w_j(x)=4/(V A_j(a_j+x))$。对任一原有正键也可逐条计算相应的 $H_j$。在有序点，$W(-s_1)\to 2N/j_1^2$，因为 $K(0)=V\chi_L/(2N)$，$\chi_L/V\to m^2$，$Vr_1\to j_1/m$，$j_1$ 为单点首根。未得到 (5) 右侧任一项的固定符号。

## 实场能量的同一平均

设 $p_j(x)=w_j(x)/W(x)$。取 $x=h^2>0$，$M_L$ 为实际正场磁化，$\chi(h)=M_L(h)/h$，$\chi(0)=\chi_L/N$。写 $E_j=H_j/V$，$P_L(h)=V^{-1}\log Z(h^2)$。则从 (1)、(3) 得到
$$
 \begin{aligned}
    \partial_t P_L(h)&=\left(1-\frac{\chi(h)}{\chi(0)}\right)
                                               \mathbb E_{p(x)} E_j,\\
    \operatorname{Var}_{p(x)}(E_j)+
           \frac{\chi(h)}{\chi(0)}(\mathbb E_{p(x)} E_j)^2
       &=\frac1{V^2 W(x)}\sum_i\frac{s_i b_i^2}{s_i+x}.
 \end{aligned}                                                       \tag{6}
$$
如果 $t$ 是所有键的共同逆温度，或一张逐键变化速度至多一的表，则最后一行至多
$$
                 C\frac{M_L(h)^2}{1-\chi(h)/\chi(0)} .
$$
由 $|\dot r_i|\le C$ 知和至多 $C K(x)$，再用 $K(x)=V M_L(h)/(2h)$。因此在固定正场、$\beta\in\mathcal D_N$ 的大周期盒中，驻点键能增量的平均恢复真实场增量，标准差为 $O(M_L(h))$。$\chi(0)\to\infty$ 用[各切面下界 (5)](scale.md#切面不收缩)。
