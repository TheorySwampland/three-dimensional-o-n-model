# 每端直到任意小于一次幂半径的正热响应

研究推导，待复核。三维零场最近邻单位自旋模型，偶周期极限，$|\beta-NG_0|\le C_0$，$N$ 足够大。令 $C_{ij}=s_i\cdot s_j,\ g(x)=\langle C_{0x}\rangle,\ b=\beta/N$，并令
$$
   S_a(z)=\frac{\beta}{2g(a)}\sum_{l\sim z}
                    \operatorname{Cov}(C_{0a},C_{zl}).
$$
每条边平分到两端。令 $D^*$ 为[访问核](../../../ising-to-o-n/work/phase-diagram/renewal.md#二严格正的访问核)乘 $b/G_0$，即 $\widehat{D^*}=2b h/(h*h),\ h=\widehat U,\ U=\mathcal L^{-1}$。以下 $|z|$ 用欧氏范数，$\langle z\rangle=1+|z|_\infty$。

## 结论

固定 $7/8\le\lambda<1$，$H=N^\lambda$，取 $|a|_\infty\ge H$，且 $g(a)\ge N^{-14}$ 或满足[指数长度条件 (2)](length.md#归一化的内插)。**不可和点不需任何分母条件。** 则
$$
 \boxed{\quad
        2 S_a(z)=D^*(z)-\mathbf1_{z=0}
                       +O_*\!\left(\frac1{H\langle z\rangle}\right)
                        \qquad (|z|\le cH).
 \quad}                                                              \tag{1}
$$
$\lesssim_*, O_*$ 允许固定的 $\log(2N)$ 幂。因而对任意 $0<\epsilon<1$，在 $|a|_\infty\ge N$ 且满足上述远源条件时，
$$
 \boxed{\begin{gathered}
       S_a(z)\ge c\langle z\rangle^{-2}\qquad (|z|\le N^{1-\epsilon}),\\
       \sum_{|z|\le r} S_a(z)
                     =\left(\frac{16b}{\pi}+o(1)\right) r
                \qquad(1\ll r\le N^{1-\epsilon}).
 \end{gathered}}                                                     \tag{2}
$$
另一端同样成立。可将 $|a|_\infty\ge N$ 降为 $|a|_\infty\ge N^{1-\epsilon'}$，$0<\epsilon'<\min(1/8,\epsilon)$。此处 $N\to\infty$，与 $g(a)$ 的大小无关。相比[原区域](../../../ising-to-o-n/work/phase-diagram/renewal.md#一真实变温的局部项)，正号半径指数从 $1/8$ 提高到任意小于一。

## 外测试的误差

用[归纳闭合](propagate.md)，取 $n=N,\ P=H^2/N,\ r_0=c H/\log^5(2N)$。[点源的扩展](length.md)适用。注意 $P=o(r_0)$。在 $Q_{cH}$ 内用[响应方程](response.md#两次求导)
$$
 b\mathcal L_i R_{ij}
       =\mathbf1_{i=0}w_j-D_i g(i-j)+E_{ij}/N,\qquad
   w_j=g(a-j)/g(a),\qquad D_i=\mathbf1_{i=0}+2S_a(i).
$$
有 $|D_i|\lesssim_*K(i)+P^{-2}$ 和 $|R_{ij}|\lesssim_*\langle i\rangle^{-1}+\langle j\rangle^{-1}+P^{-1}$，$K(i)=\langle i\rangle^{-2}$。

在 $z$ 作半径 $r_0$ 的[对角测试](../../../ising-to-o-n/work/phase-diagram/diagonal.md)，记为 $T^z$。我们需要
$$
              |\sum_{ij}T^z_{ij} E_{ij}|
                      \lesssim_*\langle z\rangle^{-1}+P^{-1}.         \tag{3}
$$
细述所用的双窗界。按到测试中心的较大距离 $t$ 及间距 $s$ 作光滑二进分割，两者加一，质量为 $O(s^2/t)$，对每层用尺度 $s$ 的双窗。

* 不限位置时，[归纳步骤 (1)](propagate.md#先提高单源上界)的 $S$ 用新单源的 $P$ 代替，给 $O_*(s^{-2}+1/(sP))$。该文最后一节也用过这个替换。具体地内测试半径取 $s$，只需[窄内窗](tight.md)。
* 置 $L=\min(\langle z\rangle/C_1,P)$，取足够大的固定 $C_1$。$t\le c'L$ 时改用[同文 (2)](propagate.md#先提高单源上界)，给 $O_*(1/(sL))$。这里 $L$ 可变，因为半径 $h=(sL^2)^{1/3}$ 的各次偏移都可以离原点至少 $L$，单源恰有 $O_*(L^{-2}),O_*(L^{-1})$ 两界。$t_{\rm in}\le Cs$ 仍用窄内窗，$t_{\rm in}\ge s$ 用[宽内窗](loose.md)在新单源界下的第二次用法，$d^{3/2}\lesssim L\sqrt s$ 且 $d\lesssim L\le P$。其余项及 $M_h$ 的迭代只用 $s\le L\le P$，不需原来的 $L=P^2/n$。

乘层质量，较小 $t$ 给 $O_*(1/L)$，其余 $O_*(1/L+1/P)$。这证明 (3)，小到无内层的 $L$ 也已包括。

## 用真实二点代替格林核的费用

[按双窗分部](reflect.md#允许稍微偏心的对称源)给 $|b\sum T^z_{ij}\mathcal L_i R_{ij}|\lesssim_* H^{-2}$，只用每个尺度 $s$ 的 $R$ 平均为 $O_*(1/s)$。第零行给 $D^*(z)+O_*(H^{-2}+1/(H\langle z\rangle))$，这是[行的一次矩](mass.md#对角读数与远点的关系)及 $|w_j-1|\lesssim_* |j|/H$。由 (3) 及 $NP=H^2$，除去换核的费用，已得 (1)。

换核费用至多
$$
     (M*|D|)(z),\qquad
     M(u)=\frac{C}{N}K(u)\mathbf1_{|u|\le C r_0}
$$
由 $|g-G|\le C/N$ 和测试的绝对行和即得。因此先有 $|D|\lesssim_* K+H^{-2}+M*|D|$，卷积项的常数可并入 $M$。用
$$
 \|M\|_1\lesssim H/N,\qquad
 (M*K)(z)\lesssim 1/(N\langle z\rangle)
                       \lesssim (H/N)K(z)\qquad (|z|\le C H)
$$
迭代固定 $k>4/(1-\lambda)$ 次即可。每次内缩 $C r_0$，最后用粗界 $O(1)$。故 $|D_z|\lesssim_* K(z)+H^{-2}$。再代回一次，换核费用也在 (1) 以内。

由[访问核的严格正性及远处系数](../../../ising-to-o-n/work/phase-diagram/renewal.md#二严格正的访问核)，$D^*(z)-\mathbf1_{z=0}\gtrsim K(z)$，且 $D^*(z)=(8b/\pi^2+o(1))|z|^{-2}$。取 $\lambda>1-\epsilon$，则 (1) 的误差在 (2) 的范围内一致为 $o(K(z))$。球内对半径二次倒数求和得 (2)。

## 任意小正磁化的导数

取任一有序点，$\nu$ 为沿 $T$ 轴的定向纯态，$m=m_*(\beta)>0$。置
$$
          S_\infty(z)=\frac{\beta}{2m}
                                \sum_{l\sim z}\operatorname{Cov}_\nu(T_0,C_{zl}).
$$
由周期极限的定向分解及纯态混合，固定 $N$ 后令 $a\to\infty$ 即有 $S_a(z)\to S_\infty(z)$。确实点积和它们的积可在任一定向态计算，把远点自旋换成 $m e_T$，分母趋于 $m^2$。故 (1)、(2) 对 $S_\infty$ 成立，常数在本页温区内与 $m$ 无关。由[纯态导数的绝对求和](../thermal/mixed.md#结论)，得到
$$
    \frac{\beta m'(\beta)}{m}
         =\left(\frac{16 b}{\pi}+o(1)\right)r+
                     \sum_{|z|>r}S_\infty(z)
                         \qquad(1\ll r\le N^{1-\epsilon}).
$$
例如若有有序分支在右端失序，则其临近右端的某些内点上，尾和必须低于 $-(16 b/\pi-o(1))r$，否则导数不可能为负。每个固定 $N$ 的尾和收敛仍不足以排除这样的负值，因绝对求和常数未对临近端点的温度一致。
