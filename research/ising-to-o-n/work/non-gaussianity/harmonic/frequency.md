# 补偿磁场的频率估计到全耦合的虚边界

**研究推导，待复核。** 三维最近邻零场单位球面，固定有限 $N\ge3$。在偶周期磁化率端点先取周期热力学极限，取 W、可积二荷纪录和[全耦合压强](terminal.md)用的共同子列。沿用其 $K,v,\eta,\tau=\eta^2$ 和两份独立原图。写
$$
 \begin{gathered}
       M=v^{\mathsf T}Y,\qquad \overline M=(M+M')/2,\qquad
              \Delta=M-M',\qquad x=\eta\overline M,\\
       U=M\cdot M',\qquad W=\langle Y,Y'\rangle,\qquad
       B=W-U,\qquad \mathcal C=B-|\Delta|^2/4 .
 \end{gathered}
$$
于是 $\tau W=|x|^2+\tau \mathcal C$。在频率很大时，直接给 $\tau \mathcal C$ 用一次误差，不能处理宽度 $\sqrt\tau$ 的定位。这里把 $\mathcal C$ 放到复耦合中，一直保留相位。

## 结论

对复数 $z$ 和 $\xi\in\mathbb R^N$ 设
$$
            A(z,\xi)=\eta^N\mathbb E
                      \exp\{W-z \mathcal C+\mathrm i\xi\cdot x\}.
$$
对每个固定 $D<\infty$、$p<\infty$，有常数 $c_*>0$ 使
$$
 \boxed{\quad
          |A(\mathrm i\tau\zeta,\xi)|\lesssim_{D,p}(1+|\xi|)^{-p}
    \qquad (|\zeta|\le D|\xi|,\quad |\xi|\le c_*/\tau).
       \quad}                                                       \tag{1}
$$
$\zeta=0$ 允许对[固定实磁参数](pinpoint.md)作任意固定阶的平滑定位。保留 $\zeta$ 则可在 $|x|$ 有正下界时给 $W$ 的次数作[整数定位](total.md)。

## 闭带上的边界导数

取 $0\le r=\Re z\le1/2$。有
$$
       \sup_{z,\xi}|A(z,\xi)|\lesssim1,\qquad
       \sup_{z,\xi}|\partial_z^j A(z,\xi)|
                          \lesssim_j\tau^{-(1-c_0)j}\quad(j\ge1)
                                                                    \tag{2}
$$
其中 $0<c_0<1$ 固定，不随阶数改变。每个观测盒上这些变换都是整函数。

确实，原权的实部用
$$
                    W-r \mathcal C=U+(1-r)B+r|\Delta|^2/4 .
$$
$\eta^N\mathbb E e^{U+(1-r)B}$ 由[张量次数单调性](../duplicate/approach.md#同一场的竖边展开)与全耦合压强一致有界。在该权下主模式的跨层强度为一，正交补为 $1-r$。[共同报告的差模式界 (8)](../duplicate/approach.md#同一场的竖边展开)用于 $v v^{\mathsf T}+\sqrt{1-r}(I-vv^{\mathsf T})$ 作用后的两份读数，给 $e^{a|\Delta|^2}$ 在 $a<1/2$ 时的一致界。因此 $j=0$ 的结论甚至在 $0\le r\le1$ 成立。

在 $\mathcal C\ge0$ 的区域，$|\mathcal C|^j e^{-r \mathcal C}\le |\mathcal C|^j$。由[全耦合图的任意阶同幂估计 (3)](slice.md#一个全耦合图上的矩界)逐轴相加，
$$
                 \|\tau \mathcal C\|_{L^j(\mathbb Q_N)}
                                  \lesssim_j\tau^{c_0},\qquad
             d\mathbb Q_N=e^W d\mathbb P^{\otimes2}/\mathbb E e^W .
$$
在 $\mathcal C<0$ 的区域用 $|\mathcal C|^j e^{-r \mathcal C}\lesssim_j e^{-\mathcal C}$，按前段的 $r=1$ 上界合计。这证明 (2)。

## 实耦合的复磁带

对实数 $\tau\le s\le1/2$ 以及 $u\in\mathbb R^N$，取[补偿图](../duplicate/approach.md#参数)的
$$
 j_s(u)=s^{N/2}\mathbb E\exp\big\{
       (1-s)W+2s\,u\cdot\overline M/\eta-s\,u\cdot u/\tau\big\}.
$$
配方后是 $s^{N/2}\mathbb E\exp\{W-s \mathcal C-s|u-x|^2/\tau\}$，因而
$$
            \widehat j_s(\xi)
                =\pi^{N/2}\exp\{-\tau|\xi|^2/(4s)\} A(s,\xi).
                                                                    \tag{3}
$$
傅里叶变换取正号，不带常数。我们要用的是存在固定 $a,c>0$ 满足
$$
              |j_s(u+\mathrm i w)|\le C e^{-c |u|^2}
                                 \qquad (|w|\le a).
                                                                    \tag{4}
$$

由 (2)–(3) 有实轴积分界。取[补偿图 (2)](../duplicate/approach.md#结论)的 $q_*=1$，可知 $j_s$ 在每个固定实紧集上一致有正的下界和有限上界。在零场真实铁磁图 $e^{(1-s)W}$ 上，对两层共同主窗用[同轴源的根乘积](../continuation/response/ising.md#固定空间分块的双层窗口)。以 $t=u\cdot u$ 为变量，可写
$$
       j_s(u)=j_s(0)\exp(b t)\prod_l(1+\lambda_l t)e^{-\lambda_l t},
                   \qquad \lambda_l\ge0.
$$
此式由整体旋转及解析延拓也适用于复向量，不取复共轭。令 $f(t)$ 为实 $t\ge0$ 上的对数。由 $2 f(1)-f(2)-f(0)\le C$，有
$$
       \sum_l\log(1+\lambda_l^2/(1+2\lambda_l))\le C,
       \qquad \sum_l\lambda_l^2\le C',
       \qquad |b|\le C'' .
$$
第二项先逐根得上界，最后一项用 $f(1)-f(0)$。由积分界有一个固定 $t_0$ 使某个 $0<t\le t_0$ 满足 $f(t)\le f(0)-1$。凹性给 $j_s(u)\lesssim e^{-|u|^2/t_0}$ 在全实空间成立。

从实 $t=|u|^2$ 移到 $t+z$，$z=-|w|^2+2\mathrm i u\cdot w$。用 $\log|1+v|\le\Re v+|v|^2/2$，每一根的对数模增加至多
$$
       \frac{\lambda_l^2 t |w|^2}{1+\lambda_l t}
              +\frac{\lambda_l^2 |z|^2}{2(1+\lambda_l t)^2}.
$$
合计上界为 $C |w|^2(1+|u|^2)$，其中也计入 $b$ 项且 $|w|\le1$。取 $a$ 足够小即得 (4)。沿 $\xi$ 方向移积分线，(3) 给出
$$
       |A(s,\xi)|\lesssim
                   \exp\{-a|\xi|+\tau|\xi|^2/(4s)\}.
                                                                    \tag{5}
$$

## 在耦合变量开一条实缝

写 $H=|\xi|$。仅需处理充分大的 $H$。取 $L$ 充分大，使得 $1/(4L)\le a/2$ 且 $D/L\le1/8$。取 $d=L\tau H$，令 $c_*$ 足够小保证 $8d\le1/2$。由 (5)，$A(d z,\xi)$ 在实段 $1\le z\le2$ 上至多 $C e^{-aH/2}$。由 (2)，它在右半圆盘 $|z|\le8,\ \Re z\ge0$ 上一致有界。

这里直接给出调和测度的下界。在右半圆盘内挖掉实段 $[1,2]$，置
$$
                P(z)=\int_1^2\log\left|\frac{u+z}{u-z}\right|du
                                           -\tfrac12\Re z .
$$
它在剩余区域调和，连续到边界且有界，实缝上的对数奇点可积。在虚轴上 $P=0$，圆弧上 $P\le0$，因为积分中的对数至多 $2u\Re z/|u-z|^2$。对 $0\le\Re z\le1/8,\ |\Im z|\le1/8$，同一对数至少为 $2u\Re z/|u+z|^2\ge 3\Re z/4$。
故取固定小 $c_1>0$，对
$\log(|A(d z,\xi)|/C)+c_1 H P(z)$ 用最大值原理得
$$
             |A(d z,\xi)|\lesssim e^{-c_2 H\Re z}
$$
在上述小矩形中成立。$C$ 取圆盘与实段上界所需的较大常数。

## 最后一段用高阶差分

取 $\theta=c_0/2,\ r=\tau H^\theta$，任取固定正整数 $l$。在 $H$ 充分大时，$z=(j r+\mathrm i\tau\zeta)/d$，$1\le j\le l$，都在小矩形中。因此
$$
         |A(j r+\mathrm i\tau\zeta,\xi)|
                     \lesssim\exp(-c_2 H^\theta/L).
$$
把这 $l$ 个值外推到 $j=0$，误差用实方向 $l$ 阶差分的积分式和 (2)，得到
$$
 \begin{aligned}
      |A(\mathrm i\tau\zeta,\xi)|
       &\lesssim_l \exp(-c_2 H^\theta/L)
                        +r^l\tau^{-(1-c_0)l}\\
       &\lesssim_l \exp(-c_2 H^\theta/L)+H^{-\theta l}.
 \end{aligned}
$$
末步用 $\tau H\le c_*$。选 $\theta l\ge p$ 即得 (1)。在实缝和小矩形之间一直用未截断的配分。只有到最后一步才支付余模式矩的幂次。

## 只对部分颜色耦合

对 $1\le k\le N$，把本页的 $M,\overline M,\Delta,x,U,W,B,\mathcal C$ 全部限到前 $k$ 轴，$A$ 的归一系数改为 $\eta^k$，$\xi,u,w$ 也在 $\mathbb R^k$。则 (1)–(5) 仍成立，各处的 $N$ 作为次数时改为 $k$。核实所用输入。

* [部分轴的压强](catalog.md#归一常数与平方)给 $\eta^k Z_k\asymp1$，且 $e^{W_k}$ 下 $x_k$ 有相应的 $k$ 维剖面极限。对[全维矩阵的同幂误差](full.md#固定总次数后转移)先把其余轴反号平均，支付 $O(\eta^{k-N})$，即可将式中例外集概率做到任意固定幂。对矩界也一样，先用超过目标阶和维数损失的固定大阶再取根，缩小一次 $c_0$。因此 (2) 不变。
* 只在前 $k$ 轴耦合的真实竖边，沿该子空间任一方向为最大强度，仍满足[实铁磁图的锥条件](../../continuity/cone-source.md#实铁磁图)。故有径向根乘积。补偿图在紧集有正底的证明照[只留主模式 (6)](../duplicate/approach.md#同一场的竖边展开)，在 $k$ 维上完成高斯积分即可。实空间积分界仍是 (2)–(3)。对数关于 $|u|^2$ 凹，若在紧集内某半径平方处有上冲，则到其右侧长度一的区间末端仍有固定正底，由弦下界在前半区间保持至少一半的对数上冲，与积分界矛盾。于是上界也成立，复磁带和开缝步骤完全相同。
