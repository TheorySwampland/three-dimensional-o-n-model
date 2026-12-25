# 在共同条件角图中把首达归约到普通二点平方的行和

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限整数 $N\ge3$。取[周期磁化率端点、选态与盒和](../decay/README.md#模型和量词)，沿用 $z=s^1+\mathrm i s^2$、$G(i,j)=\nu(z_i\bar z_j)$、$X_R$ 及 $x=\limsup\log_R X_R$。本页给出上增长过慢的一个必要条件。它用同一张 XY 角图上的独立桥，并用该图的实际停留拼合。全程不用[物理图异点混合导数界](../planes/amplitude.md#严格指数所剩的假设)，也不用 W。代价是必须在振幅平均前观察平方行和。尚未排除该必要条件。

## 正概率的大行和

在充分大偶周期图上抽第一平面的平方振幅 $a_i=|z_i|^2$，给定整张 $a$ 后记
$$
   g_a(k,y)=\langle z_k\bar z_y\rangle_{2,a}.
$$
这是带实际半径的零场条件 XY 二点。取充分大固定 $C$，$B=Q_{CR}$，用最大模距离和二进数 $1\le L\le 8CR$。置
$$
 \begin{aligned}
   M_R(a)&=\max_{k\in B,L}\ L\sum_{\substack{y\in B\\
                  L/4\le1+|k-y|\le4L}}g_a(k,y)^2,\\
   A_R(a)&=R^{-2}\sum_{\substack{k,y\in B\\ R/4\le|k-y|\le4CR}}
                       g_a(k,y)^2 .
 \end{aligned}
$$
显然 $A_R\lesssim M_R$，因为只需有限个与 $R$ 可比的档，且 $|B|=O(R^3)$。

设 $0<e<1$，$x<1+e$。沿[首达两窗所用的无穷多次二荷宽纪录](../response/bridge.md#假设和桥的质量)，对每个 $\zeta>0$，存在 $c_\zeta>0$ 使充分大的所选 $R$ 都满足
$$
 \boxed{\quad
 \liminf_{\rm vol}\Pr_a\left(
   A_R(a)\,M_R(a)\ge c_\zeta X_R R^{-e-\zeta}
                         \right)\ge c_\zeta .
       \quad}                                                        \tag{1}
$$
因 $X_R\gtrsim R$，特别以正概率 $M_R\gtrsim_\zeta R^{(1-e-\zeta)/2}$，提供最大值的距离档至少有 $L\gtrsim_\zeta R^{(1-e-\zeta)/8}$。这是 $g_a\le1$ 及每档点数界的直接推论。

例如，若想排除 $x\le1+\epsilon$，$0<\epsilon<1$，在该反设下只须沿上述纪录的一条子列证明 $M_R/R^\gamma$ 依概率有界，其中 $\gamma<(1-\epsilon)/2$，先固定 $R$ 送体积。这是一个充分条件，取 $e$ 略大于 $\epsilon$ 即得。对照之下，将行和定义中的 $g_a$ 直接换成 $G$，由 $G(k,y)\lesssim(1+|k-y|)^{e-2}$ 得至多 $C R^{2e}$，故 $e<1/5$ 时这样的替换会消去 (1) 所要求的振幅效应。

## 一张角图上从首达到平方

取上述几何的两端 $w,f$，分别在 $-Re_1,+Re_1$ 的小盒上取均匀概率权除以 $(X_R/R^3)^{1/2}$。记 $\mathcal C$ 为全路留在 $Q_{C_1R}$，$C_1$ 为[留盒质量有正底](../response/bridge.md#假设和桥的质量)的固定常数，取 $C>C_1+4$。使用[实际时间密度](../../traceaxis/active.md#普通链的绝对时间)的双实色规范，令
$$
   Z_a=\mu^a_{wf}(\mathcal C),\qquad
   b_y(a)=\mu^a_{wy}(\mathcal C,\ \text{末步首次到达高度 }y_1),
   \quad y\in\mathcal D=Q_{C_1R}\cap\{|y_1|\le R/4\}.
$$
$\mu^a$ 是该条件角图上的未归一普通桥。平方振幅几乎处处严格正。则逐张图有
$$
       R^2 Z_a^2
          \lesssim \left(\sum_{\mathcal D} b_y(a)^2\right)
                             \frac{R^2 A_R(a)}{X_R}.                  \tag{2}
$$

确实，在每个目标高度首次达到时停在落点 $y$，尚未付 $y$ 的停留。前缀裸测度包含截至入步的步权、已付的实际停留和余表配分比。此前缀的余表 $p$ 满足 $p_y=a_y$。在 $y$ 加一次长度在 $[a_y/4,a_y/2]$ 内的停留并结束，质量至少乘 $c a_y$，因为 XY 的配分没有额外径向幂，改变一颗星的有界作用至多付固定倍数。原继续段放开留盒限制，质量至多 $g_p(y,f)\le g_a(y,f)$，由 XY 余弦 Ginibre 及显式端腿。对高度求和即得
$$
                R Z_a\lesssim\sum_{\mathcal D} b_y(a)g_a(y,f)/a_y .
$$
对不同点 $k,y$ 有
$$
          g_a(k,y)/a_k\le\sum_{j\sim k}(J_{kj}/2)g_a(j,y).            \tag{3}
$$
这是沿一条有向边的展开。把作用写成 $\sum_{kj}J_{kj} z_k\bar z_j/2$，逐有向边展开，平衡表中为吸收 $z_k$ 至少有一枚 $z_j\bar z_k$。按这种副本总数乘权后删去一枚，在 $k$ 留下 $a_k$。同点则 $g_a(k,k)/a_k=1$。因 $f$ 与 $\mathcal D$ 有固定比例间隔，两小窗可取半径至多 $R/8$，故 (3) 和 $\sum_i f_i^2\lesssim1/X_R$ 给
$\sum_{\mathcal D}(g_a(y,f)/a_y)^2\lesssim R^2 A_R(a)/X_R$。再用 Cauchy 即得 (2)。

## 两条独立角桥在首次公共点以前

仍固定 $a$。取同终点 $y$ 的两条 $b_y(a)$ 路，按[首次公点的选法](../further/separation.md#在首次公共点前收取密度差)在两步列相同顶点的下标对中选下标和最小的一对，平局用固定次序。记公点 $k$，两前缀各读到入 $k$ 这一步但未付 $k$ 的停留。此前两条顶点列不交且都没有 $k$。允许一路直接从 $k$ 开始。设已读停留为 $T,U$。这两份前缀在同一余表下的密度除以各自在原图上读取的密度为
$$
   \frac{Z_2(a-T-U) Z_2(a)}
             {Z_2(a-T) Z_2(a-U)}\ge1,
$$
这里 $Z_2$ 是 XY 方向配分。确实其对数的异点二阶导数非负，求导给出邻边余弦的协方差非负和直接边的非负项，均由圆周 Ginibre。由于两前缀支撑不交，相同坐标的导数不会出现。

丢掉两续段上的所有约束，各付至多 $g_a(k,y)$。将第二段前缀反向，在 $k$ 补一次长在 $[a_k/4,a_k/2]$ 的停留，拼成一条 $\mathcal C$ 内的 $w\to w$ 路。若同时积分该停留内一枚时间标记，则质量至少乘 $c a_k^2$。给定标记可恢复两前缀，不需另数步列长度。放开标记以外的步列限制前，整条拼合路的最高层 $H$ 满足 $k_1\le H\le y_1$。故以 $I_t$ 表标记位置、$\ell$ 表总时长，
$$
 \sum_y b_y(a)^2
 \lesssim\int_{\mathcal C}d\mu^a_{ww}
       \int_0^\ell dt\sum_{\substack{y\in\mathcal D\\y_1\ge H}}
                       \left(\frac{g_a(I_t,y)}{a_{I_t}}\right)^2 .
                                                                    \tag{4}
$$
同点 $k=y$ 的零步续段也已计入。此处 $\mathcal C$ 只限制拼合路。

按 $L\le1+|I_t-y|<2L$ 分档，(3) 和有界度给内和每档至多 $C M_R(a)/L$，有界小档的同点项可另加常数。标记在最高层以下至多 $2L$ 层内。令
$$
     U_a=\int_{\mathcal C}d\mu^a_{ww}
             \max_h\int_0^\ell \mathbf1_{\{(I_t)_1=h\}}\,dt .
$$
对档求和得
$$
       \sum_y b_y(a)^2 \lesssim
             (1+M_R(a))\,\log(2R)\, U_a.                             \tag{5}
$$

## 撤去路径，只留下角核

由[含实际时间的两块卷积 (2)](../decay/color.md#在同一张角图读整条路)，$\mathbb E_a Z_a$ 就是原物理图的留盒桥质量，故有固定正底。又
$$
   \mathbb E_a Z_a^2
       \le \mathbb E_a[g_a(w,w)g_a(f,f)]
       \le \langle |z_w|^4\rangle^{1/2}
                  \langle |z_f|^4\rangle^{1/2}\lesssim1 .
$$
这里用条件 Jensen 及[同号负相关](../../reconnect/pin.md#钉点后的同号源)给出的四阶界。因此 $\Pr_a(Z_a\ge c)\ge c$。同一卷积把 $\mathbb E_a U_a$ 换成物理 $\mu_{ww}$ 的留盒层时间最大值积分，按[层时间高矩 (5)](../response/bridge.md#两条路在首次公共点以前)至多 $C_\zeta R^{e+\zeta/2}$。该时间高矩的证明适用于任何分量，见[奇数标记 (4)–(5)](../next/arrival.md#一用大阶时间标记控制依首达点选出的盒)，把分格改成二维，子片递推系数为 $C_n H_0^{-(n-1)e}$，固定大奇数 $n$ 后取足够大分格比 $H_0$ 即可。先取充分大的周期体积保证所用固定盒内的物理二点上界。

由 Markov，在一批概率有正底的 $a$ 上同时有 $Z_a\ge c$、$U_a\le C'_\zeta R^{e+\zeta/2}$。将 (2)、(5) 合并得
$$
         A_R(a)(1+M_R(a))\gtrsim_\zeta X_R R^{-e-\zeta}.
$$
先取 $\zeta<1-e$，因 $A_R\lesssim M_R$ 可消去加一，较大的 $\zeta$ 随之成立。这证完 (1)。

只把桥从物理图换成共同角图，已经足以在首达下界和拼合上界中同时去掉物理径向导数。尚缺的控制是条件核随振幅的涨落。普通二点的退火上界只控制 $\mathbb E_a g_a$，双角比较给 $\mathbb E_a g_a(k,y)^4\lesssim G(k,y)^2$，仍未给出与 (1) 冲突的平方行和上界。
