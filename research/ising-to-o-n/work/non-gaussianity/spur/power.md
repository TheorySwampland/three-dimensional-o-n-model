# 纵场配分的活动点判据不随磁腿数变坏

**研究推导，待复核。** 取 $N=3,4$，用[有号积分因子](balance.md)的无场普通桥、活动点 $i$ 和平方半径 $q$。给定任意非负窗 $g$，取
$$
    P(q)=\langle e^{t X_g}\rangle_q,\qquad
    M_i(q)=\mathbb E_{if}^q P(q-T^\gamma),\qquad
    D_i(q)=P(q)-M_i(q),\qquad t\ge0 .
$$
主桥终点窗仍是 $f$。则不论场强和窗形状，
$$
 \boxed{\quad
 D_i(q)\ge0,\qquad
    \big(-q_i\partial_{q_i}P(q)\big)_+
       \le \lambda(\lambda+2)D_i(q),\qquad \lambda=(N-2)/2 .
 \quad}                                                            \tag{1}
$$
同一常数适用于任意多枚同实轴非负磁腿的偶矩。只在负的一侧要求常数不依赖腿数，已足以给[有号上冲](balance.md#积分因子)和下文的比较。

## 同一实轴的多项式

先取偶数枚实磁腿，窗可各异。按[固定投影比例的导数](../traceaxis/slope.md#其余振幅的条件序)，在当前点固定第一平面的平方振幅占比 $\alpha$，以 $\psi(\alpha)$ 记条件磁矩，$X$ 在该平面内。此处有一个加强，$\psi$ 是**各项系数非负**的多项式。

确实先固定 $i$ 处单位方向 $\omega$，以 $x$ 记其在 $X$ 轴的坐标。分母不依赖 $\omega$。分子逐边展开，在除 $i$ 外各点作球面配对，各路径终端的向量只有 $X$ 轴单位向量和 $\omega$。每次收缩得到一、$x$ 或闭圈因子 $N$，其余系数均非负，且异类收缩的数目为偶数，至多为外腿数。磁腿本来落在 $i$ 时也直接作同一收缩。故给定 $\omega$ 的磁矩是 $x^2$ 的非负系数多项式。再平均 $x=\sqrt\alpha\cos\theta$，$\theta$ 在平面上均匀，即得结论。

把全部指定配对合并，$\Pi$ 记这些磁腿的普通链组测度，质量为 $P$。在所引导数证明中可先给所有磁腿第一平面的同一实轴，条件振幅递增性由平面 Ginibre 或先分实轴符号后用 FKG。故[时间比例 (7)](../traceaxis/slope.md#同一点的时间分布)和[导数比较 (8)](../traceaxis/slope.md#积分两侧的导数)对这些配对之和仍成立，
$$
   \Pi\{T_i/q_i\in du\}=(1-u)^\lambda\psi'(u)\,du
        \quad(0<u<1), \qquad
       -q_i\partial_{q_i}P\le\lambda\Pi\{T_i>0\}.
$$
因 $\psi'$ 不减，在 $T_i>0$ 时 $T_i/q_i$ 的均值至少为 $1/(\lambda+2)$。再用[当前点的直接代价 (1)](../traceaxis/charge.md#当前点的直接代价)，得
$$
  -q_i\partial_{q_i}P
       \le\lambda(\lambda+2)\int(T_i/q_i)d\Pi
       \le\lambda(\lambda+2)D_i .
$$
最后那项的证明也只需第一平面条件均值随振幅递增。对 $g$ 的偶数幂按指数系数求和即得 (1)，有限图上各导数局部一致收敛。

## 直接用配分作探针

现在取 $g=f$，只用一个固定 $t>0$，初图 $V_{q_0}(f,f)=1$，令 $s=t^2/2$。对主桥持续时间参数用 $r$。记
$$
   p=P(q_0),\qquad
   A_r=-\int_0^{r\wedge\zeta}
       \frac{\partial_{q_{u,i_u}}P(q_u)}{D_{i_u}(q_u)}\,du,\qquad
   R=\frac{P(q_\zeta)}{\mathbb E_0P(q_\zeta)} .
$$
非零窗及连通图上当前外端与普通探针能同时到达 $i_u$，故 (1) 证明中的一访为正，分母严格正。有限图几乎每条路径的全部剩余半径有正下界，沿途积分有限；不连通时只看主桥所在的分支，其余分支的配分在商中约去。

令 $d=1-\langle X_f^4\rangle_{q_0}/3$。初图的相对后验缺口
$\eta=1-\mathbb E_0 P(q_\zeta)/p$ 满足 $0\le\eta\le s\sqrt d$。确实以[交错 (3)](../traceaxis/tilt.md#与普通源相同的交错)比较插入与原始配分，$Q(s)/P(s)$ 至少为 $1/(1+s\sqrt d)$。因此对任意 $h\ge0$，
$$
 \boxed{\quad
   \mathbb E_0(1-R)_+
         \le \mathbb P_0\{\sup_r A_r>h\}
           + C e^h\eta \log(1+1/(e^h\eta)).
 \quad}                                                            \tag{2}
$$
这是[下降部分 (5)](balance.md#任意分拆)对单个探针的应用，因为 $R\ge P(q_\zeta)/p$。若 $d\to0$，则在一个固定场强上控制 $\sup A_r$ 的上尾到 $h=(1/2-\delta)\log(1/d)$，$\delta>0$，就足以[换回无场](entropy.md)。此处只需要超出该门槛的概率趋零。粗略上界 $\lambda(\lambda+2)\int du/q_{u,i_u}$ 会随着主桥长度增长，尚不足以核验这个条件。
