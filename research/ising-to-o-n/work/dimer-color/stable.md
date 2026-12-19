# 齐次实稳定端角的二阶与三阶导数

设 $p$ 是非零齐次实稳定多项式，系数非负，变量有 $m$ 个。实稳定指全部变量都在开上半平面时 $p$ 无零点。取 $a_i>0$ 及任意实数 $\psi_i$。令
$$
 F(t)=\log p(a_i e^{t\psi_i}:1\le i\le m),\qquad
 D=\max_i\psi_i-\min_i\psi_i .
$$
对每个实 $t$ 存在一族非负权 $w_{\lambda i}$，其中 $\lambda$ 遍历至多 $\deg p$ 个实数，且
$$
 \sum_i w_{\lambda i}(\psi_i-\lambda)=0,\qquad
 \sum_{\lambda,i}w_{\lambda i}=\deg p ,
$$
满足
$$
 \boxed{\quad
 F''(t)=\sum_{\lambda,i}w_{\lambda i}(\psi_i-\lambda)^2,\qquad
 F'''(t)=\sum_{\lambda,i}w_{\lambda i}(\psi_i-\lambda)^3 .
 \quad}                                                            \tag{1}
$$
从而
$$
 |F'''(t)|\le D F''(t),\quad
 e^{-D|s|} F''(t)\le F''(t+s)\le e^{D|s|}F''(t).
 \tag{2}
$$
特别地，对 $D>0$，
$$
 \boxed{\displaystyle
 \frac{e^{-D|t|}-1+D|t|}{D^2}F''(0)
 \le F(t)-F(0)-tF'(0)
 \le\frac{e^{D|t|}-1-D|t|}{D^2}F''(0) .}                             \tag{3}
$$
$D=0$ 时 $F$ 仿射。给 $p$ 乘除单项式只在 $F$ 中产生仿射项，所以 (2)、(3) 直接适用于允许此类单项式的稳定逼近。在纯乘积情形，每个线性因子本身就是一个离散分布的矩母函数。这里的行权适用于不分解成线性因子的情形。

## 对数导数的分式

令 $x_i=a_i e^{t\psi_i},\,y_i=x_i\psi_i$，$l=\deg p$，先设 $l>0$。单变量多项式 $p(y+zx)$ 的根全部实，因所有 $x_i>0$，且最高项系数 $p(x)$ 非零。将其不同根写作 $-\lambda$，重数记为 $d_\lambda$。有
$$
 R_i(z)=x_i\frac{\partial_i p(y+zx)}{p(y+zx)}
       =\sum_\lambda\frac{w_{\lambda i}}{z+\lambda},\qquad
 w_{\lambda i}\ge0 .
 \tag{4}
$$
确实当 $\Im z>0$ 时，固定其余变量，把第 $i$ 变量当成单独自变量，所有根都在闭下半平面，所以此对数导数虚部非正。$R_i$ 是实有理函数，只有实极点，且在无穷远处趋零。极点若高于一次，沿其上方小半圆虚部会变号。一次极点的留数必须非负，故得 (4)。此论证容许重根，不要求各根随 $t$ 可微。

沿 $z$ 求导给 $\sum_i R_i(z)=\sum_\lambda d_\lambda/(z+\lambda)$，故 $\sum_i w_{\lambda i}=d_\lambda$。齐次性给 $\sum_i(z+\psi_i)R_i(z)=l$，比较各极点即得行均值。特别每个 $\lambda$ 在 $\psi_i$ 的最小值与最大值之间。

## 三阶链式法则

写 $L=\log p$，$y_i^{[k]}=x_i\psi_i^k$。从 $R_i(z)=z^{-1}x_i\partial_i L(x+z^{-1}y)$ 展开到 $z^{-2}$ 项，有
$$
 x_i\partial_i L(x)=\sum_\lambda w_{\lambda i},\qquad
 x_i\partial_i L'(x)[y]=-\sum_\lambda w_{\lambda i}\lambda .
$$
又由 $p(x+s y)=p(x)\prod_\lambda(1+s\lambda)^{d_\lambda}$，
$$
 L''(x)[y,y]=-\sum_\lambda d_\lambda\lambda^2,\qquad
 L'''(x)[y,y,y]=2\sum_\lambda d_\lambda\lambda^3.
$$
所以
$$
 \begin{aligned}
 F''(t)&=L'(x)[y^{[2]}]+L''(x)[y,y]
     =\sum_{\lambda,i} w_{\lambda i}(\psi_i^2-\lambda^2),\\
 F'''(t)&=L'(x)[y^{[3]}]+3L''(x)[y^{[2]},y]+L'''(x)[y,y,y]\\
     &=\sum_{\lambda,i} w_{\lambda i}
          (\psi_i^3-3\lambda\psi_i^2+2\lambda^3).
 \end{aligned}
$$
对每个 $\lambda$ 使用行均值即得 (1)。用 $|\psi_i-\lambda|\le D$ 并积分得到 (2)、(3)。

## 三分量与圆周模型的多端压强

给各标签 $\alpha$ 一个固定方向角 $\theta_\alpha$，标签可为场端或钉住的平面自旋。对齐时取零角，$\theta_\alpha=-it\psi_\alpha$ 时的配分函数记为 $Z(t)$。对 XY 使用[端角稳定逼近](../embedding/phase.md#应用到端点净荷)，对各向同性 Heisenberg 使用[平面荷变量](../continuity/heisenberg.md#端角与实场)。代入 $e^{i\theta_\alpha}=e^{t\psi_\alpha}$ 即得上述齐次实稳定多项式除以单项式的紧集逼近。两类模型均有正的实指数展开，反号对称，故 $\log Z$ 在实轴上良好定义且在零点导数为零。固定局部实参数的紧集上可过各阶导数，也可直接在 (3) 中取极限。

令 $Q_\alpha$ 为对齐时各标签的净荷，$\sigma^2=\operatorname{Var}(\sum\psi_\alpha Q_\alpha)$。则
$$
 \frac{e^{-D|t|}-1+D|t|}{D^2}\sigma^2
 \le \log\frac{Z(t)}{Z(0)}
 \le\frac{e^{D|t|}-1-D|t|}{D^2}\sigma^2 .
$$
例如对于第三分量未加场的 Heisenberg 模型，$\sigma^2$ 为多端曲率的这一个二次型，无须汇总各标签对的绝对值。对 XY，[标记开路](../lee/screen.md)还允许把上界分到不同端角差上。本页使用多端的纯虚梯度，不主张一般含旋度的边权扭转也有同一稳定性。

## 不同方向的方差比较

可以让测试与改变背景的方向不同。写 $G(h)=\log p(e^{h_i})$。对任意实向量 $u,v,h$ 有
$$
 \boxed{\quad |G'''(h)[u,v,v]|\le
       (\max_i u_i-\min_i u_i)\,G''(h)[v,v].\quad}                    \tag{5}
$$
因此改变实指数背景 $h\to h+u$，整个协方差矩阵按半正定序至多乘 $e^{\operatorname{osc}u}$，至少乘 $e^{-\operatorname{osc}u}$。特别适用于上述多端净荷的任意实线性组合。

证明令 $x_i=e^{h_i}$，以 $v$ 作前文的 $\psi$，记 $L=\log p$，
$$
 B_{ij}=-x_i x_j\partial_i\partial_jL(x),\qquad
 A_i=\sum_\lambda w_{\lambda i}(v_i-\lambda)^2,\qquad
 C_i=\sum_j B_{ij}v_j^2-\sum_\lambda w_{\lambda i}\lambda^2 .
$$
由 (4) 展开到 $z^{-3}$ 项，
$$
 \tfrac12 x_i\,\partial_i L''(x)[y,y]=\sum_\lambda w_{\lambda i}\lambda^2,
 \qquad y_j=x_j v_j .
$$
对每个 $i$，实有理函数
$$
 H_i(z)=x_i\partial_i\log p\left(
        \left(\frac{x_j}{z-v_j}\right)_{j=1}^m\right)
$$
将开上半平面映入闭上半平面。因为各个输入都在下半平面，作为第 $i$ 个变量的对数导数虚部非负。其极点都在实轴且留数非正。利用齐次性将 $1/z$ 从输入中提出，得到
$$
 H_i(z)=z x_i\partial_i L(x)+x_i\partial_i L'(x)[y]
               - C_i/z+O(z^{-2}) .
$$
所以 $-C_i$ 为留数之和，$C_i\ge0$。又由齐次性 $\sum_i B_{ij}=x_j\partial_j L(x)$，因而 $\sum_i C_i=\sum_i A_i=G''(h)[v,v]$。对 $G''(h)[v,v]$ 沿 $u$ 求导，逐项链式法则给
$$
 G'''(h)[u,v,v]=\sum_i u_i(A_i-C_i).
$$
确实右端的第 $i$ 项系数为 $x_i v_i^2\partial_i L+2x_i v_i\partial_i L'[y]+x_i\partial_i L''[y,y]+x_i\partial_i L'[y^{[2]}]$。两个同质量非负向量之差与 $u$ 配对，得到 (5)。
