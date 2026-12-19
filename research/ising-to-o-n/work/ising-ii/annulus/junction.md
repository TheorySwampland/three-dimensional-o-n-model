# 多个二端网络与多邻点的共同记录

## 定理

在[接缝问题](../seam.md)中，以下结构仍满足逐对平方根比较。

* 每个未观测平面点 $x$ 是一张有限二端 XY 网络的端点，另一端是某个记录 $z$。各网络可共用记录端点，内部允许任意非负耦合、分支和回路，但除端点外没有外接边。单独取每个网络的自由态，要求其端点关联 $a=\langle s_x\cdot s_z\rangle\le1/32$。
* 每个 $x$ 还与若干平面共同记录 $m_j$ 有铁磁边，边强 $c_j$ 满足 $\sum_j c_j\le1/4$。不同 $x$ 可共用这些 $m_j$。除此之外 $x$ 没有其他邻接。
* 记录之间及其余区域允许任意有限铁磁图。

则
$$
\frac{\int A_z A_{z'}\,dm}{\int A_0^2\,dm}
\le\frac{\int B_z B_{z'}\,dm}{\int B_0^2\,dm}.\tag{1}
$$

这是[二端网络定理](network.md)的多邻点扩展。证明中除了转动末端记录，还共同减弱其余各条记录边。该减弱用于处理非零 Fourier 指标而总荷为零时的比较。三维完整体图中的不同网络还可能共享内部自旋，此处未允许该结构。

## 两端谐波的估计

取一张网络。沿用[二端网络记号](network.md)，$T$ 为端点权重，$\kappa_n$ 为其 Fourier 系数，$D_n=(\kappa*\kappa)_n$。设 $0<a=\kappa_1\le1/32$，$a=0$ 时角核恒定，可直接删去。对 $N\ge1$ 及 $q=\cos\alpha\in[0,1]$ 定义
$$
b_N(q)=\frac{\sum_l\kappa_l\kappa_{N-l}\cos((2l-N)\alpha)}{D_N}.
$$
如[实根卷积证明](chain.md)，它是非负整数随机变量的概率生成函数，次数与 $N$ 同奇偶。还有
$$
b'_N(1)\le1.04 N,\qquad
1-b_N(q)\le1.04(1-q^N).\tag{2}
$$

为说明第一式的常数，取[两源实根证明](../../lee/phase/angle.md)中的有限逼近并写成 $\prod_j|1+\lambda_j e^{i\theta}|^2$ 乘常数，$0\le\lambda_j\le1$。充分大的逼近可以取 $A_*=\sum_j\lambda_j\le0.04$。事实上 $4A_*\le\log[T(0)/T(\pi)]$ 在每个逼近上成立，极限中 $\kappa_n\le a^n$，所以比值至多 $(1+2a/(1-a))/(1-2a/(1-a))\le33/29$。

记 $e_k$ 为 $\lambda$ 的初等对称函数。未归一化系数满足
$$
e_k\le \sum_{j\ge0}e_j e_{k+j}\le e_k e^{A_*^2}\qquad(k\ge0),
$$
因为 $e_{k+1}\le A_* e_k/(k+1)$。由 Newton 不等式，$k!e_k$ 对数凹。因此在 $0\le l\le N$ 上，权重 $e_l e_{N-l}$ 相对 $\binom Nl$ 向中央集中。对 $(2l-N)^2$ 取平均，并用上式比较，就知极限中间段按 $\kappa_l\kappa_{N-l}$ 的平均不超过 $e^{0.0032}N$。两端用 $\kappa_{N+j}/\kappa_N\le e^{0.0016}(0.04/(N+1))^j$ 及 $\kappa_j\le a^j$。故两尾对 $b'_N(1)$ 的贡献总和至多
$$
8e^{0.0016}(N+1)\sum_{j\ge1}j^2(0.04/32)^j<0.021N .
$$
这证明导数界，第二式由 Jensen 推出。

## 角平移与共同减弱

写
$$
\sum_j c_j e^{im_j}=r e^{i\gamma},\quad
u=ra,\quad 0\le r\le1/4.
$$
取两个末端记录的中点为零，角为 $\pm\alpha$，$q=\cos\alpha\ge0$。固定 $r$ 后，记
$$
P_r(\gamma)=\sum_n I_n(2r)D_n e^{in\gamma},\qquad
V_r(\gamma)=\sum_n I_n(r)\kappa_n e^{in\gamma},\qquad
A_r=\sqrt{P_r}.
$$
于是 $P_r$ 是共同平面点 $x$ 在两个对齐副本中的局部积分，$V_r$ 是单份积分。置
$$
\varepsilon=1-q^2,\qquad t=1-1.21a^2\varepsilon,\qquad
s=q/\sqrt t\le1.
$$
取角度 $\delta$ 的概率律为参数 $s$ 的 Poisson 核（权 $3/5$）与 $\{0,\pi\}$ 上余弦均值为 $s$ 的两点律（权 $2/5$）的混合。写
$$
w_n=\mathbb E\cos(n\delta)
=\tfrac35 s^{|n|}+\tfrac25
\begin{cases}
1& n\text{ 偶},\\
s& n\text{ 奇}.
\end{cases}
$$
构造
$$
Q_\alpha(m)=\mathbb E_\delta P_{r\sqrt t}(\gamma-\delta).
$$
它在 $\alpha=0$ 时精确回到 $P_r$。对于每个 $\delta$，上式只给第二份图的 $c_j$ 乘 $\sqrt t$ 并移动端点角，故与第一份未减弱、全对齐的图组成双角半正定核。具体地，把每条强度 $c_j$ 写成 $c_j\sqrt t$ 和 $c_j(1-\sqrt t)$ 两部分。第一部分两份都有，使用[双角公式](twist.md)。第二部分仅在未平移的第一份中，双角变化后是关于差变量的非负 Fourier 核。取正混合保留所需正性。

### 点态估计

有
$$
A_r(\gamma-\alpha) A_r(\gamma+\alpha)\le Q_\alpha(m).\tag{3}
$$
沿用[二端网络点态估计](network.md)已证的数值，简记 $P_n=I_n(2r)D_n$。视 $A_r$ 为 $\cos\gamma$ 的函数，其导数至少 $1.84u$。还有
$$
\tfrac12 u^2\le P_2\le1.54u^2,\quad
P_1\le2.07u,\qquad
\sum_{n\ge3}n^2 P_n\le6.4u^3.
$$
将左边换成两项平方的算术平均后，增加量至少为 $2(1.84u)^2\varepsilon\sin^2\gamma$。再比较 $Q_\alpha$ 与该算术平均。其常数项损失至多
$$
D_0 r I_1(2r)(1-t)\le1.002 e^{1/32}\cdot1.21u^2\varepsilon<1.26 u^2\varepsilon.
$$
对 $n\ge1$ 写 $p_n=w_n I_n(2r\sqrt t)/I_n(2r)$，$r=0$ 时直接取极限。使用正级数逐项比较，
$$
e^{-r^2(1-t)/(n+1)}
\le\frac{I_n(2r\sqrt t)}{t^{n/2}I_n(2r)}\le1,
$$
因为左端分式的对数关于 $t$ 的导数位于 $[0,r^2/(n+1)]$。故 $|p_1-q|\le r^2(1-t)/2$，第一项损失至多 $0.02u^2\varepsilon$。第二项的差为 $2P_2(p_2-\cos(2\alpha))\cos(2\gamma)$，其中
$$
1.399\varepsilon\le p_2-\cos(2\alpha)\le1.4\varepsilon.
$$
此式来自 $t w_2=0.6q^2+0.4t$。对更高次数，由 $1-p_n\le n^2(1-q)$、$1-\cos(n\alpha)\le n^2(1-q)$ 得到总损失至多 $12.8u^3\varepsilon\le0.10u^2\varepsilon$。将第二项的差与算术平均获得的增加量相加，除以 $u^2\varepsilon$ 后，在 $\sin^2\gamma=0,1$ 两端的下界分别为 $1.399$ 和 $2\cdot1.84^2-2\cdot1.54\cdot1.4$，均大于其他三项总损失 $1.38$。即得 (3)。

## 多指标的残差

回到共同记录 $m$ 的多维 Fourier 系数。写
$$
P(m)=P_r(\gamma),\quad B^{[\alpha]}(m)=V_r(\gamma-\alpha)V_r(\gamma+\alpha),\qquad
C=9/8.
$$
要证常数项
$$
\widehat Q_\alpha(0)-C\widehat B^{[\alpha]}(0)
\le\widehat P(0)-C\widehat B^{[0]}(0),
$$
以及对 $\nu\ne0$，
$$
\left|\widehat Q_\alpha(\nu)-C\widehat B^{[\alpha]}(\nu)\right|
\le\widehat P(\nu)-C\widehat B^{[0]}(\nu).\tag{4}
$$

设 $N=\sum_j\nu_j$，$k=\sum_j|\nu_j|$，不妨 $N\ge0$。略去零耦合点。令独立整值变量 $Y_j$ 取分布
$$
\Pr(Y_j=l)=\frac{I_l(c_j)I_{\nu_j-l}(c_j)}{I_{\nu_j}(2c_j)},\qquad p_l=\Pr(\textstyle\sum_j Y_j=l).
$$
由卷积公式，
$$
\begin{aligned}
\widehat P(\nu)&=D_N\prod_j I_{\nu_j}(2c_j),\\
\widehat Q_\alpha(\nu)/\widehat P(\nu)&=
d_\nu:=w_N\prod_j I_{\nu_j}(2c_j\sqrt t)/I_{\nu_j}(2c_j),\\
\widehat B^{[\alpha]}(\nu)/\widehat P(\nu)
&=D_N^{-1}\sum_l p_l\kappa_l\kappa_{N-l}\cos((2l-N)\alpha).
\end{aligned}\tag{5}
$$
最后一式使用 $p_l=p_{N-l}$。因此须证
$$
1\mp d_\nu\ge C D_N^{-1}\sum_l p_l\kappa_l\kappa_{N-l}
 (1\mp\cos((2l-N)\alpha)),\tag{6}
$$
其中加号只须对 $k>0$。

### 最大单点质量

$k>0$ 时有 $\max_l p_l\le1/2$，见[多邻点证明](fan.md)。$k\ge3$ 时还可取 $0.43$。对负指标把 $Y_j$ 换成 $Y_j-\nu_j$，由分布对称性，该变量对应正指标 $-\nu_j$，总和只平移一个常量。落在 $[0,|\nu_j|]$ 的项由 Bessel 级数控制在相应二项分布权重乘 $e^{c_j^2/2}$ 以内。外尾总和至多 $2(e^{c_j^2/4}-1)$，这是因为 $I_l(c_j)I_{|\nu_j|+l}(c_j)/(I_0(c_j)I_{|\nu_j|}(c_j))\le (c_j^2/4)^l/(l!)^2$。用 $\sum c_j^2\le1/16$，卷积后的最大值不超过 $(3/8)e^{1/32}+2(e^{1/64}-1)<0.43$。

### 减号

若 $N>0$，由 $d_\nu\le t^{k/2}w_N\le 0.6q^N+0.4$ 得 $1-d_\nu\ge0.6(1-q^N)$。由最大质量界和 (2)，右侧至多 $(9/16)1.04(1-q^N)$。

若 $N=0$，则 $k$ 为偶数。此时在 (6) 中，$l=0$ 项为零，对 $l\ne0$ 有
$$
\kappa_l^2(1-\cos(2l\alpha))\le2l^2 a^{2|l|}\varepsilon\le2a^2\varepsilon.
$$
$k\ge4$ 时 $1-d_\nu\ge1-t^2>2.4a^2\varepsilon$（$\varepsilon>0$），已足够。$k=2$ 时只有一个 $+1$ 和一个 $-1$ 指标，在各自中间两项取相反值、其余取零给出 $p_0\ge\tfrac12 e^{-\sum c_j^2}$。于是右侧至多 $2C(1-\tfrac12 e^{-1/16})a^2\varepsilon<1-t$。

$k=0$ 时用 $\operatorname{Var}(\sum_jY_j)=\sum_j c_j I_1(2c_j)/(2I_0(2c_j))\le\tfrac12\sum c_j^2$。该方差可由单点特征函数 $I_0(2c_j\cos(\theta/2))/I_0(2c_j)$ 在零处的二阶导数读出。故右侧至多 $C a^2\varepsilon\sum c_j^2$。另一方面
$$
-\log d_0
=\sum_j\int_t^1\frac{c_j I_1(2c_j\sqrt v)}{\sqrt v I_0(2c_j\sqrt v)}dv
\in\left[\frac{32}{33}(1-t)\sum c_j^2,\ (1-t)\sum c_j^2\right].
$$
下界由 $I_0(x)-I_2(x)=2I_1(x)/x$ 和 $I_2(x)\le x I_1(x)/4$ 给出。上界小于 $0.001$，故 $1-d_0\ge0.96(1-t)\sum c_j^2$，也足够。

### 加号

$k\ge3$ 时用 $2C\cdot0.43<1$。$k=1,2$ 时，由 Bessel 级数的对数导数界，
$$
d_\nu\ge w_N t^{k/2}e^{-(1-t)\sum c_j^2}\ge0.998 w_N.
$$
$N$ 偶时 $w_N\ge0.4$，足以控制右侧 $2C\cdot(1/2)$。$N$ 奇时只能 $N=1$，此时 $w_1=s\ge q$，右侧由 $b_1(q)\le q$ 控制在 $(C/2)(1+q)$。这证明 (6) 和 (4)。

## 完成还原

如[二端网络的还原步骤](network.md)，在其他因子给出的双角半正定背景下，用 (4) 和常数项比较、逐谐波的双角比较，得到
$$
\nu(Q_\alpha-C B^{[\alpha]})\le\nu_0(P-C B^{[0]}),\qquad
\nu(B^{[\alpha]})\le\nu_0(B^{[0]}).
$$
此处 $\nu,\nu_0$ 分别为当前和对齐背景的归一化边缘。$\nu_0(P)\le1.11<C$，$\nu_0(B^{[0]})\ge1$。因此每一替换都保持归一化的上界。先对全部网络使用 (3)，再逐个还原即可得到 (1)。
