# 在普通首迹上按剩余响应设标记

取有限连通无自环零场铁磁 XY 图，正耦合可以不等，$z_i=e^{\mathrm i\theta_i}$，$G_{ij}=\langle z_i\bar z_j\rangle$。固定同一非零非负测试 $f$，记 $m_x=G_{fx}$，$V=G_{ff}$，下标 $f$ 均指按 $f$ 线性求和。记 $R=R_{ff}$ 为一份有源流的普通开迹测度，$M=M^{J,J}_{ff}$ 为有源流与独立真空叠加的[双副本开迹测度](../../ising-i/trace.md)，各自总质量都是 $V$。在[混合命中](../../ising-i/mixed.md)中令
$$
 H=\sum_{a,b,c,d} f_a f_b f_c f_d H_{ab;cd}.
$$
即先从第一有源流中单独抽出普通首迹，再把余图和第二有源流合并重配，要求第二迹碰到首迹，总质量以原真空配分平方归一。

[Ising I 的搭档选择](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/support/NonGaussianQFT/Current/Hit.lean#L165)在三种配对中保住至少两份四臂权。这里改在普通首迹上读出一族权 $X_x$。不要求普通首迹经过标记点，也无需假设[共用第一份流的竞争分支](../../ising-i/README.md#首臂保护的具体充分条件)相互独立。

## 结论

任取 $1/2<\theta<1$，令 $a_\theta=(1-\theta^2)(1-1/(2\theta))$。在同一个 $R$ 上可以同时定义 $0\le X_x\le1/\theta$，使
$$
 (1-1/(2\theta))m_x^2\le R[X_x]\le m_x^2,
 \qquad
 \boxed{\quad
 a_\theta^2\left(\sum_x w_xm_x^4\right)^2
 \le 8 H\sum_{x,z}w_xw_z R[X_xX_z]\,M(x,z).
 \quad}                                                            \tag{1}
$$
这里 $w\ge0$ 任意，$M(x,z)$ 为同一条双副本开迹访两点的质量。已有 $M(x,z)\le4m_xm_z G_{xz}$。若另有
$$
 R[X_xX_z]\le C m_xm_z G_{xz},                                      \tag{2}
$$
则 (1) 右边至多为 $32 C H\sum w_xw_z m_x^2m_z^2 G_{xz}^2$，得到 Ising I 的二矩形式，代价是 $H$。可只在所需权重下求和验证。下面给出 (2) 的停时条件。[极小权的行和估计](bubble.md)已在任意有限图上完成所需的求和版，无须逐点的 (2)。尚未证明所需的 $H$ 与负四阶累积量比较。

## 连续时间与改换终点

普通开迹 $\sigma$ 在每个经过的顶点消耗一份停留时间，含起点、终点及各次重复。写 $p_i^2=1-$ 在 $i$ 的累计耗时，$J^p_{ij}=p_ip_jJ_{ij}$，用上标 $p$ 读该图的核。设
$$
 F_{ij}(p)=p_i p_j G^p_{ij},\qquad m_i(p)=F_{if}(p).
$$
初始 $p=\mathbf1$，终值记 $r$。这些两点量沿轨道连续非增，由 Ginibre 及端点因子即知。轨道只逐步披露当前位置和已经消耗的时间，未提前查看本次停留还剩多久或将到何处。

在 $R$ 下令 $\tau_x$ 为 $m_x(p)$ 首次降到 $\theta m_x$ 的时刻，未达到取 $\infty$。若到达时当前位置为 $y$，置
$$
 X_x=m_x \frac{F_{yx}(p)}{m_y(p)} ,
$$
未达则置零。下文总忽略恰好在跳步或终止的瞬间首次达到阈值的零质量事件。由[双迹单访](../../ising-i/trace.md)，$G^p_{yx}G^p_{xb}\le G^p_{yb}$。所以 $F_{yx}(p)m_x(p)\le p_x^2m_y(p)$，从而 $X_x\le1/\theta$。

对任意依赖截至 $\tau_x$ 披露的非负读数 $A$，有换终点公式
$$
 R[X_x A]=m_x R_{fx}[\mathbf1_{\{\tau_x<\infty\}}A].                 \tag{3}
$$
确切地说，$R_{fx}$ 把普通链终点固定在 $x$，总质量 $m_x$。由[时间密度](../../os/vector/suffix.md#时间密度)或[逐点配对阶乘](../../large-charge/twotrail.md#一条和两条开迹的权)，给定起点 $a$、终点 $b$ 及有序步列，含每次到达的时间后密度为
$$
       \left(\prod_{\text{步 }e}J_e/2\right)\frac{Z(J^r)}{Z(J)}
$$
相对于各次时间的 Lebesgue 测度，逐点总时间小于一。切在一次停留中，前缀末位为 $y$，从当前累计耗时起把各点剩余时间按 $p_i^2$ 换成相对时间。当前停留的剩余部分也算后段的第一份。Jacobian 半边分配后，后段全部求和给出 $Z(J^p)F_{yb}(p)/Z(J)$，再乘前段步权。给定此前全部步与停留时间，本次从到达到触及阈值的耗时已确定，只须本次实际停留大于该数。故对每个可能的停留序号直接用上述切口即可，不引入额外时间密度。在切口将终点从 $f$ 改为 $x$ 就得到 (3)。此证明也允许 $f_x=0$。

在 $R_{fx}$ 上插入另一条同向 $f\to x$ 腿，[删迹公式](../../embedding/association/jensen.md#一次削弱的代价)给出
$$
 R_{fx}[m_x(r)]=\frac12\langle z_f^2\bar z_x^2\rangle\le \frac12m_x^2.
$$
第一式的 $1/2$ 来自两枚带标号的 $x$ 终点，求和的起点可不相同。第二式是[同汇点次乘性](../../switch/visit/bridge.md)。未达阈值就有 $m_x(r)>\theta m_x$。用 Markov 不等式和 (3) 得到 (1) 的一访界。

## 剩余响应与混合命中

给定普通首迹连同时间，记 $W=V(\sigma)$，余下真空耦合正是 $J^r$，在 $W$ 外与 $J$ 相同。设 $H_\sigma$ 为有源图取 $J$、真空图取 $J^r$ 时，$ff$ 双迹碰 $W$ 的质量。则 $R[H_\sigma]=H$。

在[混合耦合的共同披露](../../ising-i/mixed.md#混合耦合比较)中，对 $W$ 外的双迹 $\gamma$ 连同辅助方向、阶乘积分参数，以 $U,U'$ 分别表示全图和减弱图的剩余配分除以各自真空配分。把 $f$ 的两个端点权放进共同测度 $\lambda$。也纳入碰到 $W$ 的全图开迹，在这部分仍使 $U^2d\lambda$ 等于全图测度，取 $U'=0$。故
$$
 \|U\|^2=V,\qquad \|U'\|^2\le G^r_{ff}\le V,\qquad
 \langle U,U'\rangle=V-H_\sigma .
$$
从而 $\|U-U'\|^2\le2H_\sigma$。同时
$$
 \int\mathbf1_{x\in\gamma} U^2\,d\lambda=m_x^2,\qquad
 \int\mathbf1_{x\in\gamma} (U')^2\,d\lambda\le m_x(r)^2.
$$
后一式在 $x\in W$ 时左端为零，其他情形取减弱图的单访上界，访问和端点均在 $W$ 外时对应半径都是一。

令 $Y=\sum_x w_x X_x\mathbf1_{x\in\gamma}$。由 $X_x>0$ 时 $m_x(r)\le\theta m_x$，得到
$$
 (1-\theta^2)\sum_x w_x X_x m_x^2
 \le \int Y(U^2-(U')^2)\,d\lambda
 \le 2\int Y U |U-U'|\,d\lambda .
$$
最后一步只在正差处作上界。先对 $\lambda$，再对 $R$ 用 Cauchy–Schwarz，并代入一访下界，得到 (1)。这里保留了两图的亲和项，使二矩只使用全图双迹。

## 二访只须在较早的停时估计

令 $\mathbb P_{fx}=R_{fx}/m_x$，并设
$$
 B_{xz}=\mathbb E_{fx}\left[
 \mathbf1_{\{\tau_x\le\tau_z,\ \tau_x<\infty\}}
 \,m_x\frac{F_{yz}(p)}{m_y(p)}
 \right],\qquad y=I_{\tau_x},\quad p=p(\tau_x).
$$
则
$$
 R[X_x X_z]\le m_xm_z(B_{xz}+B_{zx}).                               \tag{4}
$$
事实上，在 $\tau_x\le\tau_z$ 的部分，先在 $\tau_z$ 换终点为 $z$，再舍掉从 $\tau_x$ 到 $\tau_z$ 之间确实达到后一个阈值的要求。所得上界为 $m_z R_{fz}[\mathbf1_{\{\tau_x\le\tau_z,\ \tau_x<\infty\}} X_x]$。在 $\tau_x$ 由同一切口把 $z$ 换成 $x$，比为 $F_{yz}(p)/F_{yx}(p)$，即得所述第一项。另一顺序同理。

因此 (2) 仅需 $B_{xz}+B_{zx}\lesssim G_{xz}$。在较早停时，$m_z(p)\ge\theta m_z$，故总有 $m_x F_{yz}(p)/m_y(p)\le m_x/(\theta m_z)$。这个逐历史上界没有远距离衰减。需要平均控制的是同一削弱图中从移动点出发的**终点分布**，无需再估计两条共享有向流的分支谁先碰到给定前缀。
