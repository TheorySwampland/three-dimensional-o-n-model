# 斜半空间只用一个楔形区域的条件信息

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，$N=3,4$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态 $\mu$，先取热力学极限。在[斜面推进](../cascade/angle.md)中用两次坐标反射。以下只须检验一个条件密度比，信息从一张坐标面传入，另一张坐标面的近半已经给定。所需的条件信息上界仍未证明。

## 检验和结论

用[两枚磁开关](../cascade/switch.md)的分块和 $q_i=|P_A s_i|^2-\dim(A)/N$。写格点坐标为 $(x,y,w)$，考虑两张整格坐标面
$$
   \Pi_x=\{x=0\},\qquad \Pi_y=\{y=0\},\qquad
   \Pi_y^-=\Pi_y\cap\{x\le0\},\qquad \Pi_x^-=\Pi_x\cap\{y\le0\}.
$$
在条件期望中用这些记号表示给定相应集合上的全部真自旋。取二进 $R$、$n=R^3$、$b=b_R$、$Y=n b^2$，要求
$$
        b_l\le C b(R/l)^\rho,\qquad 1\le l\le R,\qquad
           \rho=1+\eta,\qquad 0<\eta\le 10^{-4}.
$$
对固定充分小的 $s_*>0$ 和充分大的 $C_*<\infty$，取
$$
   U=Q_{C_*R}\cap\{y\le0,\ x\le-d-s_*|y|\},\qquad 1\le d\le R .
$$
在 $U$ 上读一份固定剂量的报告 $O_i=\sqrt{\tau_0/Y}\,q_i+Z_i$，$Z_i$ 为独立标准实高斯，$\tau_0>0$ 固定。记 $p(o\mid\,\cdot\,)$ 为给定所列真自旋以后的报告密度。

若在这列纪录上
$$
 \boxed{\quad
     \left\|\log^+
             \frac{p(O\mid\Pi_x,\Pi_y)}{p(O\mid\Pi_y^-)}
                              \right\|_{14}
                     \lesssim (R/d)^{1/100},
         \qquad 1\le d\le R,         \quad}                                      \tag{1}
$$
则方差定标磁场的所有极限不能都有 Wick 四点。更具体地，在两方向均领先磁窗正比例的测量盒内，若两枚开关的初始响应均 $\gtrsim b$，则磁四阶亏损沿此列有固定正下界。前述非高斯结论只需在 W 反设下使用此初值。由[分离张量链 (2)](../tensor/apply.md#结论)，在测量点和磁窗中的两个分离小盒代入两磁一张量即可得到初值。普通核为分离紧集严格正的 Yukawa 混合，系数 $\alpha\ge1/2$，其余项按同号正性保留，沿共同子列使用即可。磁窗和测量盒的相对位置固定，选择第一、第二坐标的正向均从磁窗指向测量盒。

(1) 在真实自旋和报告的联合律上取矩。可将分母换成任意给定 $\Pi_y^-$ 后的正概率密度，允许只在下文所用的 $d$ 及 $U$ 上检验。关键是 $U$ 到 $\Pi_x$ 的间距随离 $\Pi_y$ 的距离增大。在 $-x\asymp l$ 上只有 $O_{s_*,C_*}(R l^2)$ 点。对比不要求条件化的单面估计，这个几何给
$$
       \frac1Y\sum_{i\in U}\|\mathbb E_\mu[q_i\mid\Pi_x]\|_2^2
              \lesssim_\eta (R/d)^{2\eta}.
$$
事实上每项为镜像二点，按 $l$ 分壳即得。这里未把这条界用于给定 $\Pi_y^-$ 以后的信息。

## 给定两张面的截断

用 $\theta_x,\theta_y$ 表关于两面的反射。令 $V,H$ 为真自旋读数，各固定阶矩一致有界。另给出 $y\ge0$ 侧的任意记录，允许用独立噪声。所需的支撑条件是
$$
         \operatorname{supp}V\subset\{x>0,\ y<0\},\qquad
         \operatorname{supp}H\subset\{x<0,\ y\le0\}.                \tag{2}
$$
取 $O$ 和上侧记录的任意实联合测试 $g$，$|g|\le1$，先将上侧记录积分为 $g_o(\Pi_y)$，仍有模至多一。记
$$
      a_o=\mathbb E_\mu[f_o\mid\Pi_x,\Pi_y],\qquad
          r_o=p(o\mid\Pi_y^-),\qquad
      T_o=\mathbf1_{\{a_o\le e^L r_o\}},\quad L\ge1 .
$$
由[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)，$a_o$ 同时有对 $(\Pi_x,\Pi_y^-)$ 和 $(\Pi_x^-,\Pi_y)$ 可测的版本。第一种用两边给定 $\Pi_x$ 后独立，再给出两份 $\Pi_y$ 的各自半面，另一种交换坐标。两种表示可在 $d\mu\,do$ 下一起使用，且 $T_o$ 也有这两种表示。特别在将上侧积分为 $g_o$ 之前即允许插入 $T_o$。并没有假设给定角域边界的全局 Markov 性。

记 $H_L=H\mathbf1_{\{|H|\le e^L\}}$。由 (1)、Markov 和 Hölder，截去 $T_O=0$ 及 $|H|>e^L$ 部分，$V H g$ 的期望误差至多
$$
                 C\left((R/d)^{1/100}/L\right)^{14\cdot 0.99}.
                                                                    \tag{3}
$$
对保留部分记期望为 $J$。以密度 $r_o$ 作 Cauchy，由 $\int r_o\,do=1$，
$$
   |J|^2\le
       \int\mathbb E_\mu
       \frac{|\mathbb E_\mu[V H_L T_o f_o\mid\Pi_y]|^2}{r_o}\,do
             =\mathbb E_\mu[V\theta_y V\,W],
$$
其中读数取实数，且
$$
              W=\int
                 \frac{H_LT_o f_o\,\theta_y(H_LT_o f_o)}{r_o}\,do .
$$
等式用 $y$ 面反射，因所有被积因子可用 $y\le0$ 的表示。又 $W$ 在 $x\le0$ 有可测版本，因 $T_o$ 可用另一种表示，$r_o$ 只读 $\Pi_y^-$。先按绝对值使用以上等式，下面的估计保证可积。

给定 $\Pi_x,\Pi_y$ 后，$y$ 两侧仍独立，$\mathbb E[\theta_y f_o\mid\Pi_x,\Pi_y]=\theta_y a_o$。于是
$$
  \mathbb E[|W|\mid\Pi_x,\Pi_y]
       \le e^{2L}\int
             \frac{T_o a_o\,\theta_y(T_o a_o)}{r_o}\,do
       \le e^{3L}\int\theta_y a_o\,do=e^{3L}.
$$
给定 $\Pi_x$ 后的期望也保留这一上界。最后用 $x$ 面反射，得
$$
          \boxed{\qquad
      |J|\ \le e^{3L/2}
          \left(\mathbb E_\mu V\,\theta_y V\,
                         \theta_x V\,\theta_x\theta_y V\right)^{1/4}.
                  \qquad}                                          \tag{4}
$$
这里只对一份报告取密度比，两次反射都用真面。

## 对斜面使用

取[同一切线的选择](../cascade/tangent.md)里的正测度斜率集 $E=[s_*,2s_*]$，缩小 $s_*$ 以满足该页的开区间条件。用[改进位权](../cascade/angle.md)，设
$$
      \kappa=1/200,\quad\theta=1/10,\quad
      h=\lfloor c_0Rz^{1+\kappa}\rfloor,\qquad
      l=\lfloor c_1Rz^{1+\theta}\rfloor .
$$
$c_1/c_0$ 足够小，只在 $l\ge1$ 时替换，故可取 $h\ge100$。以目标为原点，用 $(x',y',w)$ 表格点位置。早于目标的相应各块都满足
$$
                            x'-s y'\le-h,\qquad s\in E .
$$
取 $y'=a=\lfloor h\rfloor$ 及 $x'=-b_*=-\lfloor h/3\rfloor$ 为两面，置 $x=x'+b_*,\ y=y'-a$。原目标在 $x>0,y<0$。在 $y\le0$ 的较早记录全部满足
$$
              x\le -h+b_*+s a+s y
                      \le -\lfloor h/2\rfloor-s_*|y|.
$$
所以取 $d=\lfloor h/2\rfloor$ 和固定 $C_*$ 即可覆盖于 (1) 的 $U$。$y>0$ 的较早记录可用该侧任意真记录。磁窗落在 (2) 的低侧，因为两个方向都留出固定比例的空带，且 $c_0$ 充分小。

取[格点截断 (3)–(5)](../cascade/band.md#一个格点截断)的平滑，$1\le r\le l$，写
$$
     U_r=A_{j,\lfloor r/2\rfloor}-A_{j,r},\qquad
                  M_r=b(R/r)^\rho,\qquad V=U_r/M_r .
$$
$A_{j,0}=q_j$，支撑半径取 $h$ 的充分小固定比例。由[分离四点的使用](../cascade/band.md#代入双图反射)，$V$ 的各固定阶矩一致有界，(4) 右侧的四点期望至多为 $C\exp(-c h/r)$。以开关切片密度为 $H$，对全部联合测试取上确界。取 $L=(h/r)^{0.99}$。由 (3)–(4)，在开关律 $\nu$ 下，给定两开关、$U$ 上固定剂量报告和上侧真记录的域 $\mathcal G$ 有
$$
         \|\mathbb E_\nu[U_r\mid\mathcal G]\|_1
            \lesssim M_r (R/h)^{0.14}\,(r/h)^{13.7}.
$$
确实 $14\cdot 0.99^2>13.7$，指数项也能被吸收。从 $r=l$ 起向下逐次减半并求和，得
$$
   \|\mathbb E_\nu[q_j-A_{j,l}\mid\mathcal G]\|_1
       \lesssim b(R/h)^{\rho+0.14}(l/h)^{13.7-\rho}
       \lesssim b(c_1/c_0)^{13.7-\rho}z^{1/25} .
                                                                    \tag{5}
$$
最后的幂来自 $(13.7-\rho)(\theta-\kappa)-(\rho+0.14)(1+\kappa)>1/25$。

## 代回开关

在[凸面试验](../cascade/convex.md)采用上面给出的 $A_{j,l}$。它有快速下降的尾部。该页的薄层行和 (2) 及平均的矩 (3) 仍成立，具体按 $l,2l,4l,\ldots$ 的壳分开。每壳按 (3) 的权衰减可以付任意固定的半径倍数幂，支撑均不超过 $h$ 的小固定倍，故加厚后仍在当前柱长上界内。原页对平滑点的平方费用由[凸面费用](../cascade/angle.md#凸面费用)给出正幂。

对每个目标和每一级中先于它的兄弟段，按[只在两个端点替换](../cascade/end.md#较早的兄弟块)的同一证明。实际时钟取 $\tau\le\tau_0$，故由[确定剂量模拟](../cascade/leakage.md#用确定报告控制可预测时钟)，兄弟段两端的开关协方差误差一次均值各至多为 (5) 右边的两倍。每级只用固定多个兄弟段，幂次可和。该级的漂移绝对积分对每枚目标至多付 $C\tau b z^{\beta_1}$，$\beta_1=1-2\kappa$，由[薄层行和 (2)](../cascade/convex.md#块的薄层估计)。平滑点的鞅增量先在全级求平方和再按目标取 Cauchy，平均后至多付 $C b\sqrt\tau$ 乘取上述正指数一半的 $z$ 幂。末级用 $q_j$ 本身。最后先取固定 $c_1/c_0$ 足够小，再取固定 $\tau$ 足够小，即保留正比例目标在其活跃时段的两份正响应，得开关亏损的固定正下界。这里使用固定正数，不随磁四阶亏损或模型尺度一同趋零。
