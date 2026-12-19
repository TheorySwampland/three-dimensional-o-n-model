# 圆周转子的两个切面变分

这里在三维经典 $O(2)$ 模型上取得一个**弱横向耦合**区域内的算子范数结果。单点是完整圆周，远处的单键影响在普通算子范数下指数下降。有限层对数在两个切面上的谱相同，本节的加和与横键范数结论用于竖向键中间的切面。没有据此证明各向同性临界 XY 的传播或应力结论。

## 横键与竖向动量

取有限正方格横层 $\Lambda$，每点空间 $L^2(S^1,d\theta/(2\pi))$。$P_x$ 为乘 $e^{i\theta_x}$，在傅里叶基上将动量 $n$ 提到 $n+1$，$p_x=-i\partial_{\theta_x}$。横键 $e=(x,y)$ 任选一个方向，设
$$
 B=\sum_{e=(x,y)}
       \operatorname{Re}(J_e P_xP_y^*),\qquad |J_e|\le b.
$$
允许复数 $J_e$ 仅用于局部角度变换，物理模型对应实数。竖向单点卷积的傅里叶本征值是
$$
 \lambda_n=I_{|n|}(\beta_{\rm v}),\qquad
 I_j(v)=\frac{(v/2)^j}{j!}
    \sum_{k\ge0}\frac{(v^2/4)^k\,j!}{k!\,(j+k)!},
 \qquad \beta_{\rm v}>0 .
$$
这来自展开 $e^{\beta_{\rm v}\cos(\theta-\theta')}$。记 $V=\bigotimes_x\lambda_{p_x}$，定义两个转移及半层对数
$$
 T=e^{B/2}V e^{B/2},\qquad
 G=V^{1/2} e^B V^{1/2},\qquad K_B=-\log G .
$$
两者严格说都是单射的正算子，但无正的谱下界。无横键时 $K_0=-\sum_x\log\lambda_{p_x}$ 是非有界局部动能。

令 $\ell(n)=\log\lambda_n$，定义
$$
 d(n)=2\ell(n)-\ell(n+1)-\ell(n-1),\quad
 D(\theta)=\sum_{n\in\mathbb Z}d(n)e^{in\theta},\qquad
 L=\int_{-\pi}^\pi |D(\theta)|\,\frac{d\theta}{2\pi}.
\tag{1}
$$
级数在 $L^2$ 中定义，$L$ 有限。特别地
$$
 0<\beta_{\rm v}<\infty
 \quad\Longrightarrow\quad
 L=2\log\frac{I_0(\beta_{\rm v})}{I_1(\beta_{\rm v})}.
\tag{2}
$$

**定理。** 若
$$
 \boxed{\qquad 2 b L<1,\qquad}
\tag{3}
$$
则对任意一条横边上的 $W_e=\operatorname{Re}(c P_xP_y^*)$，$|c|\le1$，存在有界自伴算子
$$
 \Gamma_B(W_e)=-\left.\partial_u K_{B+uW_e}\right|_{u=0},\qquad
 \|\Gamma_B(W_e)\|\le1.
$$
若 $\Lambda'$ 包含距 $e$ 至多 $r$ 的所有点，将相同横键限制到 $\Lambda'$，则
$$
 \|\Gamma_B(W_e)-\Gamma^{\Lambda'}_{B|_{\Lambda'}}(W_e)\|
 \le C e^{-c_1 r}.
\tag{4}
$$
小层算子按外张量恒等延拓。常数只依赖 $b,\beta_{\rm v}$ 及严格余量。对每个横边参数沿实线段积分，得
$$
 K_B=K_0-\sum_e\int_0^1
       \Gamma_{tB}\big(\operatorname{Re}(J_e P_xP_y^*)\big)\,dt.
\tag{5}
$$
各积分项具有 (4) 的局域性和对应的热力学极限。只有 $K_0$ 非有界，其定义域不因横键改变。式 (3) 的确限制了参数。例如 $\beta_{\rm v}=b=0.45$ 时，(2) 及 $I_0/I_1\ge2/\beta_{\rm v}$ 给 $2bL>2.68$。从这个定理不能进入目标临界区域。

## 两种变分的恒等式

先证明对每个单点对数 $\ell_x(n)$ 有界的辅助模型成立，暂允许任意有界实序列。用 [flow](flow.md) 记号
$$
 e^{B/2}V^{1/2}=T^{1/2}Q,\qquad
 \mathcal F=\operatorname{Ad}_{V^{1/2}e^{B/2}},\qquad
 \mathcal F^\#=\operatorname{Ad}_{e^{B/2}V^{1/2}}.
$$
$\operatorname{Ad}_A(X)=AXA^{-1}$，$\mathbf T=\mathcal F^\#\mathcal F=\operatorname{Ad}_T$。定义
$$
 M_s=(I-e^s\mathbf T)(I+e^s\mathbf T)^{-1},\quad
 N_s=2 e^{s/2}\operatorname{Ad}_{T^{1/2}}(I+e^s\mathbf T)^{-1}.
$$
这些式子在有界算子的 Banach 空间中成立。$I+e^s\mathbf T$ 可逆，因为所需的 Sylvester 方程 $X T+e^s T X=A T$ 可用 $\int_0^\infty e^{-t e^s T} A T e^{-tT}\,dt$ 求解。$T$ 在此阶段有严格正下界。$N_s$ 仍有 [flow](flow.md) 式 (4) 的傅里叶公式，故 $\|N_s\|\le1$。可先在有限谱上证明，再用含同一谱下界的有限谱逼近，傅里叶端用支配收敛。

始终取固定的实对角乘子 $W$，以后取 $W_e$。设
$$
 Y=M_s W,\qquad U=Q^*N_s(W)Q=e^{s/2}\mathcal F(W+Y).
$$
$U$ 的算子范数至多 $\|W\|$。下列两式都不含 $M_s$ 的算子范数。

* 横向变分 $B\mapsto B+tA$，其中 $A$ 为实对角乘子。由 $[A,W]=0$ 及 [flow](flow.md) 式 (8)，
$$
 \partial_t U|_0=\tfrac12 Q^* N_s([A,Y])Q .
\tag{6}
$$
* 竖向变分 $V\mapsto V e^{tF}$，其中 $F$ 是有界实动量乘子，故与 $V$ 对易。此时
$$
 \boxed{\quad\partial_t Y|_0=-\tfrac12 N_s\big(Q[F,U]Q^*\big).\quad}
\tag{7}
$$
事实上 $e^s\mathbf T(W+Y)=W-Y$，且
$\partial_t \mathbf T=\mathcal F^\#\operatorname{ad}_F\mathcal F$。所以
$$
 (I+e^s\mathbf T)\partial_t Y
       =-e^{s/2}\mathcal F^\#[F,U].
$$
应用逆并使用极分解即得 (7)。

若 $W$ 也沿路径变化，另加 $M_s(\partial_t W)$ 或 $Q^*N_s(\partial_t W)Q$ 的线性项。下文只在 (6) 中需要后一项。与 [flow](flow.md) 中 Ising 的直接半步公式相比，(7) 避开了 $V^{1/2}P_x V^{-1/2}$ 的非有界性。

## 角度弦长与竖向差分

对于任一格点 $x$，定义
$$
 A_x(Y)=\|[P_x,Y]\|,\qquad
 C_x(U)=\sup_{0<|\theta|\le\pi}
       \frac{\|[e^{i\theta p_x},U]\|}{2|\sin(\theta/2)|}.
$$
第一量是动量平移的效应，第二量是角度平移按单位弦长的效应。令 $k(n)=\ell_x(n+1)-\ell_x(n)$，$d_x(n)=k(n-1)-k(n)$，$L_x$ 依 (1) 定义。先让 $\ell_x$ 在正负无穷远分别恒定，因而 $k$ 有限支撑。对动量值 $m,n$，
$$
 k(m)-k(n)=\int_{-\pi}^{\pi}
 D_x(\theta)\frac{e^{-im\theta}-e^{-in\theta}}{e^{i\theta}-1}
 \,\frac{d\theta}{2\pi}.
$$
逐矩阵元或者直接用 $k$ 的有限傅里叶和，得到
$$
 \|[k(p_x),U]\|\le L_x C_x(U).
\tag{8}
$$
这里要保留弦长。若改成普通角导数估计，直接积分将额外引入 $|\theta|/(2|\sin(\theta/2)|)$。

将单点 $V_x$ 由 $\ell_x(n)$ 沿线段变为 $\ell_x(n+1)$。终点是 $P_x^* V P_x$，而 $P_x$ 与 $B,W$ 对易，故 $Y$ 终点是 $P_x^* Y P_x$。由 (7)、(8)，
$$
 A_x(Y)\le \tfrac12 L_x \int_0^1 C_x(U_u)\,du .
\tag{9}
$$
为容纳反复改变竖向动量，以各点独立地取基准 $\ell$ 的整数平移的有限凸组合作为允许背景。再次位移并插值留在此类中，每次 $L_x\le L$，因为整数平移在 (1) 的傅里叶空间只乘模一相位。

另一方面，用 $e^{i\theta p_x}$ 共轭只是把关联横键系数乘 $e^{\pm i\theta}$，同时 $W$ 按相同角度转动。在新旧横键和新旧 $W$ 之间作直线插值。每条改动横键沿线的导数是弦长乘一个幅度至多 $b$ 的一阶谐波，整个路径仍满足横键上界。对于 $|c|\le1$，
$$
\|[\operatorname{Re}(cP_xP_y^*),Y]\|
\le A_x(Y)+A_y(Y)
$$
由乘积交换子和 $\|[P^*,Y]\|=\|[P,Y]\|$ 得到。若 $W=W_e$，其导数除弦长至多为 $\mathbf1_{x\in e}$。记 $\bar A_x,\bar C_x$ 为在上述全部横向、竖向背景及所有实 $s$ 上的上确界，$W_e$ 允许 $|c|\le1$。由 (6) 和 (9)，
$$
 \bar C_x \le \mathbf1_{x\in e}
          +\tfrac12 b\sum_{y\sim x}(\bar A_x+\bar A_y),\qquad
 \bar A_x\le\tfrac12 L\bar C_x .
\tag{10}
$$
取上确界前是在固定有限横层、固定有界 $\ell$ 上进行。$T,T^{-1}$ 有依赖该层和 $\ell$ 界的一致范数控制。$M_s W$ 对所有实 $s$ 有界，可以用 [flow](flow.md) 式 (14) 及 $N_s$ 的收缩性，故这时上确界有限。这一粗界随后被 (10) 消去。

令 $\rho=2bL<1$。由 (10)，$\sup_x\bar A_x\le L/(2(1-\rho))$。在 $x\notin e$ 处，令 $u=bL$，则
$$
 \bar A_x\le\frac{u}{1-u}\max_{y\sim x}\bar A_y .
\tag{11}
$$
因 $u<1/2$，得到距离上的指数衰减。常数与横层大小和被截断动能的上界无关。这个估计对接触源的点也有初值控制，并不借助原模型中全局 $M_s$ 的算子范数。

## 对数变分与极限

在有界动能情形，半层单键负导数有表示
$$
 \Gamma_B(W)
 =\frac14\int_{\mathbb R}\operatorname{sech}(s/2)\,U_s\,ds.
\tag{12}
$$
这里恢复 $U$ 下标表示谱参数。由 [dual](../../ward/flux/dual.md) 式 (7)，经 $Q$ 搬到物理层的谱乘子为 $z/(2\sinh(z/2))$，而
$$
 \frac14\int_{\mathbb R}\operatorname{sech}(s/2)
            \operatorname{sech}((s+z)/2)\,ds
 =\frac{z}{2\sinh(z/2)}.
$$
后式对非零 $z$ 由两个双曲正切之差积分得到。有限谱逼近给 (12)。范数至多 $\|W\|$ 的较强界直接来自 [dual](../../ward/flux/dual.md) 的保幺完全正表达式。

从 (6)、(11)、(12)，对任一处于 $e$ 远处的横边 $f$，若以幅度至多一的一阶谐波改变该边，$\Gamma_B(W_e)$ 的导数范数至多
$C \exp(-c_1\operatorname{dist}(e,f))$。逐条删去 $\Lambda'$ 与其外部的连边并积分，平面格各距离的边数只有多项式增长，故得到 (4)。完全断开时 $G$ 的对数按张量因子相加，横键导数确实是小层版本张量恒等。所有估计只用到了 $L$ 与严格余量的一致控制。

现构造动能逼近。对原始 $\ell$，在 $|n|\le M$ 保持不变，正向从 $k(M-1)$ 开始，在其后的 $M$ 步中线性插到零，以后取零，再按 $\ell_M(-n)=\ell_M(n)$ 确定负端。原始 $k(n)=O(\log(2+n))$，$d\in\ell^2$，见下节。替代斜率的一阶差在插值段平方和至多 $C\log^2(2+M)/M$，而被删除的原差尾也趋零，故 $d_M\to d$ 于 $\ell^2$。由 Parseval，$L_M\to L$。当 $M$ 充分大，原有严格余量的一半仍成立。$e^{\ell_M(n)}$ 在尾端不超过 $e^{\ell(M)}$，对充分大的 $M$ 成立。因此单点正转移在算子范数下收敛，有限横层的 $V_M^{1/2},T_M,G_M$ 也都在范数下收敛。

对固定 $B,W$，$\Gamma_{B,M}(W)$ 强收敛到 $\Gamma_B(W)$。为说明这一点，取 $X_M=e^{B/2}V_M^{1/2}$，定义到 $L^2((0,\infty),dr;\mathcal H)$ 的映射
$$
 (\mathcal J_M\xi)(r)=X_M(G_M+rI)^{-1}\xi .
$$
其为等距嵌入，极限 $\mathcal J$ 亦然，因为 $G$ 仍为单射。在 $r$ 的任何紧正区间核有范数收敛，故 $\mathcal J_M$ 弱收敛再由等距得强收敛。伴随先作用于支在紧正区间的向量函数时强收敛，再由一致界得全空间强收敛。于是
$\mathcal J_M^* W\mathcal J_M\to\mathcal J^* W\mathcal J$
强收敛，正是所需结论。(4) 的范数上界在强极限中保留。原始非有界对数的可微性、共同定义域和 (5) 可直接用 [dual](../../ward/flux/dual.md) 式 (2)、(3) 的有界差公式。没有把正转移的范数收敛直接当成其对数的范数收敛。

## Bessel 序列的差分常数

写 $v=\beta_{\rm v}$，$t=v^2/4$，对 $n\ge0$ 有
$$
 \ell(n)=n\log(v/2)-\log(n!)+h_n,\qquad
 h_n=\log\left(\sum_{j\ge0}
 \frac{t^j}{j!\,(n+1)\cdots(n+j)}\right).
$$
空乘积为一。$0\le h_n\le t/(n+1)$，且 $h_n$ 递减凸。确实每个正求和项关于实 $n\ge0$ 对数凸，总和也对数凸，由 Hölder 不等式即得。于是
$$
 d(0)=2\log(2/v)+2(h_0-h_1),\qquad
 d(n)=\log(1+1/n)-(h_{n-1}+h_{n+1}-2h_n),\quad n\ge1 .
$$
括号各项非负，总和为 $h_0-h_1$。$d$ 偶且平方可和，$k(n)=O(\log(2+n))$ 也成立。

对全部 $v>0$，可以用圆盘正边值问题精确处理 $L$。令
$\ell_n(v)=\log(I_{|n|}(v)/I_0(v))$。对任意 $0<a<b$，
$$
 \exp(\ell_n(a)-\ell_n(b))
$$
是 $\mathbb Z$ 上的正定序列。事实上，给半径 $b$ 的圆盘取非负边值三角多项式 $f=\sum f_n e^{in\theta}$，则
$$
 u(r,\theta)=\sum_n f_n\frac{I_{|n|}(r)}{I_{|n|}(b)} e^{in\theta}
$$
在原点也光滑，且由 Bessel 方程满足 $(\Delta-1)u=0$。内部负最小值会使 $\Delta u=u<0$，故 $u(a,0)\ge0$。用 $f$ 等于任意三角多项式的平方模，再乘以正的归一化常数，就得到所述正定性。

对有限支撑且 $\sum c_i=0$ 的复系数取二次型，先除以 $b-a$，再使 $b\downarrow a$，极限非负，即
$\sum_{i,j}\overline c_i c_j(-\partial_a\ell_{i-j}(a))\ge0$。
固定 $n$ 时 $\ell_n(a)\to0$ 于 $a\to\infty$，这是因为 $e^{a\cos\theta}$ 归一化后集中到零角度。故从 $v$ 积至无穷给
$$
 \sum_{i,j}\overline c_i c_j\ell_{i-j}(v)\ge0
 \qquad\big(\textstyle\sum_i c_i=0\big).
$$
令 $c_i=b_i-b_{i-1}$，得到 $d(n)$ 是正定序列。因此 $D(\theta)$ 几乎处处非负，可用它的非负 Fejér 均值在 $L^2$ 中收敛看出。这样 $L=d(0)$，证明 (2)。

同一论证还给出圆周单点转移的任意正实数幂有非负角度核。对有限点组，
$\ell_{i-j}-\ell_i-\ell_j$ 为半正定矩阵，这是附加原点使系数和为零的结果。用正系数幂级数和 Schur 乘积，逐项取指数，再将各行列乘回 $e^{t\ell_i}$，得到 $e^{t\ell_{i-j}}$ 半正定。Bessel 级数给 $I_{|n|}(v)^t$ 在每个 $t>0$ 都绝对可和，所以其 Fourier 级数连续且非负。此事实不要求核仍有原始余弦 Gibbs 形式。

## 与临界情形之间的差距

本节把竖向半步共轭差的非有界性换成了一个有限的傅里叶常数。剩下的损失出现在 (10)，这里把沿角度与动量两条插值路径的最大影响分别取了上确界。已知的 $L$ 含零动量处的完整对数跳跃，尚不能与邻点数一起满足临界所需的收缩。
