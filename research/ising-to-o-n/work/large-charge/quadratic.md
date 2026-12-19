# 中性隙分离时的二次荷谱窗

取有限连通横截面 $B$，点数 $M\ge2$，层内正边沿时间重复，时间边有同一强度 $\beta>0$。允许自由或周期侧壁。用[真实格点传递核](../lee/spectrum.md) $P=K/\lambda_0$，两端层内边各占一半。写 $E_j$ 为荷 $j$ 扇区相对真空的首态能量，$\psi_j$ 为 Fourier 系数正的单位首向量，且
$$
 m=E_1,\quad \gamma_j=E_{j+1}+E_{j-1}-2E_j,\quad
 \Delta=\Delta_{0,+},\quad \delta=\min(1,\Delta).
$$
$\Delta$ 是荷零、关于角反射 $\omega\mapsto-\omega$ 偶的空间内，第一激发相对于真空的能量。空间若只有真空取 $\Delta=\infty$。

## 结论

令 $t_L$ 为同一截面长 $L\ge2$ 的柱子两端分别全取角 $0,\varphi$ 时，角配分函数在零处的负对数二阶导数。定义
$$
 K_{\rm soft}^2=\frac{\delta}{m\log(2M)},\qquad
 K_{\rm fixed}^2=\min\left(\frac{1}{(Lm)^2},\frac{\delta}{L m^2 t_L}\right),
 \qquad W=\max(1,K_{\rm soft},K_{\rm fixed}).
$$
有仅依赖 $\beta$ 的常数 $C$，对所有整数 $q$ 有
$$
 \boxed{\begin{aligned}
 0&\le 2m-\gamma_q \le C m q^2/W^2,\\
 0&\le m q^2-E_q \le C m q^2(q^2-1)/W^2 .
 \end{aligned}}                                                       \tag{1}
$$
因此 $W\to\infty$ 时全部 $1\le |q|=o(W)$ 都有 $E_q\sim m q^2$。即使不测量固定角端面，单独 $\delta\gg m\log(2M)$ 也足够得到增长的二次窗。题设自由方截面取 $M=(8R+1)^2,L=2R+2,t_L=\mathcal T_R$。若在某列上 $Rm$ 有正下界且 $\delta/(m\log(2R))\to\infty$，便排除了该列上任意增长的近线性窗 $R E_q\le C_0q$。这里没有证明临界点满足这个分离条件。

用到三个已有输入。

* [整数荷凸性](../lee/spectrum.md)及[双副本 Ginibre 比较](strict.md)给 $0\le\gamma_j\le2m$。于是 $E_j\le m j^2$。另由[均摊虚角](../lee/potential.md)有 $m\ge c_\beta/M$，具体为 $m\ge u-\beta M(\cosh u-1)$，取 $u=c_\beta'/M$。
* [中性反射偶谱 (2)](distinct.md)给所有扇区的非首态相对真空的能量均至少 $\Delta/2$。因此若 $\Pi_j$ 是荷 $j$ 扇区投影，则对所有正整数 $l$ 有
$$
 \|P^l\Pi_j-e^{-l E_j}|\psi_j\rangle\langle\psi_j|\|
       \le e^{-l\delta/2}.                                               \tag{2}
$$
* 对 $A=M^{-1}\sum_{x\in B}e^{\mathrm i\omega_x}$，记 $a_j=\langle\psi_j,A\psi_{j-1}\rangle$。由[单条差线](../lee/line.md)的 $\sum_x\langle\psi_j,z_x\psi_{j-1}\rangle^2\ge1$ 及 Fourier 正性，有 $a_j\ge1/M$。这一结论先用于正 $j$，其余用 $a_{1-j}=a_j$。差线的计数只需有限连通截面。

下文由两种端面分别产生一个具有负实零点的多项式。它在中心的对数曲率很小，而改变柱长只改变荷能量项，故能量的曲率也可控。

## 负实根系数的局部平坦性

设 $b_i$ 是一串非负数，平移指标并归一化后是有限个独立 Bernoulli 变量之和的分布。区间内记
$$
 d_j=2\log b_j-\log b_{j-1}-\log b_{j+1}.
$$
对任意固定常数 $C_0$，若 $d_0\le C_0/k$ 且 $k$ 足够大，则有
$$
 |d_j+d_{-j}-2d_0|\le C j^2/k^3,\qquad |j|\le c k .                   \tag{3}
$$
这里自动包含了所用系数严格正，常数只依赖 $C_0$。对所有所需系数皆正的逐点极限也成立，应用时略放大 $C_0$。

**从中心比值读出方差。** 乘 $e^{ui}$ 并重新归一化不改变 $d_j$，且保持独立 Bernoulli 和。先令 $b_{-1}=b_1$，此时由对数凹性 $b_0$ 最大。写平移后的和为 $X$，方差 $V$，各成功概率为 $p_i$。由 Chebyshev，$b_0\ge c/\sqrt{1+V}$。删去任一项后任一点概率至多 $C/\sqrt{1+V}$，因其方差至少为 $V-1/4$，且对任一 Bernoulli 和有
$$
 |\mathbb E e^{itX}|\le e^{-2V\sin^2(t/2)}.
$$
故条件 $X=0$ 下每个成功概率和失败概率分别至多为 $C p_i,C(1-p_i)$。

令 $Y$ 为独立同分布副本，给定逐项两份的和且 $X+Y=0$。两份不同的坐标必有偶数个 $2H$，它们各自独立等概率分给任一份。所以条件下 $(X,Y)=(1,-1)$ 和 $(0,0)$ 的概率比为 $H/(H+1)$。因此
$$
 1-e^{-d_0}=\mathbb E[(1+H)^{-1}\mid X=Y=0]\ge (1+C V)^{-1}.
$$
这里用到条件于 $X=Y=0$ 时两份仍独立，故 $H$ 的条件均值至多为 $C\sum_i p_i(1-p_i)$。于是 $V\ge c k$。

**四阶差分。** 写 $F(u)=\log\mathbb E e^{u X}$，$\mathbb E_u$ 表示对应倾斜。$V(u)=F''(u)\asymp V$ 于 $|u|\le1$，且 $|F^{(r)}(u)|\le C_r V$ 对 $2\le r\le6$ 成立，逐个 Bernoulli 因子求导即可。由 Chebyshev 与中心质量下界，$|F'(0)|\le C(1+V)^{3/4}$。故在 $|x|\le c V$ 内都有 $|u(x)|\le1$ 解 $F'(u)=x$，且 $u^{(r)}(x)=O_r(V^{-r})$ 对 $1\le r\le4$ 成立。置
$$
 G(u)=\frac1{2\pi}\int_{-\pi}^{\pi}\mathbb E_u
      e^{it(X-F'(u))}\,dt .
$$
一致有 $G(u)\asymp V^{-1/2}$ 及 $|G^{(r)}(u)|\le C_r V^{-1/2}$ 对 $r\le4$。为说明这些界，$|t|\le1/2$ 时被积函数的对数为
$F(u+it)-F(u)-it F'(u)=-V(u)t^2/2+O(V|t|^3)$，其前四阶 $u$ 导数均为 $O(Vt^2)$。复邻域的导数估计仍由单项分母 $1-p_i+p_i e^{u+it}$ 的模至少为正常数给出。导数被积式因此受 $C(1+Vt^2)^4 e^{-cVt^2}$ 支配。令 $t=s/\sqrt{V(u)}$ 即得 $G\sim(2\pi V(u))^{-1/2}$。在其余圆弧，可逐项对居中的单因子求导。各阶正阶导数至多为 $C p_i(1-p_i)$，未求导的乘积仍有指数衰减，因为至多去掉四个因子。故这段及其导数为 $O((1+V)^4e^{-c V})$。

在整数点 $x$，$\log b_x$ 恰为光滑函数
$$
 F(u(x))-xu(x)+\log G(u(x)).
$$
其四阶导数为 $O(V^{-3})$，因为前两项合起来的一阶导数为 $-u(x)$，末项的四阶导数为 $O(V^{-4})$。先作步长一的对称二差再作步长 $j$ 的对称二差，用两次积分余项得 (3)。

## 从两种长度读荷谱

只需对足够大的偶数 $k$ 证明下述论断，然后令 $k$ 分别是两个窗口的小固定倍数向下取偶数。取 $n=\lceil 1/(km)\rceil$，在所用范围均有 $1/k\le nm\le2/k$。若对于 $N=n,2n$ 均构造了上述类型的系数 $b_j(N)$，且
$$
 \begin{aligned}
 \log b_j(N)&=c_j-NE_j+O(k^{-4})\qquad (|j|\le c k+1),\\
 d_0(N)&\le C_0/k ,
 \end{aligned}                                                        \tag{4}
$$
其中 $c_j$ 不随 $N$ 变，则相减给 $d_j(2n)-d_j(n)=n\gamma_j+O(k^{-4})$。用 (3) 及 $\gamma_j=\gamma_{-j}$，便有 $|\gamma_j-\gamma_0|\le C m j^2/k^2$ 对 $1\le |j|\le ck$ 成立。范围外扩大常数后由 $0\le\gamma_j\le2m$ 得同样结论。累加并使用 $\gamma_0=2m$ 即得 (1)。窗口有界的情形也已涵盖。

## 分散的单荷端面

令 $k=2p\le c_1 K_{\rm soft}$，取
$$
 l=\left\lceil C_1\log(2M)/\delta\right\rceil.
$$
先固定充分大的 $C_1$，再取充分小的 $c_1$。于是 $m l k^2\le1$，$k\le C_\beta\sqrt M$，$n\ge l$。由 $E_j\le m j^2$，所有 $|j|\le p$ 满足 $E_j\le\delta/4$。在左侧连续 $k$ 个相隔 $l$ 层的时刻，依次插入乘子
$$
 1+y u_i A,\qquad u_i>0\quad (1\le i\le k).
$$
右侧镜像，插入 $1+u_i\bar A$，最近的两个插入层相距 $N$。左侧从 $\psi_{-p}$ 出发，右侧以同一态收束。时间间隔用 $P$ 的相应次幂。两侧所选单荷数相同，记 $y^{p+j}$ 的系数为 $b_j(N)$。

**实根性。** 先把两端的 $\psi_{-p}$ 换成远端点荷 $-p$ 传播来的归一化向量 $P^t e_{-po}/\|P^t e_{-po}\|$，其中 $e_{-po}=z_o^{-p}$。令 $t\to\infty$ 恢复首向量。有限柱用[荷多项式](lorentz.md)的 Laurent 逼近，将每边指数换成
$$
 (1+J_{ab}s_a/(2D s_b))^D(1+J_{ab}s_b/(2D s_a))^D,\qquad s_x=z_x.
$$
把左侧乘子改写为 $v+u_i A$，最终再反转多项式。所有 $s_x,v$ 都在上半平面时，边因子非零，左侧乘子虚部正，右侧乘子虚部负。端点荷为单项式。清除分母后仍非零。取各 $s_x$ 的指定系数等于偏导后代入零，由 Gauss–Lucas 与 Hurwitz 仍保持上半平面无零点或恒零。取原 Laurent 常数项即完成全部角积分。令 $D\to\infty$、$t\to\infty$，所有系数有限且极限非负，常数选择给非零项，故所得实系数多项式只有非正实根。倒序后归一化正是独立 Bernoulli 和。

**首态读数。** 令 $S\subset\{1,\ldots,k\}$ 是左侧选择单荷的时刻，$h_r(S)=-p+|S\cap[1,r]|$。对 $|S|=p+j$，单荷的首态矩阵元之积等于
$$
 D_j=\prod_{b=-p+1}^j a_b .
$$
空积为一。于是
$$
 \begin{aligned}
 b_j(N)&=(1+O(k^{-4}))\,e^{-N E_j}D_j^2 H_j^2,\\
 H_j&=\sum_{|S|=p+j}\left(\prod_{i\in S}u_i\right)
       \exp\left(-l\sum_{r=1}^{k-1} E_{h_r(S)}\right).
 \end{aligned}                                                        \tag{5}
$$
具体地，固定两侧每一个选择，将各传播因子除以对应首值，按 (2) 写成首投影加范数至多 $\epsilon=e^{-l\delta/4}$ 的余项。若用了 $b$ 个余项，至多 $2b$ 个相邻插入失去首投影夹持，改用 $\|A\|\le1$，每个损失至多 $M$ 倍。因此所有误差相对于全首态项至多 $(1+M^2\epsilon)^{2k}-1\le C k^{-4}$。这给 (5)，不必除以 $D_j^2$ 的粗略下界。

**中心比值。** 以下权重同时用于两种柱长。令 $\mathcal E$ 是 $E_j$ 的线性插值，$x_r=-p+r/2$，选 $g_r$ 为 $\mathcal E$ 在 $x_r$ 的任一次梯度，取
$$
 u_i=\exp\left(l\sum_{i\le r\le k-1}g_r\right).
$$
这样 $H_j$ 除去与 $j$ 无关的正因子后为
$$
 \binom{k}{p+j}\,\mathbb E_{p+j} e^{-V(S)},\qquad
 V(S)=l\sum_{r=1}^{k-1} v_r(h_r(S)),\quad
 v_r(h)=\mathcal E(h)-\mathcal E(x_r)-g_r(h-x_r),
$$
其中 $\mathbb E_b$ 表示在大小为 $b$ 的子集上均匀取样。凸性及 $\gamma_i\le2m$ 给
$$
 0\le v_r(h)\le C m(1+|h-x_r|^2),\qquad
 |v_r(h\pm1)-v_r(h)|\le C m(1+|h-x_r|).
$$
在 $\mathbb E_p$ 下，$h_r$ 的均值为 $x_r$，方差至多 $k$，故 $\mathbb E_p V\le Cml k^2\le C$。令 $\nu$ 是按 $e^{-V}$ 倾斜的大小 $p$ 的子集分布。Jensen 给 $\mathbb E_p e^{-V}\ge c$，因而 $\mathbb E_\nu |h_r-x_r|^2\le C k$。

从 $S$ 均匀补一个未选位置得到 $S^+$，或均匀删一个已选位置得到 $S^-$。原来均匀抽 $S$ 时，所得子集在各自大小上仍均匀。故
$$
 \log\frac{\mathbb E_{p+1}e^{-V}\ \mathbb E_{p-1}e^{-V}}
                 {(\mathbb E_p e^{-V})^2}
 \ge -\mathbb E_\nu[V(S^+)+V(S^-)-2V(S)] .                             \tag{6}
$$
给定 $S$，在第 $r$ 步 $h=h_r(S)$ 增一与减一的概率分别为
$(r/2-(h-x_r))/p$ 与 $(r/2+(h-x_r))/p$。两概率的平均至多一，差的模是 $2|h-x_r|/p$。将 $v_r$ 的两次增量分成和与差，和等于 $\gamma_h\le 2m$，故条件平均的对应贡献至多
$$
 C m l\left(1+\frac{1+|h-x_r|^2}{k}\right).
$$
积分求和至多 $Cml k\le C/k$。再计入二项系数比 $(p/(p+1))^2$，得 $H_{-1}H_1/H_0^2\ge e^{-C/k}$。而 $D_{-1}D_1/D_0^2=a_1/a_0=1$，这是把起始荷放在 $-p$ 的用处。由 (5) 得 $d_0(N)\le 2Nm+C/k$，完成 (4)。

## 同角固定端面

这一构造可在 $K_{\rm fixed}$ 较大时省去对数。采用[传递谱 (3)–(4)](../lee/spectrum.md)的配分函数 $Z_N(\varphi)$，写
$$
 b_j(N)=\frac{\int Z_N(\varphi)e^{-\mathrm i j\varphi}\,d\varphi/(2\pi)}
               {\lambda_0^N\psi_0(\mathbf0)^2}.
$$
由[相对角零点分解](../lee/phase/angle.md)，这些系数经归一化是独立 Bernoulli 和平移后的逐点极限。确实，每个因子 $1-p+p\cos\varphi$ 在乘 $z=e^{\mathrm i\varphi}$ 后是两个非正实根的二次式，因 $0<p\le1/2$。有
$$
 b_0(N)\ge1,\quad
 \sum_j b_j(N)\le e^{2\log(2)t_N},\quad
 \frac{b_j(N)}{b_0(N)}\ge e^{-N E_j}.                                   \tag{7}
$$
前两式由所引谱估计。为证末式，长 $aN$ 的柱子两端面各自接成一个自由角，在两端插入相反 $j$ 荷，点积矩即 $b_j(aN)/b_0(aN)$。把各中间整倍数层分别接成一个共同角，由 Ginibre 该矩只增不减。各层的共同角独立积分，结果为 $(b_j(N)/b_0(N))^a$。接线可用层内新增树边强度趋于无穷实现。令整数 $a\to\infty$，按各荷首投影在同角层取值非零，取 $a$ 次根得末式。

令 $k\le c_2 K_{\rm fixed}$ 为充分大偶数。于是 $n\ge4L$，由 (7) 有 $d_0(N)\le 2Nm\le8/k$。另有 $Lm t_L\ge c$。确实 $Lm$ 充分小，取 $j=\lfloor 1/\sqrt{Lm}\rfloor$，(7) 及 $E_j\le m j^2$ 给 $b_j(L)/b_0(L)\ge e^{-1}$。系数对称且对数凹，故归一化分布在 $[-\lfloor j/2\rfloor,\lfloor j/2\rfloor]$ 外有正常数质量，二阶矩恰是 $t_L$。

在相同截面上，[固定中间层](slab.md)给 $1/t_{r+s}\ge1/t_r+1/t_s$，故 $t_{\lfloor N/2\rfloor}\le C L t_L/n$。将谱矩分出首态，对余项用 (2)，得到
$$
 0\le b_j(N)-e^{-NE_j}
 \frac{|\psi_j(\mathbf0)|^2}{\psi_0(\mathbf0)^2}
 \le e^{-N\delta/4}\sum_i b_i(\lfloor N/2\rfloor)
 \le \exp(-n\delta/4+C L t_L/n).
$$
因 $k^2\le c_2^2\delta/(Lm^2 t_L)$，有 $n\delta\ge c_2^{-2}L t_L/n$ 及 $n\delta\ge c_2^{-2}k Lm t_L\ge c c_2^{-2}k$。而 (7) 保证 $|j|\le k$ 时 $b_j(N)\ge e^{-4k}$。先固定充分小的 $c_2$，便可将上式误差除以 $b_j(N)$ 后界为 $O(k^{-4})$。故 (4) 再次成立。

以上两种情形都先在固定截面上取端向量的长柱极限，再比较两个有限长度，常数不随截面变化。论证没有使用临界性。它给出中性谱分离与低荷近线性同时出现的限制，仍允许 $Rm\to0$ 时斜率很小的二次谱，也未在 $\beta_\chi$ 排除中性隙与一荷能量同阶。
