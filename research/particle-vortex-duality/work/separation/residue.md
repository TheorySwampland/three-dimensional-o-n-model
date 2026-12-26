# 一枚任意远层与真二荷给出的质量微分界

**研究推导，待复核。** 三维最近邻零场自由 XY，$0<\beta<\beta_\chi$，记
$$
    G(x)=C(x-o),\quad K(x)=C(2x-2o),\quad
    X(R)=\sum_{Q_R}G,\quad Y(R)=\sum_{Q_R}K,\quad
    \Gamma(R)=\sqrt{R^3Y(R)}.
$$
$C$ 为整数磁角色矩，$o$ 为原点，以上量都用**当温**自由态。长度用最大范数。记 $\Pi_n$ 为首坐标等于 $n$ 的格平面，$H_n=\sum_{\Pi_n}G$，用[磁质量反演](../mass/inversion.md)的 $m=m_{\rm ax}(\beta)$ 与 $a=\lim_{n\to\infty}e^{mn}H_n\ge1$。固定 $3/2<\rho<3$，定义
$$
     b(l)=\sqrt{K(le_1)},\qquad
     b_*(R)=\max_{0\le l\le R}((1\vee l)/R)^\rho b(l).
$$

## 结论

给定 $A<\infty$，在 $mR\le A$ 的所有整数 $R\ge1$ 一致有
$$
     \boxed{\quad
       \limsup_{k,l\to\infty}
          \frac{\sum_{u\in\Pi_{-k},v\in\Pi_l} C(2o-u-v)}
                           {H_k H_l}
              \lesssim_{A,\rho} \frac{R^3 b_*(R)}{X(R)} .
     \quad}                                                         \tag{1}
$$
因此在此范围，几乎每个逆温有
$$
     \boxed{\quad
       0<-\frac{m'(\beta)}{a(\beta)}
              \lesssim_{A,\rho} \frac{R^3 b_*(R)}{X(R)}
              \lesssim_\rho \frac{\Gamma(R)}{X(R)} .
     \quad}                                                         \tag{2}
$$
这里没有柱界、全格距收敛、热变化可见或临界纪录前提。$b_*(R)$ 可换成临界上盖，分母仍用当温量。$c\le mR\le A$ 时另有
$$
          -m'(\beta)\lesssim_{c,A,\rho} R^2 b_*(R)
                       \lesssim \sqrt{R\,Y(R)} .                    \tag{3}
$$
核心是[一个远端与多个标记](../../../ising-to-o-n/work/large-charge/onefar.md)及[实际远端的一次平均](../../../ising-to-o-n/work/xy-cft/arm/weak.md)。用**真实远层**取代远处一个点后，在层原子的极限方向工作，局部辅助偶极只用当温的短距离相对比较。这样无需所有小尺度二点倍增，且去掉了[最后离盒](../mass/plane.md#在最后一次离盒处切开)所需的格距幂损失。对照[原有层导数](../mass/warm.md#层谱原子和定温宽度)，(2) 直接保留了二荷单位与原子权的乘积。

## 先送一枚远层

写 $H_{ij}(x)=C(2x-i-j)$，下标为两个位置时表示三点。对于有限整数荷表 $P$，总荷一，定义
$$
      L(P)=\lim_{n\to\infty}
          \frac1{H_n}\sum_{u\in\Pi_n} C(P-u).
$$
这里每次都先固定逆温及原格尺度。极限存在，由[零横动量转移](../mass/patch.md#真实零横动量空间)的顶端投影。若 $P$ 不在时间零一层，就在其右留一层固定切口，用该侧的局部词作反射向量。对横向平移按大方片归一求和后取极限，范数有限由[各轴原格隙](../mass/threshold.md#谱的下限)，正转移的上界 $e^{-m}$ 不变。因此其与单点传播的配对除以 $e^{-mn}$ 有极限，$e^{mn}H_n\to a>0$。有
$$
       L(o)=1,\qquad L(\tau_z P)=e^{m z_1}L(P).
$$
令 $h(x)=L(2x-o)$，$W(r)=b_*(R)(R/(1\vee r))^\rho$。将证
$$
                     h(x)\lesssim_{A,\rho} W(|x|),\qquad |x|\le R .
                                                                    \tag{4}
$$
$h(0)=1$。先记 $Z$ 为一与上述范围内所有 $h(x)/W(|x|)$ 的最大值，固定 $R,\beta$ 时有限。下文求出不依赖它们的界。

## 只留一个特殊普通端

取整数 $p$ 充分大使 $p(3-\rho)>3$。令 $1\le r\le R$，$x_1,\ldots,x_p$ 在 $D_r=\{r/16\le|x|\le r/8\}$ 内，互距及到原点距离均至少 $l\ge1$。在这些点上放任意符号的双荷，在 $o$ 放一枚普通腿，总荷一，记整表为 $P$。则
$$
                              L(P)\le C_{p,A,\rho}\, W(l)^p Z .     \tag{5}
$$
为了不要求当温二点在全部小尺度有历史下界，说明[辅助偶极递推 (4)](../../../ising-to-o-n/work/large-charge/onefar.md#固定倍率和多标记比较)各费用的取法。

令 $g(j)=G(je_1)$。在 $l$ 足够大时，所有双荷用同一长度 $d=\lfloor c_p l\rfloor$ 的辅助腿，$v_i=x_i+de_1$，$B=b(\lfloor d/8\rfloor)$，$U=g(d)$。只用到
$$
      U\ge C_*(p+2)^4 g(\lfloor l/2\rfloor),\qquad
      B\lesssim_{p,\rho} W(l).
$$
前者是[逐点单向比较 (6)](../../../ising-to-o-n/work/continuity/prediction.md#逐点的尺度比较)，适用于当温图，先选足够大 $C_*$ 再选足够小 $c_p$。后者是 $W$ 的定义。不需 $U$ 在其它固定倍率反向可比。

* 任意一组不同中心的正反短偶极乘积期望至少为 $U^j/2$，$j$ 为该组数目，由[分开偶极 (5)](../../../ising-to-o-n/work/large-charge/hardycharge.md#交换及其基本估计)。两枚异号双荷各带一根反号辅助腿时，矩上界为 $C_p W(l)^2 U$，用[六腿 (2)](../../../ising-to-o-n/work/large-charge/pointmirror.md#两个方向的六点交换)。普通异号近腿的二点至多 $U$，因为同处的普通腿一律同号。单枚剩余双荷及两枚反号普通伙伴至多 $C_p W(l) U$，由同文[逐腿反射 (1)](../../../ising-to-o-n/work/large-charge/pointmirror.md#反射和链)，辅助点可在内。
* 在 $C(P-u)$ 上递推，$u\in\Pi_n$。只要普通腿 $u$ 落入一枚终项，这项其余标签都在 $Q_{r/4}$。普通配对后含 $u$ 的二点在层和除以 $H_n$ 后至多 $e^A$。若由一枚双荷同时抽出它与近腿 $v$，则含 $u$ 的三点对应 $e^{m v_1} h(x_i-v)$，至多 $C_{p,A,\rho} W(l)Z$，因为 $d\le |x_i-v|\le R$。
* 因此可给双荷取权 $W(l)$，每根近普通腿取权 $\sqrt U$，特殊远腿在层和取限后取权 $Z/\sqrt U$，外乘固定常数。具体递推对正双荷 $i$ 用 $Q=x_i-v_i+\sum_{j:\,\text{负双荷}}(v_j-x_j)$，从 $x_i$ 出发交换，一份少掉至少一枚双荷，另一份至多两枚双荷且有辅助腿。两枚带辅助的异号双荷另有普通腿时，先只用这两枚的辅助偶极作背景，输出要么已是上面的六腿与普通配对，要么各有至多一个双荷。新增的每对普通腿由分母 $U$ 抵消。特殊远腿在每个乘积项恰有一枚，故只在线性求和时付一次 $Z$。可先在固定 $u$ 展开到终项才对层求和，交换方向需共轭时取原来整表的共轭。这个计数与所引[单远端的证明](../../../ising-to-o-n/work/large-charge/onefar.md#固定倍率和多标记比较)相同。
* 有界 $l$ 时 $W(l)\ge (1\vee l)^{-\rho}$，普通 Wick 保留一个含 $u$ 的实际二点即可。

首个普通端 $o$ 的 $\sqrt U$ 抵消特殊普通端的分母，证得 (5)。

## 真实层上的一次时间积分

用[普通桥与时间标记](../../../ising-to-o-n/work/xy-cft/winding/mass.md#沿圈的颜色)，将从 $o$ 到 $\Pi_n$ 的普通桥求和，除以 $H_n$ 得概率 $\mathbb P_n$，$T_x$ 为单桥在 $x$ 的实际时间，$0\le T_x\le1$。则
$$
                  \lim_{n\to\infty}\mathbb E_n T_x=h(x)/2.
$$
对于上节的 $p$ 个位置，有
$$
          \limsup_{n\to\infty}\mathbb E_n\prod_{i=1}^p T_{x_i}
                       \le C_{p,A,\rho} W(l)^p Z .
$$
确实按[平面标记的时间上盖](../mass/plane.md#有限盒中的平面时间矩)，用 $\cos 2\theta$ 和两端第一色读数，多出的项非负，展开得到 (5) 的有限和。固定层先把有限图送到全格再求和，正项均由当温全格普通配对保留一枚可和的层端核。没有把 $n$ 与格距同时送极限。

在整个 $D_r$ 内分格即可得
$$
              \limsup_n\mathbb E_n
                     \left(\sum_{x\in D_r}T_x\right)^p
                           \le C_{p,A,\rho} (r^3 W(r))^p Z .         \tag{6}
$$
具体在边长 $s\le r$ 的子格内按 $T_x$ 占比取 $p$ 点，若互距至少 $s/N$ 及距原点至少 $s/N$ 的概率不低于一半，用上节估计，$N>32$ 足够大。否则某个直接子格至少占总量的固定正比例，因过近的一对必在相邻子格内，$D_r$ 已离原点 $r/16$。按[分格 (5)](../../../ising-to-o-n/work/large-charge/onefar.md#访问的高矩)求和递推，归一后系数至多 $C_p N^{3-p(3-\rho)}<1/2$。取整可先用边长为 $N$ 的幂的格块，最高一级用有限多个此类块覆盖。底层用 $W(1)\ge1$。故 $r^{-3}\sum_{D_r}h\lesssim W(r) Z^{1/p}$。

固定 $|x|=r$，对每个 $z\in D_r$ 取 $y=x-z$。在[同号三角式 (3)](../../../ising-to-o-n/work/large-charge/collisionlimit.md#两条格点比较)中有
$$
       H_{ou}(x)G(z)\le H_{oy}(x)G(x-u)+H_{yu}(x)G(x).
$$
第一项的三点至多 $C W(r)\sqrt{G(z)G(x)}$，而 $G(z)\ge G(x)$，因 $|z|_1\le r$。对 $u$ 作层和，除以 $H_nG(z)$，取极限再平均 $z$，得到
$$
                  h(x)\lesssim_{A,\rho} W(r)(1+Z^{1/p}).
$$
小 $r$ 时普通 Wick 直接给出同一界。于是 $Z$ 一致有界，证明 (4)。

## 第二枚远层与质量微分

由平移及 (4) 有
$$
   \lim_{n\to\pm\infty}\frac1{H_n}
       \sum_{z\in Q_R,u\in\Pi_n} H_{zu}(o)
                   \lesssim_{A,\rho}\sum_{z\in Q_R} W(|z|)
                   \lesssim_\rho R^3 b_*(R).
$$
负方向只用镜像。再对两个远端 $u,v$ 用同号三角式
$$
               H_{uv}(o) G(z)
                  \le H_{zu}(o)G(v)+H_{zv}(o)G(u) .
$$
对 $z\in Q_R$ 及两个端层求和，就得到 (1)。这里分母恰是当温普通盒和，允许 $G(Re_1)$ 比盒平均小。

最后，[层导数 (4)](../mass/inversion.md#温度导数的两侧)中的邻键双腿可按[局部移荷](../mass/plane.md#两个任意远端)换回 $2o$，常数在 $mR\le A$ 时一致，因为此处 $\beta$ 有正下界。沿用[先积分再取指数率](../mass/inversion.md#先积分再取指数率)，深处每一层用 (1)，两头和端层以外用原来的普通配对，得到 (2)。具体可先在紧逆温区间作积分，每个 $\beta$ 的上极限用深处层的 Cesàro 平均控制，积分与上极限按原来的有界上盖处理。固定 $R$ 再作微分，全部整数 $R$ 只需去掉同一个零测集。$b_*^2\lesssim_\rho R^{-3}Y(R)$ 由位置比较 $l^3 b(l)^2\lesssim Y(l)$ 和 $2\rho>3$ 得出。$mR\ge c>0$ 时由整层尾 $\chi\lesssim_c X(R)$，再用 $a\le\chi\tanh(m/2)$，即得 (3)。
