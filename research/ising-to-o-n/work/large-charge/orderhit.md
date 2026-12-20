# 一条开链的有序二访排除自由磁场的荷二快衰减支

在三维最近邻零场铁磁单位球面 $O(N)$ 模型，固定任意整数 $N\ge2$，取[周期磁化率端点](../continuity/endpoint.md) $\beta_*$ 的平移不变态。XY 也可取 $\beta_\chi$ 的全空间自由态。先对每组固定位置取热力学极限，再送尺度。令
$$
 z=s^1+\mathrm i s^2,\qquad
 G(x)=\langle z_x\bar z_0\rangle,\quad K(x)=\langle z_x^2\bar z_0^2\rangle,\qquad
 H_{uv}(x)=\langle z_x^2\bar z_u\bar z_v\rangle .
$$
记 $g(r)=G(re_1)$，$k(r)=K(re_1)$，距离取最大范数，$Q_R=[-R,R]^3\cap\mathbb Z^3$，$X_R=\sum_{Q_R}G$，$a_R=X_R/|Q_R|$。

**结论。** 若在全部二进尺度 $R$ 上
$$
 Z_R(f)=\frac1{R^3\sqrt{a_R}}\sum_u f(u/R)z_u
$$
的二、四点测试矩收敛到非退化圆对称复无质量高斯自由场的矩，协方差为 $c/|x-y|_2$，则
$$
 \boxed{\qquad k(r)=r^{-2+o(1)} .\qquad}                             \tag{1}
$$
特别地，对任意有限分量，
$$
 \boxed{\qquad
 \liminf_{r\to\infty}\frac{-\log k(r)}{2\log r}>1
 \quad\Longrightarrow\quad X_R=o(R^2),\qquad G(x)=o(|x|^{-1}).
 \qquad}                                                            \tag{2}
$$
后式用[端点的遍历态红外结论](../continuity/ergodic.md)与[非零重构](../continuity/endpoint.md)中正红外振幅给全列自由场的结论，以及 $G(x)\lesssim X_{|x|}/|x|^3$。

下面直接证明 (1)，无需[多层预测二分](mergepair.md)或其临界指数处的预测估计。关键是用同一条链在两个位置的访问次序表示反对称六点差。当荷二壳衰减很快时，两条链共同访问的点数可能很小，但一条链的访问总数仍有足够的尺度增长。用一次分格估计就能排除一访相对很小而有序二访仍然很大的情形。

## 单链的次序恒等式

先在任意有限零场自由铁磁图上计算，允许周期图。对四个互异点 $x,y,u,v$ 写
$$
 J_{uv}=\langle z_x^2\bar z_y^2 z_u\bar z_v\rangle ,
 \qquad F_{uv}=\langle z_x\bar z_y z_u\bar z_v\rangle .
$$
在[球面配对展开](universalwire.md)中，取 $u,v$ 各一枚第一色外腿，用真空配分归一，记测度为 $\mu_{uv}$，总质量 $\langle s_u^1s_v^1\rangle=G(u-v)/2$（有限图按两点读数理解）。每条编号边副本来自边指数的幂展开，每点 $d_w$ 对端头的每种配对权为
$$
 c_N(d_w)=\prod_{h=0}^{d_w-1}(N+2h)^{-1}.
$$
闭圈给 $N$，开链给两个端向量的双线性内积。按 $u$ 到 $v$ 遍历唯一的开链，记 $L_w$ 为它经过 $w$ 的接合数。定义
$$
 P_w=\frac{L_w}{N+2d_w}\le\frac12,\qquad
 P_{xy}=\frac{\#\{(i,j):i<j,\ \text{接合 }i,j\text{ 分别在 }x,y\}}
                  {(N+2d_x)(N+2d_y)}.
$$
则 $P_{xy}+P_{yx}=P_xP_y$，且
$$
 \boxed{\quad
 H_{uv}(x)=8\int P_x\,d\mu_{uv},\qquad
 J_{vu}-J_{uv}=32\int(P_{xy}-P_{yx})\,d\mu_{uv}.
 \quad}                                                            \tag{3}
$$

为证第一式，在 $x$ 切开一个接合，两端各接一根新的正腿，$u,v$ 改用负腿。球面权的比为 $1/(N+2d_x)$，两根新腿有两种指派。向量 $e_1\pm\mathrm i e_2$ 同号的双线性内积为零，异号为二，故外端配对贡献 $2^2$。反过来把 $x$ 的两根外腿去掉，原来连它们的两个端头接合，恰恢复一条带指定接合的开链。

在 $J_{vu}$ 中先除去 $u,v$ 互配的项，它们与 $J_{uv}$ 中对应项完全相同。余下外端配对必为 $u$ 到 $x$、$x$ 到 $y$、$y$ 到 $v$。把两个标记各接回一次就恢复了有序访问 $x,y$ 的链。两个标记各有两种指派，外端配对给 $2^3$，这给出 $32$。在 $J_{uv}$ 中次序相反，得第二式。这里始终保留所有边副本的编号，允许这条链多次经过两点。

还有一个不限阶的正上界。若 $x_1,\ldots,x_m$ 互异且避开 $u,v$，则
$$
 \int\prod_{i=1}^m P_{x_i}\,d\mu_{uv}
 \le \left\langle s_u^1s_v^{\alpha_m}\prod_{i=1}^m s_{x_i}^1s_{x_i}^2\right\rangle,
 \qquad \alpha_m=\begin{cases}1&m\text{ 偶},\\2&m\text{ 奇}.\end{cases}       \tag{4}
$$
沿链按实际访问次序把每个选中的接合切开一次。各段从颜色一开始交替赋色，在切口接一、二色新腿，未动闭圈仍自由求色。新权恰为原权乘各分母的倒数。像中把每个切口接回去即可恢复原图和被选接合。右边还容纳切口接回后落在闭圈上的图，其权非负。这是[单链多点插入](wirebubble.md)在保留球面分母时的形式。

## 允许荷二壳向内快速增大

令 $R=2^j,\ a=a_R,\ b=\sqrt{k(R)},\ w_i=2^{3i}k(2^i)$。先只取满足以下条件的尺度，
$$
 \frac{X_l}{X_R}\le C_0(l/R)^\rho\quad(1\le l\le R),\qquad
 w_i\le C_0 2^{\sigma(j-i)}w_j\quad(0\le i\le j),\qquad
 \rho=7/4,\quad \sigma=5/4.                                        \tag{5}
$$
常数允许依赖固定模型、$C_0$、固定的盒子和矩阶，一致于 $R$。以下用到的临界输入是[滑动红外与轴值和比较](tensorhardy.md)给出的
$$
 X_d/X_l\le C(d/l)^2\quad(1\le l\le d),\quad
 g(\lfloor d/4\rfloor)\le C X_d/d^3,\qquad X_d\le C d^2.
$$
由 (5)，在固定正倍率上 $g(tR)\asymp a,\ k(tR)\asymp b^2$，整数取整略。普通轴值下界先由 (5) 删掉足够小的内盒，得到某固定小倍率的下界。再由轴向对数凸、半径折半处的上界向外推。荷二用 $k(R/2)\le Ck(R)$ 同样外推。

具体地，采用[荷二张量矩 (2)](tensorhardy.md)的逐腿界。任意固定阶的普通端与双荷端混合矩，绝对值至多为各自距离权的乘积乘固定常数，距离 $d$ 为最近其他端的距离截在 $[1,R]$。这也适用于 (4)，因为 $s^1s^2=(z^2-\bar z^2)/(4\mathrm i)$。每个普通端可付 $D(d)$，每个双荷端付 $J(d)$，其中
$$
 \begin{aligned}
 D(d)&=\sqrt{g(\lfloor d/4\rfloor)}\le C\sqrt a (R/d)^{(3-\rho)/2},\\
 J(d)&=\frac{D(d)}{X_d}
       \sum_{h=0}^d (1+h)^2\sqrt{g(h)k(\lfloor h/64\rfloor)}
       \le C b (R/d)^\lambda,\qquad
 \lambda=\frac32+\frac{\sigma}{\rho}=\frac{31}{14}.                 \tag{6}
 \end{aligned}
$$
在此不用该文关于四阶预测的附加条件 $\sigma<\rho/4$。核实第二行，半径 $l$ 的二进壳对和式贡献至多 $C\sqrt{X_l w_j}(R/l)^{\sigma/2}$，首壳用 $k(1)>0$。由
$X_l/X_d\le C\min\{1,(l/R)^\rho(R/d)^2\}$，在 $R(d/R)^{2/\rho}$ 两侧作几何求和，得到总和至多 $C\sqrt{X_d w_j}(R/d)^{\sigma/\rho}$。这一步只用 $0<\sigma<\rho$。由 $D(d)^2\le C X_d/d^3$ 得 (6)。

## 从小的一访到小的二访

取四个两两距离至少 $c_*R$ 的立方盒 $D_x,D_y,D_u,D_v\subset Q_R$，每盒边长与 $R$ 可比。上横线表示各标签在对应盒内独立均匀平均。在有限体积记
$$
 \mathcal E[\cdot]=\frac1a\,\overline{\int [\cdot]\,d\mu_{uv}},
 \quad A=D_x\cup D_y,\quad T_D=\sum_{p\in D\cap A}P_p,\quad
 T=T_A,\quad B=R^3 b .
$$
这里只对 $u,v$ 平均。令 $M=\lim_{\rm vol}\mathcal E T$，由 (3)、(6) 有 $M\le CB$。证明
$$
 \boxed{\quad \limsup_{\rm vol}\mathcal E T^2
       \le C B^2(M/B)^{1-\theta},\qquad \theta=1/7.\quad}            \tag{7}
$$
这一步不要求开链本身已有无限体积极限。

令 $m=8,\ \theta=1/(m-1),\ \eta=3-\lambda=11/14$，则 $m\eta>3$。用整数 $L\ge2$ 作嵌套分格，每个边长 $r=L^h\le R$ 的半开立方格 $D$ 分成边长 $l=r/L$ 的子格。令 $U_D$ 为 $D\cap A$ 内两两距离至少 $l$ 的有序 $m$ 元组的 $\prod P_{x_i}$ 之和。逐图有
$$
 T_D^2\le 54m^2\sum_{D'\subset D}T_{D'}^2
                       +2^\theta T_D^{1-\theta} U_D^\theta ,
$$
和只遍历直接子格。若 $T_D>0$，按 $P_p/T_D$ 独立抽 $m$ 点。有一对距离小于 $l$ 的概率至多 $27m^2\sum T_{D'}^2/T_D^2$，因为每格连同邻格至多 $27$ 格，两个质量的乘积至多为平方的平均。若此概率大于一半，用第一项即可。否则 $T_D^m\le 2 U_D$，用第二项。

由 (4)、(6)，各普通端付 $C\sqrt a$，每标记付 $Cb(R/l)^\lambda$。故
$$
 \limsup_{\rm vol}\sum_D\mathcal E U_D
 \le C_L (R/r)^3 [r^3 b (R/r)^\lambda]^m
 = C_L B^m (r/R)^{m\eta-3}.
$$
记 $F(r)=\limsup_{\rm vol}\sum_D\mathcal E T_D^2$。一起对图和格子用 Hölder，令 $\xi=(m\eta-3)\theta>0$，则
$$
 F(r)\le54m^2 F(r/L)+C_L M^{1-\theta} B^{1+\theta}(r/R)^\xi .
$$
在 $r=1$ 有 $F(1)\le M$。由 (5) 对 $i=0$ 的估计，$B\ge c R^{(3-\sigma)/2}$，而 $(3-\sigma)/2>\xi$。结合 $M\le CB$，得 $F(1)\le C M^{1-\theta} B^{1+\theta} R^{-\xi}$。选定 $L$ 使 $54m^2 L^{-\xi}\le1/2$，迭代至不超过 $R$ 的最大 $L$ 幂，至多 $O_L(1)$ 格覆盖 $A$，再用 Cauchy–Schwarz 得 (7)。

## 一个局部的四点判据

取[反对称磁腿](oddchannel.md)的四盒，分别以
$$
 \tfrac34 R e_1,\qquad -\tfrac34 R e_1,\qquad
 (\tfrac34-\epsilon)R e_1,\qquad \tfrac14 R e_1
$$
为中心，半径 $\delta R$，中心半径取整。写
$G_{xy}=G(x-y),\ K_{xy}=K(x-y),\ W_{uv}=G_{xy}G_{uv}+G_{xv}G_{uy}$。
记 $h_R$ 为从四盒中任选三个不同盒、指定一个双荷端和两个普通端，求相应 $H$ 的盒平均除以 $ab$ 后取最大值。存在固定 $0<\delta<\epsilon/20<1/160$ 及 $c>0$，使满足 (5) 的充分大尺度均有
$$
 \boxed{\qquad
 \frac{|\overline{F_{vu}-F_{uv}-W_{vu}+W_{uv}}|}{a^2}
       + h_R \ge c .\qquad}                                        \tag{8}
$$

确实，由[四盒比较 (4)–(5)](oddchannel.md)可选上述盒使
$$
 G_{xy}\asymp a,\qquad K_{xy}\asymp b^2,\qquad W_{vu}-W_{uv}\ge c_1 a^2.
$$
这里回顾所用条件。由滑动红外 $X_{hR}\ge c h^2 X_R$，再由 (5) 删去 $2\epsilon R$ 的内盒，可使 $g(2\epsilon R)\ge c'a/h$，$h$ 预先取很小。另三个配对因子均在固定倍率。对两种轴值，沿坐标轴和两条面对角方向作正转移，$m\asymp R$ 步后单步差由 $\sup_{0\le t\le1}t^m(1-t)\le C/m$ 控制，故固定倍率处向周围 $\delta R$ 点的变化至多为 $C_\epsilon\delta$ 乘对应尺度量。只用 (5) 在固定倍率的比较。进一步缩小 $\delta$ 可使 $K_{xy}/G_{xy}$ 与其中心值 $q_0\asymp b^2/a$ 的相对误差任意小。

由 (6)，在指定盒中 $F_{uv}\le C_\epsilon a^2,\ J_{uv}\le C_\epsilon ab^2$，且 $H\le C_\epsilon ab$。诸矩非负。由[带背景六点比较 (2)](labelexchange.md)，
$$
 |\sqrt{G_{xy}J_{uv}}-\sqrt{K_{xy}F_{uv}}|
       \le\sqrt{H_{yv}(x)H_{xu}(y)} .
$$
乘回两根号的和再除以 $G_{xy}$，平均并用 Cauchy–Schwarz，得
$$
 \overline{|J_{uv}-(K_{xy}/G_{xy})F_{uv}|}\le C ab^2 h_R.
$$
对 $vu$ 同样成立。先固定 $\delta$ 使把两个比值换成 $q_0$ 的总误差小于 $q_0 c_1 a^2/4$。若 (8) 第一项小于 $c_1/4$，便得
$$
 \overline{J_{vu}-J_{uv}}\ge ab^2(c_2-C h_R).
$$
另一方面，(3) 给 $M\le C B h_R$，再用 (3)、(7) 得
$$
 \overline{|J_{vu}-J_{uv}|}
 \le \frac{32 a}{|D_x||D_y|}\limsup_{\rm vol}\mathcal E T^2
 \le C ab^2 h_R^{1-\theta}.
$$
两式合并即证 (8)。这一判据到此没有假定任何极限场。

## 局部排除自由场

现取满足 (5) 的一列 $j\to\infty$，附加
$$
 w_{j+l}\le C_0 2^{\tau l}w_j\quad(0\le l\le L_j),\qquad
 0<\tau<1,\qquad L_j\longrightarrow\infty .                         \tag{9}
$$
断言沿该列不可能有文首的二、四点自由场矩收敛。否则由矩收敛，(8) 第一项趋零。可用光滑权逼近分离盒指示函数，因为 (6) 在稍放大的分离盒内有一致的相应上界。下面说明 $h_R$ 也趋零。

沿用[穿孔空间的调和极限论证](tensorgap.md#两个普通变量的调和极限)，列出所需细节。令
$$
 T_R(u,v)=H_{\lfloor Ru\rfloor,\lfloor Rv\rfloor}(0)/(ab),
 \qquad (u,v)\in(\mathbb R^3\setminus\{0\})^2 .
$$
这些函数非负且在紧集上一致有界，包括 $u=v$。在[轴点链 (8)](tensorhardy.md)中取小于两距离的固定小倍率 $r\asymp R$，其证明只需 $g(r/16)\le Cg(r)$，且 $k(\lfloor r/64\rfloor)\le Cb^2$，均由 (5) 保证。

任取局部弱星极限 $T$。对任意 $u,v\ne0$，取带符号的第一坐标使 $u_1=|u|_\infty$，令 $f,h$ 分别支在两点足够小的邻域。证明
$$
 b^{-1}\langle\bar z_0^2 Z_R(\Delta f) Z_R(h)\rangle\longrightarrow0 .
$$

* 若 $v_1\ge u_1/2$，在 $Ru_1/4$ 附近的整面反射，双荷的反射范数为 $O(b)$。另外两根普通腿乘积的反射平方范数趋零，因为极限 Wick 配对都跨面，含 $\Delta f$ 的协方差作用在调和核上。
* 若 $v_1<u_1/2$，在 $3Ru_1/4$ 附近的整面反射，隔开的 $Z_R(\Delta f)$ 反射范数趋零。另一侧每个 $\bar z_0^2 z_p$ 的反射平方范数由 (6) 至多为 $C b^2a$，四个点两两分离。故 $\bar z_0^2 Z_R(h)$ 反射范数为 $O(b)$。

两种情形都用反射 Cauchy–Schwarz。移动镜面取整误差由普通二点局部总量及[固定阶普通配对上界](labelexchange.md)控制。由紧集一致界，格点测试可换成对 $T_R$ 的积分。交换两变量同理，故 $T$ 分别调和，有光滑代表元。三维穿孔空间上非负调和函数只有 $A+B/|u|_2$，$A,B\ge0$，因为球平均有此形式，非零阶球谐系数受球平均常数倍控制，在零点与无穷远两端只能都消失。先后应用于两变量，得
$$
 T=c_{00}+c_{10}/|u|_2+c_{01}/|v|_2+c_{11}/(|u|_2 |v|_2)
$$
且各系数非负，分别通过送半径至无穷和乘半径送至零可见。

固定 $t\ge8$，令 $u,v$ 均在 $te_1$ 周围半径 $t/8$ 内。在 $tR/2$ 附近反射，用普通四腿配对上界和 (9)，
$$
 T_R(u,v)\le C\,\frac{\sqrt{k(\lfloor tR/2\rfloor)}}b
                 \frac{g(\lfloor tR/2\rfloor)}a
 \le C' t^{-(3-\tau)/2-1}.
$$
普通端用滑动红外。常数与 $t$ 无关，先对固定 $t$ 取弱星极限，再令 $t\to\infty$。右边为 $o(t^{-2})$，故 $T=0$。把任一分离三盒平均平移到双荷在零，两个位移均在固定紧环带内，每对位移至多有 $C R^3$ 个平移。由非负性得 $h_R\to0$，与 (8) 矛盾。

## 无穷多个纪录必然存在

最后假设文首的全二进列矩收敛。由普通二点收敛，固定 $t>0$ 有 $X_{\lfloor tR\rfloor}/X_R\to t^2$。具体地，位移测度 $X_R^{-1}\sum_pG(p)\delta_{p/R}$ 在紧集总量一致有界，两个测试的互相关识别其任一聚点为 $|u|_2^{-1}du$ 的常数倍，单位盒质量为一且盒边界无极限质量。见[二点位移测度](tensorgap.md#从局部命题到二分)。所以逐层相乘给 (5) 第一式，常数独立于尺度。

还需要
$$
                         k(r)\ge c r^{-4}.                           \tag{10}
$$
取从 $0$ 到 $Re_1$ 的单链，每条至少经过 $R/4-O(1)$ 个不同的半径在 $[R/4,R/2]$ 的点。这在边长大于 $4R$ 的周期盒上也成立。由[不带权的一访公式 (1)](universalwire.md)，每点的访问质量为 $(N+2)H_{0,Re_1}(x)/4$，对 $N=2$ 仍成立。先取热力学极限，链总质量为 $g(R)/2\asymp a$。上面用过的[轴点链 (8)](tensorhardy.md)此处取中间距离 $\lfloor R/16\rfloor$，只用普通轴值固定倍率可比，因而每项至多为 $C a\sqrt{k(\lfloor c_*'R\rfloor)}$，$c_*'>0$ 固定。这一步不使用 (5) 第二式。求和得 $Ra\le CR^3 a\sqrt{k(\lfloor c_*'R\rfloor)}$。由单调性补齐二进半径之间的空隙，证得 (10)。

于是 $2^{\sigma j}w_j\ge c 2^{j/4}$，必有任意大的历史纪录 $j$，这些尺度自动满足 (5) 第二式。任取 $0<\tau<1$。由刚证的局部排除，存在固定整数 $L,j_0$，每个 $j\ge j_0$ 的纪录后都有一个 $1\le l\le L$ 使
$$
                         w_{j+l}>2^{\tau l}w_j .
$$
否则可取越来越大的纪录和趋于无穷的向外窗口满足 (9)。取第一个这样的 $l$，则 $j+l$ 又是纪录，因为中间各项至多按 $2^{\tau l'}$ 增长。以至多 $L$ 的步长迭代，由 $w_{i+1}\le 8w_i$ 从每段右端回推，得 $w_i\ge c_\tau 2^{\tau i}$ 对所有充分大的 $i$ 成立。上界 $k(r)\le 4g(r)^2\le C/r^2$ 由[普通四标签式](labelexchange.md)和临界红外给出。令 $\tau\uparrow1$ 并用轴向单调性补齐中间半径，得到 (1)。

这消去了[多层预测二分](mergepair.md)中的整个 $r^{-4+o(1)}$ 分支，包括[临界尾估计](criticaltail.md)尚允许的无界慢变因子。留下的 $r^{-2+o(1)}$ 分支与自由场的 Wick 平方相容。这里未排除该分支，也未排除协方差不调和的广义高斯极限。特别地，这还不能推出临界刚度的一致上界。
