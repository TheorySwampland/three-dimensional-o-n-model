# 有符号容量与随机触面集上的非负纠正
**研究稿，待复核。**


取三维最近邻铁磁 XY 在 $\beta_\chi$ 的零场无限体积自由态，$G(x)=\langle s_0\cdot s_x\rangle$，
$X_r=\sum_{Q_r}G$，$\mathcal B_r=\sum_{Q_r}G^2$，$Q_r=[-r,r]^3\cap\mathbb Z^3$。记
$$
 E(u)=\int_{[-\pi,\pi]^3}\frac{|\widehat u(p)|^2}{\widehat G(p)}
                             \frac{dp}{(2\pi)^3}.
$$
以下比较只用[自由态滑动红外估计与频率比较](../infrared/scale.md)。无须假定 $G^{-1}$ 自身的非对角元非正。

## 两种容量

对非空有限 $A\subset\mathbb Z^3$，记 $G_A=(G(x-y))_{x,y\in A}$，这是**全格核的限制**，并非删掉 $A$ 外各点所得的自由二点。置
$$
 C_+(A)=\sup_{0\ne f\ge0}\frac{(\sum_{x\in A}f_x)^2}{f^{\mathsf T}G_Af},
 \qquad
 C_{\rm s}(A)=\sup_{0\ne f\in\mathbb R^A}
                 \frac{(\sum_{x\in A}f_x)^2}{f^{\mathsf T}G_Af}
             =\mathbf1^{\mathsf T}G_A^{-1}\mathbf1.
$$
第一项中的 $f$ 也只定义在 $A$ 上。空集的两个容量均为零。任意这样的点集都有
$$
                        C_+(A)\le C_{\rm s}(A)\le C C_+(A).          \tag{1}
$$
与[高响应点集上的正容量](../lee/suffix.md#高响应点集的容量)相比，右式容许把容量上界用于有符号线性预测。

取整数 $R\ge1$，$v$ 为固定的非负紧支 Lipschitz 函数，$v_R(x)=v(x/R)$。有格点势 $u$ 满足
$$
 \boxed{\quad 0\le u\le v_R,\qquad u|_A=0,\qquad
                      E(v_R-u)\le C_v C_+(A).\quad}                 \tag{2}
$$
$C,C_v$ 与点集和尺度无关。$C_v$ 只需依赖模型、上确界、Lipschitz 常数及支集直径。可先把 $A$ 换成交 $v_R$ 支撑的部分。

## 以可截断的二次型比较逆能量

令 $L$ 是格点负 Laplace 算子，乘子为 $\ell(p)=2\sum_{j=1}^3(1-\cos p_j)$，在频域中与 $|p|_2^2$ 可比。取二进 $T=2^n$。在 $0,4^{-n},\ldots,4^{-1},1,12$ 上给定递增数据
$$
 b_T(0)=1/X_T,\qquad b_T(4^{-i})=1/X_{2^i}\quad(0\le i\le n),
 \qquad b_T(12)=1/X_1 .
$$
在正节点 $s\le t$ 上有 $b_T(t)/t\le C b_T(s)/s$，这是滑动红外 $X_b/b^2\le C X_a/a^2$（$b\ge a$）。故存在非负递增凹折线 $F_T$，各节点值与给定值一致可比，常数与 $T$ 无关。具体可取
$$
 F_T(t)=\inf_{s>0\ {\rm 为节点}} b_T(s)(1+t/s).
$$
在正节点 $t$ 上，选 $s=t$ 给上界。$s\ge t$ 时由单调性给下界，$s<t$ 时用上述比值。在零点恰有 $F_T(0)=1/X_T$。折线按斜率的下降量分解为
$$
 F_T(t)=X_T^{-1}+\gamma t+\sum_\nu c_\nu\min(1,t/s_\nu),
 \qquad \gamma,c_\nu\ge0,\quad s_\nu>0 .
$$
把右边各 $\min(1,t/s_\nu)$ 换为 $1-e^{-t/s_\nu}$，记结果为 $q_T(t)$。因两者在非负轴上一致可比，节点间的单调性及相邻正节点数据的有界比值给出
$$
 q_T(\ell(p))\asymp X_T^{-1}+\widehat G(p)^{-1},\qquad
 q_T(\ell(p))^{-1}\asymp X_{\min(T,r(p))},\quad
 r(p)=\max(1,\lfloor|p|_\infty^{-1}\rfloor).                          \tag{3}
$$
上式在频域几乎处处使用。这里用了 $\widehat G(p)\asymp X_{r(p)}$ 及其远离原点的一致上下界。

记 $\mathcal D_T(h)=\langle h,q_T(L)h\rangle$。这是 $\ell^2$ 上的有界强制二次型，由 $X_T^{-1}\|h\|_2^2$、最近邻差平方及下列形式的非负组合构成，
$$
 \langle h,(I-e^{-sL})h\rangle=
 \tfrac12\sum_{x,y}P_s(x,y)(h(x)-h(y))^2,\qquad P_s=e^{-sL}.
$$
$P_s$ 是对称随机游走核，因 $L=6I-\operatorname{Adj}$ 可直接作指数展开。故把实函数逐点截到 $[0,1]$ 不增大 $\mathcal D_T$。

对非空有限 $A$，取 $\ell^2$ 中满足 $h|_A\ge1$ 的唯一最小能量解 $h_T$。由截断有 $0\le h_T\le1$，在 $A$ 上恰为一。坐标变分给出 $\lambda=q_T(L)h_T$ 支于 $A$ 且非负。写 $K_T=q_T(L)^{-1}$，则
$$
 \mathcal D_T(h_T)=\sum_A\lambda_x
      =\frac{(\sum_A\lambda_x)^2}{\langle\lambda,K_T\lambda\rangle}.
                                                                    \tag{4}
$$
任意实 $f$ 支于 $A$ 时，$(\sum_A f)^2\le\mathcal D_T(h_T)\langle f,K_T f\rangle$。由 (3) 有 $\langle f,K_T f\rangle\le C\langle f,G f\rangle$。若 $\operatorname{diam}_\infty A\le T$，则对非负 $f$ 还有
$$
                         \langle f,G f\rangle\le C\langle f,K_T f\rangle .
                                                                    \tag{5}
$$
的确，只须补偿 $|p|_\infty<1/T$ 的低频部分。由滑动红外，此处 $\widehat G(p)\le C X_T/(T|p|_\infty)^2$，故这一部分至多 $C X_T T^{-3}(\sum f)^2$。而在 $|p|_\infty\le1/(12T)$ 上，由支集直径和正性有 $|\widehat f(p)|\ge(\sum f)/2$，由 (3) 得相反方向的补偿。将 (5) 用于 (4) 给出 $\mathcal D_T(h_T)\le C C_+(A)$。再用任意实 $f$ 的比较，得 (1)。

证明 (2) 时，先限 $A$ 于 $v_R$ 的支集内，选 $T$ 与 $R$ 可比且不小于 $R$ 和该支集的直径。取 $u=v_R(1-h_T)$。由差分乘积公式，
$$
 \mathcal D_T(v_R h_T)
 \le C_v\left[\mathcal D_T(h_T)+
   \left(\frac{\gamma}{R^2}+
      \sum_\nu c_\nu\min(1,1/(s_\nu R^2))\right)\|h_T\|_2^2\right].
$$
这里用到 $\sum_y P_s(x,y)|x-y|_2^2=6s$，由 Poisson 步数展开立得。括号至多 $F_T(R^{-2})\lesssim 1/X_T$，因 $T/R$ 一致有界且 $F_T$ 凹。故整个右边受 $C_v\mathcal D_T(h_T)$ 控制。由 (3) 的第一式得 (2)。空集可直接取 $u=v_R$。

## 逐层的正测度能量

取 $j\ge0$，$R=2^j$，记 $Y_i=X_{2^i}$，$Y_{-1}=0$，$\Delta_i=Y_i-Y_{i-1}$。令 $\mathcal Q_i$ 为边长 $2^i$ 的半开格点盒分割，各层可用任意确定平移。对于支集直径至多 $C_0 R$ 的有限非负测度 $\mu$ 有
$$
 \boxed{\quad \langle\mu,G\mu\rangle\asymp_{C_0}
        \sum_{i=0}^j 2^{-3i}\Delta_i
                  \sum_{B\in\mathcal Q_i}\mu(B)^2 .\quad}             \tag{6}
$$
特别是任意多个尺度可共用，系数为实际的磁化率增量。无需对相邻尺度增量给下界。

令 $p_i$ 为 $Q_{2^i}$ 上的均匀概率，但 $p_0$ 改为原点单位质量。则
$$
       \sum_{i=0}^j \Delta_i |\widehat p_i(p)|^4
                         \asymp X_{\min(R,r(p))}.                    \tag{7}
$$
下界取 $2^i\le c/|p|_\infty$ 的全部项，所留的 Fourier 值一致离开零。无此项时用第零项。由滑动红外，损失固定尺度倍数只改变常数。上界在 $2^i\le r(p)$ 时直接累加，其余由几何级数式
$|\widehat p_i(p)|\le C/(2^i |p|_\infty)$ 及 $Y_i\le C (2^i/r(p))^2 X_{r(p)}$ 给出可和尾。由 (3)、(5) 可将左边乘子与 $\widehat G$ 比较于 $\mu$ 的二次型。若 $C_0>1$，在 (5) 中把 $T$ 选为大于等于 $C_0 R$ 的最小二进半径，(3) 仍给与 (7) 一致可比的乘子。

$i\ge1$ 时，$p_i^{*4}(x)$ 支在 $Q_{4\cdot2^i}$，上界为 $C2^{-3i}$，在 $Q_{2^i}$ 上至少为 $c2^{-3i}$。下界由 $p_i*p_i$ 在 $Q_{2^i}$ 的交集计数再卷积即得。下估只算同盒点对，上估把相距至多 $4\cdot2^i$ 的盒配成对，用 $2ab\le a^2+b^2$，每盒只有有界多个伙伴。第零项恰为单点平方和。这证明 (6)。

## 随机集合的占盒判据

设 $A$ 是任意随机点集，限在 $v_R$ 支撑内，令 $N_i$ 为 $\mathcal Q_i$ 中与 $A$ 相交的盒数。给定 $A$，按 (2) 取 $u$。有
$$
 \mathbb E E(v_R-u)\ \le\
 C_v\left(\sum_{i=0}^j\frac{\Delta_i}{2^{3i}\mathbb E N_i}\right)^{-1}.
                                                                    \tag{8}
$$
若 $A$ 几乎必为空，右边按零解释。事实上 $A$ 非空时，对支于其上的概率测度 $\mu$，每层的 $\sum_B\mu(B)^2\ge 1/N_i$。故 (6) 与 (2) 给出逐样本的 (8)，分母用 $N_i$。取平均时，用恒等式
$$
 \left(\sum_i b_i/n_i\right)^{-1}
           =\min_{\sum_i t_i=1}\sum_i t_i^2 n_i/b_i,\qquad b_i>0 .
$$
右侧取确定的 $t_i$ 再优化，即得 (8)，也处理了空样本。零增量项可省去。

特别地，若某些指标上 $\mathbb E N_i\le C L_i X_R/Y_i$，则
$$
 \frac{\mathbb E E(v_R-u)}{R^3/X_R}
 \le C_v C\,\frac{X_R^2/R^3}{\displaystyle
        \sum_{i\ {\rm 满足该界}}\frac{Y_i\Delta_i}{2^{3i}L_i}} .          \tag{9}
$$
当所有指标上 $L_i=1$ 时，分母与 $\mathcal B_R$ 可比。确实 $2Y_i\Delta_i\ge Y_i^2-Y_{i-1}^2\ge Y_i\Delta_i$，加权求和得分母与 $\sum_{i\le j}2^{-3i}Y_i^2$ 可比。后者支配 $\mathcal B_R$，因第 $i$ 壳上 $G\lesssim 2^{-3i}Y_i$。反向由逐壳 Cauchy–Schwarz 后用可和卷积，具体若 $b_l^2$ 为第 $l$ 壳上的平方和（第零壳取 $Q_1$），则 $2^{-3i/2}Y_i\le C\sum_{l\le i}2^{-3(i-l)/2}b_l$。

这说明在[固定正源判据 (3)](positiveobstacle.md) 的坏尺度上，预期占盒数上界足以给出该文 (14)，而且只要 (9) 的分母相对于分子发散即可。具体而言，取 $A$ 为 $v_R$ 支撑内的触面点，若每个 $B\in\mathcal Q_i$ 有
$$
 \Pr(A\cap B\ne\varnothing)
       \le C L_i \frac{X_R/R^3}{Y_i/2^{3i}},
$$
则支撑位置上求和就给出上述占盒条件。对有限对称自由盒抽取的随机集合，本页估计可逐盒使用，先固定 $R$ 取大盒上极限。此结论仅处理随机势的纠正代价，尚须证明相应的触面命中估计及[正源删点误差 (15)](positiveobstacle.md)。这里的常数倍容量比较不能替代后一个需要系数一的估计。
