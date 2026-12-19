# 扣除二点项后的双层压力

[不假设平方泡图的压力界](volume.md)给出了三维纪录尺度上双层压力发散时的体积首项。这里将首项精确扣除，保留可能小得多的非高斯信息。尤其在平方泡图界未知时，余项有界仍可作为四阶亏损的等价判据。

## 结论

沿用[双层极点比较](edge.md)的零场铁磁自由 Ising 或 XY 记号。$N=1,2$，$Y_i$ 为各点自旋乘正系数，单分量协方差 $K$ 满足 $\|K\|_{\rm op}=1$，$r=\operatorname{tr}K^2$。记
$$
Q(B)=\sum_{ij} B_{ij} Y_i\cdot Y_j,\quad
M=\sum_i v_i Y_i,\quad d=-\kappa_4(M^1)/3,\quad
F(q)=\log\mathbb E\exp(q\textstyle\sum_i Y_i\cdot Y'_i),\quad
\mathscr F(q)=F(q)-\tfrac N2 q^2 r.
$$
这里 $v$ 为非负 Perron 单位向量，$Y'$ 是独立副本。先有一条任意有限窗、任意 $0\le q<1$ 的界，
$$
\boxed{\quad
|\mathscr F(q)|\le \frac N2\sum_{m\ge2}\frac{q^{2m}}{m}\operatorname{tr}K^{2m}.
\quad}                                                        \tag{1}
$$

以下在三维临界点取自由态，窗 $D_R=\{1,\ldots,R\}^3$，$n=R^3$，$Y_i=s_i/\sqrt\lambda$，$\lambda$ 为窗内单分量协方差的算子范数。以 $G$ 表示点积二点函数，$X_s=\sum_{|x|_\infty\le s} G(0,x)$。假定所考察的半径列满足
$$
X_s/X_R\le C_0(s/R)^\eta\quad(1\le s\le R),\qquad
3/4<\eta\le 3/2 .                                               \tag{2}
$$
更大的 $\eta$ 可直接取 $3/2$。例如[纪录尺度](../infrared/scale.md#纪录尺度与反射块)可取 $\eta=1$，而 $\eta=3/2$ 本身并不要求 $r$ 有界。

**定理。** 在 (2) 下，有只依赖尺度常数与 $N$ 的 $c,C>0$，对 $1/2\le q\le\sqrt{1+c\sqrt d}$ 满足
$$
\boxed{
\frac N2\log\frac{1}{(1-q)_++d^{\eta/3}}-C
\ \le\ \mathscr F(q)\ \le\,
\frac N2\log\frac{1}{(1-q)_++\sqrt d}+C .}
\tag{3}
$$
特别在精确高斯极点，
$$
\frac{N\eta}{6}\log(1/d)-C
\le F(1)-\tfrac N2 r
\le \tfrac N4\log(1/d)+C .
\tag{4}
$$
因此 (2) 下 $\sup_R \mathscr F_R(1)<\infty$ 当且仅当 $\inf_R d_R>0$。$d_R$ 可等价换为整盒归一化四阶亏损。若 $\eta=3/2$，(4) 给出相同的对数系数。这是一个对有限窗的结论，未使用均匀竖耦合的热力学可微性。

## 矩阵条件

由[两尺度估计](../infrared/scale.md)、(2) 与[近远分割](volume.md#平方和发散时的首项)，有
$$
\lambda\asymp X_R,\quad
c_0 n^{-1/2}\le v_i\le C_1 n^{-1/2},\quad
K_{ij}\ge\alpha v_i v_j,\quad
K_{ij}\le \frac{C_2}n \left(\frac{R}{1+|i-j|_\infty}\right)^{3-\eta}.
\tag{5}
$$
取 $0<\alpha\le1/2$。具体地，(2) 使某个固定小比例的内盒质量至多为总质量的一半，从而由轴向对数凸性得到 $K_{ij}\ge c/n$。将特征方程分成行和小于一半的近区与逐项 $O(1/n)$ 的远区先得 $v_i\le C_1/\sqrt n$，再由 $\sum_i v_i\gtrsim\sqrt n$ 得下界。末式由轴向上界与 (2) 得到。

两个直接后果是
$$
\operatorname{tr}K^4\le C_3,\qquad
\|n K_{ij}\|_{L^{p,\infty}(D_R^2)}\le C_3,
\qquad p=\frac3{3-\eta}>1 ,                                      \tag{6}
$$
后者用均匀概率测度。确实，(5) 的位移上界截断在 $|i-j|_\infty\le R$ 后为偶函数 $k$，满足 $\|k\|_{\ell^{4/3}}\le C n^{-1/4}$，这里计算指数要求 $\eta>3/4$。于是 $(K^4)_{ii}\le (k*k*k*k)(0)\le\|k\|_{\ell^{4/3}}^4\le C/n$。弱 $L^p$ 界由球体积直接数出。下文只用其推论，对任意 $0\le D_{ij}\le 1$，
$$
\frac1{n^2}\sum_{ij} (nK_{ij})D_{ij}
\le C \left(\frac1{n^2}\sum_{ij} D_{ij}\right)^{\eta/3}.             \tag{7}
$$
将 $nK$ 按层积分，把每一层用 $\min(\mathbb E D,C t^{-p})$ 控制即证。另记 $H=K-vv^{\mathsf T}$，则 $H\succeq0$ 且 $\|H\|_{\rm op}\le1-\alpha$。后一个结论由 $K-\alpha vv^{\mathsf T}$ 逐项非负且在 $v$ 上特征值为 $1-\alpha$ 得到。

## 指数内积的测试

在所有点及分量组成的欧氏空间上，$e^{x\cdot y}$ 是正核，由张量幂展开即知。因此对独立的两份 $X,X'$ 及任一非负有限测度 $\nu$ 有
$$
\mathbb E e^{X\cdot X'}
\ge
\frac{\left(\int\mathbb E e^{X\cdot z}\,d\nu(z)\right)^2}
{\iint e^{z\cdot z'}\,d\nu(z)d\nu(z')}.
\tag{8}
$$
只需分母有限正数。对非紧支撑的测试可先截断再用正被积函数的单调收敛。

先证 (1)。取 $X=\sqrt q Y$，$\nu$ 为各分量独立、空间协方差 $qK$ 的中心高斯。分子开方后为 $\mathbb E e^{q^2 Q(K)/2}\ge e^{Nq^2 r/2}$，分母为 $\det(I-q^2K^2)^{-N/2}$。反向由[逐项 Wick 比较](../loop/overlap.md)得 $F(q)\le-(N/2)\log\det(I-q^2 K^2)$。二者展开并扣除一阶迹即证。

## 实场下的余模式能量

以下取满足 (2) 的方窗，以 $e^{sM^1}$ 倾斜。记纵向均值 $m$、中心化纵横向协方差 $L,T$，均取 $Y$ 单位，Ising 无横向。由[正场分量估计](../lee/response.md)及 Ising 的 GHS，$0\le L\le T\le K$、$0\le m\le s v$，均为逐项关系，$s\ge0$。写
$$
D=NK-L-(N-1)T.
$$
由 Ginibre 或 Griffiths，在非负场下点积二点函数只增不减，故
$$
0\le D_{ij}\le m_i m_j\le C s^2/n,\qquad
v^{\mathsf T}D v\le N v^{\mathsf T}(K-L)v\le \tfrac{3N}{2}s^2 d.
$$
最后一式来自 Lee–Yang 乘积的二阶导数，亦见[大实场估计](crossover.md#大实场的局部误差)。由 (7) 作用于 $nD/(C s^2)$ 并用 (5)，
$$
\sum_{ij}K_{ij}D_{ij}\le C s^2 d^{\eta/3}.
$$
因 $H\succeq0$ 且 $H_{ij}\le K_{ij}$，有
$$
\boxed{\quad
\mathbb E_s Q(H)
= N(r-1)-\sum H_{ij}D_{ij}+m^{\mathsf T}H m
\ge N(r-1)-C s^2 d^{\eta/3}.\quad}                                 \tag{9}
$$
$s=0$ 直接成立。这一步没有要求 $K$ 平方可和常数一致。

## 下界

在 (8) 仍取 $X=\sqrt q Y$。给定 $h\in\mathbb R^N$，令 $\nu_h$ 是均值 $v h$、各分量独立且空间协方差 $q H$ 的高斯律。取
$$
B_* =\{h:|h|\le [(1-q)_++d^{\eta/3}]^{-1/2}\},\qquad
d\nu =\int_{B_*}e^{-|h|^2/2}\,d\nu_h\,dh .
$$
缩小定理中的 $c$，保证 $q\|H\|_{\rm op}$ 一致小于一。由 $Hv=0$，分母等于
$$
\det(I-q^2 H^2)^{-N/2}\iint_{B_*^2}e^{-|h-h'|^2/2}\,dh\,dh'
\le C |B_*|\exp(Nq^2(r-1)/2).
$$
行列式展开的余项由 (6) 及谱隙控制。分子开方后等于
$$
\int_{B_*} e^{-|h|^2/2}\,\mathbb E\exp\big(\sqrt q\,h\cdot M+ q^2 Q(H)/2\big)\,dh .
$$
在 $s=\sqrt q |h|$ 下用旋转及 Jensen，(9) 给出二次项在实场下的对数贡献下界 $N q^2(r-1)/2-O(1)$。而
$$
\log\mathbb E e^{s M^1}\ge \tfrac12 s^2-d s^4/8 ,
$$
这是对 Lee–Yang 乘积逐项使用 $\log(1+x)\ge x-x^2/2$。在所选球上，$(1-q)_+|h|^2+d|h|^4\le2$。故分子开方后至少为 $c_1 |B_*|\exp(Nq^2(r-1)/2)$。代入 (8) 便得 (3) 下界。

## 上界

需要[补偿源公式](transport.md#补偿线性源)的一个直接推论。设 $B\ge0$ 逐项对称，$Bv=bv$，$0\le b\le 1-\delta$，$\delta>0$。以 $e^{tQ(B)/2}$ 倾斜单层得到 $\mathbb E_t$。对 $s\ge0$ 定义
$$
E_t(s)=\tfrac12 s^2(1-tb)-\log\mathbb E_t e^{s(1-tb)M^1}.
$$
在这个实场下，令 $D_i^*=s v_i-\mathbb E_{t,s}Y_i^1$。由补偿源的 (7)、(9)，$0\le D_i^*\le s v_i$，且
$$
\partial_t E_t(s)\ge-\tfrac12(D^*)^{\mathsf T} B D^*
\ge-\tfrac12 b s\,v^{\mathsf T}D^*
\ge -\frac{2b}{1-tb} E_t(s).
$$
因此
$$
E_1(s)\ge(1-b)^2 E_0(s)
\ge (1-b)^2\frac{d s^4}{8+4\sqrt d\,s^2}.                          \tag{10}
$$
最后一步由 $x-\log(1+x)\ge x^2/(2+2x)$ 与最大 Lee–Yang 权不超过 $\sqrt d$ 得到。这里完全不用扰动前后的配分函数比下界，也不依赖 $r$。

对 $q\ge1/2$ 固定 $a=\alpha/8$，取 $B=q^2 K-a vv^{\mathsf T}$。于是 $B$ 逐项非负且半正定，$b=q^2-a$，取 $c\le a/2$ 后有 $1-b\ge a/2$。写 $\ell=1-b$。由[一层高斯化](pole.md)再作秩一高斯积分，
$$
\begin{aligned}
e^{F(q)}&\le \mathbb E e^{q^2Q(K)/2}\\
&=\mathbb E e^{Q(B)/2}\,(2\pi)^{-N/2}
\int_{\mathbb R^N}
\exp\left(-\frac{1-q^2}{2\ell}|u|^2-E_1(\sqrt a |u|/\ell)\right)du .
\end{aligned}
$$
第一因子由逐项 Wick 比较不超过 $\det(I-BK)^{-N/2}\le C\exp(Nq^2r/2)$，仍由 (6) 与谱隙。对 $q\le1$，积分先用单纯高斯界，再由 (10) 改变量 $z=d^{1/4}u$，得到两个上界中的较小者 $C\min((1-q)^{-N/2},d^{-N/4})$，在 $q=1$ 第一项取无穷。对 $1<q\le\sqrt{1+c\sqrt d}$，改变量后额外项上界为 $c|z|^2/a$。把 $c$ 取得充分小，(10) 的负二次尾仍能吸收它，得到 $Cd^{-N/4}$。至此证毕。

## 固定的超临界参数

若只要求增长下界，(9) 还允许更强的读数。在 $1<q<(1-\alpha)^{-1}$ 固定时，存在 $c_q>0,C_q<\infty$ 使
$$
\mathscr F(q)\ge c_q/d-C_q.
$$
确实在 (8) 取单个 $\nu_h$，$|h|^2=\varepsilon/d$。合并分子分母后，除去 $Nq^2 r/2$ 的下界为
$$
(q-1)|h|^2-\tfrac14 q^2d|h|^4-C_q |h|^2d^{\eta/3}-C_q .
$$
取小的固定 $\varepsilon>0$，再取 $d$ 足够小即可。其余 $d$ 可用 $h=0$ 的常数下界。尚无相同量级的一般上界。

本页的扣除只用双层压力的二阶 Taylor 项。将这一格点估计用于三维 XY 的非高斯性仍需独立证明余项一致有界，或者在适当尺度上得到比上述高斯候选发散速度更强的上界。
