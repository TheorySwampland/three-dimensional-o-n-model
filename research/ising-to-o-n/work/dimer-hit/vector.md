# 点积 Wick 比较与三、四分量的压力判据

本页给出任意阶**点积乘积**的高斯上界，并把[压力差](deficit.md)与[极点扣除公式](subtraction.md)推广到三、四分量。这里区分单轴、点积和任意指定混色三个问题。证明没有使用任意高阶混色单项式均受逐色 Wick 配对支配的断言。

## 归一化与结论

先取有限图、任意铁磁边权、零场自由单位球面自旋，$N=3,4$。也允许这样的有限图的局部极限。取有限窗口中的 $Y_i=b_i s_i$，$b_i>0$，单分量协方差 $K$ 的算子范数归一为一，$Kv=v$，$v$ 为非负单位向量。记
$$
M=\sum_i v_i Y_i,\quad d=-\kappa_4(M^1)/3,\quad
Q(H)=\sum_{ij}H_{ij}Y_i\cdot Y_j,\quad
W=\sum_iY_i\cdot Y_i',\quad r=\operatorname{tr}K^2.
$$
撇号表示独立副本。$\Gamma$ 是与 $Y$ 同协方差的中心高斯向量，各分量独立。$F(q)=\log\mathbb E e^{qW}$，
$$
\mathscr F(q)=F(q)-Nq^2 r/2,\qquad
\mathcal D(q)=-\tfrac N2\log\det(I-q^2 K^2)-F(q)\quad(0\le q<1).
$$

**有限图结论。** 对任意有标签的点对列表 $(i_a,j_a)$，允许重合，
$$
0\le\mathbb E\prod_a(Y_{i_a}\cdot Y_{j_a})
\le\mathbb E\prod_a(\Gamma_{i_a}\cdot\Gamma_{j_a}) .                \tag{1}
$$
且对所有 $q\ge0$，
$$
\mathbb E e^{qW}\le\mathbb E e^{q^2 Q(K)/2}.
\tag{2}
$$
故[任意窗次临界扣除界](subtraction.md#结论)的式 (1) 对 $N=3,4$ 原常数成立。

**三维结论。** 用[高温端点](../os/vector/endpoint.md)选取的临界态及同页二点尺度估计。即先在每个高温点取热力学极限，再从高温侧趋于周期磁化率端点，选任一局部弱极限。取立方体窗 $D_R$，$b_i=\lambda_R^{-1/2}$，$\lambda_R$ 是窗内未缩放的单分量协方差算子范数。假设一列半径满足
$$
X_s/X_R\le C_0(s/R)^\eta\quad(1\le s\le R),\qquad 3/4<\eta\le3/2 .
\tag{3}
$$
其中 $X_s$ 是点积二点函数的半径 $s$ 盒和。更大的指数可放宽到 $3/2$。对任一固定 $0<q<1$，
$$
\boxed{
\inf_R d_R>0
\quad\Longleftrightarrow\quad
\inf_R\mathcal D_R(q)>0
\quad\Longleftrightarrow\quad
\sup_R\mathscr F_R(1)<\infty .}
\tag{4}
$$
也可将第一项换为整盒均匀磁化的归一化四阶亏损下界，因为 $v_i\asymp |D_R|^{-1/2}$、负四阶核逐项非负。与端点二点界相同，(3) 中 $\eta=1$ 的纪录尺度可取无穷多。式 (4) 自身没有证明任一项在临界点成立。

$N=3$ 时[压力差](deficit.md)式 (1) 及[极点扣除](subtraction.md)式 (3)、固定超临界参数下界保持原幂次。$N=4$ 时这里得到
$$
\mathcal D(q)\ge c q^4 d^2\quad(0\le q\le q_0<1),\qquad
\mathscr F(1)\le C+\tfrac N2\log(1/d).
\tag{5}
$$
$N=4$ 的反向用了三维的[极限四点判据](../os/vector/fourth.md)，没有使用各向同性四分量 Lee–Yang 假设。

## 任意阶点积比较

由[三、四分量振幅分解](../os/vector/cluster.md#振幅单调差与正链权)，将分量分成 $2+1$ 或 $2+2$。第一块的长度平方记为 $r_i^*$，第二块为 $1-r_i^*$。给定这些量，两块独立，各为振幅乘条件零场 XY 或 Ising；振幅边缘满足 FKG 格条件。

把每个点积分为第一块内点积与第二块内点积之和。对固定的块分配，每一块内的**点积乘积**的条件均值均非负，并随该块振幅逐点递增。对二维块，这是因为余弦差的乘积是非负系数的若干整荷余弦之和，握有各端点振幅的显式因子，各余弦均值又随全部条件耦合递增。对一维块用 Griffiths。两块的方向相反，FKG 因此将联合期望从上控制在两个无条件块期望之积。

现在在每个块内将点积进一步展开成坐标。每个项只含至多两种坐标，由[两轴的逐色 Wick 界](../os/vector/cluster.md#常数-1-的范围)至多为各色独立高斯的对应矩。高斯模型的两块本来独立，故逐项求和得到 (1)。

为证 (2)，在 $\mathbb E W^k$ 中先固定第一份自旋所在的位置列表，展开成分量并只对第一份应用球面矩张量的非负链权分解。具体地，奇阶恒为零，偶阶第一份的矩为
$$
\mathbb E\prod_a Y_{i_a}^{c_a}
=\sum_\pi w_\pi\prod_{ab\in\pi}\mathbf1_{c_a=c_b},\qquad w_\pi\ge0,
$$
见同页式 (6)。对每个配对 $\pi$，将颜色指标与第二份的矩求和，正得到
$\mathbb E\prod_{ab\in\pi}(Y'_{i_a}\cdot Y'_{i_b})$。由 (1)，可把第二份换成 $\Gamma$ 作上界，积分高斯即得 (2)。所有量在有限窗口固定后可从有限图传到局部极限。另由 (1)，对称逐项非负的 $B$ 在高斯积分有限时满足
$$
\mathbb E e^{Q(B)/2}\le\det(I-KB)^{-N/2}.
\tag{6}
$$
合并 (2)、(6) 和[指数内积测试](subtraction.md#指数内积的测试)，所有使用混合高斯配分函数的双向夹逼均有效。

同样先分块再分轴，还给出
$$
\mathbb E e^{q W}\le
\left(\mathbb E e^{q\sum_i Y_i^1 {Y'_i}^1}\right)^N .
$$
第一步可条件于两份振幅，将两块的重叠指数展开；每块的条件期望随本块振幅递增，两组振幅的独立乘积仍满足 FKG。第二步对两个坐标的每项分别在两份原模型上用异轴负关联。此不等式不要求任意非负线性组合的二点函数随所有点积耦合单调。

## 扰动的四点和正场输入

固定逐项 $0\le H\le K$ 的对称矩阵，在单层施加 $t Q(H)/2$。取 $C_t$ 为扰动后单分量零场协方差，$A_t=K(I-tHK)^{-1}$。按[压力差的微分](deficit.md#一层缺口的微分)，记 $B_t=A_t-C_t$、$b_t=v^{\mathsf T}B_t v$、$S_t=C_t H C_t-C'_t$、$d_t=-\kappa_{4,t}(M^1)/3$。由同色 Wick 与异轴负关联，$S_t$ 有该页的逐项非负分解。另一方面两腿对两腿的跨组 Wick 界给出 $|C'_t|\le N C_t H C_t$ 逐项。因此
$$
C_t\le A_t,\qquad 0\le B_t\le (N+1)(A_t-K)                           \tag{7}
$$
逐项成立。第一式用 $C'_t\le C_t H C_t$ 与 Riccati 比较，第二式用 $C_t\ge K-N\int_0^t A_s H A_s\,ds$。这里没有调用三、四分量零场二点对耦合的下单调性。[压力差](deficit.md)式 (4)、(5) 仍成立，特别
$$
H=K\ge\alpha vv^{\mathsf T}
\quad\Longrightarrow\quad
b_t'\ge c d_t,\qquad
\partial_t D(K,t)\ge c b_t ,
\tag{8}
$$
其中 $D(H,t)=-\tfrac N2\log\det(I-tKH)-\log\mathbb E e^{tQ(H)/2}$。式 (2) 及指数内积给出 $D(K,q^2)\le\mathcal D(q)\le 2D(K,q^2)$。

在任意一组非负实场沿第一分量施加后，记均值 $m$、纵向中心化协方差 $L$ 与任一横向协方差 $T$，用 $Y$ 的单位。有
$$
0\le L\le T\le C_t,\qquad 0\le C_t-L\le mm^{\mathsf T}               \tag{9}
$$
逐项成立。的确，把第一轴放在上述二维块，横向轴选在另一块。条件于振幅，在第一块用 XY 实场比较，第二块用零场两点单调性。第一块的均值、纵向非中心化二点均随该块振幅递增，第二块的横向二点方向相反。加入平行非负场后振幅密度仍满足格条件，因为第一块加同一幽灵点即可保持所需的混合偏导数非负。由条件关联及 FKG，纵向中心化协方差非负，横向核随外场逐项递减，而纵向原始二点随外场逐项递增。第一块的非中心化纵向二点可写成两个整荷余弦均值的平均，故上述单调性包含重合点。由整体转角 Ward 关系 $m=T h$ 并对 $h$ 微分给 $L\le T$，得到 (9)。参见[端点证明](../os/vector/endpoint.md#第二步零磁化与同一自由极限)。

## 一个不使用零点的比较

这里给出对 $N=1,2$ 也适用的简化。令 $B$ 为对称逐项非负矩阵，$Bv=bv$，$0\le b<1$，$v>0$。单层按 $tQ(B)/2$ 扰动，$0\le t\le1$。设 $\ell=1-tb$。对任意 $u\ge0$，
$$
\boxed{
t\longmapsto \log\mathbb E_t e^{u\sqrt\ell M^1}
\quad\text{非增。}}
\tag{10}
$$
证明在此实场下有 $0\le m\le u\sqrt\ell C_t v\le u v/\sqrt\ell$，由比较解 $A_t v=v/\ell$。这里 (7) 的第一步只需 $B\ge0$ 逐项及 $\|B\|_{\rm op}=b$，不要求 $B\le K$。微分 (10) 左侧，利用 (9)，得上界
$$
\tfrac12 m^{\mathsf T} B m-\frac{b u}{2\sqrt\ell}v^{\mathsf T}m\le0 .
$$

取 $B=K$、$0\le t\le t_0<1$，$\ell=1-t$。沿 (10) 比较前后两个矩母函数与 $e^{u^2/2}$ 的差。扰动前按逐项 Wick，差至少为 $d u^4/8$。扰动后的方差为 $1-\ell b_t$，四阶亏损为 $\ell^2 d_t$，故在 $0\le u\le1$ 上通过前四阶展开，
$$
\frac{d u^4}8\le
e^{u^2/2}-\mathbb E_t e^{u\sqrt\ell M^1}
\le C(b_t u^2 + d_t u^4 +u^6).
$$
余项界可直接用方差一的高斯级数。取 $u^2=c_0 d$、$c_0$ 足够小，得 $b_t+d_t\gtrsim d^2$。代回 (8) 两次积分，得到 (5) 的压力差下界。

为得极点上界，记 $p(u)=\log\mathbb E e^{u M^1}$。$p'(u)/u$ 由 Ward 与横向单调性非增（Ising 用 GHS），故 $p(u)/u^2$ 也非增。上面的四阶下界给 $p(1)\le1/2-cd$，遂有
$$
u^2/2-p(u)\ge c d u^2\quad(u\ge1).
$$
在 (2) 右边分解 $K=B+\alpha vv^{\mathsf T}$，$B\ge0$ 逐项，$b=1-\alpha$。先用 (6) 控制 $B$ 的配分函数，再用 (10) 及旋转对称性控制秩一项，得到
$$
e^{F(1)}
\le \det(I-KB)^{-N/2}
\int_{\mathbb R^N} e^{p(|u|)-|u|^2/2}\frac{du}{(2\pi)^{N/2}}
\le C\exp\big(Nr/2+C\operatorname{tr} K^4\big)\,d^{-N/2}.
\tag{11}
$$
行列式估计用 $\alpha$ 给出的次谱隙。由[四次迹界](subtraction.md#矩阵条件)，(3) 下有统一的 $\operatorname{tr} K^4$ 上界。这证明 (5)。

## 三分量的精确幂次

对 $N=3$ 的单位球面先验及各向同性铁磁耦合，[Fröhlich–Rodriguez，命题 6](https://arxiv.org/pdf/1205.6643#page=7) 给出多元零点性质。只取其非负单轴方向，可能为零的系数先加微小正数再用 Hurwitz。有限窗的单源矩母函数为偶的指数型整函数，因而同样有 $\prod_j(1+p_j u^2/2)$ 的乘积。一般四分量模型这里未使用该输入。

现在[压力差证明](deficit.md)中一切用到的单层微分、补偿源、不等式及零点表示均成立。其中对角带插值上界将 $A_t-C_t\le A_t-K$ 换成 (7) 中的常数 $N+1$ 即可。下界亦可在 (10) 取 $u=1$，Lee–Yang 乘积把 $O(u^6)$ 余项替换为包含在 $C d_t u^4$ 内的界。故三分量保持原幂次。至于[极点扣除](subtraction.md)，实场下的余模式能量用 $0\le N K-L-(N-1)T\le N mm^{\mathsf T}$，这是 (9) 的后果。其余高斯测试、秩一积分均保持原式或改动固定常数。上界的补偿式可直接以 (10) 替换。因而三分量在 (3) 下亦有该文的对数夹逼、厚度 $c\sqrt d$ 的邻域和固定超临界参数下界。

## 四分量的反向

设沿某序列 $d\to0$。由 (3) 和端点二点尺度估计，[矩阵条件](subtraction.md#矩阵条件)式 (5)、(6) 成立。单分量负四阶核逐项非负，$v_i\asymp n^{-1/2}$，所以任一固定支在单位窗内部的非负非零光滑磁窗在当前单位下的四阶累积量趋零。沿任意子列可再取磁场收敛子列；由[四点判据](../os/vector/fourth.md)极限为高斯场。这里 $\lambda_R\asymp X_R$ 只改变一个可取收敛子列的有界正标量。

将 $K$ 嵌入单位窗的积分算子，格胞内核为 $nK_{ij}$。在固定对角带外其核沿再取子列在 $L^2$ 强收敛，由[截断总变差估计](highpass.md#临界自由态上的充分输入)得到。带内靠 (3) 行和为 $O(\delta^\eta)$，因此整算子在算子范数上收敛到紧算子。对应的单位 Perron 向量沿子列在 $L^2$ 中强收敛，因为 $v=Kv$。所以 $M$ 收敛到标准 $N$ 维高斯，所有固定实场下的矩及其导数也收敛，由单分量 Wick 上界及旋转对称性即可。以下两个结论对每个这样的再取子列成立。

**极点下界。** 在[指数内积测试](subtraction.md#下界)取 $q=1$，将积分球的半径改成任意固定 $L_*$。按 (9)，实场下矩阵 $D=N K-L-(N-1)T$ 逐项在零与 $N mm^{\mathsf T}$ 之间。对固定 $s$，$v^{\mathsf T}D v\to0$ 由上述高斯收敛给出。因此 $\sum K_{ij}D_{ij}\to0$，用该文式 (7) 与 $D_{ij}\le C_{L_*}/n$ 即可。高斯测试中的 $p(s)-s^2/2$ 也趋零。保持该文对 $N(r-1)$ 的扣除，分母的谱隙和四次迹控制给
$$
\liminf_R \mathscr F_R(1)\ge N\log L_*-C
$$
对所有 $L_*\ge1$ 成立，$C$ 与 $L_*$ 无关。可先用 Fatou 取得定半径球内的体积因子。于是 $\mathscr F_R(1)\to\infty$。

**次临界上界。** 固定 $0<t<1$，证明 $D(K,t)\to0$。取 $H$ 为去掉宽度 $\delta$ 的对角带后剩余的 $K$。由[压力差的对角带估计](deficit.md#对角带)及 (7)，
$$
0\le D(K,t)-D(H,t)\le C_t \delta^{\eta-3/4}
$$
对每个固定 $\delta$、充分大的窗口成立。固定 $\delta$，$H$ 的核在 $L^2$ 中强预紧。$Q(H)$ 与同协方差高斯场的对应二次型具有同样的弱极限。具体将 $H$ 作有限分块平均，固定分块时由磁场收敛即得。分块误差 $E$ 在 Frobenius 范数下趋零，并支撑在半宽对角带之外。故其均值代价 $N|\operatorname{tr}(EK)|\le C_\delta\|E\|_{\rm F}$，方差则由两腿对两腿的跨组 Wick 至多为 $C_N\operatorname{tr}(|E|K|E|K)\le C_N\|E\|_{\rm F}^2$，其中绝对值逐项取。高斯对照同样成立。由 (6) 取稍大于 $t$ 而仍小于一的参数，$e^{t Q(H)/2}$ 一致可积。确实行列式的一阶迹 $\operatorname{tr}HK$ 在固定带外有界，二阶及以后用 $\|H\|_{\rm F}$ 与谱隙控制。因此 $D(H,t)\to0$，再令 $\delta\downarrow0$ 即得所需上界。用 (2) 与指数内积夹逼回到真实双层。至此证明 (4)。

## 以实场偏差定位极点窗口

四分量时也有一种有明确幂次的实场表述。它对以上四种模型统一适用。记
$$
\psi(s)=s^2/2-\log\mathbb E e^{sM^1},\qquad
\psi(T_*)=1,\quad T_*>0,\qquad \theta=\eta/(3-\eta).
$$
由 $\psi(s)/s^2$ 非负不减以及有限窗有界性，$T_*$ 存在且唯一，$T_*\ge\sqrt2$。在 (3) 下，$1/2\le q\le \sqrt{1+c/T_*^2}$ 时
$$
\boxed{
\frac N2\log\frac1{(1-q)_++T_*^{-2\theta}}-C
\ \le\ \mathscr F(q)\ \le\
\frac N2\log\frac1{(1-q)_++T_*^{-2}}+C .
}
\tag{12}
$$
特别在 $\eta=3/2$，
$$
\mathscr F(1)=N\log T_*+O(1).
$$
这里 $T_*\lesssim d^{-1/2}$ 由 (11) 前的单源估计可得。$N\le3$ 的 Lee–Yang 乘积还给 $T_*\asymp d^{-1/4}$。

**上界。** 在 (2) 中取 $B=q^2K-a vv^{\mathsf T}$，$a=\alpha/8$，令 $\ell=1-q^2+a\ge a/2$。先利用 (6) 及四次迹控制 $B$ 项。用 (10) 后，秩一高斯积分的指数上界为
$$
-\frac{1-q^2}{2\ell}|u|^2-\psi(\sqrt{a/\ell}|u|).
$$
当 $s\ge T_*$ 时，$\psi(s)\ge s^2/T_*^2$，故对充分小的 $c$，积分至多为 $C\min((1-q)_+^{-N/2},T_*^N)$，在零处分母按无穷解释。这证明上界。

**下界。** 以 $sM^1$ 倾斜原层，令 $m(s)$ 为点均值向量，$L_s$ 为纵向协方差。置
$$
e(s)=s-v^{\mathsf T}m(s)=\psi'(s),\qquad
e'(s)=v^{\mathsf T}(K-L_s)v\ge0 .
$$
由于 $e(s)/s$ 非负非减，对 $s\le T_*/2$ 有
$$
1\ge\int_s^{T_*} e(u)\,du\ge\frac{e(s)}{s}\frac{T_*^2-s^2}2,
\qquad e(s)\le C s/T_*^2 .
$$
取 $L_*=[(1-q)_++T_*^{-2\theta}]^{-1/2}\le T_*^\theta\le T_*$。在 $s\in[L_*/8,L_*/4]$ 中有相对长度至少一半的一组值满足 $e'(s)\le C'/T_*^2$，由上一式对 $e'$ 积分即得。

在这些 $s$ 上，$D_s=NK-L_s-(N-1)T_s$ 逐项受 $N m(s)m(s)^{\mathsf T}$ 控制，$T_s$ 为横向二点（Ising 略去）。且 $m(s)\le s v$，$v^{\mathsf T}D_s v\le N e'(s)$。用[弱幂积分界](subtraction.md#矩阵条件)式 (7)，
$$
\sum_{ij}K_{ij}(D_s)_{ij}
\le C (L_*^2)^{1-\eta/3}(T_*^{-2})^{\eta/3}\le C .
$$
最后一步恰用 $\theta=\eta/(3-\eta)$。在[高斯测试](subtraction.md#下界)中只保留 $s=\sqrt q\,|h|$ 落入上述好值集合的辅助场，体积至少 $c L_*^N$。这些场上 $\psi(s)\le1$，$(1-q)_+ |h|^2\le C$，余模式能量与 $N(r-1)$ 的差有统一下界。沿用同一指数内积估计即得 (12)。

还可令 $1<q<(1-\alpha)^{-1}$ 固定，在 $s\in[T_*/8,T_*/4]$ 中取一个有上述 $e'$ 界的值。此时余模式的误差至多 $C_q T_*^{2-4\eta/3}=o(T_*^2)$。用同页的单个平移高斯测试，得到 $\mathscr F(q)\ge c_q T_*^2-C_q$。该下界不需要已知最大 Lee–Yang 权。

## 实场偏差与热核比较

还有一种次临界定量估计，四分量时也给出 (5) 第一式的改进，不用 Lee–Yang 或场论极限。对任意固定 $0<q\le q_0<1$，在 (3) 给出的二点矩阵条件下，
$$
\boxed{
c q^4 d\le\mathcal D(q)\le C q^2 T_*^{-\tau},
\qquad \tau=\frac89(\eta-3/4),\qquad
\mathcal D(q)\ge c_q e^{-C_q T_*^2}.
}
\tag{13}
$$
这里 $c,C$ 除了尺度条件只需依赖 $q_0,N$。由此 $\mathcal D(q)\to0$ 与 $T_*\to\infty$ 的等价性本身是有限图估计。若要从 $d\to0$ 推出 $T_*\to\infty$，四分量仍可用上面的场论推导。

**秩一比较。** 按 (7) 的第一式，$D(H,t)$ 对正耦合矩阵 $H$ 逐项非减。故 $D(K,t)\ge D(\alpha vv^{\mathsf T},t)$。在秩一方向，由旋转对称及单分量 Wick 上界，所有 $\mathbb E|M|^{2j}$ 都不超过标准高斯向量的对应矩。第四阶相差 $N(N+2)d$。取 $t=q^2$，仅在指数展开保留这项缺口、除以高斯配分函数，即得
$$
\mathcal D(q)\ge D(\alpha vv^{\mathsf T},t)
\ge \tfrac18 (t\alpha)^2 N(N+2) d\,(1-t\alpha)^{N/2}.
$$
同一个秩一比较，将实际配分函数除以高斯配分函数后，所得比值为
$$
\mathbb E_G\exp\{-\psi(\sqrt{t\alpha/(1-t\alpha)}\,|G|)\},
$$
其中 $G$ 为 $N$ 维标准实高斯。若括号内的自变量达到 $T_*$，指数至多为 $-1$。由高斯尾在固定正比例的半径上有 $c_q e^{-C_q T_*^2}$ 的下界，得到 (13) 的末式。

**一维热核。** 逐项 $0\le H\le K$，另设 $H_{ij}\le L_*v_i v_j$，$L_*\ge1$。在 $tQ(H)/2$ 的扰动下令 $g_t=v-tHv$，
$$
E_t(s)=\tfrac12s^2 g_t^{\mathsf T}v-
\log\mathbb E_t\exp\left(s\sum_i g_{t,i}Y_i^1\right).
$$
令 $L_s,T_s$ 为这个实场下的纵横向协方差，省略 $t$ 指标。按[补偿源微分](transport.md#补偿线性源)式 (7)，由 (9)、$g_t\ge(1-t_0)v$ 和 $A_tg_t=v$，
$$
\begin{aligned}
\partial_t E_t(s)&\le\frac12\sum H_{ij}\big[N C_t-L_s-(N-1)T_s\big]_{ij}\\
&\le\frac{N L_*}{2(1-t_0)^2}\,g_t^{\mathsf T}(A_t-L_s)g_t
=\frac{N L_*}{2(1-t_0)^2}\,\partial_s^2 E_t(s).
\end{aligned}                                                       \tag{14}
$$
被舍去的项是均值偏差关于 $H$ 的负二次型，其所有坐标同号，$H$ 只需逐项非负。$E_t$ 为偶函数，式子对整个实轴成立。

设 $D_*=N L_*/[2(1-t_0)^2]$。由 $0\le E_t(s)\le s^2/2$，热核比较给
$$
E_t(s)\le\mathbb E\psi(s+\sqrt{2D_*t}\,Z),\qquad Z\sim N(0,1).
$$
例如可对 $E_{t-r}(s+\sqrt{2D_*}B_r)$ 用 Itô 公式并先在有界区间停止，漂移非负，二次增长允许去掉停止。取 $s=T_*/2$。在 $|s+\sqrt{2D_*t}\,Z|\le T_*$ 时被积函数至多为一，余下用 $\psi(x)\le x^2/2$，故
$$
E_t(T_*/2)\le 1+C(T_*^2+L_*)\exp(-c T_*^2/L_*).
$$
另一方面单源 Wick 界给
$$
E_t(s)\ge \tfrac12 s^2 g_t^{\mathsf T}(A_t-C_t) g_t
\ge\tfrac12 s^2(1-t_0)^2 b_t .
$$
若 $L_*\le C T_*^{2-\tau}$，则 $b_t\le C' T_*^{-2}$。于是 $\partial_t D(H,t)=\tfrac N2\operatorname{tr}(H B_t)\le C L_* T_*^{-2}$。

在 (3) 的方窗中，取 $\delta=T_*^{-8/9}$，$H$ 为去除相对宽度 $\delta$ 对角带的矩阵。若 $\delta R<1$ 则不去掉任何项。按[带宽估计](deficit.md#对角带)，$L_*\le C\delta^{-(3-\eta)}=C T_*^{2-\tau}$，而 $\|K-H\|_{S_4}\le C\delta^{\eta-3/4}=C T_*^{-\tau}$。用 (7) 控制补带代价，得到
$$
D(K,t)\le C t L_* T_*^{-2}+C t^2 T_*^{-\tau}\le C't T_*^{-\tau}.
$$
最后由双向夹逼得 (13)。
