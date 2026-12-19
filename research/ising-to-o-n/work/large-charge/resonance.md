# 弱场慢谱与零场整数荷的交叉

在三维临界最近邻 XY 的[平均荷定理](mean.md)中取原纪录截面 $B_R$，侧壁自由，$T=\mathcal T_R$ 为纪录且充分大，$N=|B_R|$，时间传递一步为原格点间距。取 $H M(H)=T/R^3$，$0<h\le H/2$，$\epsilon=h/H$，$D=T/R$。用[回程偏移](drift.md)的真实层算子 $A_{v,h}$、首值 $\lambda_{v,h}$、归一化算子 $P_{v,h}$ 以及 $-\log P_{v,h}$ 的低能投影 $\Pi_{v,h}(E)$。另写
$$
 W(v,h)=\log(\lambda_{v,h}/\lambda_{0,0}),\qquad
 J(v,h)=\partial_v W(v,h),\qquad Q=Q_{\rm rot}.
$$
$v$ 为实化学势。采用[完整第二能级](visible.md)的 $m(v,h)$，在 $h=0$ 时也按本征值计重数定义，首值简并时取零。令 $E^{\rm lin}$ 是原柱零场整数荷能量 $E_q$ 的线性插值，定义
$$
 d_q=E_q-E_{q-1},\qquad
 \mathcal S=\{d_q:q\in\mathbb Z\},\qquad d(v)=\operatorname{dist}(v,\mathcal S).
$$
以下 $|v|\le b/R$，$b$ 可取任意固定常数。常数允许依赖模型、$b$ 及固定的带宽倍数 $C_0$。

## 结论

有第一激发能量和整带比较
$$
 \boxed{\begin{aligned}
 |m(v,h)-d(v)|&\le C\epsilon D,\\
 \|(1-\Pi_{v,0}(E+\tau D))\Pi_{v,h}(E)\|&\le C\epsilon/\tau
 \qquad (0\le E\le C_0D,\ 0<\tau\le1).
 \end{aligned}}                                                       \tag{1}
$$
第二式也可反过来交换有场和无场。投影 $\Pi_{v,0}$ 使用的是 $K_R$ 的原本征向量，各荷内的能量仅减去 $v q$ 再加 $W(v,0)$。

对 $\epsilon<\tau\le1$，定义闭区间
$$
 [x_-,x_+]=
 \{x:\ E^{\rm lin}(x)-vx+W(v,0)\le E+C_1\tau D\},
$$
其中 $C_1$ 为下文固定的大常数。同一能量范围内，对每个实数 $u\ge0$，
$$
 \boxed{\qquad
 \|\mathbf1_{\{Q\ge x_++u\}}\Pi_{v,h}(E)\|
 +\|\mathbf1_{\{Q\le x_--u\}}\Pi_{v,h}(E)\|
 \le C(\epsilon/\tau)^u .
 \qquad}                                                              \tag{2}
$$
特别地，可以把 $E$ 取为 $m(v,h)$，同时控制首态和全部首次激发。这里追踪的是荷本身，(1) 的投影界另控制同荷内部的高激发。

以下是对平均荷和增压的推论。把 $b$ 固定为不小于[平均荷定理](mean.md)的上端常数。对满足 $C\epsilon T\le\delta\le1$ 的参数置
$$
 U_\delta=\{v\in[0,b/R]:d(v)<\delta/R\}.
$$
当 $v\notin U_\delta$ 且 $0\le v\le b/R$ 时，令 $q(v)$ 为 $vq-E_q$ 的唯一整数最大点。有
$$
 \boxed{\begin{aligned}
 |J(v,h)-q(v)|&\le C(\epsilon T/\delta)^2,\\
 R |U_\delta|&\le C T\delta,\\
 \frac{\int_{[0,b/R]\setminus U_\delta} (b/R-v)\partial_v J(v,h)\,dv}
      {W(b/R,h)-W(0,h)}
     &\le C(\epsilon T/\delta)^2 .
 \end{aligned}}                                                       \tag{3}
$$
在 $I=[\alpha T,2\alpha T]$ 上以实数 $p$ 定义 $J(v(p),h)=p$，则
$$
 \frac{|\{p\in I:v(p)\notin U_\delta\}|}{|I|}
 \le C(\epsilon T/\delta)^2 .                                         \tag{4}
$$
若 $\epsilon T^2\to0$，取 $\delta=(\epsilon T^2)^{2/3}/T$，则 (3) 后两行和 (4) 的上界均为 $O((\epsilon T^2)^{2/3})$。即平均荷和增压的绝大部分被压缩到总长度 $o(1/R)$ 的零场交叉邻域中。在[谱二阶矩](speed.md)的场值 $h M(h)=R^{-3}$，现有的 $\epsilon\le T^{-1/2}$ 不足以推出这里的稀疏性。

在 $h M(h)=R^{-3}$ 上仍有整带定位。此时 $\epsilon\le T^{-1/2}$，由 (1) 首行 $m(v,h)\le C\sqrt T/R$。在 (1) 次行及 (2) 取 $E=m(v,h)$、$\tau=T^{-1/4}$，则首态和全部首次激发投到零场偏移能量大于 $C T^{3/4}/R$ 的子空间，算子范数至多 $C T^{-1/4}$。若只关心荷，则在相应线性插值窗外再走 $u$ 个单位，投影范数至多 $C T^{-u/4}$。此处的零场能量仍包含 $-vq+W(v,0)$。

## 用整幂作算子扰动

先记录两个零场事实。按[荷凸性](../embedding/charge.md)和[扇区隙](gap.md)，最大荷 $q$ 唯一时，同荷内部激发隙至少为 $d_{q+1}-d_q$，其它荷最低激发由 $q-1,q+1$ 之一给出。故
$$
 m(v,0)=d(v)\le |v|+E_1\le C/R .
$$
最后用了[原纪录的增量界](proof.md)。另由[平均荷 (3)](mean.md)及其证明，对任意固定 $b_1,c_1$，
$$
 0\le W(t,s)\le C_{b_1,c_1}D,\qquad
 0\le W(t,s)-W(t,0)\le C_{b_1,c_1}(s/H)D                               \tag{5}
$$
在 $|t|\le b_1/R$、$0\le s\le c_1 H$ 成立。第二式由第一式及场方向凸性、Fourier 非负性得出。再者可取任意大的固定 $b_2$ 使
$W(b_2/R,0)\ge c b_2^2 D$。只需从[平均荷证明](mean.md)的 $W(a/R,0)\ge c_1' D$ 开始反复用二倍偏移界，沿 $b_2=2^j a$ 即可。

令 $L=\lceil1/D\rceil$，故 $1\le LD\le C$，后一个界用 $T\le C R$。复参数 $z$ 上的算子
$$
 B(z)=(A_{v,z}/\lambda_{v,0})^L
$$
整解析。圆盘 $|z|\le H$ 内，Fourier 坐标逐元取绝对值后由 $B(H)$ 逐元控制，故由 (5) 有 $\|B(z)\|\le C$。Cauchy 估计及 $\epsilon\le1/2$ 给 $\|B(h)-B(0)\|\le C\epsilon$。再由 (5) 归一化，得到
$$
 \|P_{v,h}^L-P_{v,0}^L\|\le C\epsilon .                                 \tag{6}
$$
由极小极大原理两者第二特征值相差至多 $C\epsilon$。当 $\epsilon$ 足够小时，因 $Lm(v,0)\le C$ 可直接取对数，得 (1) 第一式。对其余 $\epsilon$ 还需有场次值的一致下界。取 $e^{vQ}K_R$ 的两个最高正交本征向量，均取确定荷，令 $V$ 为其张成的空间。对单位 $f\in V$，其有场 Rayleigh 商满足
$$
 \langle f,A_{v,h} f\rangle
 \ge \lambda_{v,0} e^{-d(v)}
       \|\operatorname{Proj}_V e^{hX/2}f\|^2
 \ge \lambda_{v,0}e^{-d(v)} e^{-h\|\operatorname{Proj}_V X\operatorname{Proj}_V\|}.
$$
第二步用 Cauchy 和实角 Jensen。$V$ 上的 $X$ 压缩范数至多 $C D/H$。确实 $V$ 中无偏移零场能量至多 $C D$，因由 (5) 对 $t=v\pm1/R$ 的比较知两荷的绝对值至多 $C T$。于是[实场带内比较 (4)](band.md)给 $H|\langle f,X f\rangle|\le C D+N P(H)\le C D$，整体转半周可控制反号。再用极小极大原理和 (5) 得有场次隙至多 $d(v)+C\epsilon D$，补齐第一式。

对 (1) 的投影界，令 $U=P_{v,0}^L$ 限制到能量大于 $E+\tau D$ 的子空间，$V=P_{v,h}^L$ 限制到能量不大于 $E$ 的子空间。两子空间间的投影矩阵 $Z$ 满足 $\|U Z-Z V\|\le C\epsilon$。写 $Z=U Z V^{-1}+(Z V-U Z)V^{-1}$ 并迭代，因 $\|U\|\|V^{-1}\|\le e^{-L\tau D}$ 且 $\|V^{-1}\|\le C$，得到 $\|Z\|\le C\epsilon/\tau$。交换两子空间的角色同理。

## 追踪荷尾的指数

取固定 $b_2$ 足够大，使 $W(b_2/R,0)\ge c b_2^2 D$，暂只考察能量不超过 $(C_0+1)D$ 的窗。由 (5) 对 $v\pm1/R$ 的估计，其所有荷均在某个 $[-C'T,C'T]$ 内，常数不依赖 $b_2$。在 $b_2/R$ 处每个最大荷都至少为 $c b_2 T$，由 $E_q\ge0$ 即见。故所考察荷窗的两端支撑斜率都可取在 $[-b_2/R,b_2/R]$ 内。令 $C_1\ge1$ 大于 (5) 对 $b_2,1$ 的常数，且令 $\tau_0=1/C_1$。

对 $\tau\le\tau_0$，$s=\log(\tau/\epsilon)>0$，令 $t_+$ 为 $x_+$ 处的一个支撑斜率，$\alpha=t_+-v>0$。因为该点的能量超出最小值 $E+C_1\tau D>0$，有
$$
 W(v+\alpha,0)-W(v,0)=\alpha x_+-E-C_1\tau D.
$$
取 $l=\lceil s/\alpha\rceil$。由[回程平摊 (4)](drift.md)，$e^s h=\tau H$，故
$$
 \log\| e^{sQ}\Pi_{v,h}(E)\|
 \le l[E+W(v+s/l,\tau H)-W(v,h)]
 \le s x_++(l-s/\alpha)(E+C_1\tau D).
$$
最后一步用 (5) 和 $0<s/l\le\alpha$ 处的割线比较。余项至多 $(C_0+1)D\le C$，乘 $e^{-s(x_++u)}$ 得所求上尾。对反号荷和 $-v$ 同理。

对 $\tau\ge\tau_0$，固定 $\alpha=1/R$。令 $B$ 为 (5) 在 $b+1,1$ 内的常数，则同样的 $l$ 给
$$
 \log\|e^{sQ}\Pi_{v,h}(E)\|\le (sR+1)(C_0+B)D .
$$
只须将 (2) 中荷窗的 $C_1$ 放大为新的固定常数 $C_2$，使 $x_+\ge(C_0+B)T$、$x_-\le-(C_0+B)T$。这由 $E^{\rm lin}(\pm(C_0+B)T)\le C' D$ 得到，后者把 $b_2$ 再取足够大后，用相应最大荷及过原点的割线上界即可。$C_2$ 取为 $C_1$ 和 $(C'+b(C_0+B)+B)/\tau_0$ 中较大者。较小 $\tau$ 时此前的小窗估计在放大的区间外仍然成立。最终将 $C_2$ 记成结论里的 $C_1$ 即得 (2)。

## 远离交叉的平均荷

令 $d(v)\ge\delta/R$，$r=\epsilon T/\delta$，并在 (3) 的前提中令常数足够大，使 $r$ 充分小。零场最大荷为 $q=q(v)$，在 $[v-\delta/R,v+\delta/R]$ 内仍为一个最大荷。取 $\psi$ 为 $A_{v,h}$ 的单位首向量。由 (1) 的投影界，取 $E=0,\tau=\delta/(2T)$，有
$$
 \|\mathbf1_{\{Q\ne q\}}\psi\|\le C r .
$$
还要控制很远处的荷。置 $s=\tfrac12\log(1/r)$，$l=\lceil sR/\delta\rceil$。由同一回程估计，$e^s h/H=\sqrt r\,\delta/T$，故
$$
 \log\|e^{\pm s(Q-q)}\psi\|
 \le l C\sqrt r\,\delta D/T\le C .
$$
这里 $W(v\pm s/l,0)-W(v,0)=\pm(s/l)q$ 恰好相消。因而对 $i\ge2$，
$\|\mathbf1_{\{|Q-q|\ge i\}}\psi\|^2\le C r^i$。对 $i=1$ 用前一个投影界的平方，求和得
$$
 \langle\psi,|Q-q|\psi\rangle\le C r^2 .
$$
又 $J(v,h)=\langle\psi,Q\psi\rangle$。微分 $A_{v,h}$ 再在首向量两侧用本征方程，剩余交换子为 $\mathrm i hY/2$ 或其反号，因 $\psi$ 的 Fourier 坐标为实数，$Y$ 的均值为零。所用首向量在 $Q$ 定义域内亦由上述指数矩得到。至此证明 (3) 首行。

由 (5) 向前差商知 $[0,b/R]$ 附近宽 $1/R$ 内至多有 $C T$ 个整数荷交叉，所以 $|U_\delta|\le CT\delta/R$。在其补集每个连通分段上 $q(v)$ 恒定，而 $J$ 不减，故该段上 $\int\partial_v J\,dv\le C r^2$，包括端点用连续性。各段相加得补集上总增量至多 $CT r^2$。再乘 $b/R$ 并用[平均荷证明](mean.md)的 $W(b/R,h)-W(0,h)\ge cD$，得到 (3) 末行。用 $dp=\partial_v J\,dv$ 及 $|I|=\alpha T$ 即得 (4)。

这些结论先作固定截面的真实谱比较，再沿纪录放大。它们解释了为什么极弱场时的慢化可以集中于整数荷交叉。尚未在 $h M(h)=R^{-3}$ 上控制交叉之外的慢谱，也未排除大量零场荷以线性代价共存。

## 与未倾斜整带的分离

这里对 $h M(h)=R^{-3}$ 也有指数级结论。设 $a,b$ 如[平均荷定理](mean.md)，$v\in[a/R,b/R]$。存在只依赖模型的 $\eta,c,c'>0$，对充分大的纪录 $T$ 及任意 $0\le h,k\le H T^{-1/2}$，若有界算子 $B$ 连接的总荷之差绝对值均不超过 $\eta T$，则
$$
 \boxed{\quad
 \|\Pi_{0,k}(cD)\,B\,\Pi_{v,h}(cD)\|
       \le C\|B\| \exp[-c'T\log T] .
 \quad}                                                               \tag{7}
$$
两带都包括首态和全部首次激发。可取 $B$ 为恒等算子，亦可取至多 $\lfloor\eta T\rfloor$ 个单位自旋分量乘积。这里未倾斜的一侧也允许零场。只估计两个不同带之间的读数，未估计同一带内的横向响应。

事实上 $W(v,0)\ge c_a D$。取 $\eta$ 足够小，$x\le4\eta T$ 时
$$
 E^{\rm lin}(x)-v x+W(v,0)\ge (c_a-4b\eta)D\ge c_a D/2.
$$
另一方面，按二倍偏移和 (5)，$|t|\le 1/R$ 时有 $W(t,0)\le C R T t^2$，把 $|t|$ 加倍至 $[1/(2R),1/R]$ 即可。故 $|x|\ge\eta T$ 时在凸共轭中取 $t=\operatorname{sgn}(x)c_2\eta/R$，$c_2$ 固定得足够小，得到 $E^{\rm lin}(x)\ge c_3\eta^2 D$。

在 (2) 取 $C_0=1$，再取足够小的固定 $c,\tau>0$，使 $c+C_1\tau<\min(c_a/2,c_3\eta^2)$。对有场一侧令 $E=cD$、$u=\eta T/2$，则带投影落在 $Q<3\eta T$ 的部分范数至多 $C e^{-c'T\log T}$。对未倾斜带，落在 $|Q|>3\eta T/2$ 的部分同样小。场恰为零时用精确扇区分解，相关尾项为零。剩下的两部分间 $B$ 的矩阵元为零，故有 (7)。由 (1) 首行，$m(v,h)/D$ 及 $m(0,k)/D$ 均为 $O(T^{-1/2})$，故两个带确实包含所说的能级。
