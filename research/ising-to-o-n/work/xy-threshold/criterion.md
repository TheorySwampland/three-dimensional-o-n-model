# 从正场闭迹损耗到磁化率阈值

取三维零场最近邻铁磁单位圆自旋的自由态。$\beta_\chi$ 为点积磁化率发散阈值，$\beta_m$ 为固定角正磁化的起点。用 $h>0$ 表示加到指数中的齐次纵向场强，$M(h)$ 表示正场热力学磁化，$T_h(x)=\langle Y_0Y_x\rangle_h$ 为横向单分量二点。用
$$
 \chi(h)=M(h)/h=\sum_x T_h(x),\qquad
 B(h)=\sum_x T_h(x)^2,\qquad g(h)=\langle s_0\cdot s_{e_1}\rangle_h .
$$
本页的 $g$ 以场强为自变量。其余记号省略逆温度 $\beta$。所用正场极限取同心自由立方盒。

## 结论

记 $h_n=2^{-n}$。在有限自由盒中按[闭迹式 (4)](closed.md#两个场强之间的损耗)取场从 $h$ 增至 $2h$ 的增压 $P(r)$ 和损耗 $D(r)=P(\mathbf1)-P(r)$，取该页在较小场 $h$ 的根测度 $\nu_{0,h}^\Lambda$，定义
$$
 \begin{aligned}
 \mathcal L_\beta(h)&=\liminf_{\Lambda\uparrow\mathbb Z^3}
   \frac12\int(1-e^{-2D(r)})\,d\nu_{0,h}^\Lambda,\\
 b_\beta(h)&=h M(h)+\beta [g(2h)-g(h)],\qquad
 A_\beta(h)=\frac{\mathcal L_\beta(h)}{B(h)M(h)\sqrt{b_\beta(h)}} .
 \end{aligned}
$$
$A$ 比较的是沿实际闭迹造成的损耗与按未削弱图局部响应估计的量。以下研究推导尚待复核。

**定理。** 如果 $\beta_\chi<\beta_m$，那么其中间开区间内几乎每个 $\beta$ 均有
$$
 \boxed{\qquad
  \limsup_{n\to\infty} A_\beta(h_n)=\infty .
 \qquad}                                                          \tag{1}
$$
更具体地，对任意闭区间 $[a,b]\subset(\beta_\chi,\beta_m)$，记
$$
 X_R(b)=\sum_{|x|_\infty\le R}\langle s_0\cdot s_x\rangle_{b,0},\qquad
 d_k=2^{-2k}X_{2^k}(b),\qquad k_n=\lfloor n/6\rfloor .
$$
在 $[a,b]$ 几乎处处，对每个 $K<\infty$ 有
$$
 \boxed{\qquad
 \liminf_{N\to\infty}\frac1N
 \#\left\{1\le n\le N:
 A_\beta(h_n)>K\sqrt{n/d_{k_n}}\right\}\ \ge\ \frac15 .
 \qquad}                                                          \tag{2}
$$
由于 $n d_{k_n}\to0$，(2) 的门槛比 $\log(1/h_n)$ 高出无界倍数。只要能在某个候选温带内的正测度温度集上证明 $A_\beta(h_n)=O_\beta(n)$，便可排除该温带。这里不用临界幂律或正场体积上界。

## 有限图损耗与两个局部尺度

沿 $s_v\in[r_v,1]$ 改变半径，记 $m_v(s;t)$、$G_{uv}(s;t)$ 为半径参数为 $s$、场强为 $t$ 时的单位自旋均值及点积二点。有限盒有
$$
 \partial_{s_v}P(s)
 =2h m_v(s;2h)-h m_v(s;h)+
 \beta\sum_{u\sim v}s_u[G_{uv}(s;2h)-G_{uv}(s;h)] .                 \tag{3}
$$
各项非负。由[纵横响应](../lee/response.md#正场与分离源)，
$$
 G_{uv}(s;2h)-G_{uv}(s;h)
 \le G_{uv}(s;2h)-G_{uv}(s;0)
 \le m_u(s;2h)m_v(s;2h) .
$$
$M(2h)\le2M(h)$，而 $h\le C M(h)$ 对 $h\le1$ 成立，后者只需孤点下界。故一般状态下 (3) 至多 $C M(h)^2$，原齐次无限图在 $s=\mathbf1$ 的读数则与 $b_\beta(h)$ 双向可比。分母中的 $M(h)\sqrt{b_\beta(h)}$ 正是这两个上界的几何平均。

令 $s_v$ 同时线性下降，因 $1-r_v\le\ell_v$，用[闭迹式 (2)、(4)](closed.md)，有
$$
 \frac{M(2h)^2-M(h)^2}{2}\le \mathcal L_\beta(h)
 \le C M(h)^2 B(h).                                               \tag{4}
$$
说明右侧取极限的步骤。将有限盒的横向核在盒外补零，逐点收敛来自固定场的自由盒谐波极限，非负核的行和由有限图 Ward 式恰为 $m_0^\Lambda(h)/h$。极限核的行和是 $M(h)/h$，可用[正场端点公式及衰减](../lee/partner.md#终点位移与曲率)。因而这些核在 $\ell^1$ 收敛，平方和同样收敛。有限图的量全部可测，所用下极限也可测。正 $h$ 时分母严格正。

## 温度积分

令 $q_\beta(h)=b_\beta(h)/(h M(h))\ge1$。对上述闭区间有
$$
 \int_a^b q_\beta(h_n)\,d\beta\le C_{a,b}(n+1).                    \tag{5}
$$
确实，单位体积从 $h$ 到 $2h$ 的增压 $p_\beta$ 满足
$$
 h M(h)\le p_\beta=\int_h^{2h} M(t)\,dt\le 2h M(h),\qquad
 \frac{d p_\beta}{d\beta}=3[g(2h)-g(h)]\quad\text{几乎处处}.
$$
后一式可先在有限盒对 $\beta$ 积分，单位体积边和有界，体内夹逼用正场 Ginibre，如[场增压的温度预算](../lee/pressure.md#压强预算)。因 $ch^2\le p_\beta\le h$，对 $\log p_\beta$ 的导数积分即得 (5)。

## 横向平方和

在整个候选闭温区一致有
$$
 \frac{B(h_n)}{\sqrt{\chi(h_n)}}\le C_{a,b}d_{k_n}^{3/2}.          \tag{6}
$$
证明如下。由[无磁化滑动估计](../infrared/sharpness/extension.md)及[内壳和](../os/temperature.md)，存在与 $k,l$ 无关的常数使
$$
 \sum_k d_k<\infty,\quad d_l\le C d_k\ (l\ge k),\quad
 \sup_{\beta\le b} T_h(x)\le C 2^{-l}d_l
   \quad(2^l\le |x|_\infty<2^{l+1}).
$$
最后一式先用 $2T_h$ 不大于零场点积核，再用位置比较。特别地，$T_h(x)\le C/(1+|x|_\infty)$。对所有 $R\ge2^k$，
$$
 B(h)\le C\big[2^k +R d_k^2 +d_k\chi(h)/R\big].
$$
第一项计小于 $2^k$ 的半径，中项在内外半径间分壳求和，最后一项在 $R$ 外把一份 $T_h$ 用上确界控制。取 $k=k_n$、$R=\max(2^k, \sqrt{\chi(h_n)/d_k})$。由[发散磁化率下的场下界](../lee/transverse.md)，$M(h_n)\ge c h_n^{1/3}$，故 $\sqrt\chi\ge c2^{n/3}$。因此大 $n$ 时最大值取第二项，$2^k/\sqrt\chi\le C2^{-k}$。在 $b>\beta_\chi$ 用[二点倒数和](../infrared/inverse.md)给的 $G_b(x)\gtrsim_b (1+|x|_\infty)^{-3/2}$，得到 $d_k\gtrsim_b 2^{-k/2}$，所以 $2^{-k}\lesssim d_k^{3/2}$。这证明 (6)。

## 求和矛盾

由 (5)、(6) 和 Cauchy–Schwarz，
$$
 \int_a^b\sum_{n\ge1}
 \frac{B(h_n)}{\sqrt{\chi(h_n)}}\,
 \frac{\sqrt{q_\beta(h_n)}}{\sqrt{n d_{k_n}}}\,d\beta
 \le C_{a,b}\sum_{n\ge1} d_{k_n}<\infty .                          \tag{7}
$$
另一方面，(4) 给每个温度上的逐项上界
$$
 \log\frac{M(2h_n)}{M(h_n)}
 \le \frac{\mathcal L_\beta(h_n)}{M(h_n)^2}
 = A_\beta(h_n)\frac{B(h_n)}{\sqrt{\chi(h_n)}}\sqrt{q_\beta(h_n)}.
$$
左侧级数望远镜求和。因为 $\beta<\beta_m$，$M(0+)=0$，见[磁化与正场极限](../continuity/onset.md#正磁化与右连续)，所以级数发散。在 (7) 的级数有限的每个温度上，只要 $\sqrt{n d_{k_n}} A_\beta(h_n)$ 最终有界，就会矛盾。由 $\sum d_k<\infty$ 和 $d_l\le C d_k$ 对 $l\ge k$ 成立，$n d_{k_n}\to0$，故得到 (1)。

为证 (2)，令 $\lambda_n=\log(M(2h_n)/M(h_n))$。由 $M(h)/h$ 递减知 $0\le\lambda_n\le\log2$。而由[混合场的五次方上界](field.md)，
$$
 \sum_{n=1}^N\lambda_n=\log M(1)-\log M(2^{-N})
       \ge \tfrac15 N\log2-O_\beta(1).
$$
固定 (7) 中级数有限的温度。对任意 $K>0$，在 $A_\beta(h_n)\le K\sqrt{n/d_{k_n}}$ 的那些指标上，$\lambda_n/n$ 之和有限，因其至多是 (7) 中级数的 $K$ 倍。故这些指标在 $[1,N]$ 的 $\lambda_n$ 之和为 $o(N)$，只需先去掉任意固定的前段再用 $n\le N$。其余指标必须至少有 $(1/5-o(1))N$ 个，得到 (2)。

## 尚缺的比较

在 (3) 中直接使用一般上界，只给 (4) 的右侧。用未削弱的齐次响应来压低该上界，需要在正场根闭迹的真实分布下阻止削弱图的局部增压导数过度放大。至少要有 (1) 或 (2) 中相应的上界。这个问题保留了沿闭迹已发生的全部削弱，既不能把逐点场强增加的单调性直接用于两场能量差，也不能把有限图的带荷读数当成未削弱自旋期望。

## 只有长闭迹和大响应同时发生才需要控制

下面把剩余问题缩小到沿闭迹削弱时的一部分单边。对场 $h=h_n$ 及逆温度 $\beta$，令 $s_v(t)=1-t(1-r_v)$，$0\le t\le1$，记
$$
 Y=\sum_v\ell_v,\qquad
 D_v(t)=\partial_{s_v}P(s(t)).
$$
它们是当前有限图上的读数。给 $K>0$，置
$$
 D_{>}(r)=\mathbf1_{\{Y>c_0 n\}}\int_0^1\sum_v(1-r_v)D_v(t)
    \mathbf1_{\{D_v(t)>K\sqrt{n/d_{k_n}}\, M(h)\sqrt{b_\beta(h)}\}}\,dt.
$$
其中 $M,b_\beta$ 仍取无限图。可只依赖 $[a,b]$ 选择 $c_0>0$，使 (2) 在把 $D$ 换成 $D_{>}$ 后仍成立，右侧仍是 $1/5$，(2) 的检验常数和这里的 $K$ 可独立选取。换言之只留下耗时超过对数门槛，且实际经过的插值状态在该点的响应也超过所示高门槛的部分。

先控制短闭迹。任意中间参数 $s(t)$ 下，(3) 中近邻键 $e$ 的点积差至多为
$$
 e^{C_b Y}[G_e(\mathbf1;2h)-G_e(\mathbf1;h)].
$$
确实沿场强从 $h$ 到 $2h$ 积分，将场接到共同鬼点，导数是 $s_x(t)$ 乘两条键的协方差再对 $x$ 求和。每个协方差乘相应配分函数平方后具有非负系数展开，参见[有限降耦合](../infrared/sharpness/extension.md#有限降耦合下的相等传递)。场强不超过一时，从全半径到当前状态的对数配分差至多 $(6b+1)Y$，所以可取 $C_b=2(6b+1)$。场项本身至多 $4hM$。由 $1-r_v\le\ell_v$ 和[横向平方公式 (2)](closed.md)，
$$
 \limsup_\Lambda\int\mathbf1_{\{Y\le c_0 n\}}D(r)\,d\nu_{0,h}^\Lambda
 \le C_b' e^{C_b c_0 n} b_\beta(h) B(h).
$$
取极限时先限制 $v$ 在固定盒内，各固定键的全半径点积差收敛。盒外用逐键点积差至多二及有限图横向核平方和的一致小尾，理由与 (4) 相同。

右侧除以 $M(h)^2$ 后至多 $C e^{C_b c_0 n} q_\beta(h) 2^{-n/3}$，用 (6) 和 $\sqrt{\chi(h)}\ge c2^{n/3}$。取 $C_b c_0<(\log 2)/3$，由 (5) 得到几乎处处关于 $n$ 可和。未过单点门槛的那一部分除以 $M(h)^2$ 后，在取上极限时至多
$$
 2K\sqrt{n/d_{k_n}}\,\frac{B(h)}{\sqrt{\chi(h)}}\sqrt{q_\beta(h)}.
$$
由 (7)，它再除以 $n$ 后几乎处处可和。因此 $(D-D_{>})$ 的闭迹积分除以 $n M(h)^2$ 后，其上极限序列可和。用 $1-e^{-2D}\le1-e^{-2D_{>}}+2(D-D_{>})$，在 (2) 的证明中只多出一个可和项，结论不变。任取可数个整数 $K$ 后按包含关系即可同时处理所有 $K>0$。
