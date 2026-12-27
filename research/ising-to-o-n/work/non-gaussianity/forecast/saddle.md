# 用偶次系数支付三色换权的反向二次项

**研究推导，待复核。** 在三色系数 $(2,-1+2\mathrm i,-1-2\mathrm i)$ 上，单圈权在正实轴严格为正。零点的二次系数为负，适合估计一项中心化平方和的负部。这里单独给出所需的实变结论。输入只要求形式幂级数的期望系数，无需预先交换期望和指数和。

## 命题

取一份有限正测度，积分简记为 $\mathbb E$。给定非负随机数 $L$、一列非负随机数 $x_j$ 及实随机数 $Y$，均有各固定阶矩。设
$$
 \begin{gathered}
     M=L+\sum_j\min(x_j^3,x_j),\qquad
     w(z)=\tfrac13(e^{2z}+2e^{-z}\cos(2z)),\\
     P(z)=e^{2zL}
        \prod_{x_j>1} w(z x_j)
        \prod_{x_j\le1} \big[e^{z^2 x_j^2/3} w(z x_j)\big].
 \end{gathered}
$$
取 $A\ge1,\ 0<a\le1$ 使
$$
      \mathbb E e^{a(M+Y_-)}\le A,\qquad
    \big|\mathbb E [z^{2k}]\{e^{Yz^2} P(z)\}\big|
                            \le A\,a^{-2k}\qquad(k\ge1),            \tag{1}
$$
$Y_-=\max(0,-Y)$。则存在仅依赖 $a$ 的 $c>0,C<\infty$ 使
$$
           \boxed{\qquad \mathbb E e^{c|Y|}\le C A .\qquad}       \tag{2}
$$
特别是 $A$ 可以按几何尺度的数目指数增长，所得指数矩的半径不随这一数目缩小。若 $x_j=1$ 处要分配到另一组，也可将相应 $x_j^2/3$ 移到 $Y$ 中。

## 正半轴和负半轴的比较

以下先作确定性计算。$w(z)=1-z^2/3+5z^3/3+O(z^4)$，故小项乘积在 $M<\infty$ 时紧集绝对收敛。对充分小的数值常数 $r_0>0$，
$$
                  |P(z)|\le e^{C|z| M}\quad(|z|\le r_0).
                                                                    \tag{3}
$$
确实大项逐个按 $e^{C|z| x_j}$ 控制，小项则只付 $e^{C |z|^3 x_j^3}$。

对每个 $x>0$ 有 $w(x)>|w(-x)|$。两者之差乘三是 $4\sinh x(\cosh x-\cos2x)>0$，两者之和乘三是
$$
                  2\cosh(2x)+4\cosh x\cos2x .
$$
$x\le1$ 时 $\cos2x>-1/2$，$x\ge1$ 时 $\cosh x\ge3/2$，两段均正。因而在某个固定闭角区 $|\arg z|\le\theta_0$ 内，
$$
       w(z)\ne0,\qquad
           |w(-z)/w(z)|
                      \le \exp\{-c\min(|z|^3,|z|)\}.                \tag{4}
$$
小模用 $\log(w(-z)/w(z))=-10 z^3/3+O(|z|^5)$，大模提出 $w(z)$ 的 $e^{2z}$ 主项，余下的紧环用刚才的严格比较，再将 $\theta_0$ 缩小一次即可。

记 $\mathcal D=z\,\partial_z$。在此角区及 $|z|\le r_0$，由正半轴连续选取对数，有
$$
       |\mathcal D^l\log P(z)|\lesssim |z|M\quad(0\le l\le3),
               \qquad
          \Re\left(1+\frac{P(-z)}{P(z)}\right)\ge c_0>0 .           \tag{5}
$$
首式中大项用 $|\mathcal D^l\log w(u)|\lesssim |u|$，由上面的三段论证，在无穷远提主项后余下的各次导数指数衰减。小项的对数及导数有三次零。次式令
$$
           B=|z|L+\sum_j\min(|z x_j|^3,|z x_j|).
$$
若 $B$ 大于某固定小数，用 (4)，因为小项的二次修正是偶函数，商的模至多为 $e^{-cB}$。若 $B$ 不超过该小数，所有 $|z x_j|$ 都小，商的对数为 $O(B)$，因此商接近一。另有 $|1+P(-z)/P(z)|\le2$。

## 两个相反的鞍点一起读

有数值常数 $C_0$ 足够大、$\epsilon>0$ 足够小，使
$$
     Y\ge C_0 k,\qquad M\le\epsilon\sqrt{kY}
        \quad\Longrightarrow\quad
       [z^{2k}]\{e^{Yz^2}P(z)\}\ge (cY/k)^k .                      \tag{6}
$$
先考虑充分大的 $k$。在 $[\frac12\sqrt{k/Y},2\sqrt{k/Y}]$ 内选解 $r$ 满足
$$
                   2Yr^2+\mathcal D\log P(r)=2k.
$$
此区间在 $[0,r_0]$ 内，扰动项按 (5) 至多 $C\epsilon k$，故两端异号可解，并有 $Yr^2=k+O(\epsilon k)$。

以半径 $r$ 读 Cauchy 系数，将两半圆配对。在 $|\theta|\le\theta_0$ 记
$$
      z=r e^{\mathrm i\theta},\qquad
      A(\theta)=Y(z^2-r^2)+\log P(z)-\log P(r)-2\mathrm i k\theta .
$$
提去 $r^{-2k}e^{Yr^2}P(r)$ 后，配对的被积项恰为
$$
              e^{A(\theta)}
                    \left(1+\frac{P(-z)}{P(z)}\right).
$$
$A(0)=A'(0)=0$，$A''(0)=-4Yr^2-\mathcal D^2\log P(r)$ 为实数，$|A'''|\lesssim k$。缩小 $\theta_0$ 以后，
$$
         -Ck\theta^2\le\Re A(\theta)\le-c k\theta^2,
              \qquad |\Im A(\theta)|\lesssim k|\theta|^3 .
$$
固定足够大的 $H$。在 $|\theta|\le H/\sqrt k$，$k$ 充分大，按 (5) 被积项实部至少为 $(c_0/2)e^{-Ck\theta^2}$。从此处到 $\theta_0$ 的余积分模至多 $C e^{-cH^2}/\sqrt k$。余下 $\theta_0\le|\theta|\le\pi/2$，二次项给 $e^{-c_{\theta_0}k}$，按 (3)、(5) 两份 $P(\pm z)/P(r)$ 至多付 $e^{C\epsilon k}$，故选取足够小的 $\epsilon$ 能保指数衰减。先固定 $\theta_0$，再选 $\epsilon,H$，最后增大 $k$。于是归一后积分至少为 $c/\sqrt k$。恢复所提的正因子，$P(r)\ge e^{-C\epsilon k}$，即得 (6)。

还剩有限多个 $k$。在 $|u|\le1$ 上用 $z=u/\sqrt Y$，有 $P(z)=1+O_k(\epsilon)$ 一致成立，将 $\epsilon$ 缩小即可。这次可直接对各大项使用 $\sum_{x_j>1}|z|x_j\le\epsilon\sqrt k$，小项仍从三次起步。于是相应系数除以 $Y^k$ 后趋于 $1/k!$，故 (6) 对全体正整数成立。

## 用已有的指数矩支付余区

将 (6) 的区域记为 $G_k$。在其补集上有
$$
              Y_+\le C(k+M^2/k).
$$
取 Cauchy 半径 $r=b\min(1,k/M)$，$M=0$ 时取 $b$，其中 $b>0$ 充分小，$b\le r_0,\ b^2\le a/2$。按 (3)，
$$
 \begin{aligned}
   \mathbf1_{G_k^c}\left|[z^{2k}]\{e^{Y z^2}P(z)\}\right|
       &\le C_a^k(1+M/k)^{2k} e^{b^2 Y_-},\\
   \mathbf1_{G_k^c} (Y_+)^k
       &\le (C k)^k(1+M/k)^{2k}.
 \end{aligned}
$$
这里 $r^2Y_++rM\le Ck$。右侧的 $(1+M/k)^{2k}$ 至多为 $C_a^k e^{a M/2}$。取期望，按 (1) 移去首式的补集贡献，(6) 给
$$
      \mathbb E[\mathbf1_{G_k}(Y_+)^k]\le A(C_a k)^k .
$$
补集同样。逐项对正部的指数级数求和，再用已有的负部指数矩，得到 (2)。这一步没有要求偶次系数逐个样本均为正。
