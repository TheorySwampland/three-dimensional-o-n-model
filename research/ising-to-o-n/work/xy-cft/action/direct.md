# 整个远端的直接核分解与低能量子信息

**研究推导，待复核。** 三维最近邻铁磁 XY 在 $\beta_\chi$，真自由整数面。将[联合双交换中的高能截断 (5)](../intersect/joint.md#同层乘积的有限余维)与[整方窗的共同复时间](unit.md#有界宽的共同复时间)合用，可以直接处理[统一逼近](uniform.md)的全部能级，不作条件似然截断。所得量子互信息上界对任意低能向量及附加参考同时有效。保留真实压强的代价。

## 几何与参数

记 $R\ge1$ 为格点长度，$Q_R$ 为平面最大范数方窗。以
$$
       A=Q_{\epsilon R},\qquad C=\Pi\setminus Q_R,\qquad
       P_M=\mathbf1_{\{RH\le M\}},\qquad H=-\log T
$$
表示小窗、整个远端、物理能带及原整面能量，$T$ 是一步正转移，$M\ge0$。$\epsilon$ 取固定的充分小正常数。记
$$
   \mathcal P=\mathcal P_R
    =1+\sup_{m=2^i,\,4\le m\le R}(m/R)^\alpha\Pi_m,\qquad
   \Pi_m=\log Z(m,m,m)-\mathsf p\,m^3 ,
$$
其中 $\mathsf p$ 为体压强，固定 $\alpha\ge0$，$\delta=(2+\alpha)/(3+\alpha)$。无条件有
$$
                \mathcal P_R\le C R^{1-\delta_0}                     \tag{1}
$$
对某个 $\delta_0>0$ 成立，由[标准柱曲率的严格幂界](../intersect/stiff.md)及[绕数与压强 (3)、(5)](../charge/mean.md#逐次支付横向加倍的代价)即可。取 $\mathcal P_R$ 有界是较强的[带权压强前提](rank.md#定理)。

对 $X\in\mathcal B(\mathcal H_A)$，定义
$$
       \Phi_M(X)(Y)=P_M XY P_M,\qquad Y\in\mathcal B(\mathcal H_C).
$$
以 $\mathscr V$ 表 $\mathcal B(\mathcal H_C)$ 到真平面算子上的正规完全有界映射空间，取完全有界范数。对 $\Phi$ 的核分解是指
$$
         \Phi(X)=\sum_i \omega_i(X) L_i,\qquad
           \omega_i\in S_1(\mathcal H_A),\quad L_i\in\mathscr V .
$$
总费用 $\sum_i\|\omega_i\|_1\|L_i\|_{\rm cb}$ 的下确界记为 $\|\Phi\|_{\rm nuc}$。

**结论。** 存在只随 $R,J$ 改变、与 $M$ 无关的正规有限秩投影 $Q_J$，$J$ 为任意正整数，
$$
 \begin{aligned}
    Q_J X&=\sum_{i=1}^{n_J}\omega_i(X) X_i,\qquad
         \|\omega_i\|_1,\|X_i\|\le1,\\
    \log(1+n_J)&\le C\big(\mathcal P+\mathcal P^{1-\delta}J^\delta\big).
 \end{aligned}                                                       \tag{2}
$$
对任意充分大的 $R$，同时对**所有** $J,M$ 有
$$
  \boxed{\qquad
       \|\Phi_M(1-Q_J)\|_{\rm nuc}
                            \le e^{C(M+\mathcal P)-c J}.
   \qquad}                                                          \tag{3}
$$
尤其对 $\mathcal P$ 有界的每一列，(3) 把[联合误差](screen.md#低能向量)的 $J$ 范围从一个小幂扩大到任意大值。取 $J\asymp R$ 可同时对 $M\le c_0R$ 有指数精度，且秩至多 $e^{o(R)}$，此处无须 $\mathcal P$ 有界。

## 两套坐标

取 $d=5P\,2^j$，$P=201$，$R/4\le d\le R/2$。对任意固定小 $\kappa>0$，有第一组坐标，在其公共核上
$$
       \|T^{\kappa d} X T^{\kappa d}\|
                    \le e^{C\mathcal P-c_1J}\|X\|.                   \tag{4}
$$
这是[正时间板](../energy/warm.md#正时间核分解)的版本。另有第二组坐标，在其公共核上
$$
       \|Y\mapsto T^{d/2} X Y T^{d/2}\|_{\rm cb}
                    \le e^{C R-c_2 J}\|X\| .                         \tag{5}
$$
这是[开口段和高能坐标 (5)](../intersect/joint.md#同层乘积的有限余维)本身，不需要获得角棱费用的局部常数界。其 $\epsilon$ 与 (4) 同时取小。坐标均为正规泛函。

说明数量及常数。两套坐标都是[最后斜图上的能量压缩 (13)](rank.md#在最后的横截面作一次低能截断)，只是长周期的法向不同。该处固定比例的热迹对数至多为 $C\mathcal P$，因为所有周期均可在一个二进小立方体上用固定次双盖并按每点压强单调放缩。因此所有固定次的热迹费用合计为 $e^{C\mathcal P}$，在 (5) 中已由 $e^{CR}$ 包含。对 $1\le J\le\mathcal P$ 以固定比例热迹估秩。对 $J>\mathcal P$，在该文[小时间热迹 (14)–(15)](rank.md#任意高的能量)中，所需的上界是
$$
          \log\operatorname{Tr} T_0^h
                 \le C\mathcal P(d/h)^{2+\alpha}\quad(0<h\le d),
$$
$T_0$ 是按范数归一的末图正转移。确实 (14) 中只需保留一次相应尺度的 $\Pi_m$，(15) 不用压强上界。取 $h=d(\mathcal P/J)^{1/(3+\alpha)}$，投影到原始能量 $\le J/d$，则
$$
       hJ/d+\log\operatorname{Tr}T_0^h
                       \le C\mathcal P^{1-\delta}J^\delta .
$$
坐标数至多为秩的平方。故两套合并及取伴随后仍有 (2) 的数量界。可将次数至 $J$ 的全体坐标同时使用，只多一个 $J$ 因子。

## 不付角棱费用的中低阶部分

要在 (5) 中去掉 $CR$，只需改进 $J\le C'R$ 的一段。取第一组坐标公共核内的 $X$，$\|X\|\le1$，另取 $Y$ 为带任意参考的收缩。用[无指示的共同复时间](moving.md#几何)，在该页 $w=0,\ U=X,\ V=Y$ 时，有一个固定盘中模至多常数的全纯函数 $F(z)$。在中心及两竖边有
$$
 \begin{aligned}
   F(0)&=T^d XY T^d+O(e^{-c_3d}),\\
   F(z)&=T^{d(1-z)}X T^{dz}Y T^d+O(e^{-c_3d})
                       &&(\Re z=r/3,\ |\Im z|\le r/4),\\
   F(z)&=T^d Y T^{-dz}X T^{d(1+z)}+O(e^{-c_3d})
                       &&(\Re z=-r/3,\ |\Im z|\le r/4).
 \end{aligned}                                                       \tag{6}
$$
也可直接使用[方窗单位速度的全纯取样 (3)](unit.md#有界宽的共同复时间)，在两半条带中按[逐次收窄](../energy/patch.md#逐次收窄)将次指数上界改为常数。后一取法的 $d$、指数中各段的固定比例允许不同，只在 (4) 中相应取小 $\kappa$。

用第一种写法，取 $\kappa<r/6$，按 (4) 两竖边的范数至多 $e^{C\mathcal P-c_1 J}+C e^{-c_3 d}$。另两边在固定内盘中为常数。对各单位矩阵元的对数模使用最大原理。中心处两竖边的调和测度之和为固定正数，故
$$
      \|T^d XY T^d\|\le e^{C\mathcal P-c_4\min(J,R)} .
$$
参考维数不进入上界。在 (5) 和此式各自的两端撤去 $T^{d/2}$ 或 $T^d$，代价至多 $e^{CM}$。取两种上界的较小者，$J\le C'R$ 用后式，$J>C'R$ 则以充分大固定 $C'$ 用 (5)。共同核内得到
$$
                       \|\Phi_M(X)\|_{\rm cb}
                       \le e^{C(M+\mathcal P)-c_5 J}\|X\| .           \tag{7}
$$

## 相邻两级相减

在上述正规坐标的迹类线性包上取 Auerbach 基，并将各个坐标泛函保范延拓，即得 (2)，使 $X-Q_J X$ 在共同核内。自伴需求可按[厄米部分](uniform.md#从乘积误差到联合误差)选取。故 (7) 对 $\Phi_M(1-Q_J)$ 的普通映射范数只多 $1+n_J$。取 $\Phi_M(Q_{J+1}-Q_J)$，在值域上另取 Auerbach 基，维数至多 $n_{J+1}+n_J$，系数为原有限个正规泛函的线性组合，范数至多
$$
               (2+n_J+n_{J+1})e^{C(M+\mathcal P)-c_5J}.
$$
因此相邻差的核范数至多再多一个秩因子。由
$C'\mathcal P^{1-\delta} J^\delta\le c_5J/2+C''\mathcal P$
可对 $J$ 以上全部相邻差求和，且普通映射误差趋零，故得 (3)。每个核项在空间张量积上都通过正规切片定义，完全有界范数至多为该项费用。于是 (3) 给任意联合测试的同一界。

对任一固定 $q>0$，还可以取同一类展开使
$$
 \boxed{\qquad
       \Phi_M=\sum_i\omega_i\otimes L_i,\qquad
       \sum_i(\|\omega_i\|_1\|L_i\|_{\rm cb})^q
          \le\exp\{C_q(\mathcal P+\mathcal P^{1-\delta}M^\delta)\}.
   \qquad}                                                          \tag{8}
$$
从 $J_0=\lceil C_*(M+\mathcal P)\rceil$ 的首项 $\Phi_M Q_{J_0}$ 开始，每个因子范数至多一。对后续相邻差的展开，以 (2) 同样吸收取 $q$ 次方后的秩费用，选择 $C_*$ 足够大即可。$q$ 很小时也只须改变给定的常数。

## 低能向量的正乘积支配

对一切 $P_M$ 上的归一向量 $\psi$，允许带任意参考 $\mathcal D$，以
$\rho_\psi$ 为内窗 $A$ 与整个外部 $C\mathcal D$ 上的联合偏迹。设
$$
                 K=C(\mathcal P+\mathcal P^{1-\delta}M^\delta).
$$
存在一份内窗正规态 $\omega$，与 $\psi,\mathcal D$ 无关，对每个 $\psi$ 有一份外部正规态 $\tau_\psi$，使
$$
        \rho_\psi\le e^K\,\omega\otimes\tau_\psi,\qquad
                          I_\psi(A:C\mathcal D)\le K .               \tag{9}
$$
确实，在 (8) 取 $q=1/2$，将每一项按系数拆为
$w_i\, f_i\otimes B_i$，$\|f_i\|_1,\|B_i\|_{\rm cb}\le1$，$w_i\ge0$。
对外侧加参考并取 $\psi$ 的矩阵元，$B_i$ 给出 $C\mathcal D$ 上迹类 $g_{i,\psi}$，范数至多一。正规性对无限参考可由有限维截断向量取得。于是
$\rho_\psi=\sum_i w_i f_i\otimes g_{i,\psi}$。
取厄米部分，分别将 $f_i,g_{i,\psi}$ 分成两个厄米收缩迹类，所得至多两项的第一侧因子仍与 $\psi$ 无关。对每对厄米矩阵使用
$\pm f\otimes g\le |f|\otimes|g|$。相应的正项和由下式支配，
$$
       \left(\sum_i \sqrt{w_i}|f_i|\right)
       \otimes\left(\sum_i\sqrt{w_i}|g_{i,\psi}|\right),
$$
其中项数按上述拆分计。两括号的迹均至多为 (8) 给出的界乘二，补到同一质量后归一并调大 $C$ 即得第一式。由对数的算子单调性和到乘积参考的相对熵分解得到第二式，允许某一侧 Hilbert 空间无限维。

特别地，$\mathcal P_R$ 有界时，所有物理低能向量的该互信息在 $R$ 上一致有界，随物理能量至多按 $1+M^\delta$ 增长。若只用已证的柱曲率，则固定 $M$ 时由 (1) 给出次线性幂界。这里两区间有正比例空隙，未估计让两边接触时的熵差。

## 任意两层矩形

固定轴向物理开矩形 $U,W$，$\overline U\subset W$，格步为物理长度 $1/R$。取 $A$ 为 $U$ 的任意子集，$C$ 为 $W$ 外的任意子集，仍可有辅助。结论 (2)–(9) 原样成立，常数允许依赖两个矩形。

事实上只改三处。第一组坐标 (4) 选择新的 $d=5P\,2^j$，取为 $R$ 的充分大固定倍数，使整个 $U$ 在末图要求的小窗内。调整两端的固定留白比例，使 (6) 的有效时间可以使用。第二组坐标 (5) 改用[三个方向加长热隙 (3)](../intersect/rectangle.md#三个轴的热隙)后的未反射原件。该处取对数凸性固定正次幂，故 $c_2$ 仍严格正，且对 $J$ 不加限制。两套末图的坐标数量仍按 (2)，因为不超过 $R$ 的固定倍数的周期只须将 $\mathcal P_R$ 乘常数。第三处共同图 (6) 用[任意两层矩形的八槽取样](../modular/duality.md#矩形)。次指数界至常数界的最后一步可按[两半条带的收窄](moving.md#插值与窄段)取 $w_0=\lceil\sqrt R\rceil$。于是 (7) 及以下论证全部保留。
