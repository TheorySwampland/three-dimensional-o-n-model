# 自由柱的一荷能隙有幂次增益

在三维最近邻铁磁 XY 模型取 $\beta=\beta_\chi$。横截面是 $B_R=[-4R,4R]^2\cap\mathbb Z^2$，侧面自由，使用[主文](proof.md)的真实传递核和扇区能量。存在只依赖临界模型的 $c>0$，对所有整数 $R\ge1$ 都有
$$
 \boxed{\displaystyle
 E_1(R)\ge \frac{c}{R^{9/5}\log^{2/5}(2R)},\qquad
 E_q(R)\ge \frac{c|q|}{R^{9/5}\log^{2/5}(2R)} .}                         \tag{1}
$$
第二式只用整数凸性，允许所有整数荷。即使不引用零剩余刚度的研究稿，(1) 也比单纯虚角平摊的 $c q^2/R^2$ 在 $1\le |q|\ll R^{1/5}/\log^{2/5}(2R)$ 时强。仍未得到所需的线性尺寸分母。

证明把[开路删减](deletion.md)从正场的吸收过程转到**零场的两点开路**。不同终点共用同一个前段权。先对到远处的路证明一次首达前的总权重有上界，再把前段的终点换到首达层，沿一条到该层的路只支付一次截断后的总权重。这样直接读到一荷首投影。

## 无限柱中的记号

固定 $R$。写 $M_B=(8R+1)^2$，$m=E_1(R)$，$z_x=e^{\mathrm i\omega_x}$，$\psi_j$ 是第 $j$ 荷扇区取非负 Fourier 系数的单位首向量。记
$$
 a_x=\langle\psi_1,z_x\psi_0\rangle,\quad a_*=\max_x a_x,\quad
 S=\sum_x a_x^2,\quad A=a_*\sum_x a_x,\quad B=M_B a_*^2 .
$$
这些量均正，$S\le A\le B$。以 $G$ 表示无限柱自由态零场点积。在同一横向位置 $x$，有
$$
 a_x^2 e^{-k m}\le G((0,x),(k,x))\le C/(1+k).
$$
下界取正算子 $(K/\lambda_0)^k$ 在 $z_x\psi_0$ 上的首特征投影，上界由增边到临界全格及[自由态红外估计](../infrared/scale.md)得到。特别是 $m\le1$ 时
$$
 a_*^2\le C m .                                                         \tag{2}
$$
抽取首投影所用的幂都是原格点时间的整数次。下文还使用[虚角平摊](landing.md)给出的 $m\ge c/M_B$。

## 任意终点的共同前段

先在有限自由柱中工作。给各顶点参数 $p_z\in[0,1]$，以 $G_p$ 记边强度 $\beta p_zp_w$ 的零场点积。令
$$
 U_y(p,z)=p_y G_p(z,y).
$$
对 $0\le u\le1$，以 $p'$ 表示只将 $p_z$ 乘 $\sqrt u$，记 $r=Z_{p'}/Z_p$。由[逐步削弱 (2)](absorption.md)的零场版本，
$$
 U_y(p,z)=\mathbf1_{\{z=y\}}p_z\int_0^1 r\,du
 +\sum_{w\sim z}\int_0^1 \tfrac12\beta p_zp_w r\, U_y(p',w)\,du .          \tag{3}
$$
可由该式除去场因子再令场趋零，因零场横向核为点积的一半。这里 $e^{-6\beta}\le r\le1$。从 $p=\mathbf1$ 和点 $u_0$ 出发，每一步保留所走邻点及标记值。所有前段按 (3) 的跳步项连乘，称为前段权。它与终点 $y$ 无关。最后在 $y$ 乘停止项，完整路径的总权为 $G_{\mathbf1}(u_0,y)$。无限步余项消失，见[有限图的路径公式 (7)](../sector/fold.md)或[首击递推](../lee/phase/stop.md)。更直接地，长 $n$ 的跳步项中，每点若有 $l$ 次出发，重复出现的参数因子至少包含各次标记的幂 $l-1,\ldots,0$（首末点可能各少半次，首点出发后每次重访均有进出）。对终点的未展开余项可丢弃最后进入的因子。积分贡献至多 $1/l!$，某点 $l\ge n/|\Lambda|$，压过固定有限图上的指数项。

用 $\mathbb P_{u_0v}$ 表示终点为 $v$ 时由总权归一的律。若 $V_z$ 为访问次数，逐次计入重复访问，则
$$
 \mathbb E_{u_0v} V_z
 \le C\,\frac{G_{\mathbf1}(u_0,z)G_{\mathbf1}(z,v)}
                   {G_{\mathbf1}(u_0,v)}.                               \tag{4}
$$
事实上在任一次到达 $z$ 时，剩余到 $v$ 的总权为 $U_v(p,z)$。由 (3)、增边和单边下界，
$$
 U_v(p,z)\le C p_z G_{\mathbf1}(z,v).
$$
当 $z=v$ 时直接用定义。否则每个邻点 $w$ 有 $G_{\mathbf1}(w,v)\le C G_{\mathbf1}(z,v)$，这是[点积三角不等式](../infrared/charged.md)和原图单边的正常数下界。恰在该步停止于 $z$ 的因子至少为 $c p_z$，所有可达前段乘这个停止因子的和就是 $G_{\mathbf1}(u_0,z)$。由此得到 (4)。

## 加权截断及其长柱预算

固定 $o\in B_R$，在时间 $[-N,N]$ 取 $u_0=(-N,o),\,v=(N,o)$，首次到达时间零层的点记为 $i$。横向坐标按需与该层的点等同。记 $\tau$ 为这一次首达。总是先令有限自由柱的两端远离 $[-N,N]$，再让 $N\to\infty$。下述概率估计只需上极限，不必预设无限路径律。

时间坐标 $-k<0$ 的每次访问赋权
$$
 b_k=\frac{e^{-mk/2}}{1+k}.
$$
对该层与零层的任意一对点，$G\le C b_k$。事实上在两端各留 $\lfloor k/4\rfloor$ 步，以中段一荷扇区范数控制其余步骤，再由 Cauchy–Schwarz 和同点红外上界控制两端。有限柱和任意削弱图也满足此上界。

令 $W_0$ 为首达前权重和。由 (4) 和一荷投影，在上述极限顺序下有
$$
 \limsup\mathbb E_{u_0v} W_0\le C S\log(2R),\qquad
 \limsup\mathbb P_{u_0v}(i\in F)\le C\sum_{x\in F}a_x^2
                       \quad(F\subset B_R).                            \tag{5}
$$
具体地，固定 $k,x$，无限柱中 (4) 的二点比趋于 $a_x^2$，因为
$G((0,o),(j,x))\sim a_o a_x e^{-mj}$。对任意 $z=(-k,x)$，即使 $k>N$，分子至多为 $e^{-m(|N-k|+N+k)}$，分母至少为 $a_o^2 e^{-2mN}$。这给固定 $R$ 的可和支配，先在有限柱穷竭时也可用分母最终至少为此下界的一半。最后 $\sum b_k\le C\log(2R)$ 用 $m\ge c/M_B$。取 $F=B_R$ 还给 $S\ge c$。

## 改换终点

设 $r\ge1$，$D=C_0r$，$C_0$ 取自[双重滑动折叠 (1)–(2)](slide.md)。若
$$
 C R D\, a_*^2\le 1/8                                                   \tag{6}
$$
（$C$ 包含边带点数和 (5) 中的常数），则首达点以高概率离侧壁至少 $D$。由 (5) 和 Markov 不等式，取 $W=C_1 S\log(2R)$，$C_1$ 足够大，在充分大的 $N$ 和随后足够长的有限柱中，事件
$$
 \mathcal E=\{\operatorname{dist}(i,\partial B_R)\ge D,\ W_0\le W\}
$$
概率至少为 $1/2$。取 $N>D$。设 $Y$ 为原图中从 $i$ 到零层全体点的点积之和。在 $\mathcal E$ 上，$i+Q_D$ 是完整的临界自由盒的增边图中的子盒，故 $Y\ge c\sqrt r$。

在首达前的步 $\alpha$，位置为 $z_\alpha=(-k_\alpha,x_\alpha)$，当时的参数为 $p^\alpha$。由[单点删减 (3)](deletion.md)在零场的版本（有限图中令 $h\downarrow0$），将原图到首达时的变化望远镜求和，得
$$
 c\sqrt r\ \le\
 \sum_{y\in B_R}G_{p^\tau}(i,y)
 + C\sum_{\alpha<\tau} b_{k_\alpha}\sum_{y\in B_R}G_{p^\alpha}(z_\alpha,y).
                                                                            \tag{7}
$$
因本层均未削弱，各 $G_{p^\alpha}(z_\alpha,y)$ 就是 $U_y(p^\alpha,z_\alpha)$，在 $\tau$ 也成立。

记 $d\nu$ 为到首达的前段权，**尚未**在 $i$ 处作跳步或停止。取不随前段变化的
$$
 L_N=\max_{x\in B_R}G_{\mathbf1}((0,x),v).
$$
则归一化前的首达分布为 $d\nu\,U_v(p^\tau,i)\le L_N d\nu$。对 (7) 的末次读数，直接得
$$
 \int G_{p^\tau}(i,y)\,d\nu=G_{\mathbf1}(u_0,y),
$$
因为到 $y$ 的每条路都首次经过零层，不必在首达时停止。

对较早的读数，取前段恰到步 $\alpha$ 的权 $d\nu_\alpha$。这里要求尚未首达。将本步也算入累计权重，只有不超过 $W$ 才取 $w_\alpha=b_{k_\alpha}$，否则取零。$\mathcal E$ 上全部所需权重都保留。对每个这样的前段，所有继续至首达且满足 $\mathcal E$ 的后缀乘原终点因子的总权，至多为
$$
 U_v(p^\alpha,z_\alpha)\le G_{\mathbf1}(z_\alpha,v)
 \le G(({-k_\alpha},x_\alpha),v).
$$
此处需要一个在所有 $k_\alpha$ 上统一的远端因子。无限柱的谱展开给
$$
 \sup_{k\ge0,\,x\in B_R}G((-k,x),v)
 \le e^{-Nm}(a_o a_*+o_N(1))=:\widehat L_N.                           \tag{8}
$$
固定 $R$ 后首值单重且与其余谱严格分开，故归一化幂在所有长度 $\ge N$ 上的误差一致趋零。$L_N$ 也不超过这一上界。

于是对 (7) 积分时，每一个较早读数可先去掉从该步开始的未来限制，用 (8) 支付原终点因子，再改用 $y$ 作终点。精确地，
$$
 \sum_\alpha\int w_\alpha U_y(p^\alpha,z_\alpha)\,d\nu_\alpha
 \le W G_{\mathbf1}(u_0,y).
$$
左侧等于在所有从 $u_0$ 到 $y$ 的完整路径上读出首达前的截断权重和。每条路上该和至多 $W$。先用有限路径长度截断再以非负性求和也给同一式。合并得
$$
 \tfrac12 c\sqrt r\,G_{\mathbf1}(u_0,v)
 \le C\widehat L_N(1+W)\sum_{y\in B_R} G_{\mathbf1}(u_0,y).
$$
先取有限柱穷竭，再固定 $R$ 送 $N\to\infty$。分母首投影系数为 $a_o^2$，两项分子各有一个 $a_o$，完全抵消。因此
$$
 \boxed{\qquad \sqrt r\le C A(1+S\log(2R))\qquad\text{若 (6) 成立}.}       \tag{9}
$$

## 半径和能量

由 $B\ge S\ge c$，可取 $r=\lfloor c_2 R/B\rfloor$，$c_2$ 选小以满足 (6) 并使 $D\le R$。若取整前小于二，则 $B\ge cR$。否则 (9) 给
$$
 \sqrt{R/B}\le C B^2\log(2R),\qquad
 B\ge c R^{1/5}\log^{-2/5}(2R).
$$
若 $m\le1$，由 (2) 和 $M_B\le81R^2$ 得到 (1)，$m>1$ 时显然。常数的最终选择不依赖 $R$、横向起点或电荷。用到 $\beta_\chi$ 的地方分别是完整内盒的下界和长柱的全格红外上界，后者不延伸到一般有序相。
