# 多维中性方向只检验一次径向收缩

**条件推导，待复核。** 取[尺度首出](../exit/crossing.md#状态和前提)的紧度量空间、序列 $Y_i$、聚点集 $K$、作用 $T$ 和不动聚点 $P$。使用该文的 (1)、(2)。特别是，在局部没有从 $P$ 出发的非平凡后向渐近轨道。此处不假设所有聚点不动。应用到三维自由 XY 的 $\beta_\chi$ 时，这些动力学输入及下面的峰处比较仍待证明。

[Huang 第 42–43 章](https://hexagonmath.org/2612.02399v2)在尺度访问中控制整个外导数，再构造一份势。[Ising II 的相对反对称差](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Analysis/Rigidity/Chain/WeakRelative.lean)允许任意有限秩。下面在横向漂移有有限阶主项时，直接在实际步上构造势。可有多维零集和多维横向。只测一个反对称差的收缩，允许它达到主阶，亦不要求解析坐标。

## 可直接检验的条件

在 $P$ 附近取有限实坐标 $x=(y,z)\in\mathbb R^d\oplus\mathbb R^m$，$x(P)=0$，$m\ge1$。只要求沿 $Y_i\to P$ 时 $x_i=x(Y_i)\to0$。可选光滑坐标展平候选的固定流形为 $z=0$，但无须预先知道其上每个点都出现。取 $k\ge2$ 为整数。令 $A(z)=(A_y(z),A_z(z))$ 为固定的 $k$ 次齐次多项式向量，$\alpha=A_y\,dy+A_z\,dz$ 采用欧氏配对，$E=(0,z)$。设
$$
 d_i=d(Y_i,Y_{i+1}),\qquad
 e_i=\max\left(q^i,\sup_{j\ge0}q^{|i-j|}d_j\right),\qquad 0<q<1.
$$
称 $d_i=e_i$ 的指标为峰。只对充分晚、趋向 $P$ 的峰要求以下各项，$v_i=x_{i+1}-x_i$。
$$
 \begin{aligned}
 &d_{i\pm1}\ge r d_i,\qquad q<r<1,\qquad
 c d_i\le |v_i|\le C d_i, \qquad |z_i|^k\le C d_i,\\
 &A(z_i)=v_i+o(d_i),\\
 &d\alpha_{x_i}(E_i,v_i)\le
        k|v_i|^2+|(v_i)_z|^2-c|v_i|^2 .
 \end{aligned}                                                        \tag{1}
$$
$c>0,C<\infty$ 可随基点固定。最后一行只有上界，不取绝对值。对所有足够晚的峰在一个足够小邻域上一致使用这些条件，等价地允许沿任一峰列趋向 $P$。若初始配对含一固定正定内积，可对有限坐标先作一次等距识别再取正交分解。

则每次留在某个小邻域内的晚期访问 $[a,b]$ 都满足
$$
       \boxed{\quad
       \sum_{i=a}^{b} e_i\le C'(e_a^{1/k}+e_b^{1/k}).
       \quad}                                                        \tag{2}
$$
从而 $Y_i\to P$。只在邻域有峰时需要非零坐标，若没有峰则用下文的几何和直接得到 (2)。

## 势的构造

令
$$
        H(x)=\alpha_x(E)=\langle A_z(z),z\rangle .
$$
用 $d\alpha(u,v)=\langle DA[u],v\rangle-\langle DA[v],u\rangle$，齐次性给
$$
       DH(x)[v]=k\langle A(z),v\rangle+
                  \langle A_z(z),v_z\rangle-d\alpha_x(E,v).
                                                                    \tag{3}
$$
所以在峰处 $DH(x_i)[v_i]\ge c' d_i^2$。又 $D^2H=O(|z|^{k-1})$，在整段 $[x_i,x_{i+1}]$ 上一致趋零。由 (1)、(3) 及齐次性，
$$
  H(x_{i+1})-H(x_i)\ge c''d_i^2,\qquad
  |H(x_i)|+|H(x_{i+1})|\le C d_i^{1+1/k}.
$$
第二个端点不必是峰。令 $h_i=\operatorname{sgn}(H(x_i))|H(x_i)|^{1/(k+1)}$。逆函数 $h\mapsto h|h|^k$ 在这对值之间的导数至多为 $C d_i$，故
$$
                h_{i+1}-h_i\ge c'''d_i,\qquad
                |h_i|+|h_{i+1}|\le C d_i^{1/k}.                     \tag{4}
$$
不需在整个坐标球上验证 Łojasiewicz 梯度不等式。

## 访问长度和首出

记 $b_i=\max(q^{i-a}e_a,q^{b-i}e_b)$。若 $e_i>b_i$，折扣的最大项来自内部某个峰 $j$。若 $j\ne i$，朝 $i$ 走一步应用 (1) 第一行会增大该项，故 $j=i$。由 $q e_i\le e_{i+1}\le e_i/q$，严格超过左端贡献以后向右始终超过，右端同理。于是 $e_i>b_i$ 的指标若非空恰为一段 $[u,w)$。其余指标的和至多 $(e_a+e_b)/(1-q)$。在中段对 (4) 求和，用 $e_u\le b_{u-1}/q$、$e_{w-1}\le b_w/q$ 即得 (2)。

若不收敛，取中心为 $P$、闭包落在上述邻域的小球，从趋于 $P$ 的晚指标起取首次出球。按紧性令出球前一刻的极限为 $Q$。由[尺度作用的固定偏移性质](../exit/crossing.md#状态和前提)，$TQ$ 在球外，故 $Q\ne P$，每次停留长度趋无穷。由 (2) 长度一致有界，先保留出球前固定步数，再让步数增大，得 $\sum_{j\ge1}d(T^{-j}Q,T^{1-j}Q)<\infty$。故 $T^{-j}Q$ 收敛至某个不动场 $R$。向后取趋于无穷但足够慢的步数，得球内访问的起点趋于 $P$ 而终点趋于 $R$。两端的 $e$ 都趋零，因为各固定偏移的步长趋零，余下项折扣一致。再次用 (2) 即得 $R=P$。这与后向刚性矛盾。

## 系数检验及其限制

当 $A(z)\ne0$ 于单位球面，取峰的 $z_i/|z_i|$ 的极限方向 $u$，只需在这些方向验证
$$
         \langle \nabla_z\langle A_z(u),u\rangle,A_z(u)\rangle>0.     \tag{5}
$$
梯度作用于整个多项式再在 $u$ 取值。紧性和 (3) 给出 (1) 的最后一行。若只有一根法向，则 $A_z(z)=b z^k$，仅需 $b\ne0$，允许任意多个切向分量及任意切向首项。若 $k$ 为奇数，例
$$
       A_z(z)=|z|^{k-1}(z+Jz),\qquad J^{\mathsf T}=-J
$$
满足 (5)，任意固定 $J$ 均可，因为 $H=|z|^{k+1}$。对 $J\ne0$，全外导数通常只有 $O(|z|^{k-1})$ 而非 $O(|z|^k)$。这给出一次径向检验与完整外导数界之间的实际差别。

纯切向漂移会破坏结论。在圆柱上取 $(y,z)\mapsto(y+z^2\bmod 1,z/(1+z^2))$，从小正 $z$ 开始。$z_{i+1}^{-2}=z_i^{-2}+2+z_i^2$，故 $z_i^2\sim1/(2i)$。角位移趋零但和发散，整条零圆均为聚点。其上导数为恒等，即使至多线性增长的双向解也全是常列，后向刚性在聚点集成立。局部坐标满足 (1) 的前两行，$A=(z^2,0)$ 恰好使第三行的允许正余量为零。只有多维的一阶常列结论仍不足够。
