# 弱正场中长开链的净热响应

取[长键响应](response.md)的模型，固定 $0<a<\beta_*<b<\beta_{\rm ord}$。本页研究这项阈值分离假设的后果。下文两种取参方法一般给不同的逆温度。开链从均匀正场产生，有限图上一切计数都先在同一温度与同一场强进行。与[无场的返回游走](../phase-diagram/maximum.md)所读的体积大偏差不同。

记 $M=M_\beta(h),P=P_\beta(h)$ 为[正场磁化与压强增量](field.md)，$D(r)=D_{\beta,h}(r)$ 为点积增量。$X$ 沿场，$Y$ 是一个横向分量。令
$$
 K(x)=\nu_{\beta,h}(Y_0Y_x),\quad
 H(x)=\operatorname{Cov}_{\nu_{\beta,h}}(X_0,X_x),\quad
 B(x)=\nu_{\beta,h}(X_0X_x-Y_0Y_x),\quad z=hM.
$$

## 两种必要的温度选择

任意充分小的 $u>0$，在 $u^6<h<u$ 中都能选 $h$，再取 $\beta\in(a,b)$，使
$$
 \boxed{\qquad
 \frac{h\partial_h M}{M}\le \frac23,\qquad
 z\ge cP_{\beta_*}(h),\qquad
 c\le \partial_\beta\log P\le C\log(1/h).
 \qquad}                                                          \tag{1}
$$
并且保留[长键响应 (2)](response.md#主结论)的全部增长下界。另可选一组 $(\beta,h)$，使
$$
 \boxed{\qquad
 \frac{h\partial_h M}{M}\le \frac23,\qquad
 z\ge cP_{\beta_*}(h),\qquad
 c\le \partial_\beta\log M\le C\log(1/h).
 \qquad}                                                          \tag{2}
$$
此时不要求 (1) 的压强温度导数界。在两种选择下 $M\to0$，因为 $[a,b]$ 上零场的平移不变态唯一且无磁化，取任意逆温聚点并令 $h\to0$ 即可。也有 $z/h^{3/2}\to\infty$。

### 正场微分

在正参数紧集上，周期磁化对 $h$ 的导数收敛到 $\sum_x H(x)$。这是[正场指数尾](../ising-ii/positive.md#加权旋转)和 $|H|\le K$ 的直接结果。逆温导数同样收敛，逐键用[三分量的估计](../os/vector/qubit.md)与[其余分量的估计 (2)](../os/vector/energy.md#两轴与能量)，绝对值由固定倍的两端横向核之和控制，相邻窗口另用有界性。有限项收敛允许参数同时变化，因为正场平移不变态唯一。故导数均连续，确为热力学函数的导数。由有限周期凸性和 [Ward 行和](../embedding/uniform.md#横向二点的二阶空间矩)，
$$
       0\le \partial_h M\le M/h,\qquad P\le z\le2P .
$$

### 截断的权

令 $c_0=2/(b-\beta_*)$，$T=8\log(1/u)$，$d=\beta_*+(1-1/T)/c_0$。在 $[a,b]$ 定义正的连续可微函数
$$
 w(t)=
 \begin{cases}
  [1-c_0(t-\beta_*)]^{3/4},& t\le d,\\
  T^{-3/4}\exp[-3c_0T(t-d)/4],& t\ge d .
 \end{cases}
$$
有 $w(\beta_*)=1$，$w(a)\le C$，$w(b)\le u^6$，且
$$
 c\le -w'(t)/w(t)\le C\min\{T,w(t)^{-4/3}\}.
$$
在全部 $u^6\le h\le u$ 上，最大化 $w(t)P_t(h)$ 或 $w(t)M_t(h)$。两种函数的最大点都在开区间 $(a,b)$。事实上，左端 $P_a(h)\le C h^2,M_a(h)\le C h$，右端未乘权前分别至多 $h,1$。用 $h^{1/2}\ge u^3$ 及[端点下界 (2)](field.md#不可和时的积分下界)，端点都严格劣于 $\beta_*$。在各自的最大点求逆温导数，得到 (1) 或 (2) 的最后一对不等式。与 $t=\beta_*$ 比较即得 $z$ 的下界。在压强最大点还得到
$$
 \partial_\beta\log P\le C(P/P_{\beta_*}(h))^{4/3}.
$$
将这个式子代进[长键响应的证明](response.md#正场尺度外的所有长键)，即保留该处 (2) 的下界，常数可依赖 $a,b$。

### 在同一个点选场导数

先看磁化最大值 $U(h)=\max_{[a,b]}w(t)M_t(h)$。它在所用闭场区间上正且 Lipschitz，有 $U(u)\le C$，$U(u^6)/u^3\to\infty$。在可微处，其导数等于任一最大项的导数。因
$$
 \int_{u^6}^u\frac{hU'(h)}{U(h)}\,\frac{dh}{h}
    =\log\frac{U(u)}{U(u^6)}
    \le 3\log(1/u)+O(1),
$$
存在可微点满足 $hU'/U\le2/3$，证毕 (2)。

改看凸函数 $F(h)=\max_{[a,b]}w(t)P_t(h)$。在区间内部的右导数 $G=F'_+$ 正且不减，上界为 $C$，下界为 $F(h)/h$，故 $G(u^6+)/u^3\to\infty$。单调函数 $\log G$ 的几乎处处导数的积分至多为其总增量，同样可选 $h$ 使 $G$ 在此点可微且 $hG'/G\le2/3$。此时 $F$ 在该点有二阶 Taylor 展开，系数为 $G,G'$，这是对单调导数积分得到的。任一最大项 $w(\beta)P_\beta$ 在下方相切，故 $w(\beta)M=G$、$w(\beta)\partial_h M\le G'$，得 (1)。两个构造中满足导数要求的场集均可取对数长度至少 $c\log(1/u)$，只须将上述积分上界与 $5\log(1/u)$ 的区间长度比较。

## 正比例的远端和开链长度

正场偶周期配对图令 $J$ 为全图场腿数，$K_{\rm tot}$ 为普通边副本总数。先把图按 $J$ 乘权，再均匀选一枚场腿，沿其配对走到另一场腿。取端点位移为 $x$，普通边步数为 $\ell$。允许两枚场腿在同点直接相接。下标 $L$ 表示周期边长，$\mathbb E_L^\circ$ 为这种取样，$\mathbb E_L$ 为未乘权正场图的期望。由配对展开
$$
 \Pr_L^\circ(x=y)=h K_L(y)/M_L,\qquad
 \mathbb E_L^\circ\ell=\frac{6\beta B_L(e_1)}{hM_L}.                  \tag{3}
$$
在第一式把起止场腿改成两枚 $Y$ 标签，它们必须彼此相接，选择次数抵消场腿阶乘，分母为 $\mathbb E_L J=L^3 h M_L$。二式用[染色计数](../phase-diagram/infinite.md#一加场再撤场)，每条边在开链上的副本期望为 $\beta B_L(e_1)$，所有场腿作起点时每条开链的长度都计两次。

两种取参都给
$$
 0\le K(x)-H(x)=M^2-B(x)\le\min\{M^2,2K(x)\},\qquad
 \sum_x (K(x)-H(x))\ge M/(3h).
$$
第一步用纵横支配及 $B(x)\ge0$，后者可在有限图由配对看出，两个纵标签彼此配到的项恰为横向二点，余项都非负。求和用 Ward 等式和 (1) 或 (2)。半径 $r=c_1 z^{-1/3}$ 的盒子体积乘 $M^2$ 至多为 $M/(6h)$，只须 $c_1$ 固定充分小而 $u$ 充分小。由 (3) 得
$$
 \liminf_{L\to\infty}\Pr_L^\circ(|x|_\infty>r)\ge1/12,\qquad
 \mathcal L:=\lim_{L\to\infty}\mathbb E_L^\circ\ell
             =\frac{6\beta B(e_1)}{z}\ge c z^{-1/3}.                \tag{4}
$$
长距离用最短周期代表即可。特别地，平均每点开链副本数 $3\beta B(e_1)=z\mathcal L/2\ge c z^{2/3}$。

## 同温的闭环补偿

在 (1) 取参下，令 $d_0$ 为零场每点平均普通边副本数，$d_{\rm cl}$ 为正场每点闭环副本数，均取周期极限。由逐色计数
$$
 d_0=3\beta\pi_\beta(s_0\cdot s_{e_1}),\qquad d_{\rm cl}=3N\beta K(e_1).
$$
因此有
$$
 \boxed{\qquad
 c\le\mathcal L-\frac{2(d_0-d_{\rm cl})}{z}
      =\frac{2\beta\,\partial_\beta P}{z}
      \le C\log(1/h).
 \qquad}                                                          \tag{5}
$$
第二项表示将闭环密度的损失按每条正场开链均摊，因为每点有 $z/2$ 条开链。由 (4)，其与 $\mathcal L$ 的比值趋于一，差的相对量最多为 $C z^{1/3}\log(1/h)$。

## 同场下只删一条链

在 (2) 取参下，普通边及场腿分别求导给
$$
 \begin{aligned}
 \lim_L(\mathbb E_L^\circ K_{\rm tot}-\mathbb E_L K_{\rm tot})
               &=\beta\,\partial_\beta\log M,\\
 \lim_L(\mathbb E_L^\circ J-\mathbb E_L J)
               &=1+h\,\partial_h\log M .
 \end{aligned}
$$
这是对 $\mathbb E_L J=L^3hM_L$ 求对数导数，使用正场微分一节的收敛。令
$$
 \mathcal D=\lim_L
       \left[\mathbb E_L K_{\rm tot}-\mathbb E_L^\circ(K_{\rm tot}-\ell)\right].
$$
则
$$
 \boxed{\qquad
 c\le\mathcal L-\mathcal D\le C\log(1/h),\qquad
 \lim_L\big[\mathbb E_L J-\mathbb E_L^\circ(J-2)\big]\ge1/3 .
 \qquad}                                                          \tag{6}
$$
这里扣除一条开链后，剩余图相对普通正场图还要少掉至少 $1/3$ 枚场腿。也可将剩余图解释为按这条链的访问记录升维，仍只在原来的 $N$ 维做相互作用和加场。确实两端的选择与各步的副本选择抵消阶乘后，每次访问抽掉一对半边，余下的球面分母从相应的升维数起算。

故若能对无序内区的正热响应点，证明 (5) 或 (6) 中任一净增长量相对 $\log(1/h)$ 必趋于无穷，就足以排除阈值分开。只须处理 (4) 的远端概率有统一下界、$z/h^{3/2}\to\infty$ 的情形。(5) 在正场图与零场图之间比较，(6) 仅在正场图上用场腿数乘权。相对误差趋零与净增长仍可有对数大小相容，尚待排除。
