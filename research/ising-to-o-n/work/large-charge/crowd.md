# 一荷近简并导致指数大的热迹

沿用[一荷四阶矩](lowband.md)的有限连通自由横截面、正耦合、原步长转移核 $K$、真空变换 $P$、平稳概率 $\pi$ 和硬端刚度 $t_n$。写
$$
 m=E_1,\qquad r=e^{-m},\qquad s=r^2.
$$
假设一荷空间中有 $N$ 个正交归一态，均为本征态，相对真空能量属于 $[m,(1+\delta)m]$。令
$$
 \eta=\delta+m+N^{-1}.
$$
存在绝对正常数 $\eta_0,c_0,c,C$，若 $\eta\le\eta_0$，则
$$
 \boxed{\quad c\,\eta^{-1/2}\le
 \log\operatorname{Tr}P^{2n}\le C\,t_{2n},
 \qquad 2\le n\le c_0/m.\quad}                                       \tag{1}
$$
只计入这 $N$ 个态本身给出 $\log N-O(1)$。当 $\delta+m\le 1/N$ 时这里把热迹的下界从 $cN$ 提高到 $\exp(c\sqrt N)$。还将证明在二荷与中性非常数两个空间，各有至少 $cN^2$ 个计重本征能量落在 $[2m,(2+C\eta)m]$。

在题设临界方截面，令 $T_*=\max_{1\le j\le R}\mathcal T_j$。同一假设下有
$$
 \boxed{\quad \eta^{-1/2}\le C T_*[1+\log(2+T_*)]^2.\quad}              \tag{2}
$$
这里及下文临界尺度的常数可依赖模型。近线性荷谱只涉及各荷首值，目前尚不能从它推出一荷空间内有如此多的近简并态。

## 平均四阶矩

在 $L^2(\pi)$ 以 $f_a$ 表示这 $N$ 个一荷本征态，$f_\alpha=\sum_a\alpha_a f_a$，$\alpha$ 取复单位球面的均匀概率。设 $f=f_\alpha$，$F=f(\omega)$，$F'=f(\omega')$，其中 $\omega,\omega'$ 为平稳一步。记
$$
 \mathcal D(g)=\langle g,(s-P)g\rangle_\pi,\qquad
 \mathcal E(g)=\langle g,(1-P)g\rangle_\pi .
$$
由[中性隙](neutral.md)及荷凸性，$\mathcal D$ 在二荷、负二荷和中性非常数空间的正交和上非负，且不大于 $\mathcal E$。平稳可逆性与[四次增量恒等式](lowband.md)的同一展开给出
$$
 \begin{aligned}
 &\tfrac12\mathbb E |F'-F|^4+
   2\mathcal D(|f|^2-1)+\mathcal D(f^2)\\
 &= (1-r)[2(1+r)-(3r-1)\|f\|_4^4]
     -4\operatorname{Re}\int |f|^2\bar f(P-r)f\,d\pi .
 \end{aligned}                                                       \tag{3}
$$
令 $M=\max_{\|\alpha\|=1}\|f_\alpha\|_4$。该有限维空间上 $\|(P-r)f\|_4\le M m\delta$，因为 $L^2$ 范数至多 $m\delta$ 且空间不变。对取到最大值的 $f$ 使用 (3) 和 Hölder 得
$$
 (3r-1-4m\delta/(1-r))M^4\le 2(1+r),\quad M^4\le 2+C(m+\delta).
$$
另一方面若 $A=\sum_a|f_a|^2$，则
$$
 \mathbb E_\alpha\|f\|_4^4=\frac{2\int A^2\,d\pi}{N(N+1)}
                      \ge\frac{2N}{N+1}.
$$
用到球面矩 $\mathbb E_\alpha\alpha_a\alpha_b\bar\alpha_c\bar\alpha_d=
(\delta_{ac}\delta_{bd}+\delta_{ad}\delta_{bc})/[N(N+1)]$，由独立标准复高斯除以长度得到。代回 (3) 有
$$
 \mathbb E_\alpha\left[\mathbb E|F'-F|^4+
       \mathcal D(|f|^2-1)+\mathcal D(f^2)\right]\le C m\eta.            \tag{4}
$$

## 两个空间的二次乘积

取 $V_{ab}=f_a f_b$，$U_{ab}=f_a\bar f_b-\delta_{ab}$。展开 (4) 中两个二次型，用刚才的球面四阶矩，分别得到
$$
 2\sum_{ab}\mathcal D(V_{ab})\le C N^2m\eta,\qquad
 \sum_{ab}\mathcal D(U_{ab})+\mathcal D(A-N)\le C N^2m\eta.
$$
两族的平方范数之和分别为 $\int A^2\,d\pi$ 和 $\int A^2\,d\pi-N$，都在 $[cN^2,CN^2]$ 内。各族 Gram 矩阵的 Hilbert–Schmidt 范数平方都至多 $CN^2$。事实上去掉中心化时两者均等于
$$
 \iint\left|\sum_a f_a(x)\overline{f_a(y)}\right|^4d\pi(x)d\pi(y)
 \le M^4\int A^2d\pi .
$$
中心化是正交投影，只减小 Gram 矩阵。向能量 $[2m,(2+C_1\eta)m]$ 的谱空间投影，在带外有 $s-P\ge c C_1m\eta$，这里先固定充分大的 $C_1$ 再取 $\eta_0$ 小。故各族 Gram 矩阵投影后迹仍至少 $cN^2$，Hilbert–Schmidt 范数仍至多 $CN$。由迹与秩的 Cauchy 不等式得两空间的计数结论。

## 随机选取多维投影

给定 $1\le k\le N$，取均匀随机的 $k$ 个复正交单位向量作系数，组成 $k$ 个复函数。将其实部、虚部顺次排成实向量 $X$，用 $X'$ 表示下一层取值，$h=X'-X$。有 $\mathbb E X_i X_j=\delta_{ij}/2$，因整体角旋转使任意两复函数不取共轭的乘积均值为零。记
$$
 W_{ij}=X_iX_j-\delta_{ij}/2 .
$$
所有 $W_{ij}$ 属于上述 $\mathcal D$ 非负的空间。可以固定一组系数，使
$$
 \mathbb E|h|^4+\sum_{ij}\mathcal D(W_{ij})\le C k^2m\eta.              \tag{5}
$$
第一项用 $(\sum_{a=1}^k b_a)^2\le k\sum_a b_a^2$ 及 (4)。对任一实单位向量 $u$，$u\cdot X$ 在随机系数下分布为 $\operatorname{Re} f_\alpha$（函数的分布）。因此 $(u\cdot X)^2-1/2$ 的 $\mathcal D$ 期望至多 $Cm\eta$，由 $(\operatorname{Re} f)^2=(|f|^2+\operatorname{Re} f^2)/2$ 及 (4)。以 $e_i$ 和 $(e_i\pm e_j)/\sqrt2$ 极化即得 (5) 的期望界。

以下用此固定的 $X$。由一荷本征值所在区间，
$$
 \mathbb E|X|^2=k,\quad \mathbb E|h|^2\le C km,\quad
 \mathbb E|h|^3\le C k^{3/2}m\sqrt\eta,\quad
 \|b\|_{L^2(\pi)}\le m\delta\sqrt k,\qquad b=(P-r)X .
$$
其中三阶矩由 (5) 和二阶矩得到。

## 维数一致的高斯比较

令 $Z$ 有 $2k$ 个独立方差 $1/2$ 的中心实高斯分量。对于 $0\le u\le 1$、$\operatorname{Lip}(u)\le L/\sqrt k$ 的函数，固定 $\tau>0$，设 $g(x)=\mathbb E u(x+\tau Z)$。则
$$
 \left|\mathbb E g(X)-\mathbb E g(Z)\right|\le C_{L,\tau} k\sqrt\eta .  \tag{6}
$$
关键是将 Hessian 作为整体估计。以 $H_g$ 为 Hessian，$\|\cdot\|_{\rm HS}$ 为 Hilbert–Schmidt 范数，则
$$
 \|\nabla g\|_\infty\le L/\sqrt k,\qquad
 \sup_x\|H_g(x)\|_{\rm HS}\le C_\tau,\qquad
 \|H_g(x)-H_g(y)\|_{\rm HS}\le C_\tau L|x-y|/\sqrt k .
$$
事实上任一对称矩阵 $D$ 与 Hessian 的收缩等于
$\tau^{-2}\mathbb E[(4Z^t D Z-2\operatorname{tr}D)u(x+\tau Z)]$，中心二次式的二阶矩为 $8\|D\|_{\rm HS}^2$。对函数本身及差分用 Cauchy 即得。

令 $G_t(x)=\mathbb E g(e^{-t}x+\sqrt{1-e^{-2t}}Z)$，满足 $\partial_t G_t=\frac12\Delta G_t-x\cdot\nabla G_t$。上面三界对 $G_t$ 分别多出 $e^{-t},e^{-2t},e^{-3t}$。平稳一步 Taylor 展开，线性项用 $\mathbb E(h\mid\omega)=-(1-r)X+b$，二次项用
$$
 \mathbb E(hh^t\mid\omega)=(P-s)W+
       \tfrac{1-s}{2}I+(1-r)^2XX^t-Xb^t-bX^t .
$$
以 $H=H_{G_t}(X)$，用 $\mathcal D$ 的 Cauchy 不等式（先把 $H_{ij}$ 投影到相应空间）估计
$$
 \begin{aligned}
 \left|\sum_{ij}\mathbb E\,H_{ij}(P-s)W_{ij}\right|
 &\le \left(\sum_{ij}\mathcal D(W_{ij})\right)^{1/2}
       \left(\sum_{ij}\mathcal E(H_{ij})\right)^{1/2}\\
 &\le C_{L,\tau}e^{-3t} k m\sqrt\eta .
 \end{aligned}
$$
最后因 $\sum\mathcal E(H_{ij})=\mathbb E\|H_{G_t}(X')-H_{G_t}(X)\|_{\rm HS}^2/2\le C_{L,\tau}e^{-6t}m$。其余二阶项与 $(1-r)I$ 的差，收缩后期望绝对值至多 $C_\tau e^{-2t}k(m^2+m\delta)$，这里用 $|(1-s)/2-(1-r)|=(1-r)^2/2$。漂移误差至多 $Le^{-t}m\delta$，三阶余项至多 $C_{L,\tau}e^{-3t}\mathbb E|h|^3/\sqrt k$。由 $\mathbb E[G_t(X')-G_t(X)]=0$ 得
$$
 (1-r)\left|\mathbb E\,\partial_t G_t(X)\right|
 \le C_{L,\tau}e^{-t}km\sqrt\eta .
$$
积分即得 (6)，只使用原始一步的平稳性。

## 从小球到热迹

固定充分小的绝对常数 $\rho>0$，记 $\nu$ 为 $X$ 的分布，令
$$
 S=\{x:\nu(B(x,\rho\sqrt k))>e^{-k}\}.
$$
若 $S$ 非空，以其中点为心取极大不交开球族，半径 $\rho\sqrt k$，至多 $e^k$ 个，半径扩大为两倍即覆盖 $S$。取 $u$ 在距 $S$ 不超过 $\rho\sqrt k$ 内为一，在距 $S$ 至少 $2\rho\sqrt k$ 处为零，线性过渡。取 $\tau=\rho/10$ 则 $g\ge 0.99$ 于 $S$，由 $\mathbb E|Z|^2=k$ 可知。另一方面 $\mathbb E g(Z)$ 至多是方差 $(1+\tau^2)/2$ 的高斯向量落在至多 $e^k$ 个半径 $4\rho\sqrt k$ 的球中的概率。以最大密度乘体积，再用 $k!\ge(k/e)^k$，此概率至多 $(16 e^2\rho^2)^k$。

固定 $k=\lfloor c_1/\sqrt\eta\rfloor$，先取 $c_1$ 充分小再取 $\eta_0$ 充分小，则 $1\ll k\le N$ 且由 (6) 有 $\nu(S)\le 1/4$。对平稳链隔 $n$ 步的 $X,X_n$，
$$
 \mathbb E |X-X_n|^2\le 2k n(1+\delta)m .
$$
取 $c_0$ 充分小，$nm\le c_0$ 时事件 $X\notin S,\ |X-X_n|<\rho\sqrt k$ 的概率至少 $1/2$。同一事件对两独立层的概率至多 $e^{-k}$。相对独立层的联合密度正是 $P^n$ 关于 $\pi$ 的核，故 Cauchy 给
$$
 \operatorname{Tr}P^{2n}=\|P^n\|_{\rm HS}^2\ge e^k/4 .
$$
这里仅要求高斯比较的加性误差小于固定常数。

最后，由[双盖恒等式 (2)](../continuity/winding.md)与热迹递减，
$\log\operatorname{Tr}P^{2n}\le 2D_{B,2n}(\pi/2)$，其中 $D_{B,2n}$ 指时间周期柱的相位代价。[实相位二次上界](../walsh/finite/opposite.md)再将右端控制为 $(\pi^2/4)\operatorname{Var}W_{B,2n}$，$W_{B,2n}$ 为时间绕数。依[锁定一整层](../continuity/winding.md)的单调性，方差至多 $t_{2n}$。横向全程可保持自由，(1) 得证。

## 临界尺度

若 $(R+1)m\le c_0$，代入 $n=R+1$ 即得 (2)。否则取 $n=\lfloor c_0/m\rfloor<R+1$，由[平板比较](force.md)有 $t_{2n}\le C(R/n)^2T_*$。再用[主文的一荷估计](proof.md)、[短柱分片](../lee/spectrum.md)及[临界全尺度下界](../lee/series.md)，如[一荷四阶矩](lowband.md)末节得 $Rm\le C[1+\log(2+T_*)]$，即证 (2)。只有此处需要临界输入。以上结论对每一固定截面先成立，未交换大荷与大截面极限。
