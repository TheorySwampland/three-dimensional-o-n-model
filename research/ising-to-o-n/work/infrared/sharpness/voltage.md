# 带场角流的单边温度响应

在有限铁磁 XY 图，取两组非负场 $u,v$，$h=u+v$，方向均为角零。记 $Y_i=\sin\theta_i$，$Y_u=\sum_i u_i Y_i$，$K_{ij}=\langle Y_iY_j\rangle_h$。沿用[带电容量](../../lee/phase/flow.md)的记号

$$
T=u^{\mathsf T}K v,\qquad U=Ku,\quad V=Kv,\quad m=U+V,\qquad
j_{ij}=J_{ij}\langle\sin(\theta_i-\theta_j)Y_u\rangle_h .
$$

全局转角 Ward 式给 $m_i=\langle\cos\theta_i\rangle_h$。对内部正耦合边 $e=(i,j)$ 置

$$
\rho_e=\langle\cos(\theta_i-\theta_j)\rangle_h,\quad
H_e=\langle\cos(\theta_i+\theta_j)\rangle_h,\quad
D_e=U_i V_j-U_j V_i .
$$

只对这一条内部边的耦合求偏导，保持场不动，则

$$
\boxed{\qquad
\partial_{\log J_e} T\ \ge\max\left\{\frac{|j_{ij}|^3}{J_e^2 m_i^2m_j^2},\quad
\frac{J_e D_e^2}{H_e}\right\}.
\qquad}                                                                      \tag{1}
$$

并且对所有实数 $a,b$ 有

$$
(a j_{ij}+b J_e D_e)^2
\le J_e(\rho_e a^2+2m_i m_j a b+H_e b^2)\,\partial_{\log J_e}T .                \tag{2}
$$

分母为零时 (1) 对应分子也为零，商取零。以下用同一个边副本上的三个条件读数证明。

## 双副本与副本标记

给全部源边加同一鬼点 $g$，每个 $i$ 由两条分别带标号的边 $gi$ 承载 $u_i,v_i$，正向从 $g$ 到 $i$。在单份 Fourier 流中记 $Q$ 为所有 $u$ 边的正向净流。实角微分给 $\mathbb E Q^2=T$ 和 $\mathbb E I_eQ=j_{ij}$，见[两源相位的曲率](../../lee/phase/rayleigh.md)。

取两份独立流，合并重数为 $M$，每条边的副本随机编号。给定 $M$ 后，和向 $\alpha$ 与差向 $\delta$ 独立，都是全图均匀平衡定向。设 $Q_\alpha$ 为 $\alpha$ 在 $u$ 边的净流，正是两份 $Q$ 之和。$\alpha$ 在 $g$ 以外各点作独立均匀入出配对。对 $e$ 上的一个指定副本 $c$，置

$$
p_c=\Pr(c\text{ 所在迹到达 }g\mid M),\qquad
d_c=\mathbb E[\alpha_c Q_\alpha\mid M].
$$

由[端点和定向偏差](terminal.md) (2)，$|d_c|\le p_c^2$。记 $\mathcal E$ 为先对 $e$ 上所有编号副本求和，再取重数期望。有

$$
\begin{array}{lll}
\mathcal E 1=2J_e\rho_e,&
\mathcal E p=2J_e m_i m_j,&
\mathcal E p^2=2J_e H_e,\\
\mathcal E d=2j_{ij},&
\mathcal E (dp)=2J_e D_e,&
\mathcal E d^2=2\partial_{\log J_e}T.
\end{array}                                                               \tag{3}
$$

第一列由两份独立物理流相加并用实相位导数或箭头计数。末项是[电流的单边导数](../../continuity/cumulant.md#增边导数)，也可把两份 $Q^2$ 之差写成 $Q_\alpha Q_\delta$，把两份边数之差写成 $\sum_{c\in e}\alpha_c\delta_c$，相乘取期望。

其余三项删去指定副本，余图定向数记 $N$。删边重数因子是 $J_e/2$。对一层方向，总定向数为 $2 N_{i-j}$；若带 $p$ 标记，定向数乘 $p$ 为 $2N_{i+j-2g}$，即切开两端要求两端都通到 $g$，反转其中一段后成为两同号外端。带一个或两个 $p$ 标记时，两套定向分别反换为物理流，物理源分别是

$$
(i-g,\ j-g)\quad\text{或}\quad (i+j-2g,\ 0),
$$

允许全反向或交换两份。故给出 (3) 的两项。

对 $dp$，让 $d$ 在 $\alpha$ 层，$p$ 在独立 $\delta$ 层。固定 $\alpha_c=+1$ 时，剩余 $\alpha$ 净出量 $j-i$，$\delta$ 切开后净出量 $i+j-2g$，反解物理源为 $j-g,\ g-i$。剩余的 $Q_\alpha$ 读作两个物理源上的 $u$ 边净流之和。具体地，以真空配分函数为分母，单份源 $g-x$ 上的带 $Q$ 质量为 $U_x$。这是因为该方向流和对应角积分插入 $z_x\bar z_g$，各 $u$ 边上计净量等于插入 $-\mathrm i Y_u$，用反射对称即可；反向源则给 $-U_x$。所以带 $Q_\alpha$ 的总质量是 $U_i m_j-U_j m_i=D_e$。$\alpha_c=-1$ 时由 $\alpha$ 整体反向给同一贡献，得到 (3) 余项。

由 $|d|\le p^2$ 和 Hölder，

$$
|\mathcal E d|^3\le (\mathcal E d^2)(\mathcal E p)^2 .
$$

又由 Cauchy–Schwarz，$|\mathcal E [(a+b p)d]|^2\le \mathcal E (a+b p)^2\,\mathcal E d^2$。代入 (3) 即得 (1)–(2)。这也从带标记边副本重新给出 $|j_{ij}|\le J_e H_e$。

## 一种温区比较

设两组场支撑不交，取 $\phi$ 在 $u$ 支撑为一、$v$ 支撑为零，其他点任取。令 $J_e=\beta b_e$，场先固定。由[守恒流](../../lee/phase/flow.md#守恒流)有 $T=\sum_e j_e\nabla_e\phi$，每条内部边一次。用 (1) 第一项再作 Hölder，得

$$
T^3\le (\partial_{\log\beta}T)
\left(\sum_{e=ij}J_e m_i m_j |\phi_i-\phi_j|^{3/2}\right)^2 .
$$

若 $T>0$，对 $0<a<b$ 用 $m_i(\beta)\le m_i(b)$ 后积分，有

$$
T(a)\le
\frac{\sum_{e=ij}J_e(b)m_i(b)m_j(b)|\phi_i-\phi_j|^{3/2}}
     {\sqrt{2\log(b/a)}}.
$$

两标签固定端可在这条结论中把非负场趋于无穷，或直接作固定角收缩。这里需要温区宽度，不直接给出同温度的三维临界曲率上界。
