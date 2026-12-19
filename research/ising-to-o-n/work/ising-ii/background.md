# XY 任意背景比较的一个反例

Ising II 的 [ExternalField/Critical](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/ExternalField/Critical.lean) 用有符号外场比较来得到允许任意先前钉扎的比值估计。这里排除一种可能的 XY 中间步骤。对固定 $\beta>0$，即使只取 $\mathbb Z^3$ 的有限诱导子图，并只在同一平面钉扎相反方向，也不存在统一有限 $C_\beta$ 使

$$
|\operatorname{Cov}_{\rm pin}(s_{x,2},s_{y,2})|
\le C_\beta\,\mathbb E_{\rm free}(s_x\cdot s_y) \tag{1}
$$

对所有这些图成立。右侧是同一图的无钉扎自由态。此结论没有排除改用全格点临界关联函数的较弱上界。

## 例子

取主链 $(i,0,0)$，$0\le i\le r$。对每个严格内部偶数 $i$ 添上 $(i,\pm1,0),(i,\pm2,0)$，钉住 $(i,2,0)$ 为 $e_1$，$(i,-2,0)$ 为 $-e_1$。相邻装饰相隔两个格距，故无额外交叉边。若不钉扎，每条支链积分后给常数，主链仍是自由 XY 链。

写主链上的 $s_i=(\sigma_i\cos\psi_i,\tau_i\sin\psi_i)$，$0\le\psi_i\le\pi/2$。在钉扎图上积分掉两条支链，对主链每个装饰顶点的权重乘以

$$
w(\psi)=I_0\!\left(\beta\sqrt{2+2\cos\psi}\right)
          I_0\!\left(\beta\sqrt{2-2\cos\psi}\right),
\qquad I_0(t)=\int e^{t\cos\theta}\frac{d\theta}{2\pi}.
$$

$w$ 严格递增。为直接验证，令 $F(z)=I_0(2\sqrt z)=\sum_{k\ge0}z^k/(k!)^2$。则 $F'/F$ 是 $1/(k+1)$ 对权重 $z^k/(k!)^2$ 归一化后的期望，在 $z>0$ 上严格递减。因此 $\log F$ 严格凹，两个参数之和固定时，越接近相等其对数之和越大。

## 每个装饰顶点都有严格且一致的增益

各钉扎的分量方向均沿 $e_1$，$e_2$ 分量的均值由反射为零。给定所有 $\psi$，主链的 $\tau$ 是耦合 $\beta\sin\psi_i\sin\psi_{i+1}$ 的自由 Ising 链，故二点协方差对幅度取平均前为

$$
A(\psi)=\sin\psi_0\sin\psi_r\prod_{i=0}^{r-1}
 \tanh(\beta\sin\psi_i\sin\psi_{i+1}).
$$

在主链上逐个加上 $w$。每一步的幅度分布满足 FKG 格条件，见[幅度分解](mixing.md)，单点倾斜不破坏该条件。设当前要添加的顶点为 $i$，固定其他角。$A$ 中依赖 $\psi_i$ 的两项除以邻点正弦的乘积后为

$$
a_{u,v}(t)=\frac{\tanh(\beta u\sin t)}u\frac{\tanh(\beta v\sin t)}v,
\qquad u=\sin\psi_{i-1},\quad v=\sin\psi_{i+1},
$$

零参数以连续极限取值。所有 $u,v\in[0,1]$ 上它均严格递增。主链无环，两个条件符号配分函数正比于各边 $\cosh$ 的乘积，故给定其他角的 $\psi_i$ 条件密度只依赖两邻点，关于这两个参数连续且严格正。于是

$$
\frac{\mathbb E[a_{u,v}(\psi_i)w(\psi_i)\mid\psi_{\ne i}]}
 {\mathbb E[a_{u,v}(\psi_i)\mid\psi_{\ne i}]\,\mathbb E[w(\psi_i)\mid\psi_{\ne i}]}
\ge 1+c_\beta
$$

对某 $c_\beta>0$ 一致成立。严格性由一变量的严格正协方差给出，一致性由紧性给出。乘回不依赖该角的非负因子，得到 $A,w$ 的同一条件不等式。$A,w$ 的条件均值都是其他角的递增函数，再由 FKG 取平均，

$$
\mathbb E[Aw]\ge (1+c_\beta)\mathbb E[A]\mathbb E[w].
$$

若装饰数为 $k$，迭代得

$$
\operatorname{Cov}_{\rm pin}(s_{0,2},s_{r,2})
\ge\tfrac12 (1+c_\beta)^k\,\mathbb E_{\rm free}(s_0\cdot s_r).
$$

$k=\lfloor(r-1)/2\rfloor$ 无界，(1) 因而不成立。例中的协方差仍可能随距离指数衰减，故它只排除以同图自由二点函数作逐点比较，不能据此否定任何立方盒临界态的尺度混合。
