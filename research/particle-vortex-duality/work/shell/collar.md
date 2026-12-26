# 有限自由盒内保留两根普通腿及中面二荷

**研究推导，待复核。** 三维最近邻 $\beta_\chi$ XY。距离用最大范数，$Q_r=[-r,r]^3$。全格零场复二点写作 $G(x-y)$，$g_r=G(re_1)$，$a_r=\sqrt{g_r}$，$b_r^2=\langle z_0^2\bar z_{re_1}^2\rangle$。固定立方盒 $D$，$C_D(P)$ 是该盒自由边界下的整数荷矩。本文先把[分离三点](../../../ising-to-o-n/work/embedding/association/harmonic-bridge.md#结论)的下界转到真有限盒，再把[整层二荷](../../../ising-to-o-n/work/xy-cft/arm/calibrate.md#一张平移不变层)的量级转到有自由侧壁的中面。后一步不能直接用增边得到下界。

## 结论

下列两种尺度都允许。

* $R=2^j$ 来自[正下密度的母步](../../../ising-to-o-n/work/xy-cft/recurrent/power.md#选择及记号) $j\in\mathcal A$。无需磁极限。
* 假设[非零全格距磁极限](../../../ising-to-o-n/work/xy-cft/normalization.md)，$R$ 任取。

给定 $0<c<C<\infty$，设 $D$ 的边长至多 $CR$，$x,y,z\in D$ 彼此及距盒外都至少 $cR$。则
$$
 \boxed{\qquad
      G_D(x,y)\asymp g_R,\qquad
      H_D(x;y,z)=C_D(2x-y-z)\asymp g_R b_R .
 \qquad}                                                             \tag{1}
$$
第一式只需关于 $x,y$ 的假设。允许 $D$ 为长方盒。对[标准柱](same.md#中面的一臂单位) $[-R,R]\times[-4R,4R]^2$，只在两端层加 $\beta_\chi$ 的正场 $h$，侧向自由。写 $U_x=\langle z_x^2\rangle_h$。两种尺度均有
$$
             U_x\gtrsim b_R\qquad(x\in\{0\}\times[-3R,3R]^2).        \tag{2}
$$
在第二种情形，取 $w=W_R$ 为 $Q_R$ 外正固定时的中心磁化。设 $s$ 是满足 $s\le R/1000$ 和 $w\le\epsilon_0 a_s$ 的最大二进幂，$\epsilon_0$ 固定充分小，$R$ 足够大。此时有更强的
$$
 \boxed{\qquad
       U_x\asymp b_s\quad(x\in\{0\}\times[-2R,2R]^2),\qquad
       U_x\lesssim b_s\quad(x\in\{0\}\times[-4R,4R]^2).
 \qquad}                                                             \tag{3}
$$
不预设柱曲率有界，也不要求 $W_{R/2}\lesssim W_R$。

## 内部短距离

先选 $r$ 为 $R$ 的充分小固定比例，允许该比例在固定紧子区间内变动。第一种情形取 $r=2^i$，$i\in\mathcal E$。确实每个以 $j$ 为右端的指标区间内 $\mathcal E$ 至少占固定比例，故可令 $M\le j-i\le C_0 M$，$M$ 任意充分大的固定数。第二种情形直接取固定小比例二进数。两种情形都有共同的 $3/2<\rho<3$，在 $L=r,R$ 有
$$
   X_L=\sum_{Q_L} G\asymp L^3 g_L,\qquad
   b_l\lesssim b_L(L/l)^\rho\quad(1\le l\le L).
$$
且 $g,b$ 在上述两个尺度各自的固定倍数上与本值可比。第一种用[纪录传递 (1)](../../../ising-to-o-n/work/xy-cft/winding/record.md#两方向的纪录传递)及[合格壳 (3)](../../../ising-to-o-n/work/embedding/association/residence-power.md#结论)，第二种用[两核指数](../../../ising-to-o-n/work/xy-cft/pole/exponent.md)。下文选 $r/R$ 时，先在 $r$ 用常数不依赖此比的估计，选定后才把 $g_r,b_r$ 改回 $g_R,b_R$。

设 $y,z$ 相距固定倍 $r$，距盒外至少 $cR/2$。在全格以普通开路连 $y,z$，质量 $G(y-z)$。离开以 $y$ 为中心、半径 $cR/4$ 的盒的质量至多
$$
        C_c\, X_r/(r^2 R)\lesssim_c (r/R) g_r.
$$
这是[六面命中](../../../ising-to-o-n/work/non-gaussianity/mirror/window.md#穿过窗口与绕开窗口)及[滑动红外界 (1)](../../../ising-to-o-n/work/infrared/scale.md)。可先在大自由盒中只取固定六面的条件预测内积，再送全格用各面的整面反射。未离开的路在删外边后权不减，因固定步列、时间的余图配分比随外边增强而减小，见[实际路](../../../ising-to-o-n/work/xy-cft/amplitude/late.md#一枚未动的标记)。故 $G_D(y,z)\gtrsim g_r$。

在每个距盒外至少 $cR$ 的 $x$ 处，还有至少 $c_1 r^6$ 对 $y,z\in x+Q_r$，三点距离均可比于 $r$，使
$$
                      H_D(x;y,z)\ge c_2 g_r b_r .                    \tag{4}
$$
给出不依赖两核正规变化的理由。先在全格将三点分别取在三枚互距约 $r/4$、边长约 $r/100$ 的小盒内。三点总和至少 $c_3 r^9 g_r b_r$，由[合格壳分离下界 (1)](../../../ising-to-o-n/work/embedding/association/harmonic-bridge.md#结论)。每一项是普通桥 $y\to z$ 上 $x$ 的实际时间积分的两倍，桥按复二点计质量。若 $B$ 是标点小盒，$D_B$ 为其总时间，则
$$
                  \int D_B^2\,d\mu_{yz}\lesssim g_r(r^3 b_r)^2 .
$$
确实取大奇数 $p$ 使 $p(3-\rho)>3$。对 $B$ 内边长 $l$ 的子格，互距至少 $l/A$ 的 $p$ 个标点的时间乘积积分由[奇数标记 (2)–(3)](../../../ising-to-o-n/work/embedding/association/harmonic-bridge.md#多枚二荷的有限端费用)至多 $C_{p,A}g_r[b_r(r/l)^\rho]^p$。按子格时间独立抽 $p$ 点，若这类分离的概率不到一半，必有边长约 $l/A$ 的小格占总时间固定比例，见[重访分格](../../../ising-to-o-n/work/xy-cft/amplitude/occupation.md#允许重访)。故以 $g_r[l^3 b_r(r/l)^\rho]^p$ 为单位递推，较小子格项的总系数至多 $C_p A^{3-p(3-\rho)}$。取 $A$ 大，底层用单点时间至多一和 $b_r r^\rho\gtrsim1$，再插值得所需估计。可先取边长为 $A$ 的幂的小盒，固定比例缩小不影响结论。

由 Cauchy 及六面命中，删去出大盒的路在三点总和上至多损失 $C_c r^9 g_r b_r \sqrt{r/R}$。选定 $r/R$ 后，保留的路在自由小图仍给下界。固定一枚平均以上的标点，将全部小盒和所留自由图平移，使标点落在指定 $x$，再用 Ginibre 恢复 $D$。因逐项有全格上界 $C g_r b_r$，得到 (4)。这些桥估计均可先在有限穷竭中做，总和只涉及有限点，取极限只需上述命中上界和荷矩。

## 移动一根外腿

用[任意背景开迹 (1)](../../../ising-to-o-n/work/switch/background.md#定理)。对 $K_{ab}=C_D(P+a-b)/C_D(P)$ 及任意点集 $E$，由一访、双访及 Cauchy，
$$
  \left(\sum_{t\in E}K_{at}K_{tb}\right)^2
               \le 4 K_{ab}\sum_{t,u\in E} K_{at}K_{tu}K_{ub}.       \tag{5}
$$
先取 $P=0$，沿 $x,y$ 间线段布置间距 $[r,2r]$ 的小盒链，每盒边长约 $r/10$，首尾可取单点。相邻盒间已有下界 $c' g_r$。若从首点到当前盒 $E$ 内各点都有下界 $c''g_r$，在 (5) 取 $a$ 为首点、$b$ 在下一盒。右侧和至多 $C |E|^2 g_r^3$，内部一行用 $X_r\lesssim r^3 g_r$。故下一盒保持下界，所需次数有固定上界。由此得 (1) 第一式。

对 (4) 选出的好对，至少 $c' r^3$ 枚 $z$ 各自都有 $|E_z|\gtrsim r^3$ 个好搭档 $t$。固定一个这样的 $z$，取背景 $P=x-z$。则
$$
        K_{xt}=H_D(x;z,t)/G_D(x,z)\asymp b_R\quad(t\in E_z).
$$
令 $a$ 是最终要放置的第一根外腿，距 $x$ 及盒外至少 $cR$。普通 Wick 给
$$
    K_{ta}+K_{at}\lesssim g_R,\qquad
    K_{tu}\lesssim G(t-u)+g_R\quad(t,u\in E_z).
$$
这里用 $r/R$ 已固定及各点与 $x,z$ 的分离。又[带荷乘积下界](../../../ising-to-o-n/work/infrared/charged.md#条件下界)给 $K_{ta}K_{at}\ge G_D(t,a)^2\gtrsim g_R^2$，从而 $K_{ta}\gtrsim g_R$。用 (5) 从 $x$ 到 $a$，右侧和至多 $C |E_z|^2 b_R g_R^2$，故 $K_{xa}\gtrsim b_R$。现已对上述全部 $z$ 有 $H_D(x;z,a)\gtrsim g_R b_R$。再取 $P=x-a$，以这些 $z$ 为中间集，将另一腿同样移至任一满足分离要求的终点。上界用全格，得 (1)。

## 中面

为证 (2)，先延长时间区间到 $[-4R,4R]$。零场时在两枚边长约 $R/10$、时间分别约 $2R,3R$ 的外部立方块上加同向场 $a_R^{-1}(f+f')$，$f,f'$ 各为均匀概率。普通 Wick 及 $X_R\lesssim R^3g_R$ 给配分比常数上界。二荷分子只保留每块各出一根反号腿的正项，由 (1) 至少得 $c g_R b_R/a_R^2$。最后将时间 $\pm(R+1)$ 两整层全钉，Ginibre 使该矩只增，而柱内恰取所需有限律。这给 (2)。

在全格距假设下 $m_x=\langle X_x\rangle_h$ 在半径 $3R$ 的中面上满足 $w/3\le m_x\le w$，且 $w\asymp a_s$，$s\to\infty$，见[同面一臂](same.md#中面的一臂单位)。增边到同端无限薄层，由[层内上界](same.md#在同一张平面上点裂)得全中面 $U_x\lesssim w^2 b_s/g_s\lesssim b_s$。

固定半径 $2R$ 内的 $x$，在距它约 $3s$ 的同面方块 $E_0$ 上，$|E_0|\asymp s^2$。对其中的 $y$，由[带荷乘积下界](../../../ising-to-o-n/work/infrared/charged.md#条件下界)在共同场端 $\star$ 取 $q=x-\star,\ p=y-\star$，得
$$
      M_{xy}G_h(x,y)\ge m_x^2m_y^2,\qquad
              M_{xy}=\langle z_x z_y\rangle_h .
$$
故 $M_{xy}\gtrsim w^2$，因为 $G_h(x,y)\le G(x-y)+m_xm_y\lesssim g_s\asymp w^2$。此处无需把两点放远到撤场二点小于磁化乘积。

对相距至少 $\delta s$ 的 $y,z\in E_0$，(1) 可用在 $x+Q_{10s}$ 内，故 $H_h(x;y,z)\gtrsim_\delta g_s b_s$。记 $V_y=C_h(2x-y-\star)$。同号三角给
$$
          m_x H_h(x;y,z)\le V_y G_h(x,z)+V_z G_h(x,y).
$$
固定小 $\delta$，筛出 $|E|\gtrsim s^2$ 枚 $V_y\gtrsim w b_s$ 的点。按[同面点裂](same.md#在同一张平面上点裂)在背景 $\star-x$ 取访问权 $1/V_y$ 得
$$
   \left(\sum_E M_{xy}\right)^2
      \le 4U_x\sum_{y,z\in E} M_{xy}\frac{C_h(\star+y-x-z)}{V_y}
      \lesssim U_x \frac{|E|g_s}{b_s} \sum_E M_{xy}.
$$
末步只用普通 Wick 与 $\sum_{z\in E}G(y-z)\lesssim |E|g_s$。代入 $M_{xy}\gtrsim w^2$ 即得 (3)。
