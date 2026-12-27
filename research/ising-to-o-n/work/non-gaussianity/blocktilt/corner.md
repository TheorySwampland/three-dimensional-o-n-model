# 三次对三次在两个 Hermite 零点交会处的符号

**研究推导，待复核。** 取[相反方向比较](opposite.md#结论)的三维最近邻零场单位球面、任意固定有限 $N\ge3$、偶周期磁化率端点原温度周期热力学极限、W、宽二荷纪录 $r\ll s$、内端向外正则半径与标准光滑外窗。使用该页的 $X,Y,Z,U,t,\lambda,d$。$t$ 是实际二臂读数，$\lambda$ 是实际三臂读数。下文不对 $\lambda/t^2$ 设下界。

## 结论

记 $H=w_s/G(0,w_s)$，用[轴盒最小响应](carrier.md#结论)的 $m_3(r)$，则
$$
   \boxed{\qquad
         \liminf\frac{\pi[z_H^3\bar z_0^3]}
                           {6\,\lambda\,m_3(r)}\ge c_*>0 .
                      \qquad}                                      \tag{1}
$$
$c_*$ 只看固定的内端普通增长、向外正则及轴盒参数。即使 $\lambda=o(t^2)$ 且 $m_3(r)=o(d^2)$，仍按这两个实际读数的乘积作比较。以下保留一条非负的二荷余项，不需要先把它消去。

## 两端都用真实单位

取[相反均值扇面](transport.md#报告及两列对偶测试)的 $m$ 个壳，全部半径倍率在任意给定大数以上。沿用[三荷的边缘调权](vanishing.md#在共同背景上抽取普通负腿)中的 $P,F,J,w_x,w_y,D$ 及
$$
      A(f)=\pi[\bar S_0^3 S(f)^3]/6,\quad
                A_j(P)=A(W^j,P^{3-j}),
                 \qquad W=g_r H.
$$
这里将两份单位改为
$$
     (l_0,l_1,l_2,l_3)=(1,1,t,\lambda),\qquad
                          M(P)=\sum_{j=0}^3 A_j(P)/l_j .
$$
对 $P$ 的熵极小仍用 $\sum_{j=0}^2\log A_j(P)$，所以与单位的改变无关。所有报告固定 $m$ 后先取格距极限。

用[消去相反均值](invert.md#设定)的 $E_0(w)$，写
$$
               R_j(w)=\frac{\pi[X^j Y^3 E_0(w)]}{l_j M(P)}
                              \quad(0\le j\le3).
$$
在熵权磁列上，这些表都满足共同位移所需的有限方向界。$j\le2$ 见所引[共同背景的抽取](vanishing.md#在共同背景上抽取普通负腿)，那里只用 $A_a(P)/l_a\le M(P)$ 于 $a\le j$。$j=3$ 时，对
$$
          C(3W-3\cdot0+kf-kh)
                 =\pi[Z^3\bar S_0^3 S(f)^k\bar S(h)^k]
$$
与第二表 $2W-2\cdot0$ 冻结这份共同背景。其质量 $\asymp td$。$f,h$ 为熵权列上的任意非负单位方向窗。交换多出的一枚 $W$，只有两种伙伴。

* 若移走另一枚根负腿，一项为 $6 A_3(P)$，另一项用[两层同时提取](../duplicate/doubleweak.md#两个小量可以同时提取)至多 $C_m td$。
* 若移走一枚普通负腿，一项用[实际三臂点界 (1)](thirdarm.md#结论)至多 $C_m\lambda d$，另一项有两枚 $W$、三枚根负腿和额外的普通腿，恰为 $j=2$ 的界，至多 $C_m t M(P)$。

约去背景后得到 $C_m\lambda M(P)$。扣除普通配对仅需有界算子。因而每份未知表的有限方向极限次数至多 $3+j$。各阶的短步界及几何尾都可用[共同位移](../duplicate/translate.md#结论)。

## 传回确定的三次多项式

在 (1) 的两根报告行上令 $w=xw_x+yw_y$，必要时还可加 $z w_z$，其中 $w_z^\top U=\mathrm i S(P-mF)$，两根行在它上面均为零。设
$$
       \widetilde R_j=e^{-D(\partial_x-\partial_y)^2/2} R_j
$$
按有限方向的系数聚点计算。记 $Q_j$ 为
$X^jY^2/(l_j d)$ 传递后的参考。$j\le2$ 时为两根对应的形式高斯矩，$j=3$ 时取[允许余项 (1)](opposite.md#结论)的多项式作同一热算子更新。于是
$$
               \boxed{\quad
        Q_{j-1}\widetilde R_j\ \le\ Q_j\widetilde R_{j-1}
                       \qquad (j=1,2,3).
                    \quad}                                         \tag{2}
$$
这是[线性不等式的回拉](invert.md#线性不等式的回拉)的直接版本。在末步取 $X^{j-1}Y^2$ 为背景，对各一枚 $X,Y$ 用 Rayleigh，所有单位成对相消。参考的两根均值用该文 (5) 共同移去，因此 $Q_{j-1},Q_j$ 在末步为确定值，包括 $Q_3$。所需不等式关于未知表线性，原文的有限阶选择证明即给 (2)。这里不要求关于 $X$ 的四个单位能同时由一次平移实现。

逐个固定充分大的 $m$，有 $M(P)\lesssim_m M(F)$。反设 $M(F)/M(P)\to0$。由[小剂量比较](vanishing.md#两次实特化)知 $A(P)=o(M(P))$，故 $R_0=0$。依次令 $j=1,2,3$，若前项已为零，便有 $Q_{j-1}\widetilde R_j\le0$。在 $z=0$ 时每个 $R_j$ 均为零，因为方向估计里只须使用 $F,J$，有真三荷的子表只读 $A_a(F)$。一般的 $z$ 下，
$$
    R_j=\sum_{l=0}^j x^{j-l} B_{jl}(y,z),
            \qquad \deg B_{jl}=3-l
$$
其中各 $B$ 为齐次式，由总荷及次数得到。$Q_{j-1}$ 对 $x$ 的最高项是 $x^{j-1}(y^2-D)$。因此 $\widetilde R_j$ 的 $x^j$ 项由 $x$ 取两端的符号必为零，其 $x^{j-1}$ 项乘 $y^2-D$ 后非正。该项是 $y,z$ 的至多二次式，只能是 $y^2-D$ 的常数倍。由 $z=0$ 知该倍数为零。其余部分对 $x$ 的次数至多 $j-2$。固定一般 $y$，$Q_{j-1}$ 有 $j-1$ 个互异实根，故 $\widetilde R_j$ 在每一根必须为零，遂恒零。这里取 $|y|$ 充分大即可，因 $Q_{j-1}/y^2$ 趋于自配 $-D$ 的 $j-1$ 次 Hermite 式，$D>0$。反演得所有原表均为零，与 $M(P)$ 的定义矛盾。此处 $z\ne0$ 的符号只用到背景不超过两枚 $X$ 的参考。

改取 $M=M(F)$ 作分母，(2) 仍成立。只取 $z=0$，则
$$
 \begin{aligned}
     R_j(x,y)&=\sum_{l=0}^j c_{jl} x^{j-l}y^{3-l},\qquad
       c_{jj}=\lim\frac{(-1)^j6 A_j(F)}{(3-j)!\,l_j M}.
 \end{aligned}                                                      \tag{3}
$$
各系数现在对 $m$ 一致有界。前两阶用[对偶窗的配对](vanishing.md#极限分母少一次)。第三阶用本页首节的共同背景交换。具体地，两枚 $W$ 接真二荷与额外普通窗的表用已知强回归，参考只需 $K(J,W)=K(0,F)=1,\ K(J,F)\lesssim1$；三枚 $W$ 接真二荷与 $J$ 用[实际三臂点界](thirdarm.md#结论)，或用 (1) 所据的[强回归](opposite.md#结论)。后者可直接采用，因为每次先固定 $m$，$J$ 的列范数此时有界，最后的参考只读 $K(J,W)$。其它表用 $j=2$ 的同一估计。强回归中的常数 $a$ 在整个同侧共用。

## 两条穿过零点的符号

送 $m\to\infty$，取系数聚点，$D\to1$。记
$$
     P(x)=x^2-1,\quad H(x)=x^3-3x,\qquad
        P_x=P(x),\quad H_x=H(x)
$$
以及 $y$ 的同样记号。由 (3)，
$$
       \widetilde R_j=\sum_{l=0}^j b_{jl}H_{j-l}(x) H_{3-l}(y),
       \qquad
       \sum_l b_{jl} x^{j-l}y^{3-l}
                                 =e^{\partial_x\partial_y}R_j .
                                                                    \tag{4}
$$
$H_k$ 带整数下标时表示概率 Hermite 多项式。四个已知分母为
$$
         Q_0=P_y,\quad Q_1=x P_y,\quad
               Q_2=P_xP_y,\quad Q_3=H_xP_y-a P_x y .
$$
设 $C=c_{00}\ge0$。由 (2) 首式比较 $x$ 的一次项，再由第二式跨 $y=\pm1$ 比较，
$$
       \widetilde R_0=C H_y,\qquad
       \widetilde R_1=C x H_y-q_1 P_y,\qquad
       \widetilde R_2=C P_x H_y-q_2 x P_y,\qquad
                        q_2\ge q_1\ge0 .                           \tag{5}
$$
确实第二式约去公共的 $P_y$ 时须注意它在两个零点两侧变号，故 $\widetilde R_2$ 在零点处等于 $C P_x H_y$。余项比较是 $(q_2-q_1)x^2+q_1\ge0$。

写
$$
          \widetilde R_3=b_0 H_x H_y+b_1P_xP_y+b_2xy+b_3.
$$
第三份 (2) 变成
$$
       P_xP_y\widetilde R_3
           \le (H_xP_y-aP_x y)(C P_xH_y-q_2 xP_y) .
$$
最高齐次项两边相等，因为总次数十的 $x^5y^5$ 可取两种符号，故 $b_0=C$。在 $y=0$，$P_x(b_1P_x-b_3)\le0$，所以 $b_3=0$。余下正好是
$$
         -q_2 x H_x P_y^2-a C y H_y P_x^2
                 +(a q_2-b_2)xyP_xP_y-b_1P_x^2P_y^2\ge0 .          \tag{6}
$$
在无穷远取最高次项，在 $x=y=1$ 处以 $P_x,P_y$ 作局部坐标取二次项，分别得到
$$
      -b_1\ge q_2+a C,\qquad
                     (a q_2-b_2)^2\le16 a C q_2.
$$
第二式因为局部二次型为 $2q_2 P_y^2+2a C P_x^2+(a q_2-b_2)P_xP_y$。两式缺一不可。

## 回到真实三荷

在 (4) 用 $e^{-\partial_x\partial_y}$ 反演，得
$$
  \boxed{\qquad
      \lim\frac{A(W)}{\lambda M}
                  = C-\frac{b_1}3+\frac{b_2}6
           \ \ge C+\frac{(\sqrt{q_2}-\sqrt{a C})^2}{3}
                                            +\frac{a q_2}{6}.
                 \qquad}                                           \tag{7}
$$
右边严格为正，除非 $C=q_2=0$。若此时左边也为零，(5) 给 $q_1=0$，从而前面三份 $A_j(F)/(l_j M)$ 的极限全为零，与定义之和为一矛盾。故每个聚点的左边都严格正，且不小于 $C=\lim A(F)/M$。于是
$$
             \liminf_m\liminf_r \frac{A(W)}{\lambda A(F)}\ge1 .
$$
按[内壳最低响应](transport.md#还原内壳最低响应)代入即得 (1)。此推导只用三臂与真二荷的有界背景和两个 Hermite 零点的相交，不需要把 $a$ 或 $q_2$ 先认作零。
