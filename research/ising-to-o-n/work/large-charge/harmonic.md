# 正场相位曲率的逐边平方与二荷响应

取有限无自环铁磁 XY 图。普通边 $ij$ 强度 $J_{ij}\ge0$，另有固定角标签 $a$，用 $h_x^a\ge0$ 将其接到点 $x$。令 $h_x=\sum_a h_x^a$，在全部标签同向时记
$$
 m_x=\langle\cos\theta_x\rangle,\qquad
 K(x,y)=\langle\sin\theta_x\sin\theta_y\rangle,\qquad
 H_{ij}=\langle\cos(\theta_i+\theta_j)\rangle.
$$
$H_{ij}$ 是把两单位同号荷放在邻点的响应，$0\le H_{ij}\le m_i m_j$，见[带电容量 (2)](../lee/phase/flow.md)。以下保留 $H_{ij}$，不把它放大为磁化的乘积。

## 有限图结论

对复数 $f_a$ 令
$$
 \mathcal V(f)=\frac12\sum_{a,b}(h^a)^\mathsf T K h^b\, |f_a-f_b|^2,
 \qquad \operatorname{osc} f=\max_{a,b}|f_a-f_b|.
$$
实值时这是各标签以速度 $f_a$ 转角的相位曲率。对每条普通边有
$$
 \boxed{\begin{aligned}
 0\le\partial_{J_{ij}}\mathcal V(f)
 &=\left[\left|\sum_{\alpha}f_{a(\alpha)}d_\alpha\right|^2\right]_{ij}
 \le (\operatorname{osc} f)^2 H_{ij},\\
 0\le\partial_{J_{ij}}\sum_x h_x m_x
 &=\left[\sum_{\alpha}d_\alpha^2\right]_{ij}
 \le 2 H_{ij}.
 \end{aligned}}                                                         \tag{1}
$$
右边用同一个带两条标记腿的正线性泛函，下节给出构造。特别地当只有两个标签 $u,v$ 时，取 $f=1,0$ 即得
$$
 0\le\partial_{J_{ij}}(u^\mathsf T K_{u+v}v)\le H_{ij}.
$$
这里若另加背景场，则该背景也是标签，不能直接把单个交叉项的导数当成 (1) 的非负平方。

## 两条标记腿

写 $Z$ 为全部标签同向的配分函数。把每条标签边作为独立边，角差取内点减去标签角。令 $D_e x$ 表示普通角差或标签边内点的角，$J_e$ 也包含标签边的场强。按[相位 Rayleigh 比较](../lee/phase/rayleigh.md)的双份展开写
$$
 c_n=\prod_e\frac{(2J_e)^{n_e}}{n_e!},\qquad
 P_n(x)=\prod_e\cos(D_e x)^{n_e},\qquad
 W_n=\int \cos x_i\cos x_j P_n(x)\,dx ,
 \qquad [F]_{ij}=Z^{-2}\sum_n c_n W_n^2 F(n).
$$
两条额外标记腿分别在 $i,j$，原标签边副本各有独立标号 $\alpha$，$a(\alpha)$ 是对应标签。$W_n$ 是各副本和两条额外腿独立公平定向后在每个内点平衡的概率。不在固定端要求平衡。若 $W_n=0$，一切把这些余弦换成正弦的积分也为零，以下只需考虑 $W_n>0$。

给定平衡，均匀选定向，再在内点独立均匀配对入边和出边。对两个不同外腿 $u,v$，以 $p_{uv}$ 表示互配概率。外腿方向符号 $\sigma_u$ 的参考方向一致，故
$p_{uv}=-\mathbb E_n[\sigma_u\sigma_v]$。这是因为给定无向配对后，各开迹可以独立公平反向，内点配对数只依赖度数。于是将任意两条外腿余弦换成正弦，积分为 $W_n p_{uv}$，见[配对终点](../lee/partner.md)。定义
$$
 d_\alpha=p_{i\alpha}-p_{j\alpha},\qquad p=p_{ij}.
$$
$i,j$ 在这里专指两条额外标记腿。其余端点仅为原标签边副本。每次配对中标记腿必有唯一终点，所以
$$
 \sum_\alpha p_{i\alpha}=\sum_\alpha p_{j\alpha}=1-p.
$$
将一份自旋写成 $x+y$、另一份写成 $x-y$，分别展开第一份的余弦和正弦乘积，只换奇数条腿时积分为零。因此
$$
 \langle\cos\theta_i\cos\theta_j\rangle=[1+p^2]_{ij},\qquad
 \langle\sin\theta_i\sin\theta_j\rangle=[2p]_{ij},\qquad
 H_{ij}=[(1-p)^2]_{ij}.                                                 \tag{2}
$$
这不是把 $[\cdot]_{ij}$ 当作归一化概率。

## 相位与磁化的两个导数

先令 $f$ 实，标签转角 $t f_a$，写 $Z(t)$ 为所得配分。记 $P_n(x;t)$ 为 $P_n$ 中各标签边的角换成 $x_u-t f_a/2$ 的结果，$u$ 为内点。由[相位比较 (1) 的平方展开](../lee/phase/rayleigh.md)，在此普通边没有自身相位，
$$
 \partial_{J_{ij}}\log\frac{Z(0)}{Z(t)}
 =\frac{2}{Z(0)Z(t)}\sum_n c_n
  \left(\int \sin(x_i-x_j)P_n(x;t)\,dx\right)^2 .
$$
每个括号在 $t=0$ 消失。将 $\sin(x_i-x_j)$ 拆为两项，括号的一阶导数恰为
$W_n\sum_\alpha f_{a(\alpha)}d_\alpha/2$。在零点取二阶导数，得到 (1) 首式的等号。复值 $f$ 分别处理实部、虚部再相加。由上节两个等总量的非负测度，对任一 $n$ 有
$$
 \left|\sum_\alpha f_{a(\alpha)}d_\alpha\right|
 \le (1-p)\operatorname{osc} f.
$$
配合 (2) 得上界。

对第二式，在同场双份展开里用两个余弦差的乘积表示协方差，得
$$
 \partial_{J_{ij}}m_u=\frac{2}{Z^2}\sum_n c_n
   \left(\int\sin x_u\sin(x_i-x_j)P_n(x)\,dx\right)^2.
$$
乘 $h_u^a$ 并求和。在每一项中，将 $\sin x_u$ 视为标签边 $(u,a)$ 的一条新副本，读方向而保留它的标号。若新重数为 $n'=n+\mathbf1_{(u,a)}$，则
$2h_u^a c_n=n'_{(u,a)}c_{n'}$，恰好对每个可能的标号计一次。积分为 $W_{n'}d_\alpha$，得第二个平方恒等式。由
$\sum d_\alpha^2\le\sum(p_{i\alpha}^2+p_{j\alpha}^2)\le2(1-p)^2$
得到上界。以上有限图展开可逐项微分，因任意固定阶导数至多增加重数的多项式，仍有阶乘支配。零耦合可由连续性取到。

## 固定端与整段减弱

取 $\beta=\beta_\chi$ 的题设标准柱，$T=\mathcal T_R$。令
$$
 k=\lfloor R/4\rfloor,\qquad
 U_k=\langle\cos(\theta_0+\theta_{e_1})\rangle_{Q_k^{+}},
$$
即立方体外均固定于零角。在[中段切割](mark.md)中令 $n=2\lfloor R/2\rfloor$，对一层的横边及下一步时间边减去 $0\le\Delta_e\le\beta$，沿时间重复，$J_e=\beta-\Delta_e$。则对充分大 $R$，
$$
 \boxed{\quad (T-t_n(J))_+\le(n+1)U_k\sum_e\Delta_e .\quad}             \tag{3}
$$
事实上只在原柱的中间 $n+1$ 层减弱两端都在其中的边。对任意被改动的边 $ij$，把两个同向固定端认成共同幽灵点。补齐缺边，在 $i+Q_k$ 外全部固定到该点，按 Ginibre 只会增大 $H_{ij}$。原端面都在此盒外，立方对称给 $H_{ij}\le U_k$。积分 (1) 后把中段两面分别锁到相应端，曲率只增不减，得 (3)。特别是 $U_k\le W_{k-1}^2$，$W_r$ 是正边界中心磁化。若 $T$ 创纪录，每步总减量至多 $c T/(R U_k)$ 时按[中段切割的谱推论](mark.md)有 $R E_q(J)\le C q$，$1\le q\le\lfloor T\rfloor$。这里没有假设 $U_k/W_{k-1}^2$ 趋零。

## 保留有限频率的正场温度窗口

采用[温度比较](thermal.md)的全格记号，从 $\beta=\beta_\chi$ 减小逆温度到 $b=\beta-s\ge\beta/2$。固定齐次场 $0<h\le1$，写
$$
 H=\langle\cos(\theta_0+\theta_{e_1})\rangle_{\beta,h},\qquad
 V_b(t)=h^2\sum_x K_{b,h}(x)(1-\cos(t x_1)).
$$
无下标读数 $V(t),\rho,A,\chi,M,\xi,D,\delta,Q$ 均在 $\beta$ 取值，其中 $A=hM$，$\rho=A\xi^2$，$D=hM-P(h)$，$\delta=D/A$，$Q=A\xi^3$。有
$$
 \boxed{\begin{aligned}
 0\le V(t)-V_b(t)&\le 12sH,\\
 0\le A-A_b&\le 6sH,\qquad D_b\le D+3sH .
 \end{aligned}}                                                        \tag{4}
$$
给有限盒每个点独立的标签和速度 $f_x=e^{\mathrm i t x_1}$，在 (1) 用 $\operatorname{osc}f\le2$，再对普通边求和除以体积。$H_{ij}$ 可增边至临界同场全格读数 $H$，因这相当于加一个公共幽灵点的零场插入。由固定正场下的[统一指数衰减](../lee/screen.md)可取自由穷竭极限，得前两项。最后，任一边的同场点积恰为 $2K(i,j)+H_{ij}$，横向核不超过相同图零场的单分量核。因此正场相对于零场的点积增量至多 $H$，积分普通边导数得 $P_\beta(h)-P_b(h)\le3sH$。由 $A_b\le A$ 即得末式。

设 $m=m_T(\beta,h)$ 是**正场**横向核的轴向指数矩收敛半径，取 $h$ 充分小使 $0<m\le1$，见[正场质量上界](../lee/series.md)。则
$$
 \boxed{\qquad
 0\le s\le \min\{\beta/2,\ c m^2\rho/H\}
 \quad\Longrightarrow\quad
 \rho_b\ge c'\rho,\qquad
 m_{\rm ax}(b)^2\le C\frac{D+sH}{\rho}.
 \qquad}                                                               \tag{5}
$$
这里 $m_{\rm ax}(b)$ 是亚临界零场质量。为证 (5)，用[轴向平面谱](../lee/goldstone.md)，有概率测度 $\pi$ 支于 $0\le u\le e^{-m}$，使
$$
 V(t)=A\int \frac{4\sin^2(t/2)\lambda}{1+4\sin^2(t/2)\lambda}\,d\pi(u),
 \qquad \lambda=\frac{u}{(1-u)^2},\qquad
 \int\lambda\,d\pi(u)=\xi^2.
$$
取 $t=m$，$m^2\lambda\le C$，故 $V(m)\ge c m^2\rho$。由 (4) 得 $V_b(m)\ge c' m^2\rho$，再用 $1-\cos v\le v^2/2$ 即得 $\rho_b\ge c'\rho$。代入[相对熵下界 (1)](entropy.md)，有 $g_b(\mu)\ge c''\mu^2\rho-D-3sH$。取 $\mu=m_{\rm ax}(b)$ 即证 (5)。同理在 $16\le R\le c\sqrt{\rho/(D+sH)}$ 有 $\mathcal T_R(b)\ge c R\rho$。

式 (5) 的温度宽度与[原温度窗](thermal.md)的 $1/\chi$ 之比，在没有触及 $\beta/2$ 截断时是常数倍的 $(m\xi)^2 M^2/H$。两个窗口可取较大者，且 $D_b\le D+3sH$ 在全部范围都成立。由[配对终点 (3)](../lee/partner.md) 后的等价式，$H\ge M^4$，而[临界磁化下界](../lee/transverse.md)给 $M^3\gtrsim h$，故 $D/H\le A/H\le C$。特别是若 $m\xi$ 一致离零，则取充分小的常数后，整个 $s\le c D/H$ 区间均保留半径 $c\sqrt{\rho/D}$ 处的 $c Q/\sqrt\delta$ 下界。这里没有以二阶矩长度冒充指数长度。若最慢谱所占的质量过小，也可直接在任意 $t\ne0$、$s\le V(t)/(24H)$ 时用 (4) 读出 $\rho_b\ge V(t)/(2t^2)$。

(1)–(4) 的有限图机制不区分有序相。临界点用于套用纪录荷窗和正场质量趋零，且此时 $\chi\to\infty$，$\rho\to0$。尚未证明二荷响应相对 $M^2$ 或相对正边界磁化平方必有足够的衰减，也没有排除热窗内的慢衰减。
