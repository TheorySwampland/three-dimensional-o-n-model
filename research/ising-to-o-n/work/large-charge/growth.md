# 用齐次偏移下的净荷涨落定位增压的慢谱

考虑三维最近邻铁磁 XY，先在任一有限自由方截面 $B=B_R$ 上工作，$N=|B|$。时间取原格点步长，先取无限时间。有限柱定理只要求 $\beta>0$，不需要截面平移对称性。临界推论取 $\beta=\beta_\chi$。正场沿余弦方向，$h>0$。化学势 $v$ 在全柱取同一值。

## 定量结论

令 $D_N(\mu,h)$ 为保持 $h$ 时从偏移零到 $\mu>0$ 的每点增压，$M_N(h)$ 为偏移零时的截面平均磁化。记 $m_N(v,h)$ 为时间割面总荷在齐次 $v,h$ 下的可见能隙。它也等于[横向总自旋的可见能隙](dispersion.md)，下文给出两个谱的关系。对每一固定截面，
$$
 \boxed{\quad
 \log\!\left(1+\sqrt{\frac{D_N(\mu,h)}{h M_N(h)}}\right)
 \le \int_0^\mu\coth\!\left(\frac{m_N(v,h)}2\right)\,dv .
 \quad}                                                              \tag{1}
$$
更强的是增压本身有正谱分解 $D_N=\mathcal D_N((0,\infty))$。对所有 $\ell>0$ 同时有
$$
 \boxed{\qquad
 \frac{\mathcal D_N((0,\mu/\ell])}{D_N}
 \ge e^{-\mu-2\ell}-\sqrt{\frac{h M_N(h)}{D_N}} .
 \qquad}                                                             \tag{2}
$$
$\mathcal D_N$ 对齐次偏移 $0\le v\le\mu$ 作加权积分。

全格自由穷竭记 $M(h)$ 为实场磁化。对每个 $0<\mu\le1$ 取唯一的 $h_\mu>0$ 满足
$$
 h_\mu M(h_\mu)=\mu^3,\qquad T=\frac{g(\mu)}{\mu^3}.
$$
由磁化连续、非负、不减且正场时严格正，该选择存在唯一。若 $T$ 足够大，则在此场值对一切充分大的**自由横截面**，
$$
 \begin{aligned}
 \int_0^\mu \frac{dv}{m_N(v,h_\mu)}&\ge c\log T,\\
 \frac{\mathcal D_N((0,\mu/\ell])}{D_N}&\ge c e^{-2\ell}
       &&(1\le\ell\le (\log T)/8).
 \end{aligned}                                                        \tag{3}
$$
尤其有某个 $0<v<\mu$ 满足 $m_N(v,h_\mu)\le 8\mu/\log T$。常数与 $\mu,N$ 一致，截面阈值可依赖 $\mu$。**不需要纪录性或 $Q$ 有界**。若仍取较强的场 $hM(h)=g(\mu)$，则在 $T/Q(h)$ 足够大时同样有 $m_N(v,h)\le C\mu/\log(T/Q(h))$，见末节。后者和[同倾斜双流](dispersion.md)中 $(\log T)^{1/5}$ 的估计取偏移的区间不同。

## 两个传递位置

写 $D$ 为时间卷积算子，$U$ 为层内能量，$X=\sum_{x\in B}\cos\theta_x$，$Y=\sum_{x\in B}\sin\theta_x$，$Q_{\rm rot}$ 为整层旋转荷。定义
$$
 S_v=e^{vQ_{\rm rot}/2}D^{1/2}e^{(U+hX)/2},\qquad
 B_v=S_v S_v^*,\qquad A_v=S_v^*S_v .
$$
$A_v=e^{hX/2}e^{vQ_{\rm rot}}K_R e^{hX/2}$，$B_v$ 的位置在时间边中点。两者的非零谱相同。用 $\lambda_v,b_v$ 表示 $B_v$ 的首值和 Fourier 系数为正的单位首向量。令
$$
 D_N(v,h)=N^{-1}\log(\lambda_v/\lambda_0),\quad
 j(v)=\partial_v D_N(v,h),\quad
 V(v)=N^{-1}\operatorname{Var}_{v,h} q_0 ,
$$
其中 $q_k$ 是第 $k$ 个时间割面的总荷。按[单层分布](interface.md)，$q_0$ 的律是 $b_v$ 的 Fourier 系数平方在总荷下的像。固定截面时，时间卷积的 Fourier 系数有阶乘衰减，$B_v$ 正紧、无核、矩阵元严格正，首值单重。实参数紧区间上有正的首值隔离和局部解析首投影。因此以下各导数存在，且
$$
 j(v)=N^{-1}\langle b_v,Q_{\rm rot} b_v\rangle,\qquad j(0)=0.
$$

置 $P_v=B_v/\lambda_v$，$w_v=(Q_{\rm rot}-N j(v))b_v$，令 $\nu_v$ 为 $-\log P_v$ 在 $w_v$ 上的谱测度除以 $N$。其总量是 $V(v)>0$，支撑下端是 $m_N(v,h)>0$。由 $B'_v=(Q_{\rm rot}B_v+B_v Q_{\rm rot})/2$，在 $b_v^\perp$ 上有
$$
 b'_v=\tfrac12(1-P_v)^{-1}(1+P_v)w_v,\qquad
 j'(v)=\int\coth(E/2)\,d\nu_v(E).
                                                                    \tag{4}
$$
这里导数取实 Fourier 向量，首态单位化给 $\langle b_v,b'_v\rangle=0$。也可将 (4) 写成 $\sum_{k\in\mathbb Z}\operatorname{Cov}_{v,h}(q_0,q_k)/N$，因各项为 $\int e^{-|k|E}\,d\nu_v(E)$。

取 $A_v$ 的首向量 $\psi=S_v^*b_v/\sqrt{\lambda_v}$ 和任一非首单位本征向量 $\phi$，本征值为 $\lambda_v r$，$0<r<1$，对应的 $B_v$ 单位向量为 $c=S_v\phi/\sqrt{\lambda_v r}$。以 $Q_{\rm rot}=-\mathrm i\sum_x\partial_{\theta_x}$ 为约定，有
$$
 S_v^* Q_{\rm rot}S_v
 =A_v(Q_{\rm rot}+\mathrm i hY/2)
 =(Q_{\rm rot}-\mathrm i hY/2) A_v .
$$
取 $\phi,\psi$ 间矩阵元，消去 $\langle\phi,Q_{\rm rot}\psi\rangle$，得到
$$
 |\langle c,Q_{\rm rot} b_v\rangle|^2
     =\frac{h^2 r}{(1-r)^2}|\langle\phi,Y\psi\rangle|^2 .
                                                                    \tag{5}
$$
这些本征向量在微分算子定义域内，由正本征值方程、卷积的阶乘平滑及光滑乘子即可。因 $r/(1-r)^2$ 严格正，两个可见谱的支撑相同。定义
$$
 \mathcal D_N(I)=\int_0^\mu(\mu-v)
       \int_I\coth(E/2)\,d\nu_v(E)\,dv .
$$
谱测度对 $v$ 弱可测，可先对 $P_v$ 的连续函数用多项式逼近，再用单调类。由 (4) 及 $D_N(0,h)=j(0)=0$ 得上述总量等式。

## 方差的增长受均荷约束

对 $0\le a\le b$ 有
$$
 |V(b)-V(a)|\le j(b)-j(a).
                                                                    \tag{6}
$$
先取两端自由的有限时间柱，给任一割面增加非负偏移。按[割面实根的移动 (5)](crossing.md)，在有限实稳定多项式逼近中，中央割面荷的律是固定整数平移加独立 Bernoulli 和，且每个按序排列的参数 $p_i$ 都不减。于是方差变化的绝对值不超过均荷变化，因为 $p\mapsto p(1-p)$ 在 $[0,1]$ 上为 $1$-Lipschitz。逐割面从 $a$ 增到 $b$，再去掉多项式截断，取无限时间首投影并除以 $N$ 即得 (6)。这里只用有限图的嵌套割面，不依赖横向周期边。关键是右侧的均荷增量望远镜求和，没有柱长因子。

还需初值估计
$$
 V(0)^2\le \tfrac12 h M_N(h)\, j'(0),\qquad
 \mu V(0)\le \sqrt{h M_N(h)\,D_N(\mu,h)} .                            \tag{7}
$$
取 $v=0$，以 $\sigma$ 记 $A_0/\lambda_0$ 在 $Y\psi$ 上的谱测度乘 $h^2/N$。由 (5)，$V(0)=\int r/(1-r)^2\,d\sigma$，$j'(0)=\int r(1+r)/(1-r)^3\,d\sigma$。齐次实场 Ward 式给
$\int(1+r)/(1-r)\,d\sigma=h M_N(h)$。的确，在有限自由柱对中央层的 $Y$ 作整体旋转分部积分，然后对第二个 $Y$ 所在时间求和，首投影给几何级数，固定截面的谱隙允许截尾。于是用 Cauchy 不等式并用 $r/(1-r^2)\le (1+r)/(2(1-r))$ 即得第一式。由[整数流的二倍偏移界](../continuity/cumulant.md)，在固定截面也有 $D_N(2t,h)\ge4D_N(t,h)$，因为该式在时间取极限前成立。反复对半即得 $j'(0)\le 2D_N(\mu,h)/\mu^2$，证明 (7)。

## 只留下慢谱的贡献

由 (4)、(6)，
$$
 \partial_v\log(V(0)+j(v))\le \coth(m_N(v,h)/2).
$$
积分，再用 $j(\mu)\ge D_N(\mu,h)/\mu$ 和 (7) 得 (1)。对于更细的 (2)，置
$$
 d=1+2\ell/\mu,\qquad
 R_\ell(v)=\int_{0<E\le\mu/\ell}\coth(E/2)\,d\nu_v(E).
$$
因 $\coth(E/2)\le1+2/E$，
$$
 j'(v)\le d(V(0)+j(v))+R_\ell(v).
$$
乘 $e^{-dv}$ 后积分得到
$$
 j(v)\le V(0)(e^{dv}-1)+\int_0^v e^{d(v-u)}R_\ell(u)\,du .
$$
在 $[0,\mu]$ 再积分一次，
$$
 D_N(\mu,h)\le e^{d\mu}
      \big[\mu V(0)+\mathcal D_N((0,\mu/\ell])\big] .                   \tag{8}
$$
整理并代入 (7) 即得 (2)。

## 无条件的临界推论和缺口

由[正场增压与自由横截面极限](../lee/stiffness.md)，固定 $\mu,h>0$ 时 $\lim_N D_N(\mu,h)\ge g(\mu)$。又 $M_N(h)\le M(h)$，逐点由增边增场至全格得出。故在 $h=h_\mu$ 时充分大截面有 $h M_N(h)/D_N\le 2/T$。代入 (1)、(2) 并用 $\coth(x/2)\le1+2/x$ 即得 (3)。对每个固定 $\mu$ 先选场，再放大自由截面。若 $T\to\infty$，最后才让 $\mu$ 趋零。

若改取 $h M(h)=g(\mu)$，则 $\limsup_N j'(0)\le \rho(h)$，由二倍偏移界先用任意 $t>0$ 的 $2D_N(t,h)/t^2$ 作上界，送截面至无穷再送 $t\downarrow0$。用 (7) 第一式得到
$$
 \limsup_N\frac{\mu V(0)}{D_N(\mu,h)}
       \le (Q(h)/T)^{1/3},\qquad Q(h)^2=\rho(h)^3/(hM(h)).
$$
故 (8) 在 $\ell=\tfrac1{12}\log(T/Q(h))$ 时给出开头较强场的结论。

特别地，原题现在只需在 $h_\mu M(h_\mu)=\mu^3$ 证明
$\liminf_{R\to\infty}\int_0^\mu m_N(v,h_\mu)^{-1}\,dv\le C$，或只在某个固定 $\ell\ge1$ 控制 (2) 左边的截面下极限严格低于 $e^{-1-2\ell}$ 且留有一致余量。临界性用于选取 $\beta_\chi$ 时的[三次增压与扭角归约](proof.md)及其临界后果。上述有限图障碍在有序相也成立，故尚须用临界性排除正场倾斜柱的慢谱。这里没有推断零场的扇区能量就是 $m_N(v,h)$。
