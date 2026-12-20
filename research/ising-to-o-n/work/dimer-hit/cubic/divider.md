# 删去两个测量端点后分离时的锐系数

设 $N\ge5$，有限零场铁磁单位球面图，耦合可任意非负。记 $C_{ij}=s_i\cdot s_j$、$g_{ij}=\langle C_{ij}\rangle$。取四个互异标签 $p,q,i,j$。若删去 $p,q$ 后，$i,j$ 分属不同正耦合连通分量，则
$$
 \boxed{\qquad
       N\operatorname{Cov}(C_{pq},C_{ij})
                  \le g_{ip}g_{jq}+g_{iq}g_{jp}.
 \qquad}                                                             \tag{1}
$$
允许两张分离图各自任意大，且都可同时接到 $p,q$。若两侧分别只接 $p$ 和 $q$，且 $p,q$ 本身独立，则 (1) 取等。例如只给 $ip,jq$ 两边正耦合即可。因分离要求，$ij$ 在原图上是未加的键，(1) 也可读成在 $ij$ 上从零开始增边的导数上界。

双侧的有限常数见[两个钉点](two-pin.md)。本页着重改进正上端的系数。$N=2,3,4$ 时，即使没有分离条件，(1) 也已由[两轴比较](../../os/cluster.md)和[三、四分量比较](../../os/vector/cluster.md)中的分量符号得到。

## 给一条腿的有效角核

令 $e=s_p,f=s_q,t=e\cdot f$。给定 $e,f$，写
$$
 m_i=x_i(t)e+y_i(t)f,\qquad m_j=x_j(t)e+y_j(t)f
$$
为两个条件均值。记 $\rho$ 为 $t$ 在整图里的律，$r=\mathbb E_\rho t$，$K$ 为相对于独立均匀两端的内积律 $\nu_N$ 的密度。以下省去期望与协方差的 $\rho$ 下标。

由[两端角核](angle.md)，$x_i,y_i$ 均非负不增。在 $-1<t<1$ 记 $A=-x_i', B=-y_i'$，则
$$
 A^2+B^2+2tAB\le 2y_i A,\qquad
 A^2+B^2+2tAB\le 2x_i B,                                             \tag{2}
$$
另一组同样成立。

还要用一个不随角度变号的导数。只看含 $i$ 的分量及它到两端的耦合，写 $K_i(t)$ 为未归一化的角权。则
$$
 K_i x_i,\quad K_i y_i \quad
         \text{均为非负不减且对数凹的函数或恒零}.                    \tag{3}
$$
为证此点，记该分量的外场为 $A_k e+B_k f$，$A_k,B_k\ge0$。取三根正交轴 $X,Y,Z$，写 $\zeta=Y+\mathrm i Z$，按双线性点积代入
$$
           e=X+\tfrac{1+t}{2}\zeta,\qquad f=-X+\bar\zeta .
$$
二者平方为一且点积仍为 $t$。由[反向实场公式](../../longitudinal-zero/terminal.md#反向实场和两种荷源)，所得配分函数是有实场 $(A_k-B_k)X$ 的内图在两种荷源 $p_k=(1+t)A_k/2,\ q_k=B_k$ 上的值。积分中插入 $\zeta\cdot s_i$，未归一化结果是 $2K_i y_i$。确实，先对内点作球面矩配对，带一条向量腿时只可能接到 $e$ 或 $f$，再用 $\zeta\cdot e=0,\ \zeta\cdot f=2$。这也说明代入复向量与实角的系数一致。另一方面它是对正荷源的 $\partial_{p_i}$，故由[单侧荷源的导数对数凹性](../../phase-diagram/charge.md)及其非负系数得 (3)。交换 $e,f$ 给出 $K_i x_i$。有隔离的零项时，以下乘到它的式子直接取零。

整图角权为各个分量角权与直接边权之积，差一个正常数。因 $i,j$ 分离，若 $\phi$ 是 $x_i,y_i$ 之一，$\psi$ 是 $x_j,y_j$ 之一，
$$
            K\phi,\quad K\psi,\quad K\phi\psi
$$
都满足 (3) 的性质。特别 $\mathbb E[t\phi],\mathbb E[t\psi]\ge0$。最后一个乘积使用两张不同分量的导数，不能由单个核的一次对数凹直接推出。

## 交叉项

令 $L=\phi\psi$ 不恒零。按 $L$ 对 $\rho$ 重权，记新的均值为 $b=\mathbb E[tL]/\mathbb E L$。因 $K L$ 不减且 $L$ 不增，$0\le b\le r$。又因 $K L$ 对数凹，用[同均值指数倾斜的二阶比较](angle.md#球谐估计)，
$$
             N\mathbb E[t^2 L]\le(1+(N-1)b^2)\mathbb E L .
$$
故
$$
       N\operatorname{Cov}(t,t\phi\psi)
            \le (1+(N-1)b^2-Nrb)\,\mathbb E[\phi\psi]
            \le \mathbb E\phi\,\mathbb E\psi+
                                      \operatorname{Cov}(\phi,\psi). \tag{4}
$$
对交叉的两项 $x_i y_j$、$y_i x_j$ 分别用此式。剩下的两个协方差由不乘 $t$ 的两项抵消。

## 用平行项支付变化量

对 $-1<s<t<1$ 写 $\Delta x=x_i(s)-x_i(t)$、$\Delta y=y_i(s)-y_i(t)$ 和 $d=t-s$。若 $s\ge-1+2/N$，(2) 左侧不小于 $(1+\min(s,0))A^2$，故
$$
                        \Delta x\le Nd\,y_i(s).                       \tag{5}
$$
对任意 $s$ 还有第二个估计。由 $(A-B)^2\le2 y_i A$，积分再用 Cauchy 得
$$
       \Delta x\le \Delta y+\sqrt{2y_i(s)d\,\Delta x}
                   \le y_i(s)+\sqrt{2y_i(s)d\,\Delta x}.
$$
解二次式得到
$$
              \Delta x\le y_i(s) F(d),\qquad
                F(d)=1+d+\sqrt{d^2+2d}.                              \tag{6}
$$
$F$ 凹，$F(d)/d$ 递减。若 $y_i(s)=0$，直接有 $\Delta x=0$。

令 $L=y_i y_j$，$\Delta L=L(s)-L(t)$，则
$$
                 y_i(s)(y_j(s)-y_j(t))\le\Delta L .
$$
所以 $s\ge-1+2/N$ 时由 (5) 得
$$
         \Delta x\,(y_j(s)-y_j(t))\le N(t-s)\Delta L .
$$
在 $s<-1+2/N$ 时，固定 $s$，对 $t>s$ 按 $\Delta L\,d\rho(t)$ 积分。若总质量不为零，归一化后记均值为 $\mathbb E_*$。因截去低端且所乘权随 $t$ 不减，
$$
                 \mathbb E_* d\ge r-s\ge -s\ge 3/5 .
$$
又 $F(3/5)<3$，故 $\mathbb E_*F(d)\le F(\mathbb E_*d)\le N\mathbb E_*d$。由 (6) 得到与前一情形相同的积分上界，总质量为零时也成立。最后对 $s$ 积分并用协方差的双份公式，得到
$$
 \begin{aligned}
        \operatorname{Cov}(x_i,y_j)&\le -N\operatorname{Cov}(t,y_i y_j),\\
        \operatorname{Cov}(y_i,x_j)&\le -N\operatorname{Cov}(t,x_i x_j).
 \end{aligned}                                                        \tag{7}
$$
第二条由对换 $x,y$ 得到。这里用分量数的具体下界只在 (6) 后的小段。

## 合并

两点给定 $e,f$ 后独立，所以
$$
 N\operatorname{Cov}(C_{pq},C_{ij})
   =N\operatorname{Cov}\big(t,x_i x_j+y_i y_j+t(x_i y_j+y_i x_j)\big)
   \le \mathbb E x_i\,\mathbb E y_j+\mathbb E y_i\,\mathbb E x_j ,
$$
用到了 (4)、(7)。又 $g_{ip}=\mathbb E[x_i+t y_i]\ge\mathbb E x_i$，
$g_{iq}\ge\mathbb E y_i$，另一侧相同，故得 (1)。

同一论证允许 $i,j$ 各自改成分居两侧的非负线性组合，其中每一侧的若干分量均可合在一起，另一侧不使用这些分量。也可直接在 (1) 求和。该方法尚未控制 $i,j$ 同处一个分量时的条件协方差。
