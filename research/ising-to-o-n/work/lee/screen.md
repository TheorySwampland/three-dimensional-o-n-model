# 用正场横向核控制纯虚源相位

本页从带标记开路和[纯虚扭角单调性](potential.md#纯虚偏移的单调性)推出一个任意源轮廓的不等式。它把三次化学势压强上界归约到齐次正场的横向屏蔽。采用单位圆 $XY$，有限图自由边界，$J_e,h_i\ge0$，$X_i=\cos\theta_i$、$Y_i=\sin\theta_i$。记 $Z_h(\psi)$ 为在 Gibbs 指数中取 $\sum_i h_i\cos(\theta_i-\mathrm i\psi_i)$ 时的配分函数，内部边保持实铁磁相互作用。这里 $\psi$ 为任意实向量。$K_h(i,j)=\langle Y_iY_j\rangle_h$ 始终是 $\psi=0$ 时的横向核。

## 任意源的不等式

有

$$
\boxed{\quad
0\le\log\frac{Z_h(\psi)}{Z_h(0)}
\le\frac12\sum_{i,j}h_i h_j K_h(i,j)
           [\cosh(\psi_i-\psi_j)-1].\quad}\tag{1}
$$

左侧也是[整数荷](pressure.md#成对展开)的对数矩母函数 $\log\mathbb E e^{\sum_i q_i\psi_i}$。二阶导数处取等号。

**开路公式。** 取两个源端点在 $i,j$ 的无射线方向收缩值为一个变量 $c_{ij}$。确切地说，在每条边和每个源的指数中按内积次数展开，格点上的 $2k$ 条半边按全部配对求和，每个配对的权为 $1/(2^k k!)$，奇数半边没有贡献。这个系数来自单位圆偶矩。每个闭圈乘二，每个以源结束的开放路径乘其两端方向内积。把后者形式替换成对称矩阵 $c$ 的对应元，所得非负系数级数记作 $\mathscr Z(c)$。在

$$
c_{ij}(s)=\cosh(s(\psi_i-\psi_j))
$$

时即 $Z_h(s\psi)$，由两个复向量 $(\cosh(s\psi_i),\mathrm i\sinh(s\psi_i))$ 的双线性内积可见。有限图中，紧集上可按项微分，因为每个开放路径用掉两个源端点，有界的 $c$ 因子可吸收到统一放大的源强度中。

对任意对称扰动 $d$，

$$
\left.\frac{d}{dt}\right|_{t=0}\mathscr Z(c+td)
=\frac12\sum_{i,j} h_i h_j d_{ij}
   \sum_{\gamma:i\to j} \frac{\prod_{e\in\gamma}J_e}{2^{|\gamma|+1}}
      \int \mathscr Z_p(c)\,\prod_x d\lambda_{k_x}(p_x^2). \tag{2}
$$

$\gamma$ 是允许回访的有向游走，$|\gamma|$ 计边，$k_x$ 计顶点序列中 $x$ 出现的次数，包括首尾，零长路只计一个点。配分函数下标 $p$ 表示把 $J_{xy}$ 改成 $p_xp_yJ_{xy}$，$h_x$ 改成 $p_xh_x$。记

$$
d\lambda_0(u)=\delta_1(du),\qquad
d\lambda_k(u)=\frac{(1-u)^{k-1}}{(k-1)!}\mathbf1_{[0,1]}(u)\,du
\quad(k\ge1).
$$

证明只需在配对展开中标记一条开放路径，并任取两个走向之一，故有系数 $1/2$。两个源端的标签即使在同一格点也互异。依次挑选路径所用的各条边副本及源副本，恰好消去相应的阶乘。每次访问固定一对半边。若余图在 $x$ 还有 $m_x$ 对，则局部系数之比是

$$
2^{-k_x}m_x!/(m_x+k_x)!
=2^{-k_x}\int u^{m_x}d\lambda_{k_x}(u).
$$

每个余半边得 $p_x=\sqrt u$，从而有 (2)。新图仍保留活跃与未活跃的全部源，这对下步比较很重要。

在 $c\equiv1$ 时，将 (2) 中标记的两个源标签换成 $Y_i,Y_j$ 外腿并去掉 $h_i h_j$。两条 $Y$ 腿必须互连，因为其他源都沿 $X$。故内层的游走和正是 $Z_h(0)K_h(i,j)$。对一般 $c(s)$，取共同幽灵点，把源视为带偏移的边。由[纯虚偏移比较](potential.md#纯虚偏移的单调性)，所有耦合逐项减小时有

$$
\frac{\mathscr Z_p(c(s))}{\mathscr Z(c(s))}
\le \frac{\mathscr Z_p(\mathbf1)}{\mathscr Z(\mathbf1)}.
$$

因 $d_{ij}=c_{ij}'(s)\ge0$ 在 $s\ge0$，(2) 除以 $\mathscr Z(c(s))$ 再对 $s\in[0,1]$ 积分，即证 (1)。没有假设不同开路独立，也没有把任意非负矩阵 $c$ 都当作真实相位。

## 转为体压强

齐次场 $h>0$ 在 $\mathbb Z^3$ 的自由极限仍记 $K_h$，令 $M(h)$ 为纵向均值。对任意 $\mu\in\mathbb R$ 有

$$
\boxed{\quad
g_\beta(\mu)\ \le\
\frac{h^2}2 \sum_{x\in\mathbb Z^3} K_h(0,x)
       [\cosh(\mu x_1)-1].\quad}\tag{3}
$$

右侧允许无穷大。此处不要求自由有限盒与全空间横向核逐项单调。

先固定长度 $L\ge3$，横截面 $B_R$。不妨 $\mu>0$。令 $N=L-2$，$\mu_L=\mu N/L$。按[接线层比较](potential.md#切成接线层)，取 $R\to\infty$ 时

$$
g_\beta(\mu_L)\le
\liminf_{R\to\infty}\frac1{L|B_R|}
 \log\frac{Z_L^{(R)}(-\mathrm i\mu N)}{Z_L^{(R)}(0)} .
$$

将端平面删去，等价于在第 $1,L-1$ 层各加 $\beta$ 的纵场，源相位分别为 $0,\mu N$。记这两个端场之和为 $b$。把内层普通边扩展成越来越大的自由立方体，所有点再加 $h$。为控制侧面，固定整数 $A\ge1$，取仅依赖时间的有限支撑折线 $v_s$。其在 $s\le1$ 时为零，从 $s=1$ 到 $s=L-1$ 每步增长 $\mu$，之后以每步 $\mu/A$ 下降至零并保持为零。令

$$
\psi_{(s,y)}=v_s\mathbf1_{\{y\in B_R\}}.
$$

原有及新增源在端场支撑上使用同一相位。这一增边增场操作使纯虚相位的对数配分比不减。用 (1)，并用横向核随非负场下降，将 $K_{h+b}$ 逐项放大为 $K_h$，系数仍为 $(h+b_i)(h+b_j)$。

先在固定 $R,L,A$ 下取自由大盒极限。无限体积横向核有极限，因为它是两个单调余弦矩之差。有限盒外尾和也可控。具体地，齐次 $h$ 下所有有限盒的 $K_h(i,j)$ 都有统一的指数上界，见下段独立证明。因此可直接取全空间卷积。除以 $|B_R|$ 并令 $R\to\infty$，横向位移为固定值时一对点跨过 $B_R$ 侧面的比例趋零。因时间相位仅有有限个非零层，且 $K_h$ 可和，用支配收敛消去侧面。结果为

$$
g_\beta(\mu_L)\le \frac1{2L}\sum_{x}K_h(0,x)
\sum_{s\in\mathbb Z}(h+b_s)(h+b_{s+x_1})
           [\cosh(v_s-v_{s+x_1})-1],
$$

其中 $b_s=\beta\mathbf1_{\{s=1,L-1\}}$。假设 (3) 右侧有限。含 $b$ 的项只有至多四个时间值，且 $|v_s-v_{s+x_1}|\le\mu|x_1|$，所以这些项在 $L\to\infty$ 时消失。对 $d=|x_1|>0$，将 $v_s-v_{s+d}$ 写成 $d$ 个步长之和后用凸性，得

$$
\frac{1}{L}\sum_s [\cosh(v_s-v_{s+d})-1]
\le\frac NL\big[\cosh(\mu d)-1+
 A\{\cosh(\mu d/A)-1\}\big].
$$

右端至多 $2[\cosh(\mu d)-1]$。先令 $L\to\infty$，利用 $g_\beta$ 有限凸因而连续，再令 $A\to\infty$ 即得 (3)。外部的慢回程是为了允许在全格加场后仍以有限横截面作比较，不能直接把分片常值的无限平面相位当有限支撑。

## 正场统一衰减

为上段所需的极限，下面仅证固定 $h>0$ 下的一致指数衰减，不主张最优指数。对路径的弱化模型记 $P(p)=\log Z_p(h)-\log Z_p(0)$。由[横向逐步削弱](transverse.md#有限图证明)的同一单调性与接触项，对每点都满足

$$
\partial_{p_i} P(p)\ge h m_{p,i}\ge c_h h^2 p_i,
\qquad c_h=e^{-h-6\beta}/2 .
$$

所以 $P(\mathbf1)-P(p)\ge c_h h^2\sum_i(1-p_i^2)/2$。在 (2) 的实场路径展开中，给定几何游走，零场标记 $u_i=p_i^2$ 的联合权等于 $\prod_i d\lambda_{k_i}(u_i)$ 乘上 $Z_p(0)$。对 $k_i\ge1$，条件于其余标记，$u_i\le1/2$ 的概率至少 $\tfrac12e^{-6\beta}$。事实上单独的归一化 $\lambda_{k_i}$ 对此事件给质量 $1-2^{-k_i}$，只改变这一点的 $Z_p(0)$ 比值损失至多 $e^{6\beta}$。故在给定游走的零场标记律下，

$$
\mathbb E_{\rm mark}\exp\!\left[-\tfrac{c_h h^2}2\sum_i(1-u_i)\right]
\le \left[1-\tfrac12e^{-6\beta}(1-e^{-c_h h^2/4})\right]^{|\operatorname{range}\gamma|}.
$$

逐个点条件化即可，所用条件概率下界对更粗的条件也保持。归一化正场游走权与零场之比恰是 $e^{P(p)-P(\mathbf1)}$，因此正场横向核受零场核乘上述括号的距离次幂控制。这里用到了游走访问的不同点数至少是两端的格点距离加一。

## 屏蔽判据

写

$$
c_h(n)=\sum_{y\in\mathbb Z^2}K_h(0,(n,y)),
\qquad
m_T(h)=\sup\{s\ge0:\sum_n c_h(n)e^{s|n|}<\infty\}.
$$

固定 $h>0$ 时 $m_T(h)>0$。齐次场保持格点反射正性，且 $\langle Y\rangle_h=0$。与[自由态的平面谱矩](../infrared/scale.md#频率比较)相同，时间整层与半层反射给 $c_h(n)=\int_{[0,1)}r^{|n|}\,d\nu_h(r)$，其中 $r\le e^{-m_T(h)}$ 几乎处处。最后一点由定义及几何级数直接推出。统一衰减使全空间 Ward 等式成立，$\sum_n c_h(n)=M(h)/h$。当 $0<\mu\le m_T(h)/2$，每个谱分量的加权和与原和之比至多

$$
\frac{(1-r)^2}{1-2r\cosh\mu+r^2}
=\left(1-\frac{\sinh^2(\mu/2)}{\sinh^2((-\log r)/2)}\right)^{-1}
\le\frac43 .
$$

$r=0$ 按极限读取。结合 (3) 得

$$
g_\beta(\mu)\le hM(h)/6\qquad(2|\mu|\le m_T(h)). \tag{4}
$$

因此，一个充分的横向质量下界为

$$
m_T(h)\gtrsim (h M(h))^{1/3}\quad(h\downarrow0).\tag{5}
$$

确实 $M(h)$ 递增且 $M(h)/h$ 递减，故在正轴连续，$h M(h)$ 可遍取足够小的正值。选 $h$ 使 (5) 的右端含比较常数后为 $2|\mu|$ 即得 $g_\beta(\mu)\lesssim|\mu|^3$。由[传递谱等价条件](potential.md)可返回全尺度扭角上界。若 (5) 未能证明，(4) 仍给反向的必要信息。若某列 $\mu\downarrow0$ 使 $g_\beta(\mu)/\mu^3\to\infty$，则取 $hM(h)=3g_\beta(\mu)$ 有 $m_T(h)/(hM(h))^{1/3}\to0$。这里没有将低于目标的固定场衰减界当成 (5)。
