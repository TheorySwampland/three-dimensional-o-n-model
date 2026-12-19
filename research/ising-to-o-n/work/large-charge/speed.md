# 化学势增压的谱二阶矩和幂次慢化

固定 $\beta>0$，取三维最近邻铁磁 XY。横截面始终为 $B_R=[-4R,4R]^2$，$N=|B_R|$，侧面自由。沿[齐次偏移下的净荷涨落](growth.md)的原格点时间传递，记
$$
 A_{v,h}= e^{hX/2} e^{vQ_{\rm rot}} K_R e^{hX/2},\quad
 F_N(v,h)=\frac1N\log\frac{\|A_{v,h}\|}{\|K_R\|},\quad
 P_N(h)=F_N(0,h),\quad D_N(v,h)=F_N(v,h)-P_N(h).
$$
$X,Y$ 为一层的余弦、正弦之和。$Q_{\rm rot}$ 是整体旋转荷，$h>0$ 为实纵场，$v$ 为实化学势。令 $M_N(h)=P_N'(h)$，全格自由穷竭相应量记为 $P,M$。下文 $D_N$ 单独出现时指 $D_N(\mu,h)$，$\mu>0$。$\mathcal D_N$ 是把增压按传递能量分解的正测度，总量为 $D_N$，具体定义见下节。

## 定理

定义
$$
 S_N(\mu,h)=\frac1{D_N}\int 4\sinh^2(E/2)\,d\mathcal D_N(E).
$$
对每个 $H>h$ 有
$$
 \boxed{\qquad
 \frac{h M_N(h)}{2D_N}\le \frac{S_N(\mu,h)}{\mu^2}
 \le \frac{h}{H-h}\left(\frac{P_N(H)}{2D_N}+\frac14\right).
 \qquad}                                                             \tag{1}
$$

取 $\beta=\beta_\chi$，$g$ 为零场单位体积化学势增压，对 $0<\mu\le1$ 取
$$
 h=h_\mu,\qquad h M(h)=\mu^3,\qquad T=\frac{g(\mu)}{\mu^3}.
$$
若 $T\ge4$，则对每个充分大的自由截面有
$$
 \boxed{\quad
 S_N(\mu,h_\mu)\le C\mu^2 T^{-1/2},\qquad
 \frac{\mathcal D_N((0,C_1\mu T^{-1/4}])}{D_N}\ge\tfrac12 .
 \quad}                                                               \tag{2}
$$
常数为绝对常数，截面阈值可依赖 $\mu$。这里无须纪录性、二阶矩体积上界或任何幂律假设。因而在某个 $0<v<\mu$，带场传递 $A_{v,h_\mu}$ 的完整激发能隙至多为 $C_1\mu T^{-1/4}$。和[对数尺度](growth.md)相比，在同一个场值上，能量阈值降为幂次且保留了固定比例的增压。

## 精确谱矩

固定截面和 $h$，写 $j(v)=\partial_v F_N(v,h)$，令 $\nu_v$ 为[净荷谱 (4)](growth.md)中时间边中点总荷去均值后、按 $N$ 除过的谱测度。即从时间边中点的首态作用以中心化总荷，在归一化传递的负对数上取谱测度，再除以 $N$。有
$$
 j(0)=0,\qquad j'(v)=\int\coth(E/2)\,d\nu_v(E),\qquad
 \mathcal D_N(dE)=\int_0^\mu(\mu-v)\coth(E/2)\,d\nu_v(E)\,dv .
$$
因此 $\mathcal D_N$ 的总量为 $\int_0^\mu j(v)\,dv=D_N$。这里每个 $v$ 的传递都沿时间齐次。对 $A_{v,h}$ 的单位首态 $\psi$，令 $\sigma_v$ 为 $A_{v,h}/\|A_{v,h}\|$ 在 $Y\psi$ 上的谱测度乘 $h^2/N$。按[割面与层的精确关系 (5)](growth.md)，在 $r=e^{-E}$ 下
$$
 d\nu_v(E)=\frac{r}{(1-r)^2}\,d\sigma_v(r).
$$
表示两测度在同一变量下比较。$Y$ 是 Fourier 基中的纯虚反对称矩阵，$\psi$ 的 Fourier 坐标实，故没有首态原子。

同时转动全部纵场，化学势保持不变。对时间周期长度 $n$ 的配分作两次角导，得
$$
 h\,\partial_h F_{N,n}(v,h)=
 \frac{h^2}{N}\sum_{t=0}^{n-1}\langle Y_0Y_t\rangle_{N,n;v,h},
$$
其中 $F_{N,n}$ 如 $F_N$ 但范数改为 $n$ 次幂迹的 $n$ 次根。确实同向转角不改变迹，指数的一阶导为 $h\sum Y_t$、二阶导为 $-h\sum X_t$，一阶均值为零。此式对非零偏移仍成立，不要求角积分为正概率。固定截面及两参数，正紧传递有单重首值，时间卷积可迹。插入间只取两段的首投影时为零，余项由 $C_{N,v,h}(r_*^t+r_*^{n-t})$ 控制，其中 $r_*<1$ 为次首比。这里可在较长段保留一步取迹范数。令 $n\to\infty$，左侧由单重首值微分收敛，右侧得到双侧几何和。因此
$$
 h\partial_h F_N(v,h)
 =\int\frac{1+r}{1-r}\,d\sigma_v(r)
 =\int 4\sinh^2(E/2)\coth(E/2)\,d\nu_v(E).
$$
故有精确等式
$$
 D_N S_N(\mu,h)=h\int_0^\mu (\mu-v)\partial_h F_N(v,h)\,dv.            \tag{3}
$$

## 支撑平面的方向

[纯虚偏移的增场单调性](../lee/stiffness.md)在每个截面都给出 $\partial_h F_N(v,h)\ge M_N(h)$，代入 (3) 即得 (1) 左侧。由[真实核的联合凸性](../continuity/pressure.md)，在 $(v,h)$ 处用指向 $(0,H)$ 的支撑平面不等式，
$$
 (H-h)\partial_h F_N(v,h)\le P_N(H)-F_N(v,h)+v j(v).
$$
这里联合凸性在取截面极限前就成立，因首值是 $\|K_R^{1/2}e^{vQ_{\rm rot}/2}e^{hX/2}\|^2$，在两个参数的同一条复仿射带上可用三线定理。又 $F_N(v,h)\ge0$，$j(v)\ge0$ 对 $v\ge0$ 成立。对上式用权 $\mu-v$ 积分，只需
$$
 \int_0^\mu v(\mu-v)j(v)\,dv\le\frac{\mu^2}4 D_N .
$$
代回 (3) 得 (1)。这个积分消去了对端点压力斜率的需求。

## 选场及极限顺序

当 $T\ge4$ 时令 $H M(H)=g(\mu)$。两个场值均由全格磁化连续、正且不减唯一确定。由 $M(t)/t$ 不增（横向 Ward 等式及[横向核随场下降](../lee/response.md)），
$$
 T=\frac{H M(H)}{h M(h)}\le(H/h)^2,\qquad
 P_N(H)\le P(H)\le H M(H)=g(\mu).
$$
第一条压强比较由增边增场到全格再积分磁化得到。固定 $\mu,h,H$ 先取无限时间，再增大自由截面。按[自由柱的增压比较](../lee/stiffness.md)，充分大时 $D_N\ge g(\mu)/2$。于是 (1) 给
$$
 \frac{S_N}{\mu^2}\le \frac{5}{4(\sqrt T-1)}.
$$
用 $4\sinh^2(E/2)\ge E^2$ 和 Markov 不等式即得 (2)，例如可取 $C_1=3$。由[第二能级的可见性](visible.md)，$m_N(v,h)$ 恰为完整的首个激发能隙。实际上对 $j'(v)$ 加权也有
$$
 \int_0^\mu(\mu-v)j'(v)m_N(v,h)^2\,dv\le D_N S_N .
$$

## 等价的反向估计

结合 (1) 可得
$$
 \boxed{\quad g(\mu)=O(\mu^3)\quad\Longleftrightarrow\quad
 \liminf_{\mu\downarrow0}\liminf_{R\to\infty}
   S_N(\mu,h_\mu)/\mu^2>0 .\quad}                                      \tag{4}
$$
右推左用 (2)。反之，由联合凸性，
$$
 D_N(\mu,h)\le F_N(\mu,h)
 \le \tfrac12 g(2\mu)+\tfrac12 P(2h)\le C\mu^3
$$
对 $h=h_\mu$ 及充分小 $\mu$ 成立。这里零场每个自由截面增压不超过定义中的上确界，且 $P(2h)\le 4hM(h)$。固定 $\mu$ 时 $M_N(h)\to M(h)$，可由内点包含任意固定大自由盒及边界占比趋零夹逼。(1) 左侧给出 (4) 所需的下界。

特别地，只要在任意足够小的 $\mu$ 上沿任一可选的发散截面列，有一致正比例的增压由 $E\ge c\mu$ 承担，就足以证明三次增压上界。此条件比要求所有偏移有逐点谱隙下界弱。本文没有得到该比例。有限柱估计对一般 $\beta$ 成立，临界取值用于将 (4) 接到[题设扭角与非高斯归约](proof.md)。在有序相不能假设 (4) 右边，仍缺利用临界性阻止谱集中到过低能量的估计。
