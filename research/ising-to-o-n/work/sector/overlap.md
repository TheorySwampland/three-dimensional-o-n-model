# 正场双副本的单向重叠

取有限铁磁 XY 图。两份独立副本的角自旋记作 $z_i,z'_i$，均在指数中加 $\sum_i f_i\Re z_i$ 型实场，$f_i\ge0$。取另一组非负数 $h_i$。考虑复变量

$$
Q=\sum_i h_i z_i\bar z'_i,\qquad
P(s)=\mathbb E_{f,f} e^{sQ}.
$$

这里只在指数里使用 $Q$，不另加其共轭项。所有系数均为实非负数。

## 零点与增长

有一个至多可数的正数列 $\rho_j$，按重数计，使得

$$
\boxed{P(s)=\prod_j(1+\rho_j s),\qquad
 |P(s)|\le \exp\!\big[3(L|s|)^{1/3}\big],\qquad
 L=\tfrac14\|h\|_1\|f\|_1^2 .}
\tag{1}
$$

空乘积约定为一。特别地只要 $P$ 不恒定，其零点均在负实轴上。

证明从[带荷变量的多项式稳定性](../lee/response.md)出发。用 $a_i,b_i$ 分别表示 $z_i,\bar z_i$ 的源，第二份带撇。取单点 Bessel 乘积的有限截断并施加原有边算子，得到两份独立的稳定多项式。对实数 $r\ge0$，再施加

$$
\exp\!\left(r\sum_i h_i\partial_{a_i}\partial_{b'_i}\right).
$$

这个算子仍保持所有变量实部严格为正时不为零。确实 $1+c\partial_a\partial_b$ 对 $c\ge0$ 保持稳定性，取指数极限即可。对 $s\notin(-\infty,0]$，取 $r=|s|$，$\zeta=e^{-i\arg(s)/2}$。两份外场代入
$(a,b)=(\zeta f/2,\bar\zeta f/2)$，
$(a',b')=(\bar\zeta f/2,\zeta f/2)$。每次单向跨层插入都产生因子 $\bar\zeta^2=s/r$，因为插入前每份多项式总正、负次数相等。因此代入所得值正是 $s$ 对应的原始场值。严格正 $f$ 下所有变量实部为正；允许零场点和无限截断时依次用 Hurwitz，非负级数在正实参数的绝对收敛给出紧集上一致收敛，原点值一排除恒零。这个论证也可从[两源转角](../lee/phase/angle.md)的稳定性出发，在把两份副本接上镜像边后取单向极限。

给定有序指标 $I=(i_1,\ldots,i_k)$，记 $z_I=\prod_l z_{i_l}$，$z_f=\sum_i f_i z_i$。对零场积分先平均全局转角，得到

$$
|\mathbb E_f z_I|\le
\frac{\mathbb E_0 I_k(|z_f|)}{\mathbb E_0 I_0(|z_f|)}
\le \frac{(\|f\|_1/2)^k}{k!}.
$$

后一式由 Bessel 正级数逐项比较。故 $[s^k]P\le L^k/(k!)^3$。令 $a=(L|s|)^{1/3}$，将 $\sum (a^k/k!)^3$ 用 $(\sum a^k/k!)^3$ 控制即可。增长阶至多 $1/3$，由 Hadamard 分解不带额外指数因子。

## 正场曲率

写 $m_i=\mathbb E_f z_i$、$D_{ij}=\mathbb E_f(z_i z_j)$。由独立性和 (1)，

$$
A=\sum_i h_i m_i^2=\sum_j\rho_j,\qquad
B=\sum_{i,j}h_i h_j(m_i^2m_j^2-D_{ij}^2)=\sum_j\rho_j^2.
$$

用 $\log(1+x)\ge x-x^2/2$ 及 (1)，对所有 $s>0$ 有
$As-Bs^2/2\le3(Ls)^{1/3}$。当 $A>0$ 时取 $s=(5L^{1/3}/A)^{3/2}$，得

$$
B\ge \frac{4}{5^{5/2}}\frac{A^{5/2}}{\sqrt L}.
\tag{2}
$$

$L=0$ 时 $A=B=0$，不使用商式。(2) 给出正场重叠幅度平方与同向二荷张量平方的差。

## 零场两窗推论

对非负 $f$ 和任意 $\varepsilon>0$，把场换为 $2\varepsilon f$，$s$ 换为 $s/\varepsilon^2$。令 $\varepsilon\downarrow0$，逐项用全局转角守恒，得到零场函数

$$
\Psi(s)=
\sum_{k\ge0}\frac{s^k}{(k!)^3}
\sum_{i_1,\ldots,i_k} h_{i_1}\cdots h_{i_k}
\left(\mathbb E_0[z_{i_1}\cdots z_{i_k}\bar z_f^{\,k}]\right)^2.
$$

式 (1) 的增长界对该族一致，其中 $L$ 换为 $L_0=\|h\|_1\|f\|_1^2$，所以同一分解与 (2) 对 $\Psi$ 成立。记 $u_i=G_{if}$，$G_{ij}=\mathbb E_0 z_i\bar z_j$，
$J(ff;ij)=u_i u_j-\mathbb E_0[z_i z_j\bar z_f^2]/2$。则

$$
A_0=\sum_i h_i u_i^2,\qquad
B_0=\sum_{i,j} h_i h_j
 J(ff;ij)\left(u_i u_j+\tfrac12\mathbb E_0[z_i z_j\bar z_f^2]\right).
$$

由[配对比较](matching.md)两边读数非负，括号至多 $2u_i u_j$。因此对支持在 $u_i>0$ 上的非负测试 $g$，取 $h_i=g_i/u_i$，得

$$
\boxed{
J(ff;gg)\ \ge\
\frac{2}{5^{5/2}}
\frac{G_{fg}^{5/2}}
{\|f\|_1\left(\sum_i g_i/u_i\right)^{1/2}} .}
\tag{3}
$$

这是任意图、非负分离窗的四点下界。若两窗质量均为一且 $u_i$ 在 $g$ 支撑上均与 $G_{fg}$ 同阶，此式给出 $G_{fg}^3$ 量级。它仍比尺度统一的 $G_{fg}^2$ 小一因子。

## 两窗的无条件三次下界

利用固定两条正腿时的半正定性，可加强 (3) 中的零场估计。对任意有限图及任意两个非负非零窗，

$$
\boxed{
J(ff;gg)\ \ge\ \frac{G_{fg}^3}{2\|f\|_1\|g\|_1}.}
\tag{4}
$$

常数 $1/2$ 在同一单点窗达到。证明记 $u=Gf,\ v=Gg$。固定 $i,a$，核 $J(ia;\cdot\,\cdot)$ 半正定，见[极化](residue/polarization.md)及[端点投影](../infrared/occupation.md)。由硬约束
$J(ia;ii)=G_{ia}/2$ 和 $J(ia;ig)=G_{ia}v_i/2$，得 $2J(ia;gg)\ge G_{ia}v_i^2$，包括 $G_{ia}=0$。乘 $f_i f_a$，交换 $i,a$ 并平均，再用 $(v_i^2+v_a^2)/2\ge v_iv_a$，得到

$$
2J(ff;gg)\ge (fv)^{\mathsf T}G(fv).
$$

这里 $fv$ 为逐点乘积。交换两窗也有 $2J(ff;gg)\ge(gu)^{\mathsf T}G(gu)$。由 $G$ 半正定，

$$
2J(ff;gg)\ge (fv)^{\mathsf T}G(gu)
=G_{fg}\,\mathbb E_{\mathbb P}[v_i u_j],
\qquad
\mathbb P(i,j)=\frac{f_i G_{ij}g_j}{G_{fg}}.
$$

只须处理 $G_{fg}>0$，这时 $v_i,u_j$ 在 $\mathbb P$ 的支撑上为正。因
$\mathbb E_\mathbb P[1/v_i]\le\|f\|_1/G_{fg}$，Jensen 得
$\mathbb E_\mathbb P\log v_i\ge\log(G_{fg}/\|f\|_1)$，同理处理 $u_j$。再对指数用 Jensen 就得到 (4)。

特别地，对同窗 $f$，$-\kappa_4(\Re z_f)\ge 3G_{ff}^3/(8\|f\|_1^2)$。由 $G_{ff}=2\operatorname{Var}(\Re z_f)$，此式在单点响应直接估计的常数上还有改进。
