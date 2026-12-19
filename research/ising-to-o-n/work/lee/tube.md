# 横放窄柱与全尺度的电荷曲率下界

取三维最近邻铁磁单位圆自旋，$\beta=\beta_\chi$，零场。用横截面 $B_R=[-4R,4R]^2\cap\mathbb Z^2$ 的无限长自由柱，侧壁不加边。能量采用[原格点时间传递核](spectrum.md)，写
$$
 m(R)=E_1(R),\qquad d_j=E_j(R)-E_{j-1}(R),\qquad
 \gamma_j=E_{j+1}(R)+E_{j-1}(R)-2E_j(R),\qquad \gamma_0=2m(R).
$$
记 $L_R=\log(2R)$，$\log_+(x)=\max(0,\log x)$。以下常数只依赖临界模型。

## 结论

对每个正整数 $R$ 和 $q$，
$$
 \boxed{\displaystyle
 \gamma_q(R)\ge
 \exp\left\{-C q L_R
       \left[1+\log_+\left(\frac{R E_q(R)}{q L_R}\right)\right]\right\}.
 }                                                                    \tag{1}
$$
特别地，
$$
 \boxed{\displaystyle
 \gamma_q(R)\ge (2R)^{-Cq\log(2q)} .}                                    \tag{2}
$$
更精确地，若 $R E_p(R)\le A p L_R$，就有
$$
 \gamma_q(R)\ge (2R)^{-C_A q}\quad(1\le q\le p),\qquad
 E_{p+1}(R)\ge(p+1)m(R)+p(2R)^{-C_A}.                                 \tag{3}
$$
例如[整批电荷的上界](../large-charge/taper.md)中，在原耦合下的刚度纪录和相应荷窗可用 (3)。式 (1)–(2) 本身不要求刚度纪录，不要求相邻一荷能隙有固定比例的下降，不改横向边界条件。和[按一次能隙下降选尺度](../large-charge/packing.md)相比，(2) 取消了尺度的限制。这里的多项式仍然可能远小于 $1/R$，没有得到固定大荷所需的超线性系数。

核心是在一个中间宽度把越出估计与**同一宽度的长距离传播**一起使用。窄柱自由端距大柱角点只需略大于窄柱宽度，窄柱的轴却可以延伸到远得多的位置。这样在一个较长的尺度区间内只需支付一次多项式损失。

## 选取窄柱的宽度

以下以 $r$ 表示希望跨过的距离。取绝对常数 $C_0$ 充分大，置
$$
 \lambda=C_0\frac{\log(2r)}r .
$$
对一切充分大的整数 $r$，有最小的正整数 $s$ 使
$$
 m(s)\le\lambda,\qquad
 2\le s\le r/64,\qquad
 m(s-1)>\lambda.                                                       \tag{4}
$$
确实，[临界一荷上界](../large-charge/escape.md#一荷的下降与二荷的严格余量)给 $m(l)\le C\log(2l)/l$。直接证明只需把临界立方盒放在柱内，选距离为 $l$ 的端面上一点，其点积由临界盒判据至少为 $c/l^2$，又由一荷扇区范数至多为 $e^{-l m(l)}$。在 $l=\lfloor r/64\rfloor$ 用此界，最后用 $m(1)>0$ 即得 (4)。

在这根宽度 $8s+1$ 的柱上，将全部边的强度一起降低到某个 $0<\beta_*\le\beta_\chi$，使一荷能隙恰好为 $\lambda$。因为固定有限截面时传递核按算子范数连续，在零耦合趋于投影到常数的核，故一荷能隙从正耦合趋零时趋于无穷。连续性和 (4) 即够。另有统一正常数 $c_*>0$ 使 $\beta_*\ge c_*$。例如任一 $\beta\le1/6$ 的三维子图上，[逐步展开](../infrared/scale.md#首次越界与临界下界)每步总权至多 $3\beta\le1/2$，故一荷能隙至少 $\log 2$，而此处 $\lambda\to0$。选 $\beta_*$ 只用于建立原临界柱的真空点积下界，所有待证的扇区能量和矩阵元仍在原温度。

## 从自由端出发的一段长传播

在三维有限自由图
$$
 D=[0,5r]\times B_s
$$
上，存在 $a,b\in B_s$ 和 $r\le l\le 3r$，使
$$
 \boxed{\quad G_{D,\beta_\chi}((0,a),(l,b))\ge (2r)^{-C}. \quad}        \tag{5}
$$
这里 $G$ 均为零场点积。请注意第一点可以贴在自由端面上。$s$ 可远小于 $r$。

先在 $\beta_*$ 的无限柱上取一荷首投影。由[相邻电荷差线](line.md)在 $1,0$ 扇区的中层至少访问一处，有 $\sum_x a_1(x)^2\ge1$，其中 $a_1(x)=\langle\psi_1,z_x\psi_0\rangle$，$z_x=e^{i\omega_x}$，$\psi_j$ 是相应荷的单位首向量。为明确这里使用的末段，在时间 $\pm N$ 取端点 $u,v$，两份荷为 $1,0$，差方向只有一条开迹。反转中层点 $w$ 到右端的末段后，右半柱的两荷为 $0,1$，所以总衰减率不变。事实上由[任意背景的一访式](../switch/background.md)取零背景，中层点 $w$ 被访问的概率是 $G(u,w)G(w,v)/G(u,v)$，固定截面先送两端到无穷，其极限即 $a_1(w)^2$。因此这里没有对差为二的两荷只反转一条末段。于是存在 $b\in B_s$ 使
$$
 G_{\rm cyl}((0,b),(r,b))\ge |B_s|^{-1}e^{-\lambda r}.
$$
这里使用原时间核是正算子，谱中保留首项得到下界。

如[首投影的截柱](cylinder.md#将另一个柱的低能模放进自由盒)，现把两头截到时间 $-2r$ 和 $3r$。切断两面的边，每条边的代价至多 $C e^{-4\lambda r}$。确实，按[能量协方差](../embedding/energy.md)和[复 Wick 比较](../loop/overlap.md)插值，得到两个点积的乘积和，每段的时间长度至少为 $2r$。用 Ginibre 增边到当前温度的无限柱，每个因子至多为 $e^{-2\lambda r}$。可先在有限长柱实际删边，再把外端送到无穷。总损失至多 $C |B_s| e^{-4\lambda r}$。因 $|B_s|\le Cr^2$，$C_0$ 选得充分大时此项小于下界的一半。故在 $D'=[-2r,3r]\times B_s$，记 $u=(0,b),v=(r,b)$，有
$$
 G_{D',\beta_*}(u,v)\ge(2r)^{-C}.
$$

对该有限柱中从 $u$ 至 $v$ 的路用[最小坐标拆分 (2)](../large-charge/face.md#按一条路的最小坐标拆开)。记 $z$ 为第一次取全程最小时间坐标的点，$D'_z=[z_1,3r]\times B_s$，则
$$
 G_{D',\beta_*}(u,v)
 \le C\sum_{z\in D',\,z_1\le0}
              G_{D'_z,\beta_*}(u,z)G_{D'_z,\beta_*}(z,v).
$$
该拆分只用路径权在删去未用边后不减、在 $z$ 处取一条发出边切开、按前后两段求和。取全程最小值只用于事后分类。常数因 $\beta_*\ge c_*$ 可以统一。每项首因子至多一，项数至多 $C r^3$。因此某个 $z=(z_1,a)$ 的第二因子至少为 $(2r)^{-C'}$。平移使 $z$ 位于时间零，$v$ 的新位置为 $(l,b)$，其中 $l=r-z_1\in[r,3r]$。此柱长至多 $5r$，补入 $D$ 并把耦合恢复到 $\beta_\chi$，即得 (5)。

## 窄柱的横向放置

回到半径 $R$ 的无限自由柱。对 $x\in B_R$，记它与四个角点的最小最大模距离为
$$
 D(x)=\max\{4R-|x_1|,\,4R-|x_2|\}.
$$
此处 $x_1,x_2$ 是两个横向坐标。对 $r\le R/16$ 且 $r$ 充分大，采用 (4) 的 $s$，有
$$
 \boxed{\quad D(x)\ge 8(s-1)
 \quad\Longrightarrow\quad
 \exists\,x'\in B_R:\ D(x')\ge r,\quad
 G_{\rm cyl}((0,x),(0,x'))\ge(2r)^{-C}.\quad}                           \tag{6}
$$
若 $D(x)\ge r$，取 $x'=x$。否则交换两个横向坐标并反射，使到两条最近侧壁的深度为 $0\le d_1\le d_2<r$，其中 $d_2\ge8(s-1)$，正方向指向内侧。沿第二坐标向内至多走八步，使新深度至少为 $8s$；记所得位置为 $\tilde x$。

将 (5) 的第一坐标轴放在原柱的第一横向坐标方向，起点 $(0,a)$ 放在 $(0,\tilde x)$。将窄柱的两个截面方向分别放在原柱的第二横向及原时间方向。窄柱的一侧长为 $8s+1$，相对于 $a$ 的最大偏移至多 $8s$，不会越过第二坐标的任一侧壁。沿第一横向坐标深度最多变为 $d_1+5r\le6r$，同样在柱内。因此这是一张实际的子图。终点的第一横向坐标深度至少为 $r$，其横向位置记作 $x'$。由增边和时间坐标的同侧反射比较，将终点的原时间坐标压到零层，点积只增不减。最后用[零荷三角乘积](../infrared/charged.md)及前面至多八条单边的下界，即得 (6)。

由此每对满足 $D(x),D(y)\ge8(s-1)$ 的点，都有
$$
 G_{\rm cyl}((0,x),(0,y))
 \ge \exp\{-C L_R[1+\log(R/r)]\}.                                      \tag{7}
$$
实际上，两次使用 (6) 后，只需连接离角点至少 $r$ 的两点。用[单面估计](../large-charge/face.md)代价 $c r^{-4}$ 从每点进入距全部侧壁至少 $\lfloor r/8\rfloor$ 的内区，随后按[变半径的角区估计 (6)](../large-charge/packing.md#可变角区的代价)进行 $O(1+\log(R/r))$ 轮。每轮用有公共相接面的两自由盒把深度加倍，一个接面点对两盒中心各有至少 $c R^{-2}$ 的点积，乘积后与可能的一条额外单边合起来仍只付 $R$ 的固定逆幂。这里用同层或同一柱中的三角乘积即可。重要的是成本从 $r$ 而非从 $s$ 开始按二进尺度增加。

## 一步曲率比较

固定 $j\ge1$。先设有足够大的 $r\le R/16$，且
$$
 d_{j+1}\le \lambda/2.                                                 \tag{8}
$$
则
$$
 \boxed{\quad
 \min(1,\gamma_j)\ge
 e^{-C L_R [1+\log(R/r)]}\min(1,\gamma_{j-1}).
 \quad}                                                             \tag{9}
$$

以下详细说明[越出子区域的论证](../large-charge/escape.md)中角区半径的选取。写 $M=|B_R|$，
$$
 a_p(x)=\langle\psi_p,z_x\psi_{p-1}\rangle,\qquad
 W_x=a_j(x)+a_{j+1}(x),\qquad
 O_{xy}=\langle\psi_{j+1},z_xz_y\psi_{j-1}\rangle .
$$
在宽柱的同一层读取。[两个落点的平方和 (3)](../large-charge/landing.md)给 $O_{xy}\ge 1/M$ 的某对 $x,y$。此处的切换将**两条**右末段同时反转，右半柱的两荷由 $(j+1,j-1)$ 变为 $(j-1,j+1)$，两侧首值乘积均为 $\lambda_{j+1}\lambda_{j-1}$，边界投影系数同样完全抵消，见[单条与两条的区别](center.md#单条末段的边界系数)。由[首投影矩阵](../large-charge/lorentz.md)及[落点链 (5)](../large-charge/escape.md#从大值位置走出四角)，$O_{xy}\le W_xW_y$，且
$$
 \delta(x,y)=\sqrt{O_{xy}/(W_xW_y)}
 \quad\text{满足}\quad
 \delta(x,y)\le\delta(x,z)+\delta(z,y).
$$
特别地 $W_x,W_y\ge1/(2M)$，$\delta(x,y)\ge1/(2\sqrt M)$。

取 $\theta=c_1 M^{-2} R^{-2}$，固定 $c_1>0$ 充分小。从 $x$ 出发能在 $W\ge\theta$ 的点中沿最近邻路走到 $D\ge8(s-1)$ 的区域。否则该超水平集中含 $x$ 的连通分量 $U$ 全在一处角点的最大模半径 $8(s-1)$ 的邻域中，因为四处邻域互不相邻。它能平移嵌入 $B_{s-1}$，所以只保留 $U$ 内边的自由柱的一荷能隙有
$$
 m_U\ge m(s-1)>\lambda\ge2d_{j+1}\ge2d_j .
$$
这里用单柱二点随增边不减和[整数荷凸性](spectrum.md)。于是 $p=j,j+1$ 都有 $m_U-d_p\ge\lambda/2\ge c/R^2$。按[带荷的一步越出比较 (3)](../large-charge/escape.md#带荷的一步越出比较)，
$$
 a_p(x)\le C |U|\left(1+\frac1{m_U-d_p}\right)
                  \max_{z\in\partial^+U} a_p(z)\le C M R^2\theta .
$$
相加与 $W_x\ge1/(2M)$ 矛盾。对 $y$ 同样成立。可取两条路的长度各不超过 $M$。

将两条路的内端用一步连起来。由三角比较，链上至少有一步 $v,w$ 满足
$$
 \delta(v,w)\ge\frac1{2\sqrt M(2M+1)},\qquad
 O_{vw}\ge\frac{\theta^2}{4M(2M+1)^2}.
$$
每个最近邻步的点积有固定下界，唯一的长步可用 (7)，即使两端点相同这个下界也成立。由[落点乘积比较](../large-charge/landing.md#两个落点的平方和)
$$
 O_{vv}O_{ww}\ge G_{\rm cyl}((0,v),(0,w))^2 O_{vw}^2
$$
可取到某个 $z$ 使 $b_z=O_{zz}^2\ge\exp\{-C L_R[1+\log(R/r)]\}$。最后用[分隔取样 (5)](../large-charge/landing.md#分隔取样)，得到
$$
 \gamma_j\ge\frac{c b_z}{\log(1+16/b_z)}\min(1,\gamma_{j-1}).
$$
这就证明 (9)。只在固定有限截面及固定荷上用首投影，(9) 中的常数不依赖于实际的 $j$。

## 选择传播长度

令 $u_j=R d_{j+1}/L_R$。所有 $j\ge1$ 均有
$$
 \min(1,\gamma_j)\ge
 \exp\{-C L_R[1+\log_+(u_j)]\}\min(1,\gamma_{j-1}).                   \tag{10}
$$
事实上，当 $u_j\le\sqrt R$ 且 $R$ 充分大时，取
$$
 r=\left\lfloor \frac{R}{16\max(1,u_j)}\right\rfloor .
$$
这使 $r\ge c\sqrt R$，$\log(2r)\ge c L_R$，所以只要 (4) 中的 $C_0$ 足够大，(8) 成立。把 (9) 中的 $\log(R/r)$ 代回即得 (10)。当 $u_j>\sqrt R$ 时，直接用[无附加条件的落点下界](../large-charge/landing.md#临界几何)：同层任意两点的点积至少为 $e^{-C L_R^2}$，而且有 $O_{xy}\ge 1/M$ 的一对。故同一乘积比较和分隔取样给 (10)。同样的粗界处理有限个小 $R$，不需要对 $j$ 取有限集合。

因 $\gamma_0=2m(R)\ge c R^{-2}$，递推 (10) 得
$$
 \gamma_q\ge\exp\left\{-C L_R\sum_{j=1}^q[1+\log_+(u_j)]\right\}.
$$
若 $\gamma_q\ge L_R/R$，(1) 显然。否则
$$
 E_{q+1}=E_q+d_q+\gamma_q\le2E_q+L_R/R .
$$
由 $\log_+(x)\le\log(1+x)$ 及 Jensen，
$$
 \sum_{j=1}^q\log_+(u_j)
 \le q\log\left(1+\frac{R E_{q+1}}{q L_R}\right)
 \le C q\left[1+\log_+\left(\frac{R E_q}{q L_R}\right)\right].
$$
这证明 (1)。若 $R E_p\le A p L_R$，则凸性给 $E_q/q\le E_p/p$ 对 $q\le p$ 成立。用 (1) 并在
$E_{p+1}=(p+1)m(R)+\sum_{j=1}^p(p+1-j)\gamma_j$
中保留第一项曲率即得 (3)。

为得 (2)，先取 $q\le R$ 且 $R$ 足够大，在宽柱里平铺至少 $q$ 根半径 $l=\lfloor R/(4\sqrt q)\rfloor$ 的互不相交小柱。由[平铺的能量上界](../large-charge/packing.md#平铺控制边际能隙)及 (4) 前的一荷上界，
$$
 E_q(R)\le q m(l)\le C q^{3/2}L_R/R .
$$
代入 (1) 即可。当 $q>R$ 时，逐步使用前述无条件的 $e^{-C L_R^2}$ 因子即够，因 $L_R\le\log(2q)$。有限个小 $R$ 也由同一个估计覆盖。

从 (1) 到 (3) 未假定自由角点和内区的一般点积有多项式下界。几何上只为在 $W$ 超水平集中可到达的两个点寻找下界。若所选窄柱的一荷能隙降得很快，(4) 中的前一宽度仍能给出越出所需的间隙，后一宽度通过降低耦合保证传播与截柱同时可控。整个论证不要求窄柱的两个相邻能隙有任何双边比值。
