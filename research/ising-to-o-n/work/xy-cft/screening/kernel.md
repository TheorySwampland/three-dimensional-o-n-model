# 单枚迹的全阶磁矩和整函数变分

**研究推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$。在[磁聚点集](../comparison/fixed.md#从直臂到共形不动场) $K$ 上按单位距离同色二点为一归一。$S_t$ 为长度乘 $e^t$ 后恢复此单位。取有界盒 $Q\subset\mathbb R^3$，令 $M_m^\Phi(\mathbf x)$ 为按位置和两色记的普通 $m$ 点矩核。下列估计把[磁轨道导数 P39](../pulse/response.md)与[可见方向 P40](../pulse/direction.md)从固定阶提升到整函数，也给出全白噪声报告的强导数。没有使用全列唯一性。

## 结论

取 $0<\delta<3/4$ 使各场的 $a(r)=\langle\Phi^1(0)\Phi^1(r e_1)\rangle^{1/2}\le C r^{-\delta}$ 于 $0<r\le1$，见[一荷单位的双端幂](../aperture/kernel.md)。固定
$$
           2<p<3/(2\delta).
$$
按 P39 取对 $p,\delta$ 充分小的固定 $\nu>0$，
$$
      A(\Phi)=\langle\theta(0)\theta(e_1)\rangle,\qquad
      d_\Phi=\sup_{v>0}e^{-\nu|\log v|}\sqrt{A(S_{\log v}\Phi)} .
$$
记 $\dot M_m^\Phi=\partial_t M_m^{S_t\Phi}|_{t=0}$。在不动场 $P$ 上另取[单色一致检测](uniform.md)的 $z\in E_P$。则在 $Q^m$ 上，包含全部颜色的计数积分，有
$$
 \boxed{\begin{aligned}
       \|M_m^\Phi\|_{p}
          &\le C_Q^m (m!)^{\delta/3},\\
       \|\dot M_m^\Phi\|_{p}
          &\le C_Q^m (m!)^{\delta/3}d_\Phi,\\
       \|\mathcal V_z^P M_m\|_{p}
          &\le C_Q^m (m!)^{\delta/3}\|z\|_2
                       \qquad (m\ge1).
 \end{aligned}}                                                      \tag{1}
$$
常数也可依赖前面选定的指数。固定 $m$ 时三行在各自参数上强连续，第三行用[弱单位球坐标](uniform.md#单位球上的紧拓扑)并限在任意定值半径内。第二行是在此 $L^p$ 内取真导数。

对 $f\in L^2(Q;\mathbb R^2)$ 写
$$
              H_{\Phi,f}(w)=E_\Phi e^{u\Phi(f)},\qquad w=u^2 .
$$
对 $\|f\|_2\le1$ 一致地有
$$
 \begin{split}
  |H_{\Phi,f}(w)| &\le C\exp(C |w|^\alpha),\\
  |\partial_t H_{S_t\Phi,f}(w)| &\le C d_{S_t\Phi}\exp(C |w|^\alpha),\\
  |\mathcal V_z^P H_f(w)| &\le C\|z\|_2\exp(C |w|^\alpha),
                    \qquad \alpha=\frac{3}{2(3-\delta)}<\frac23 .
 \end{split}                                                        \tag{2}
$$
各行均是整函数，允许在紧集上同时对 $w$ 作固定阶微分。窗取有界集内的弱 $L^2$ 拓扑，以上仍联合连续。特别允许半数格胞图按弱星逼近。对非负实单色源，[离散零点谱 (2)](../source.md#格点量)中可能的 $e^{\alpha_0 w}$ 因子必有 $\alpha_0=0$，因为 $w>0$ 时其余乘积至少为一。

## 一枚局域代表对任意多磁腿

在固定位置表上设
$$
 d_j=\min(1,\min_{i\ne j}|x_i-x_j|),\quad
 D=\min_j d_j,\quad P_\delta(\mathbf x)=\prod_j d_j^{-\delta}.
$$
对任意支于 $\mathbf x$ 的点词，在各点的 $c d_j$ 球内取[有界代表 (3)](../pairsector/germ.md#一枚奇读数投到磁腿)，$c>0$ 固定充分小。各球有余量地互离，故逐点相容性使其余腿均可在相同一次配对内换成上述代表。这一步也可先逐窗缩点，每次先在自己的球外作预测，再缩下一枚窗。对任意固定 $m$ 只需识别极限，最终取模时仅对代表的积付费。尤其
$$
              |M_m^\Phi|\le C^m P_\delta(\mathbf x).
$$
另外两行的点态上界分别为
$$
 \boxed{\begin{aligned}
       |\dot M_m^\Phi|&\le C_Q^m P_\delta(\mathbf x) D^{-\nu} d_\Phi,\\
       |\mathcal V_z^P M_m|&\le C_Q^m P_\delta(\mathbf x) D^{-\nu}
                                    \|z\|_2 .
 \end{aligned}}                                                     \tag{3}
$$
给出阶数依赖。第一行取[绝对积分 (7)](../pulse/response.md#绝对积分与全部磁碰撞)的按腿减项。奇数阶为零。近某一腿 $x_j$，$r=|y-x_j|<c_0d_j$，应用该页 (5) 时其余腿代表之积的上界为 $C^m\prod_{i\ne j}d_i^{-\delta}$。参考二点也用同一式。主项抵消，每一小球内余项至多
$$
        C^m P_\delta d_\Phi\,
              r^{-3-\nu}(r/d_j)^\kappa .
$$
取 $\nu<\kappa$，积分只多付 $C d_j^{-\nu}$。在有界中段去掉所有这些小球。令 $r_*$ 为到最近磁点的距离，在各磁腿选更小固定倍的球，仍可在距 $y$ 至少 $r_*/2$ 外读到全部代表。该页 (3) 的一阶预测只付 $C_Q r_*^{-3-\nu}d_\Phi$，按最近点积分至多 $C_Q m D^{-\nu} d_\Phi$。各参考项在相应小球外同样处理，允许在别的小球内。远段直接用该页 (6) 对整个有界外测的界，支撑只须包含固定稍大盒。总常数至多固定次多项式乘 $C_Q^m$。这里没有使用随点数而收窄的热板时间隙。

第二行可令 $\|z\|_2=1$。取[单腿扣除 (8)–(9)](uniform.md#一致地扣除参照二点)，其余腿同样换成有界代表。更具体地，在 $x_j$ 附近用 $l=c_1 d_j$，其余代表在 $B_l(y)$ 外，外词的反射范数至多普通二阶范数。以 (8) 代替上一段的近区误差，得 $C^m P_\delta r^{-3}(r/d_j)^\sigma$。中段在 $y$ 用半径 $r_*/4$ 的球面代表，二阶范数至多 $C r_*^{-3}$。远段在包含全部磁代表的一只固定大球上反演，球心附近的 $Z$ 与外词留正距，反演权给 $O_Q(|y|^{-6})$ 乘同一外词上界。这里也可直接用内词与球外 $Z$ 的反射配对，因后者的球外反射范数为 $O_Q(|y|^{-6})$。减项在自己的近区以外只多付 $C m(1+\log(1/D))$，二点有限部分有统一界。得 (3)。

## 最近邻图的全阶求和

在 $Q^m$ 上对 $0<u<3/2$ 有
$$
            \int P_u(\mathbf x)\,d\mathbf x
                   \le C_{Q,u}^m (m!)^{u/3}.                        \tag{4}
$$
写 $b=m^{-1/3}$。各点使用
$$
    d_j^{-u}\le b^{-u}\left(1+\sum_{i\ne j}K_b(x_i-x_j)\right),
       \qquad K_b(x)=\mathbf1_{\{|x|<b\}}(b/|x|)^u.
$$
展开为每个点至多一条出边的有向图。每个 $k$ 点连通分量积分至多 $C^k m^{-(k-1)}$。确实从叶端积分每步付 $\|K_b\|_1=C b^3$。有圈时在圈上先取一个点同时积两条边，用 $\|K_b\|_2^2=C b^3$，两端相同亦可。断圈后照常积分。最后一个点付 $|Q|$。这里二次可积只需 $2u<3$。

给定 $k$ 个标号，分量的图数至多 $k^k$，因为每个点允许不出边或指向其余 $k-1$ 点。按连通分量划分标号后，除去 $b^{-um}$ 的总和至多
$$
  m![s^m]\exp\left(\sum_{k\ge1}
             \frac{C^k k^k s^k}{k!\,m^{k-1}}\right)
       \le m!(c m)^{-m}e^{C'm}\le (C'')^m .
$$
中间在 $s=cm$ 取值，$c$ 充分小。乘回 $m^{um/3}\le C^m(m!)^{u/3}$ 即得 (4)。

选 $p<q<3/(2\delta)$ 以及 $1/p=1/q+1/s$，取 $\nu s<3$。由 (4) 用 $u=q\delta$ 得 $\|P_\delta\|_q\le C^m(m!)^{\delta/3}$。$D^{-\nu}$ 的 $s$ 阶积分只需对全部点对及常数求和，至多 $C_Q^m(1+m^2)$。Hölder 给 (1)，颜色和只增加指数常数。固定阶的连续性由分离点传递及 (3) 的可积上盖得到。分离点处实际轨道的导数连续见[参照插入 (5)](../pairsector/orbit.md#绝对可积的归一响应)，形式响应的连续性见[一致扣除](uniform.md#一致地扣除参照二点)。先在时间段上积分，得到 $L^p$ 的强导数。紧支 $L^2$ 窗由二点及其余矩的逼近定义。弱收敛窗的固定阶张量积在 $L^2$ 弱收敛，因在简单张量上收敛且范数有界。以 (1) 逐阶收敛，最后用
$$
              \sum_{m\ge0}\frac{x^m}{(m!)^{1-\delta/3}}
                   \le C\exp(C x^{3/(3-\delta)})\qquad(x\ge0)
$$
合并，即得 (2)。

## 相对迹极限与实际首根

取[可见方向 P40 (1)–(3)](../pulse/direction.md#结论)的同一列 $\Phi_i\to P$、正数 $c_i$ 及已经选出的能量三磁向量 $z$。可将 P40 (1) 所用 $\nu$ 事先选得也足够小以满足本页。则固定紧时间段内，
$$
 \boxed{\begin{aligned}
     c_i^{-1}\dot M_m^{S_t\Phi_i}
                  &\longrightarrow\mathcal V_z^P M_m
                                    &&\text{于 }L^p(Q^m),\\
     c_i^{-1}\partial_t H_{S_t\Phi_i,f}
                  &\longrightarrow\mathcal V_z^P H_f
                                    &&\text{于整函数的紧开拓扑}.
 \end{aligned}}                                                     \tag{5}
$$
第二行对 $\|f\|_2\le C_0$ 一致，包含随 $i$ 改变的窗，两侧用同一窗。事实上 $d_{S_t\Phi_i}\le C c_i e^{\nu|t|}$，由 P40 的[分离点极限](../pulse/direction.md#整个固定时段的归一磁响应)及 (3) 得第一行，再按 (1) 的同一尾界求和。

若 $f_i\rightharpoonup f$ 于 $L^2$，沿一只固定小圆 $\Gamma$ 在极限的 $H_{P,f}$ 上无根，内部有 $m_0\ge1$ 个根，记 $s_i(t)$ 为 $H_{S_t\Phi_i,f_i}$ 的圈内根均值。则
$$
       c_i^{-1}\partial_t s_i(t)
           \longrightarrow -\frac1{2\pi\mathrm i m_0}
                    \oint_\Gamma\frac{\mathcal V_z^P H_f}{H_{P,f}}\,dw .
                                                                     \tag{6}
$$
由零点计数及分部积分即可。导数只作用于场，不作用于窗。若各窗均为第一色非负窗，极限首根简单且 $\Gamma$ 仅围住该根，充分晚时 (6) 读到的即为**实际的首根**。这给连续聚点轨道的真导数，不是原格离散差分的无误差替换。

## 固定精度下整盒报告的强导数

在 $Q$ 上给两色报告 $Y=\sqrt T\Phi+W$，$W$ 为独立标准白噪声，$0\le T\le T_0<\infty$。记其相对纯噪声律 $\gamma$ 的密度为 $p_{\Phi,T}$。在 $\gamma$ 的每个固定有限 $L^b$，$b\ge1$，同时有
$$
 \begin{aligned}
      p_{\Phi,T} &=\sum_{m\ge0} T^{m/2} I_m(M_m^\Phi)/m!,\\
      \partial_t p_{S_t\Phi,T}
                &=\sum_{m\ge1}T^{m/2}I_m(\dot M_m^{S_t\Phi})/m!,\\
      \left\|\partial_t\log p_{S_t\Phi,T}\right\|_b
                &\le C_{Q,T_0,b}\,d_{S_t\Phi}.
 \end{aligned}                                                       \tag{7}
$$
这里 $I_m$ 为对称 Wiener 混沌积分，二阶等距因子为 $\sqrt{m!}$，$M_0=1$。在 (5) 的极限中，(7) 后两行的导数除以 $c_i$ 强收敛到将矩变分代入相同级数所得的密度变分及其除以 $p_{P,T}$ 的商。

确实各阶按[高斯超收缩估计](../arm/moment.md#全阶与报告)只付 $C_b^m$ 乘二阶范数，(1) 的 $\delta/3<1/2$ 使所有级数绝对收敛。第一行同有限窗特征函数配对，按普通矩展开即得实际密度。负矩用[增剂再降剂 (1)](../arm/report.md#整盒报告的负矩)，在更高固定精度先用已得的正矩，然后高斯反超收缩。也可先只读有限个正交坐标再放开。商及对数差商按 Hölder 即有各固定阶有效性，例如两个正数的对数之差减一阶项的绝对值至多其差的平方乘两端倒数平方之和。由 (5) 和相同的级数余项得到所述强收敛。此处不要求 $\Phi$ 自身为 $L^2(Q)$ 值的随机函数。
