# 各端点独立取角时的力矩与压强

在有限铁磁 XY 图中，固定一组端点 $A$，端角分别为 $\theta_i$。另有端点 $B$，在 $P$ 下全部固定为角零，在 $F$ 下逐点自由。未指定的自旋都按 Haar 概率积分。不加外场。设
$$
 F_B(\theta)=\log\frac{Z_P(0)Z_F(\theta)}{Z_F(0)Z_P(\theta)},\qquad
 t_i=-\operatorname{Cov}_P(Q_i,Q_B),\qquad T=\sum_{i\in A}t_i .
$$
其中 $Q$ 是零端角的 Fourier 整数净流，$Q_B$ 表示 $B$ 上的和。因总荷守恒，$T=\operatorname{Var}_P Q_B$。各 $t_i\ge0$，为 $B$ 整体角和 $i$ 点角对 $\log Z_P$ 在零处的混合导数。以下也允许端点只是通向物理点的场标签。此时 $F$ 可直接撤掉 $B$ 上的场腿，$P$ 使用原强度，$Q_B$ 在场腿上读取。两种约定下的证明相同。

## 结论

若各 $|\theta_i|\le\pi/2$，则
$$
 \boxed{\quad
 0\le F_B(\theta)
 \le 4\sum_{i\in A}t_i\log\sec(\theta_i/2)
 \le \frac{8\log2}{\pi^2}\sum_{i\in A}t_i\theta_i^2 .
 \quad}                                                       \tag{1}
$$
这是[端角最大值原理](../embedding/cone.md)的按点形式。不需要付出 $A$ 内的相互作用或各个端口对全端口集的总曲率。若仅少数端角偏转，右边只用这些端口流向 $B$ 的份额。第一上界在小角的系数为 $1/2$，所有角相等时达到二阶精度。最后一步由正切的凸性知 $\log\sec(x)/x^2$ 在 $[0,\pi/4]$ 上递增。

非零共同背景纵场也可纳入图中，但下文按整体转角使用守恒时须把该场端点归给相应的一侧。特别地，可以把它当作 $A$ 中始终为零的一组角。

## 分别取角的力矩

记 $\mathcal J_B(\theta)$ 为把 $B$ 的共同角从零增加时 $\log Z_P$ 的一阶导数，$A$ 的角保持不动。下面的估计允许 $0\le\theta_i<\pi$，无需端角只有两种取值，
$$
 \boxed{\qquad
 0\le\mathcal J_B(\theta)
 \le 2\sum_{i\in A} t_i\tan(\theta_i/2).
 \qquad}                                                     \tag{2}
$$
对只有同一角度和零的情形，见[带标记的角因子](../walsh/finite/release.md#一条带标记的角因子)和[三组源的估计](../ising-ii/weak.md#任意背景下的两点界)。这里用所有变量的 Cayley 变换把不同角度送到同一条上半平面路径。

按[齐次稳定逼近](../embedding/phase.md#应用到端点净荷)把每边权换为
$$
 (1+J_e z_x/(2n z_y))^n(1+J_e z_y/(2n z_x))^n .
$$
清掉单项式分母，提取内部角的零净荷，并将 $B$ 端变量都取为同一个 $w$，所得多项式写成 $p(z,w)$。它是非负系数实稳定多项式。事实上清除分母前每条有向因子只提供一个正线性形式与单项式之比，提取次数用求导再置零，分别用 Gauss–Lucas 与 Hurwitz。原分母只在下文的对数导数中加一个实常数。对足够大的 $n$，实角配分及其固定阶导数一致收敛，配分严格为正。

令 $a_i=\tan(\theta_i/2)$，写
$$
 z_i(u)=\frac{1+a_i u}{1-a_i u},\qquad
 D(u)=-\frac{\partial_w p(z(u),1)}{p(z(u),1)}.
$$
当 $\operatorname{Im}u>0$ 时每个非恒定 $z_i(u)$ 都在上半平面。各恒定变量等于一，可先取实特化，稳定性仍成立。对固定 $u$，作为 $w$ 多项式的全部根 $\lambda$ 都在闭下半平面，且分母非零，因为先将 $w$ 特化到一也保稳定。故 $D(u)$ 的虚部非负，由每项 $-1/(1-\lambda)$ 即知。若 $a$ 全零则 $D$ 为实常数。

于是 $D$ 是在零点正则的实有理 Pick 函数，有
$$
 D(u)=b+c u+\sum_j\frac{\gamma_j}{r_j-u},
 \qquad b,r_j\in\mathbb R,\quad r_j\ne0,\quad c,\gamma_j\ge0.
$$
实系数与上半平面解析性迫使有限极点全实。逐个查看极点附近及无穷远的上半圆，虚部非负排除了高阶项并给出上述符号。特别地
$$
 0\le\operatorname{Im}D(\mathrm i)
 =c+\sum_j\frac{\gamma_j}{1+r_j^2}
 \le c+\sum_j\frac{\gamma_j}{r_j^2}=D'(0).
$$
左边的虚部正是有限逼近中的 $\mathcal J_B(\theta)$，因为 $z_i(\mathrm i)=e^{\mathrm i\theta_i}$ 且角导数使用 $\mathrm i w\partial_w$。右边由 $z_i'(0)=2a_i$ 恰为 $2\sum_i a_i t_i^{(n)}$，这里 $t_i^{(n)}=-\partial_{z_i}\partial_w\log p(\mathbf1,1)$。令 $n\to\infty$ 得 (2)。若另有固定的角零标签，仍可用于这一步，只需将其变量恒取一。

## 逐层降低角度

先用[相位 Rayleigh 比较](../lee/phase/rayleigh.md)及[端角最大值原理](../embedding/cone.md)得 $0\le F_B(\theta)\le F_B(|\theta|)$。对场腿版本，低端不加 $B$ 场即相当于删去该组场边，可直接用同样的增边比较。现在假设角均非负。令
$$
 \alpha_i(s)=(\theta_i-s)_+,\qquad 0\le s\le\pi/2 .
$$
在整个正角立方内 $F_B$ 逐坐标不减，正是最大值原理的式 (1)。同时旋转 $A$ 的所有角，$F$ 的配分不变，$P$ 的配分等于反向旋转 $B$ 后的配分。因此在几乎处处的 $s$ 上，
$$
 \begin{aligned}
 -\frac{d}{ds} F_B(\alpha(s))
 &=\sum_{\theta_i>s}\partial_i F_B(\alpha(s))\\
 &\le \sum_{i\in A}\partial_i F_B(\alpha(s))
 =\mathcal J_B(\alpha(s))\\
 &\le 2\sum_{i\in A}t_i \tan((\theta_i-s)_+/2).
 \end{aligned}
$$
积分即为 (1)。使用 $\pi/2$ 这一限制的环节是将活动端点的和放大为全部端点的和。单独的 (2) 不给出钝角区间内的这种比较。

## 小角加权平均

若 $A$ 角在任意共同先验下积分，写 $\nu_F$ 为以 $Z_F(\theta)$ 重加权并归一化后的律。两种条件下放开 $A$ 所产生的对数代价之差为
$$
 -\log\mathbb E_{\nu_F} e^{-F_B(\theta)} .
$$
若 $E=\{\max_i|\theta_i|\le\pi/2\}$ 且 $\nu_F(E)>0$，用条件 Jensen 得
$$
 -\log\mathbb E_{\nu_F}e^{-F_B(\theta)}
 \le-\log\nu_F(E)+\frac{8\log2}{\pi^2}
            \sum_i t_i\mathbb E_{\nu_F}[\theta_i^2\mid E] .             \tag{3}
$$
尤其在先验支撑于该立方时，只需每一点的二阶矩。无需控制最大偏角的二阶矩。

## 相关高斯端角

作为一个推论，取 $m=|A|\ge1$，端角先验为实中心高斯，协方差 $R\succeq0$，$v=\max_i R_{ii}$。以 $\mathcal E(R)$ 表示 (3) 左边。若 $v\log(2m)$ 小于绝对正数，则
$$
 \boxed{\quad
 \mathcal E(R)\le C\sum_i t_i R_{ii}
        + C\min(1,mvT)\, m\,e^{-c/v}
 \le C' vT .
 \quad}                                                        \tag{4}
$$
$v=0$ 时取零。这里使用所有方向均可相关的高斯，不假定其精度矩阵来自格点图。较之[一般高斯角的上界](../embedding/correlated.md#去掉独立尾项)，在同一小量条件下去掉了损失中的 $\log(2m)$。

由所引文的高斯积分，$\nu_F$ 下的每个角关于零次高斯，方差参数为 $R_{ii}$。因此 $\nu_F(E)\ge1/2$，(3) 给出第一上界去掉最小值中的 $mvT$ 的版本。再用该文中把第 $i$ 坐标方差加倍的比较，有
$$
 \begin{aligned}
 1-e^{-\mathcal E(R)}
 &\le \mathbb E_{\nu_F}[\mathbf1_E F_B(\theta)]
       +\sum_i \mathbb E_{\nu_F}\big[
           (1-e^{-F_B(\theta)})\mathbf1_{|\theta_i|>\pi/2}\big]\\
 &\le C\sum_i t_i R_{ii}+C m^2 v T e^{-c/v}.
 \end{aligned}
$$
只要后一个上界小于 $1/2$，即得带 $mvT$ 的版本。当 $mvT\le1$ 而该上界至少 $1/2$ 时，可直接用 $\mathcal E(R)\le mvT/2\le1/2$。当 $mvT>1$ 时使用第一版本。最后 $m^2e^{-c/v}\le1$，得到 (4)。


## 同一测度的两个方向

令 $a_i\ge0$，$a_*=\max_i a_i$。固定 $B$ 处于零角，定义 $\theta_i(y)=2\arctan(y a_i)$。有支在 $[0,a_*^2]$ 的有限正测度 $\sigma$ 使
$$
 \begin{aligned}
 \sigma([0,a_*^2])&=2\sum_i a_i t_i,\\
 \mathcal J_B(\theta(y))&=y\int\frac{d\sigma(\lambda)}{1+y^2\lambda}
                   &&(y\ge0),\\
 -\mathbb E_{b(u)} Q_B&=u\int\frac{d\sigma(\lambda)}{1-u^2\lambda}
                   &&(0\le u a_*<1).
 \end{aligned}                                                       \tag{5}
$$
这里采用 $z_i^{Q_i}$ 的约定，$b_i(u)=2\operatorname{arctanh}(u a_i)$，下标 $b$ 表示将整数流改按 $e^{\sum_i b_i Q_i}$ 加权。第一式为零时各式都为零。实际使用虚角压强时第三式可以对 $u$ 积分，不要求 $a_i$ 全相等。

在 (2) 的证明中把 Laurent 分母的实常数补回，则 $D(0)=0$。同时将所有端点变量取倒数保持有限逼近的 Laurent 配分不变，$z_i(-u)=z_i(u)^{-1}$，故 $D$ 为奇函数。因在 $|u|<1/a_*$ 的实区间内所有变量正，所有实极点都满足 $|r_j|\ge1/a_*$。有限逼近下取
$$
 \sigma_n=c\delta_0+\sum_j(\gamma_j/r_j^2)\delta_{1/r_j^2}.
$$
配对相反极点便得到 (5)。质量收敛，支撑固定紧，取弱极限即可。两个方向的配分与导数都收敛，在实偏移方向可直接在单位圆上以固定的非零端点复参数作一致指数逼近，分母的极限由正系数流展开非零。测度也由零附近的矩唯一决定。

例如 $0\le\theta_i\le\theta_*<\pi$ 时，
$$
 2\cos^2(\theta_*/2)\sum_i t_i\tan(\theta_i/2)
 \le\mathcal J_B(\theta)\le 2\sum_i t_i\tan(\theta_i/2).             \tag{6}
$$
在任意内点 $x$ 接一条强度 $\epsilon$ 的新场腿作为唯一 $B$ 端。将 (6) 除以 $\epsilon$ 再送 $\epsilon\downarrow0$，左、右两项的 $t_i$ 即换为该点横向磁化对第 $i$ 个端角在全对齐时的导数 $p_{xi}$，中间项换为 $\mathbb E_\theta \sin\theta_x$。全部 $p_{xi}$ 非负，总和为全对齐时 $\mathbb E_0\cos\theta_x$。因此任意小幅非负的边界角型都产生相对误差 $O(\theta_*^2)$ 的线性响应，常数与图、端点数、信号大小无关。
