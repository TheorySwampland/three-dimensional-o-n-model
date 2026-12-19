# 平滑缝流的伸展指数矩

取[任意固定阶矩](moment.md)的三维零场铁磁 XY，固定 $0<\beta\le\beta_m$，无限体积自由态。仍记 $B_R=\sum_{Q_R}g(x)^2$，$L_R=(R B_R)^{1/4}$。本页给定量加强，证明对每个实光滑紧支的平面窗 $\xi$ 和体积向量场 $u$，

$$
 \boxed{\qquad
 \left\|\sum_z \xi(z/R) I_0(z)\right\|_p+
 \left\|R^{-1}\sum_{x,i} u_i((x+e_i/2)/R) I_i(x)\right\|_p
 \le C p^3 L_R,\qquad p\ge1,\quad R\ge1 .
 \qquad}                                                                  \tag{1}
$$

$C$ 只需控制 $\beta$、支撑和二阶以内的导数。因而任一左侧的未取范数读数 $X$ 满足 $\sup_R \mathbb E\exp(c|X/L_R|^{1/3})<\infty$，直接对 $p$ 作 Markov 优化即可。未得到线性指数矩或有限周期体积的同一界。

证明以[整层的鞅估计](moment.md#逐轴的鞅估计)为基础。把有限个消失矩换成 Fourier 空带，代价是时间无限支撑；时间权的两个尾分别由近零线性消失与 Schwartz 衰减控制。另用[触面边数上尾](count.md)把访问量的涨落和确定性均值分开。以下为研究推导，尚待复核。

## 只控制每个变量一次差分

只证明第一项，第二项沿轴逐层再用三角不等式。可先取正整数 $R$。令 $M_p\ge1$ 为以下读数的 $L^p$ 范数除以 $L_R$ 后的上确界与一的较大值。取所有 $R$、所有坐标方向及平移，记
$$
 F_k=\sum_z w(z) I_k(z),\qquad S_k=F_k+F_{-k-1},\qquad S=S_0 .
$$
这里取上确界的读数是 $F_0$，$w$ 支在平面半径 $10R$ 的方块，且
$$
 \|w\|_\infty,\ R\|\Delta_1 w\|_\infty,\ R\|\Delta_2 w\|_\infty,
 \ R^2\|\Delta_1\Delta_2 w\|_\infty\le1.                                  \tag{2}
$$
$\Delta_i$ 为切向单位前差分。一般固定支撑放大常数可用有限个光滑分片处理。下面的归纳中，切向第 $i$ 个差分在**垂直于第 $i$ 轴的缝**上估计，不会再对此方向作窗差分。

先有 $M_2\le C$。写 $a(h)=X_h/h^2$，由[泡图和点态界 (5)、(6)](fourth.md#薄层代价的逐壳版本)有
$$
 \sum_{h\le R,\ h\text{ 二进}} h a(h)^2\le C B_R,\qquad
 |K_{ef}|\le C a(d)d^{-3},\quad d=\max(1,|x_e-x_f|_\infty) ,                 \tag{3}
$$
其中 $K_{ef}=\mathbb E I_e I_f$。取平面光滑截断 $\eta_z=\eta(z/R)$，在窗和一个固定正比例邻域内等于一。记 $K_{zz'}$ 为缝上两条时间边的协方差。对窗内每个 $z$，由守恒
$$
 \left|\sum_{z'}K_{zz'}\eta_{z'}\right|\le C a(R)/R .
$$
确实，在整个格上取势 $\mathbf1_{t\ge1}\eta(z/R)\chi((t-1)/R)$，$\chi$ 光滑紧支，在零的邻域为一。缝上跳跃给所写的和，其余梯度支在离原窗正比例距离处，系数 $O(1/R)$，应用 (3)。再展开
$$
 \mathbb E F_0^2
 =\sum_z w_z^2\sum_{z'} K_{zz'}\eta_{z'}
   -\tfrac12\sum_{z,z'}K_{zz'}\eta_z\eta_{z'}(w_z-w_{z'})^2 .
$$
第二项按切向距离二进壳求和至多 $C\sum_{h\le C R}h a(h)$。由 (3)、Cauchy–Schwarz 及 $B_{CR}\le C'B_R$，两项之和至多 $C L_R^2$。

## 带限时间权

固定实偶 Schwartz 函数 $\psi$，Fourier 变换支在 $(-\pi/2,\pi/2)$ 内且在原点邻域等于二，采用 $\widehat\psi(p)=\int e^{ipx}\psi(x)\,dx$。对 $h=1,2,4,\ldots$ 置
$$
 \omega_h(t)=h^{-1}\psi((t+1/2)/h),\qquad
 T_h=\sum_{t\ge0}\omega_h(t)S_t .
$$
由 Poisson 求和及半格对称，$\sum_{t\ge0}\omega_h(t)=1$。令
$$
 b_h(k)=\sum_{t\ge k}(\omega_h(t)-\omega_{2h}(t)),\qquad k\in\mathbb Z .
$$
这是奇序列，$b_h(k)-b_h(k+1)=\omega_h(k)-\omega_{2h}(k)$。在 $[-\pi,\pi]$ 上后者的 Fourier 变换是
$e^{-ip/2}(\widehat\psi(hp)-\widehat\psi(2hp))$，所以 $b_h$ 的 Fourier 变换只支在 $c/h\le |p|\le C/h$ 上，且上确界至多 $C h$。还有
$$
 |b_h(k)|\le C_N\min(|k|/h,(1+|k|/h)^{-N}),\qquad
 |\Delta b_h(k)|\le C_N h^{-1}(1+|k|/h)^{-N}.                              \tag{4}
$$

按[分层守恒公式](moment.md#消去时间矩)，
$$
 U_h=T_h-T_{2h}
     =\sum_{z,i=1,2}\Delta_i w(z)\sum_{k\in\mathbb Z} b_h(k) I^{(i)}_k(z).
                                                                            \tag{5}
$$
$I^{(i)}_k$ 为第 $k$ 层切向第 $i$ 轴的整数流。这里和下文的无限时间测试均可先按绝对收敛的 $L^p$ 级数定义。单边净流的全部固定阶矩一致有界。

## 两次按块求和的常数

假定 $M_r<\infty$。当 $r\ge3$ 时令 $r_0=r,r_1=11r/12,r_2=q=5r/6$；当 $r=2$，三者全取二。下文证明
$$
 \boxed{\qquad \|U_h\|_q\le C r^2 M_r L_R(h/R)^{1/4},\qquad 1\le h\le R.\qquad}    \tag{6}
$$

与[局部块证明](moment.md#薄板的局部块)相同，取平面格上的光滑分片 $\varrho(z/h-\ell)$，支半径至多 $2h$。对每一切向方向 $i$ 定义
$$
 Z_\ell=h^{-1}\sum_{z,k} v_\ell(z)b_h(k) I_k^{(i)}(z),\qquad
 v_\ell(z)=R\Delta_i w(z)\varrho(z/h-\ell).
$$
有 $\|Z_\ell\|_r\le C M_r L_h$。确实，把时间轴再按尺度 $h$ 作光滑分片，指标为 $n$。固定 $z_i$ 时，剩余一根切向轴和时间轴上的系数满足 (2)，代价至多 $C(1+|n|)^{-2}$，由 (4) 和 $\Delta_1\Delta_2 w$ 的界得出。按 $n$ 求和，再对 $O(h)$ 个 $z_i$ 取三角不等式即可。

两块或其切向反射像的平面中心距为 $d\ge C_1h$ 时，有
$$
 |\mathbb E[Z_\ell Z_{\ell'}]|\le C L_h^2 e^{-c d/h}.                       \tag{7}
$$
按照[分离块的谱估计 (9)](moment.md#薄板的局部块)选平面中心差的最大坐标作转移法向。在时间频率支撑上，[联合谱锥](../ward/flux/cone.md)使正能量转移多出 $e^{-c d/h}$，两次时间权合计上界为 $C h^2$。两边自镜像二点、横向位置求和和两个 $h^{-1}$ 的因子都与该证明相同。无限时间支撑不影响沿切向坐标严格分离；可先截断时间，用绝对和收敛后在谱上使用完整乘子。

沿两根切向轴依次使用[半空间预测及鞅差](moment.md#逐轴的鞅估计)。具体地，已处理 $j=0,1$ 根轴时把下一轴的块坐标记为 $n$。第 $n$ 片的加权和 $Y_n$ 的 $L^{r_j}$ 范数至多 $D_j L_h C_n$，$C_n$ 是该片系数的二范数，$D_0=C M_r\ge1$。沿新轴在 $k+1/2$ 处取左半空间过滤 $\mathcal F_k$。由[整数流反射 (6)](moment.md#整数流的半空间预测)及 (7) 求行和，
$$
 \|\mathbb E[Y_n\mid\mathcal F_{h(n-l)}]\|_2
 \le C L_h C_n e^{-c l},\qquad l\ge l_0 ,
$$
$l_0$ 固定充分大。插值到 $r_{j+1}$ 时，二阶端点的权至少 $c'/r$，故该式换成 $L^{r_{j+1}}$ 后可用 $C D_j L_h C_n e^{-c'' l/r}$。$r=2$ 时直接用二阶式。

将 $Y_n$ 分成自身减去 $l_0$ 的投影，以及 $l$ 和 $2l$ 的投影差，$l=2^k l_0$。后一类固定 $l$ 后，在 $n$ 的每个模 $2l$ 类中这些差构成鞅差。故各类内的和按鞅平方估计至多多付 $\sqrt r$，再合并不同类至多付 $\sqrt{2l}$。第一类同样使用固定个模类，因为 $Y_n$ 在 $\mathcal F_{h(n+l_0)}$ 内可测。于是
$$
 D_{j+1}\le C D_j\sqrt r
        \left(1+\sum_{l=2^k l_0}\sqrt l\,e^{-c''l/r}\right)
        \le C' r D_j .
$$
这里几何和的常数与 $r$ 无关。两轴共付 $C r^2$，乘 $h/R$ 再对 $O((R/h)^2)$ 块使用系数二范数，得 (6)。

## 触面量的中心化

令 $L$ 为不超过 $R$ 的最大二次幂。恒等分解为
$$
 S=T_L+\sum_{1\le h<L,\ h\text{ 二进}} U_h+(S-T_1).
$$
最后一项沿时间求和分部，写成切向权 $\Delta_i w$ 乘正负层之差，层系数在 $k\ge1$ 上至多 $C_N(1+k)^{-N}$。其 $L^q$ 范数至多 $C q$，因为每层边权的平方和有界，适用[单层的指数估计](seam.md#估计方向方差在任意事件上的质量)。故可在 (6) 中把它归入 $h=1$ 那组。

给定顶点面折叠的无向记录 $\mathcal F$，置 $V=\mathbb E[S^2\mid\mathcal F]$。对任意 $0<d\le1$，有
$$
 |\mathbb E[S T_L\mid\mathcal F]|+
 \sum_{dR\le h<L}|\mathbb E[S U_h\mid\mathcal F]|
 +\mathbf1_{dR\le1}|\mathbb E[S(S-T_1)\mid\mathcal F]|
 \le C L_R^2 d^{-1/2}+Z,\qquad
 \|Z\|_s\le C s L_R^2\quad(s\ge1),                                        \tag{8}
$$
$Z$ 为一个不依赖 $d$ 的非负误差。该式在足够大的对称有限自由盒中使用，时间测试的有限化在下节说明。

验证 (8)。每个交叉项只来自触面迹，$S$ 的迹系数至多 $2\|w\|_\infty$。故 (5) 的 $U_h$ 项至多为
$$
 \frac C R\sum_{k\ge1}|b_h(k)|\,M(D_k),
$$
$D_k$ 为第 $k$ 层在测试的水平区域内的切向边，$M$ 为[触面边副本数](count.md)。$S-T_1$ 以快速衰减的权替代 $b_1$。为处理 $T_L$，取 $\widetilde S$ 为 $S_t$ 在 $L\le t<2L$ 的等权平均。它只用高度与 $R$ 同阶的时间边，每次系数 $O(1/R)$。差 $T_L-\widetilde S$ 再用 (5) 的守恒变形，系数由 $\omega_L$ 与该等权权重的尾和差给出，满足 (4) 第一式在 $h=L$ 的上界。因此只须处理这类切向量及 $\widetilde S$。

先在 $1\le k\le R$ 用二进层带 $l\le k<2l$，必要时裁至 $R$，以每组权的最大值放大。用 $D$ 表示一带内所用的边，由[单次标记](fourth.md#边副本的二次计数)、$g(2l e_1)\le C\sqrt{B_R/l^3}$ 和[上尾估计 (1)](count.md#结论)得
$$
 \frac{\mathbb E M(D)}R\le C L_R^2\sqrt{R/l},\qquad
 \frac{\|(M(D)-\mathbb E M(D))_+\|_s}R\le C s L_R^2\sqrt{l/R}.
$$
乘 $C_N\min(l/h,(1+l/h)^{-N})$ 再求和，对每个 $h$ 的两项分别至多 $C L_R^2\sqrt{R/h}$ 和 $C s L_R^2\sqrt{h/R}$。对 $k>R$ 按长 $R$ 的连续层分组。每组两式用 $l=R$ 的上界，时间远处的均值只会减小；第 $n$ 组还可乘 $C_N(n R/h)^{-N}$，从 $n=1$ 起。$\widetilde S$ 直接用 $l$ 与 $R$ 同阶的两式。所有涨落的正部按上述确定权相加定义 $Z$，在所有 $h$ 上求二进和保留 $C s L_R^2$ 界。均值部分只对 $h\ge dR$ 求和即得 (8)。

## 事件估计和归纳

固定 $R,r$ 时，先在时间 $[-K,K]$ 截断所有层平均。在 $t\ge0$ 的各组权上把丢弃的总权加到第零层，从而保持总权一。取 $K\ge4R^2$。尾和差 $b_h(k)$ 在 $k\ge1$ 只改变了一个至多 $C_N(h/K)^N$ 的常数，超出 $K$ 的部分为零，故 (8) 的上界保持不变，包含第一层的 $O(1/h)$ 估计，因为 $h/K\le1/(4h)$ 且在 $h\le k\le K$ 可用 $h/K\le h/k$。按绝对收敛，给定 $R,r$ 后可取 $K$ 足够大使所有 (6) 的上界至多放宽两倍，再对这些有限测试取足够大的对称自由盒，再至多放宽两倍。于是 (6)、(8) 可在同一有限概率空间求和使用，常数不依赖 $r,R$。截断只在使用完整频率乘子证明 (6) 后实施。

置 $A=C r^2 M_r\ge1$。对 $\mathcal F$ 可测事件 $B$ 记 $P=\Pr(B)$，$T=\mathbb E[V\mathbf1_B]$。对 $h\ge dR$ 的项和 $T_L$ 用 (8)，其余项由 (6) 有 $L^q$ 范数和至多 $C A L_R d^{1/4}$。故
$$
 T\le C L_R^2 P d^{-1/2}+\mathbb E[Z\mathbf1_B]
          + C\sqrt T A L_R d^{1/4} P^{1/2-1/q}.
$$
吸收平方根项，取 $d=P^{2/q}/A^2$，$P=0$ 的情形略去。把该结论应用到 $B\cap\{V>2Z\}$，得
$$
 \mathbb E[(V-2Z)_+\mathbf1_B]\le C A L_R^2 P^{1-1/q}.
$$
因此 $(V-2Z)_+/L_R^2$ 的尾概率至多 $(C A/t)^q$。取 $p=3r/2$，有 $(p/2)/q\le9/10$，故积分及 (8) 给
$$
 \|V\|_{p/2}\le C L_R^2 (A+p).
$$
独立公平号之和的 $p$ 阶范数至多为 $C\sqrt p$ 乘其二阶范数，先条件于 $\mathcal F$ 再取期望。$2F_0-S$ 的 $p$ 阶范数至多 $C p$，同样用单层误差。送自由极限得
$$
 M_{3r/2}\le C r^{3/2}\sqrt{M_r},\qquad r=2\ \text{或}\ r\ge3 .                \tag{9}
$$
从 $r=2$ 起沿等比级数归纳，$M_r/r^3$ 一致有界，期间各阶由范数单调性补齐。这证明 (1)。
