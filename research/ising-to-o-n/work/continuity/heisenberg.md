# 三分量 Heisenberg 自旋的平面荷变量

取有限无自环图，每点参考律为 $S^2$ 的均匀概率。写
$$
 s_i=(X_i,Y_i,U_i),\qquad z_i=X_i+\mathrm iY_i .
$$
每条无向边先定一个方向 $ij$。考虑配分函数
$$
 \mathcal Z(p,q)=\int\exp\left\{
 \sum_{ij}\big(J^+_{ij}z_i\bar z_j+J^-_{ij}\bar z_i z_j+L_{ij}U_i U_j\big)
 +\sum_i\left[b_i U_i+\tfrac12(p_i z_i+q_i\bar z_i)\right]\right\}ds .
$$
下文 $p_i,q_i$ 是彼此独立的复变量。假设
$$
 J^+_{ij},J^-_{ij}\ge0,\qquad
 |L_{ij}|\le 2\sqrt{J^+_{ij}J^-_{ij}},\qquad b_i\in\mathbb R .
                                                               \tag{1}
$$
这包括各向同性 $J^\pm=J/2,L=J$，以及对两个平面方向分别乘 $e^\mu,e^{-\mu}$ 的实电荷倾斜。后一情形指数未必为实。

## 配分函数的稳定逼近

**定理。** $\mathcal Z$ 是具有下列三个性质的多项式在复紧集上一致收敛的极限，各固定阶偏导也收敛。

* 系数为实非负。
* 每个单项式的 $p$ 总次数与 $q$ 总次数相等。
* 在所有 $\Re p_i,\Re q_i>0$ 时无零点。

$\mathcal Z$ 本身在上述区域无零点。若所有 $J^+=J^-$，多项式还可选为同时交换 $p,q$ 不变。于是相应的[圆自旋零点与响应计算](../lee/response.md)可以直接使用这些逼近。

量子 Heisenberg 到经典自旋的途径参见 [Fröhlich–Rodriguez，命题 6](https://arxiv.org/pdf/1205.6643#page=7)。这里需要控制独立的两种平面荷源、保留多项式系数，并允许实电荷倾斜。以下直接在二态矩阵的输入和输出变量上做收缩。所用部分对称化是 [Borcea–Brändén–Liggett，定理 4.20](https://arxiv.org/pdf/0707.2340#page=29) 对复多重仿射多项式的结论。下文不要求对一般 $N$ 的 Lee–Yang 定理。

### 二态矩阵的拼接

把一组二态空间上的矩阵 $M$ 写成多重仿射核
$$
 \mathcal K_M(x,y)=\sum_{\sigma,\tau\in\{0,1\}^m}
 M_{\sigma\tau}x^\sigma y^\tau .
$$
本文称多项式稳定，是指全部变量所在的开右半平面乘积内无零点。还可有额外的场变量。两个矩阵相乘，先将各自的中间变量分开，各取一组，乘核后逐位收缩。每次的规则为
$$
 f(u,v)\longmapsto\left.(1+\partial_u\partial_v)f\right|_{u=v=0}.
$$
这保留幂次 $(0,0),(1,1)$，故恰好对共同的中间位求和。取迹也用同一规则，自由的张量积则只用乘积。

这个收缩保持稳定或给零。事实上对右半平面稳定多项式，若 $\partial_u\partial_v f$ 不恒为零，则 $\partial_u\partial_v f/f$ 是两个实部严格为正的对数导数之积，不能取负实数。各次偏导仍稳定，理由如[单点谱表示](../lee/response.md#单点谱表示)，可用 Gauss–Lucas 和首项系数的 Hurwitz 极限。最后代零用 Hurwitz。下文的非负系数及全零态对角元保证所需核与迹非零。多组场变量可在最后作相同变量的代入。

令 $P$ 交换两位，$I$ 为恒等矩阵。$I$ 的核是 $\prod_i(1+x_i y_i)$，稳定。对 $c\ge0$，$I+cP$ 的核稳定，因为除以 $1+c$ 即对输出变量作一次部分对称化。上述部分对称化定理由上半平面转到右半平面只须把所有变量同时旋转。还可将任一变量 $u$ 换成 $1/u$，同时乘 $u$，这也保持多重仿射核的稳定性。

记 $\omega=|01\rangle+|10\rangle$，则
$$
 I+c|\omega\rangle\langle\omega|\quad(c\ge0)
$$
的核也稳定。确实交换第二位的输入与输出变量，再对这两个变量各做一次倒数变换。$I$ 的核不变，交换矩阵的核 $(1+x_1 y_2)(1+x_2 y_1)$ 被换成 $(x_1+x_2)(y_1+y_2)$，正是所需秩一核。

### 允许的基本作用

用 Pauli 矩阵 $\sigma^1,\sigma^2,\sigma^3$，令
$$
 R=(\sigma^1+\mathrm i\sigma^2)/2=|0\rangle\langle1|,
 \qquad D=R^{\mathsf T}.
$$
$e^{a\sigma^3}$ 对任意实 $a$ 是正对角矩阵，核稳定。$e^{pR}=I+pR$ 的核为 $1+(x+p)y$，$D$ 情形交换 $x,y$，故把 $p$ 也看成变量时仍稳定。对 $c\ge0$，$e^{cR_iD_j}=I+cR_iD_j$ 的核为
$$
 (1+x_i y_i)(1+x_j y_j)+c y_i x_j .
$$
除以 $y_i x_j$ 后，前一项为 $(x_i+1/y_i)(y_j+1/x_j)$，不取负实值，故核稳定。对换两个点也可用。

现在考虑
$$
 H_\pm=2(R_iD_j+D_iR_j)\ \pm\ \sigma_i^3\sigma_j^3 .
$$
有 $H_+=2P-I$，$H_-=2|\omega\rangle\langle\omega|-I$。所以 $t\ge0$ 时，两种 $e^{tH_\pm}$ 都有非负矩阵元与稳定核。对任一位作正对角相似变换等于对输入输出变量分别乘正数，再乘正常数，不改变这些性质。故可将两项 $R_iD_j,D_iR_j$ 分别乘 $\lambda,\lambda^{-1}$，$\lambda>0$。

(1) 下的二态边生成元为
$$
 H_{ij}=4J^+_{ij}R_iD_j+4J^-_{ij}D_iR_j+L_{ij}\sigma_i^3\sigma_j^3 .
$$
$L_{ij}\ne0$ 时先取 $|L_{ij}|H_{\operatorname{sgn} L_{ij}}$，做上面的正对角相似变换，$\lambda=\sqrt{J^+_{ij}/J^-_{ij}}$。两个非对角系数都不超过所需系数，差额只须再加非负倍的单向生成元。$L_{ij}=0$ 时只用单向项。因而 Lie 乘积近似只用上述基本作用。不同边可以作不同的相似变换，不要求所有电荷倾斜来自同一个标量势。

### 对称子空间与经典极限

在每个原格点取 $m$ 个二态，令
$$
 S_i^a=m^{-1}\sum_{\ell=1}^m\sigma^a_{i,\ell},\qquad
 Z_i=S_i^1+\mathrm i S_i^2 .
$$
将原指数中 $s_i,z_i,\bar z_i$ 换为 $S_i,Z_i,Z_i^*$，记所得矩阵为 $H_m$，星号只作用在 $Z_i$。每条边恰为 $m^2$ 个上述二态生成元的平均。场项为 $b_i\sigma^3+p_iR+q_iD$ 的平均。固定 $m$，对 $e^{H_m}$ 用有限矩阵的 Lie 乘积公式，在参数紧集上一致收敛。每个有限乘积是场变量的多项式矩阵。

取各点全对称子空间的正交投影之积 $\mathcal P_m$。其核稳定且系数非负，例如在每个格点选生成置换群的相邻换位 $P_k$，则
$$
 \lim_{t\to\infty}\exp\!\left(t\sum_k(P_k-I)\right)
$$
正是该点投影。各负半定项的公共零空间为对称子空间，且每个指数都能由上面的稳定核作乘积逼近。有限维极限用 Hurwitz。$\mathcal P_m$ 与 $H_m$ 交换，故在 $\mathcal P_m$ 后接 Lie 乘积近似再取迹，除以 $(m+1)^{|V|}$，给出了对称子空间归一化迹的稳定多项式逼近。每个交换、边作用和投影都保持位中一的总数，只有 $R,D$ 将这一数改变 $\mp1$。取迹只保留两种改变次数相等的项。

在 $J^+=J^-$ 时还可使近似关于 $p,q$ 对称。将每个无向边作为一个整体指数使用，核稳定性已由上面的有限维极限说明。它是实对称的。场的分裂若直接用 $e^{pR}e^{qD}$ 会破坏逐步对称性，可改用精确指数 $e^{pR+qD}$ 的下述多项式近似。令 $t>0$ 为小时间步，采用
$$
 M_t(p,q)=
 \begin{pmatrix}1&t p\\t q&1+t^2pq\end{pmatrix}
 =(I+t qD)(I+t pR).
$$
它稳定且 $M_t(p,q)^{\mathsf T}=M_t(q,p)$，并有正确的一阶展开。将各类作用按正序半步再按逆序半步相乘，作相同的多次迭代。对整个乘积取转置相当于交换 $p,q$。迹中投影为对称矩阵，用迹循环性即得要求。

最后说明归一化迹的极限。对每个单位向量 $s\in S^2$，取单位二态 $v_s$ 使 $v_s v_s^*=(I+s\cdot\sigma)/2$。则
$$
 \int |v_s^{\otimes m}\rangle\langle v_s^{\otimes m}|\,ds
 =\frac{1}{m+1}\mathcal P_m^{\mathrm{site}} .
$$
直接在按一的个数 $k$ 归一化的对称基上计算，相位积分消去非对角项，对角积分为 $\binom mk\int_0^1 u^k(1-u)^{m-k}\,du=1/(m+1)$。在 $v_s^{\otimes m}$ 下，一个固定长的 $S^a$ 词展开后，同一二态标签重复的项只占 $O(1/m)$，各项模至多一。其余项的期望就是对应的经典坐标之积。各原点同时用此公式，对固定阶 $H_m^l$ 得经典指数第 $l$ 次幂的积分。$\|H_m\|$ 在固定图、参数紧集上有与 $m$ 无关的上界，故可逐项传入指数级数。这样得到 $\mathcal Z$，先在固定 $m$ 取足够细的乘积近似，再作对角选择即可。零场 $p=q=0$ 时归一化迹不小于一个固定正常数，例如选 $c$ 一致足够大使 $H_m+cI$ 逐项非负，指数的对角至少为 $e^{-c}$。极限不恒零，Hurwitz 给出定理最后的无零性。

## 端角与实场

给每个标签 $\alpha$ 角 $\varphi_\alpha$，场腿 $h_{i\alpha}\ge0$，令
$$
 w_\alpha=e^{\mathrm i\varphi_\alpha},\quad
 p_i=\sum_\alpha h_{i\alpha}/w_\alpha,\qquad
 q_i=\sum_\alpha h_{i\alpha}w_\alpha .
$$
在上述逼近中作同一代入。若所有 $w_\alpha$ 属于上半平面，则 $p_i$ 的虚部为负、$q_i$ 的虚部为正，这里先假设每个点都受到至少一个场。将 $p$ 乘 $\mathrm i$、$q$ 乘 $-\mathrm i$，配分不变而两类变量都转到开右半平面。清掉单项式分母后，得到**齐次实稳定端角多项式**。缺失的场以 Hurwitz 极限处理。固定物理点在 $XY$ 大圆上时，从图中移除这些点，把邻接边改写成场腿即可。端点间直接相连的边，可再用[线性因子逼近](../embedding/phase.md#应用到端点净荷)。在实对称平面耦合下，实角的配分为正，单个端角及固定阶导数的收敛均可在单位圆上取一致收敛。

下面用各向同性耦合、$b_i=0$。给 $A$ 组标签逐一取角，$B$ 组标签全部取零角。用 $t_i,\mathcal J_B,F_B$ 表示[逐点角压强](torque.md)的读数。则该文的 (2)、(5)、(6) 全部成立。它们只用端角稳定性、非负系数和转角反号。再由[三分量端角最大值原理](../ising-ii/cone.md)，逐层降低角度的证明也适用。因此
$$
 0\le F_B(\theta)\le4\sum_{i\in A} t_i\log\sec(\theta_i/2)
 \qquad (|\theta_i|\le\pi/2).                                  \tag{2}
$$
对于不直接相连的场标签，$t_i=(h^i)^{\mathsf T}K_h h^B$，其中 $h^i$ 为第 $i$ 个标签的场向量，$h^B$ 为 $B$ 组场之和，$h$ 为全部场之和，$K_h(x,y)=\langle Y_xY_y\rangle_h$。

在任意背景 $h_0\ge0$ 下加两组 $u,v\ge0$。记 $P(h)=\log Z(h)$，只有 $X$ 场。则
$$
 \boxed{\quad
 0\le P(h_0+u+v)+P(h_0)-P(h_0+u)-P(h_0+v)
 \le2\log(2)\,u^{\mathsf T}K_{h_0+u+v}v .
 \quad}                                                       \tag{3}
$$
下界来自同向磁化的单调性。上界把 $A$ 取为 $h_0,u$ 两个标签，只有 $u$ 转到直角，$B$ 取为 $v$。正交 $Y$ 场只减小 $X$ 向增加 $v$ 时的压强增量，故左边至多为此时的 $F_B$。这给出 [XY 带背景估计](../ising-ii/weak.md#任意背景下的两点界)的 Heisenberg 版本。

对于实的、可以逐点变号的 $X$ 背景 $h$，令 $Y_v=\sum v_iY_i$ 等。对 $v\ge0$、$|w|\le v$，有
$$
 \begin{aligned}
 \log\langle\exp[s(X_w-\langle X_w\rangle_h)+tY_v]\rangle_h
 &\le (s^2+t^2)\operatorname{Var}_h(Y_v)/2,\\
 |\partial_w\operatorname{Var}_h(Y_v)|^2
 &\le \tfrac13[\operatorname{Var}_h(Y_v)-\operatorname{Var}_h(X_w)]
                  [-\kappa_{4,h}(Y_v)] .
 \end{aligned}                                                \tag{4}
$$
这里 $\partial_w$ 沿 $X$ 背景方向求导。确实以 $v^\pm=(v\pm w)/2$，把 $p,q$ 分别专化为 $h+a v^++c v^-$ 和 $h-c v^+-a v^-$。当 $a,c$ 均在上半平面时，按刚才的总荷旋转得到二元实稳定多项式。对缺失坐标及基点处归一化取极限，套用[实背景行列式证明](../walsh/finite/pencil.md#对称行列式与收缩)中的 (6)、(11) 即得。这个专化也允许任意固定的实第三场 $b_i$，只要保留 $J^+=J^-$。此外[逐点正场谱](../lee/response.md#单点谱表示)同样成立，其多项式论证正好用到这里给出的三个性质及翻转平面两个分量的对称性。


## 电荷凸性与临界检验

固定非空、有限、连通的横截面 $B$，横向边铁磁且正强度边连通，时间耦合 $\beta>0$，取各向同性三分量。用[球面转移核](../ising-ii/vector.md#三四分量的大荷充分条件) $K$，以全层绕第三轴的整数荷分解，写 $\lambda_q=\|K|_q\|$，$E_q=\log(\lambda_0/\lambda_q)$。则
$$
 \boxed{\qquad E_{q+1}+E_{q-1}-2E_q\ge0 \qquad (q\in\mathbb Z).\qquad}       \tag{5}
$$
这里的全层荷是 $SO(2)$ 权，不预先指定整个 $SO(3)$ 的不可约分量。每个 $q$ 扇区的首值单重，首向量在全层各为 $(1,0,0)$ 处非零。

**证明。** 取两端同在大圆上的全齐向构形，夹角 $\varphi$，设 $b_q(n)$ 为 $K^n$ 在这两个端点间关于 $\varphi$ 的 Fourier 系数。端角多项式只保留一个变量后，非零根负实，系数非负。清分母造成整数平移，不改变对数凹性。因而 $b_q(n)$ 是正线性因子乘积的系数在固定 $q$ 下的极限，有 $b_q(n)^2\ge b_{q-1}(n)b_{q+1}(n)$。也可直接用每个因子的系数构成的 Toeplitz 矩阵二阶子式非负及 Cauchy–Binet。

为从 $b_q$ 读取首值，每点用高度 $U\in[-1,1]$ 和经度 $\omega$ 参数化，参考律为 $dU/2$ 乘圆周 Haar。固定高度，取经度 Fourier 基，层内半权乘算子在所有总荷相同的两个多指标之间都有严格正的矩阵元，只要各高度严格在开区间内。事实上按边作 Bessel 展开，横向连通性允许任意总和为零的指标差。时间核按经度多指标对角化后，在高度上的积分核是下列因子的乘积，
$$
 e^{\beta U U'} I_{|k|}\big(\beta\sqrt{1-U^2}\sqrt{1-{U'}^2}\big)>0 .
$$
因此整个 $q$ 扇区的核在经度指标与高度变量的乘积空间中几乎处处严格正。紧性和正半定性见[转移说明](../ising-ii/vector.md#热迹控制任意固定绕数矩)。最大 Rayleigh 商的向量取绝对值后仍取到最大，且严格正核强制相位为常数，得到首值单重。两端全齐向时 $K(\boldsymbol e,\cdot)$ 在所有指标的高度系数也严格正，所以对每个扇区的首向量投影非零。于是
$$
 b_q(n)=\langle P_q K(\boldsymbol e,\cdot),K^{n-2}P_q K(\boldsymbol e,\cdot)\rangle,
 \qquad b_q(n)^{1/n}\to\lambda_q .
$$
其中 $P_q$ 为荷投影，正负荷可互换。取根和极限即得 (5)。

由于全局 $SO(3)$ 对称，权 $q$ 的首态属于某个总自旋 $\ell\ge|q|$。$E_1>0$ 由全转移的正核及首值唯一性得到。(5) 保证正荷能量严格递增，所以 $\ell$ 必为 $|q|$，否则同一首值也会出现在更高荷。这个总自旋的最低能量多重态只出现一次。这里没有证明相邻能量差严格递增。

由[稀薄荷检验 (9)](../ising-ii/vector.md#假想无界曲率的荷密度)，若标准柱曲率无界，存在 $M=(8R+1)^2$、截面不变的较短长度 $m\to\infty$ 和 $q\to\infty$，使
$$
 q/M\to0,\qquad m^2 q/M\to\infty,\qquad
 E_j(B_R)\le Cj/m\quad(1\le j\le q).
$$
最后一步只需将所引结论的 $j=q$ 用 (5) 向下传递。这没有说明 $m\asymp R$。若能另证 $t_{\lfloor L/2\rfloor}(B_R)\le C t_L(B_R)$ 沿无界曲率纪录成立，$L=2R+2$，就可像 [XY 长柱 (6)](../lee/spectrum.md#傅里叶系数与凸性) 那样直接用 $m=L$，在 $q\asymp t_L$ 的窗口得 $R E_j\le Cj$。该步需要的两端首态压强界已在[向量柱](../ising-ii/vector.md#三四分量的大荷充分条件)给出。没有在此假设同时增加三个坐标的内边耦合会提高端角曲率。

对两个分离的同分量非负磁窗 $F,G$，$F$ 支在 $Q_R$，$G$ 支在 $Q_{4R}$ 外，写 $c=\mathbb E FG$。以标准柱曲率 $\mathcal T_R$ 衡量，另有
$$
 \boxed{\qquad
 (-\kappa_4(F+G))\,\mathcal T_R\ge \frac{c^2}{2\log2}.
 \qquad}                                                       \tag{6}
$$
取足够大的有限盒，用正权单方向的实偶多项式逼近得到 $\log\mathbb E e^{tH}\ge t^2\mathbb EH^2/2+t^4\kappa_4(H)/24$ 及相应二次上界。将它们分别用于 $H=F+G$ 和 $H=F,G$，再用 (3)、[环带比较](../ising-ii/vector.md#三维环带压到标准柱)，得到 $t^2 c+t^4\kappa_4(F+G)/24\le12\log(2)\mathcal T_R$。优化 $t$ 即得 (6)。这一步也能只用单方向的已知 Lee–Yang 定理。环带在大盒内部时固定外端隔离了所有外侧边，故上式沿[高温侧端点态](../os/vector/endpoint.md)的极限次序同样成立。没有证明该处曲率有界。
