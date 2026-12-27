# 三荷实际响应的可变一行与多条外臂

**研究推导，待复核。** 在[三层实际三荷](../blocktilt/middle.md#结论)或[真点实际三荷](../blocktilt/corner.md#结论)的设定下。即三维零场最近邻球面，任意固定有限 $N\ge3$，偶周期磁化率端点先取原温度周期热力学极限，设 W。用 $r\ll s$ 的宽二荷纪录，$3/2<\rho<2$，$r$ 的磁核有向外正则半径。内根 $P$ 为原点，或用更内一份宽纪录 $u\ll r$ 的有界密度紧支概率窗 $P_u$，后一情形也取 $u$ 的磁核有向外正则半径。

## 结论

令 $H_s$ 是标准光滑外轴盒，
$$
 \begin{gathered}
   S=z/\sqrt{g_r},\quad K=G/g_r,\quad
     W=g_r H_s/G(P,H_s),\quad X=-\mathrm i S(W),\quad
                                      Y=-\mathrm i\bar S(P),\\
     l_j=\pi[S(W)^j\bar S(P_r)^j]/j!,\quad
                      M=M_k,\quad M_j=
         \frac{\pi[S(W)^j\bar S(P)^3\bar S(h_0)^{j-3}]}{j!\,l_j}
                        \quad(j\ge3) .
 \end{gathered}
$$
$P_r$ 是 $Q_{r/4}$ 上的均匀概率。$k\ge3$ 固定，$h_0$ 是下述普通非负窗，$K(W,h_0)=1$。$l_0=1,\ l_1\to1$，可将 $l_1$ 换成一。

取 $r$ 级普通磁窗 $f,h$，支在离根有正间隙的同侧固定紧盒内，格点高度 $O(r^{-3})$，允许随格距变动及取实号。记
$$
 \begin{gathered}
       w^\top U=\mathrm i S(f)+\mathrm i\bar S(h),\quad
       E(w)=\exp\{w^\top U-\pi[(w^\top U)^2]/2\},\\
      x=K(W,h),\quad y=e(f)=K(P,f),\quad
       B_{ja}(x,y)=e^{-\partial_x\partial_y} x^j y^a,\\
      A(f)=\pi[\bar S(P)^3 S(f)^3]/6,\qquad
      L(f)=\big[3A(f_0,f_0,f)-2e(f)A(f_0)\big]/M .
 \end{gathered}
$$
$A$ 也表示对称极化。$f_0$ 是同类的固定非负窗，$e(f_0)=1$。
以下读取 $0\le j\le k$。真点与内窗均可用任意固定 $k$，下面单列实际用到的二阶输入。

有一致有界的实数 $\Gamma_j$，使逐个固定阶的测试系数有
$$
 \boxed{\quad
        \frac{\pi[X^jY^3 E(w)]}{l_j M}
           = L(f) B_{j2}(x,y)
                - j \Gamma_j B_{j-1,2}(x,y)+o(1).
       \quad}                                                       \tag{1}
$$
$j=0$ 略去第二项。每个固定的有限窗族可同时极化，不断言未调权的整张平方和。

在正窗 $e(f)=1$ 上，$L(f)=A(f)/M+o(1)$。可用下式确定 $\Gamma_j$ 至 $o(1)$，
$$
 \begin{aligned}
     \frac{3 A(W,f,f)}M &= 2L(f)+\Gamma_1+o(1),\\
     \frac{3 A(W,W,f)}{l_2 M} &= L(f)+2\Gamma_2+o(1),\\
     \frac{\pi[S(W)^j\bar S(P)^3\bar S(h)^{j-3}]}
          {j!\, l_j M} &= \Gamma_j x^{j-3}+o(1) \qquad(j\ge3).
 \end{aligned}                                                       \tag{2}
$$
最后一行在 $x=1$ 读常数，特别 $\Gamma_k=1$，$\Gamma_j=M_j/M$ 于 $j\ge3$。在每一份系数聚点上有 $C\ge0$ 满足
$$
       q_j=j(\Gamma_j-C),\qquad
              0=q_0\le q_1\le \cdots\le q_k .
                                                                    \tag{3}
$$
这里 $C$ 可取下文向外扇面上的第三行读数，$C\ge c_* \lim A(f_0)/M$。因而 (2) 的两份混合三荷在 $M,l_2 M$ 单位下均有上界。$\Gamma_j$ 也可能在更内端的 $A(f_0)/M$ 单位下很大。

## 已知的两枚内腿

除所述假设外，对拟用的全部 $j\le k$ 只要有
$$
           \frac{\pi[X^jY^2E(w)]}{l_j d}
                              \simeq B_{j2}(x,y),
              \qquad
      d=\begin{cases}
           d_r/\sqrt2 & (P=\delta_0),\\
           d_r/d_u & (P=P_u).
         \end{cases}                                                \tag{4}
$$
这里 $\simeq$ 为避开根的同侧紧盒上逐固定阶磁张量在 $r^{-3/2}$ 格胞单位的 Hilbert–Schmidt 范数下相差趋零。

真点用[多臂和真二荷 (1)](../blocktilt/armend.md#结论)。说明从典型真点移到原点的口径。将磁区稍扩大，取距原点 $o(r)$ 的一列典型点，使扩大磁区上各固定阶同时成立。共同平移后原磁区包括在内。外窗反向移动的误差按[多臂的共同平移](../blocktilt/armresponse.md#方向值和一个简单极点)分解成由原窗的小倍数支配的部分和指数小尾。前者在 $l_j d$ 单位下的固定阶方向值为 $o(1)$，由[多臂点界 (6)](../blocktilt/armbound.md#真二荷造成的未知倍数)的非负展开。尾部只需在 $d$ 单位下有界，以[幂下界](../blocktilt/absolute.md#纯弱远幂)吸收。
确实对任意有界二阶密度普通正窗并合外窗所得正源，两枚真根的费用为 $O(d)$，由[一枚固定远腿](../onset/fuse.md#一枚固定远腿)所用的一近一远界和[两团界](../onset/pin.md#结论)，普通负窗只付有界行或有界算子，使用[同号分组](../blocktilt/derivative.md#逐项界)。拆成非负外窗后对各混合词用[共同位移](translate.md#结论)，方向小量保留到各阶平方和。参考的两根行在移动后亦只差 $o(1)$，给出 (4)。内窗在全部固定阶用[内窗二荷 (1)](../blocktilt/innerarm.md#结论)，其证明只用移去普通终点及二荷强回归。若只需 $k=3$ 也可用[三层回归 (4)](../blocktilt/middle.md#两枚与三枚的磁回归)、[反号旁腿 (1)](../blocktilt/bystander.md#结论)及[三臂终点壳](thirdshell.md#结论)。

由[三层下界 (1)](../blocktilt/middle.md#结论)或[真点下界 (1)](../blocktilt/corner.md#结论)，再用[壳间比较](../blocktilt/compare.md#结论)，有 $A(f_0)\lesssim M_3$。任意普通紧壳上的第三阶式
$$
                    A(f)=M e(f)^2 L(f)+o(M_3)
$$
由[可变一行 (1)](../blocktilt/native.md#结论)得到。其内窗版本只需用 $e=K(P,\cdot)$ 代替 $K(0,\cdot)$，二阶输入由 (4) 的 $j=0$ 保证，两行在每一份固定壳表上一致相差 $o(1)$，故所用共同扣除窗不变。正窗先归一势再取极化，允许给实窗添加一份有正下界的包络。

## 对每个外幂保留实际分母

设 $T$ 是所用全部普通窗的正包络之和，含 $f_0$，另加一份 $K(W,h_0)=1$ 的普通非负窗。对非负的 $B$ 记
$$
 A_j(B)=
 \begin{cases}
   A(W^j,B^{3-j}) & j\le3,\\
   \pi[S(W)^j\bar S(P)^3\bar S(B)^{j-3}]/j! & j>3 ,
 \end{cases}
 \qquad
           N(B)=\sum_{j=0}^k A_j(B)/l_j .
$$
取[相反均值扇面](../blocktilt/transport.md#报告及两列对偶测试)的 $m$ 个向外壳，根势用 $e$。辅助窗记为 $P_*$，不和内根混用。以 $B=T+P_*$ 作输入，极小化
$$
          \sum_{j=0}^k\log A_j(B)
                 -2b\sum_l |B_l|^{-1}\sum_{i\in B_l}\log(P_*)_i,
              \qquad b=\sum_{j=0}^k |j-3|.
$$
$B_l$ 是各辅助盒。乘子方程同[熵权 (2)](../blocktilt/adaptive.md#在有限个壳上选同一组辅助权)，因各项非负，所有 $P_*$ 边缘之和至多 $b$。故每壳 $e(P_{*,l})=1$，$e_i(P_*)_i\le2/|B_l|$，各 $j$ 在辅助盒上满足
$n(P_*)_i\partial_{B_i}\log A_j(B)\lesssim_m1$，其中 $n=r^3$。

沿用上述相反均值扇面的信号、磁列上的 $n(P_*)_i$ 权及对偶窗 $F,J$，有 $e(F)=K(W,J)=1$。另将各测试窗及其包络按[复制坐标](../blocktilt/adaptive.md#两种窗列)加入磁列。$F,J,P_*$ 在原有熵权列上即可读取。对
$$
                    R_j=\frac{\pi[X^jY^3 E(w)]}{l_j N(B)}
$$
验证共同位移的初始方向界。在以下界中 $m$ 固定，常数可依赖整个固定配置。对非负单位方向，去相位后所得普通窗均有有界二阶格胞密度。在 $A_j$ 的普通槽上代入这些方向仍至多付 $O_m(A_j(B))$，用固定标签后[一阶边缘的乘积支配](layer.md#两种同时有界的边缘)及熵权方程，复制部分由 $T$ 支配。

用 $C(D)$ 暂记标签表的原矩，$P$ 仍作负根位置。$j=0,1,2$ 的方向值原样用[共同背景移出普通负腿](../blocktilt/vanishing.md#在共同背景上抽取普通负腿)。$j\ge3$ 时对
$$
                    C(jW-3P+a f-(a+j-3)h)
$$
逐级归纳。这里 $f,h$ 为非负普通方向，可加一份 $h_0$ 使 $x$ 有正底。与
$$
        D=(j-1)W-2P-(j-3)h,\qquad
                       C(D)\asymp l_{j-1}d
$$
冻结共同背景，后式由 (4) 的纯 $h$ 项。交换其余的一枚 $W$。

* 若伙伴是 $-P$，一表至多 $O_m(A_j(B))$，另一表由 (4) 至多 $O_m(l_{j-1}d)$。
* 若伙伴是 $-h$，一表按 (4) 至多 $O_m(l_j d)$，另一表按前一级至多 $O_m(l_{j-1} N(B))$。

约去 $C(D)$ 即得所需的 $O_m(l_j N(B))$。额外普通配对只用算子界。因而每份 $R_j$ 的方向极限都是次数至多 $j+3$ 的多项式。按总荷，其各项关于 $(h,f)$ 的双次数为 $(j-a,3-a)$，$0\le a\le\min(j,3)$。

## 除去辅助窗的代价

取固定有限组测试，在两种源上分别用 $J,F$ 承载 $x,y$。$J$ 仅参与 $h$，$F$ 仅参与 $f$。其余参数写为 $\xi,z$，分别是 $h,f$ 减去本身行值乘 $J,F$ 后的零行列。原先给定的普通窗可按两种号分别加入。相反均值报告沿用[线性式的回拉](../blocktilt/invert.md#线性不等式的回拉)，得到
$$
 \begin{gathered}
      \widetilde R_j=e^{-D_*(\partial_x-\partial_y)^2/2} R_j,\qquad
      Q_j=e^{-D_*(\partial_x-\partial_y)^2/2} B_{j2},\\
             Q_{j-1}\widetilde R_j\le Q_j\widetilde R_{j-1},
                           \qquad 1\le j\le k .
                                                                    \tag{5}
$$
各式在固定 $m$ 的系数极限上读，$D_*>0$ 为报告的共同均值方差，最后 $D_*\to1$。这正是[两个 Hermite 零点 (2)](../blocktilt/corner.md#传回确定的三次多项式)，采用 $X^{j-1}Y^2$ 作背景。已知表的归一化均由 (4) 给出，未知表各阶单位成对相消。方向次数界和短步选取只需标签数有固定上限。

先对每份固定 $m$ 说明
$$
                          N(B)\lesssim_m N',\qquad
     N'=\sum_{j=0}^2 A_j(F+T)/l_j+\sum_{j=3}^k A_j(J+T)/l_j .                  \tag{6}
$$
其中 $F$ 只作正测试，$J$ 只作负测试。若 $N'/N(B)$ 趋零，把 $P_*$ 也按两种号加到零行测试。由[普通窗比较](../blocktilt/compare.md#结论)，$A(B)\lesssim_m A(f_0)$，故 $R_0=0$。在两份零行都不加入时各个 $R_j$ 已为零，因为前节的方向估计现在只需 $N'$。若 $R_{j-1}=0$，由 (5) 有 $Q_{j-1}\widetilde R_j\le0$。对一般固定 $y$，$Q_{j-1}$ 关于 $x$ 有 $j-1$ 个互异实根，先取 $|y|$ 足够大即可。若 $\widetilde R_j$ 含 $\xi$，将 $\xi$ 沿一般直线放大。最高奇次由变号排除，最高偶次的系数关于 $x$ 至多 $j-2$ 次，必须在每个根消失，也不可能。

现在 $x^j$ 的系数由 $x$ 取两端必为零，$x^{j-1}$ 的系数至多是 $y,z$ 的二次，乘 $y^2-D_*$ 后非正。故它只能是 $y^2-D_*$ 的常数倍。令 $z=0$ 知常数为零，剩余部分仍由全部 $x$ 零点消去。这给出 $R_j=0$，逐步反演便和 $N(B)$ 的定义矛盾。于是 (6) 成立。

接下来只用 $F,J,T$ 和原测试，把 $N(B)$ 改成
$N'$ 作分母。(5) 仍成立。这里 $T$ 也可独立作两种测试。$R_j$ 的固定维系数对 $m$ 一致有界。否则再除以这些系数的最大模后令 $m\to\infty$。此时 $R_0=0$，因为纯反号项只用到 $N'$。在 $\xi=z=0$ 时每份 $R_j$ 均为零。确实在该限制下，作用热算子前只含 $x^{j-a} y^{3-a}$，上节的共同交换估计有一致常数。其普通配对仅用
$K(W,J)=e(F)=1$ 及[对偶配对 (4)](../blocktilt/transport.md#报告及两列对偶测试)的 $K(J,F)\lesssim1$。已知子表只在每份固定配置先取 (4) 的极限，其参考也只读这些配对。再按上一段同一论证在 $D_*=1$ 上归纳，得到全部为零的矛盾。

## 所有次数只留一个标量

送 $m\to\infty$ 取聚点，写 $H_j$ 为概率 Hermite 式，$P_y=y^2-1$，则 $Q_j=H_j(x)P_y$。由[实际三荷的一行](../blocktilt/native.md#结论)，在当前分母下
$$
        R_0=y^2 L'(f),\qquad L'(f)=C' y+L'_0(z),\qquad
                          C'=\lim A(F)/N'.
$$
这里在每份固定 $m$ 上先加入全部测试再用该相对式，误差单位至多固定倍的 $N'$。因而 $\widetilde R_0=C'H_3(y)+P_y L'_0(z)$。断言
$$
         \widetilde R_j=H_j(x)\widetilde R_0
                              -q'_j H_{j-1}(x)P_y,\qquad
              0=q'_0\le q'_1\le\cdots\le q'_k .                   \tag{7}
$$
按 $j$ 归纳。由 (5) 有
$$
  H_{j-1}(x)P_y[H_j(x)\widetilde R_0-\widetilde R_j]
                  \ge q'_{j-1} H_j(x) H_{j-2}(x)P_y^2 ,
$$
$j=1$ 右端取零。跨 $y=\pm1$ 时，括号必被 $P_y$ 整除。商 $D_j$ 对 $y,z$ 的总次数至多一，而
$$
              H_{j-1}(x)D_j\ge q'_{j-1} H_j(x)H_{j-2}(x),
$$
故商与 $y,z$ 无关。

取 $z=0$ 的 $y^2$ 系数看商，它对 $x,\xi$ 的次数至多 $j-1$。若含 $\xi$，最高奇次仍由变号排除，最高正偶次系数乘 $H_{j-1}$ 必恒非负，但它关于 $x$ 的次数小于 $j-1$，不可能。最后在 $\xi=z=0$ 将热算子分解为
$$
   e^{-(\partial_x^2+\partial_y^2)/2} e^{\partial_x\partial_y}.
$$
交叉导数指数先把 $x^{j-a}y^{3-a}$ 化成同类单项式之和，故 $y^2$ 系数只可能是 $H_{j-1}(x)$ 的倍数。称倍数为 $q'_j$，取 $x\to+\infty$ 即得 (7)。

按原方向反演热算子，不让 $\partial_y$ 作用在零行参数上，得到
$$
          R_j=L'(f) B_{j2}
                       -(jC'+q'_j)B_{j-1,2}.
$$
确实
$e^{-\partial_x\partial_y}[x^j y^2 L'(f)]
 = L'(f) B_{j2}-jC' B_{j-1,2}$。对 $j\ge3$ 取纯 $h_0$ 项得
$$
                       \lim M_j/N'=C'+q'_j/j .
$$

若 $M/N'$ 趋零，则 $C'$ 和全部 $q'_j$ 都为零。由 $A(f_0)\lesssim M_3$ 及普通窗比较，$L'$ 在全部原测试及 $T$ 上为零，又在 $F$ 上为零。于是 $L'=0$ 在所需全部位置成立，由反演公式所有 $R_j=0$。但以 $F+T$ 作 $f$ 或以 $J+T$ 作 $h$，最低次纯反号项已读出该分母的全部项，矛盾。

故可统一改回 $M$，得到 (1)–(3)。$C$ 的下界由[内壳响应比较](../blocktilt/transport.md#还原内壳最低响应)和[普通窗比较](../blocktilt/compare.md#结论)给出，所需内窗版本见[三层下界](../blocktilt/middle.md#两端都保留实际三次单位)。特别
$$
             \boxed{\qquad k M_k\ge j M_j-o(M_k)
                                    \quad(3\le j\le k).\qquad}      \tag{8}
$$
这一步保留了 $M_k$ 自己的单位。尚未由此得到 $M_k/M_3$ 有界或三荷的精确乘法。
