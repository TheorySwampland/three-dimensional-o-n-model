# 二元三次式有二重因子时的全段长度

**实变量定理，研究推导待复核。** 在[二维速度方程](annulus.md#陈述)中，用[矩阵映射的单射性](ray.md#在任意固定厚度的范围内)代替 $B(x)x$ 无非零解，即只要求
$$
              \mu=\min_{|x|=1}\|B(x)\|>0 .
$$
则仍有
$$
       \boxed{\quad
       \int_0^L |v(t)|\,dt
       \le C\big(\|S(0)\|+\|S(L)\|+
                       \sqrt{|v(0)|}+\sqrt{|v(L)|}+H^{-1}\big).
       \quad}                                                       \tag{1}
$$
和[无重因子的估计](length.md)相比，此处使用两端的矩阵，允许在一段显著位移上平方速度一直很小。证明要点是这时矩阵的大小须单调经过该段。

写 $d\ell=\gamma\,dt=(|v|+p^{-2})dt$，$d\omega=p^{-2}dt$。仍有 $|R'|\le C_0\gamma$。沿任一列 $\sup R+\epsilon\to0$ 保留[三次函数 $P$ 及导数界 (3)](length.md#随速度和矩阵一起构造三次函数)，因其构造只用线性左逆。用 $\delta\to0$ 表导数界内的小系数。以下常数只依赖方程的固定数据。

## 第一条估计

任取 $0<c<C$，若子段 $J$ 上 $c h\le R\le C h$，则
$$
                    \ell(J)\le C_{c,C}(h+\omega(J)).
                                                                    \tag{2}
$$
取固定 $M>1+(C-c)/\mu$。在 $J$ 中每段 $\ell(I)=Mh$ 上，
$$
          \omega(I)\ge c_1 h\quad\text{或}\quad
                    \int_I |v|^2\,dt\ge c_1 h^3
$$
有统一 $c_1>0$。否则取两项同时趋于相应小量的反例列，用[单向穿行 (3)](ray.md#在任意固定厚度的范围内)，得到 $M\le(C-c)/\mu$，矛盾。按 $\ell$ 顺序分段，每个完整段 $I=[u,w]$ 有
$$
          c_1h^3\le P(w)-P(u)+C_2\delta Mh^3+h^2\omega(I)
$$
确实平方积分加 $h^2\omega(I)$ 至少为 $c_1 h^3$。取 $\delta$ 足够小吸收，合并完整段只付 $P$ 总端差 $O(h^3)$。末段留 $Mh$，即得 (2)。

## 一次达到最大值再返回

存在固定 $\lambda\in(0,1/4)$ 和 $c_2>0$。若 $J$ 上的最大值为 $h$，两端 $R\le\lambda h$，则在围住一枚最大点、从左侧最后一次到达 $\lambda h$ 至右侧第一次回到 $\lambda h$ 的子段 $J_*$ 上有
$$
                             \omega(J_*)\ge c_2 h.                  \tag{3}
$$
只需在 $J$ 本身满足端点条件时证明 $\omega(J)\ge c_2 h$。再将此事用于 $J_*$ 即得。

若不成立，选一列两端 $R/h\to0$ 且 $\omega(J)=o(h)$ 的反例，$\sup R+\epsilon\to0$。固定 $0<\alpha<1/2$，围住同一枚最大点保留 $R\ge\alpha h$ 的那一次完整通过 $J_\alpha$。由 (2)，其 $\ell$ 至多 $C_\alpha h$，故按三次函数的导数界
$$
          \int_{J_{1/2}} |v|^2\,dt
             \le\int_{J_\alpha}|v|^2\,dt
             \le C_3\alpha^3 h^3+C_\alpha\delta h^3.
$$
$C_3$ 与 $\alpha$ 无关。先沿反例列，再令 $\alpha\downarrow0$，得最左侧为 $o(h^3)$。又 $C_0\ell(J_{1/2})\ge h$，因为大小由 $h/2$ 达到 $h$ 再回到 $h/2$。由 (2) 可取子列使 $\ell(J_{1/2})/h$ 有有限正极限。于是[单向穿行](ray.md)给 $R/h$ 的严格单调极限。这与两端同为 $1/2$ 矛盾。

## 同一份端点余量只计有限次

令 $h_*=\max R$。由 (3)，
$$
           h_*\le C\big(R(0)+R(L)+\omega([0,L])\big).
                                                                    \tag{4}
$$
按 $h=2^{-j-1}h_*$，$j=0,1,\ldots$，估计 $\{h\le R\le2h\}$ 的 $\ell$。取
$$
        \{\lambda h<R<2h/\lambda\}
$$
中碰到该带的连通分支，记数目为 $N_h$。对每一分支的闭包用 (2)，得
$$
    \ell\{h\le R\le2h\}
       \le C_\lambda\big(h N_h+
                       \omega\{\lambda h\le R\le2h/\lambda\}\big).
                                                                    \tag{5}
$$
在固定 $h>0$ 时，由 $R$ 的一致连续性，所计分支有限。第二项对 $h$ 求和只付固定倍。对第一项分三类。

* 两端都在低界 $\lambda h$ 的分支，最大值 $A\ge h$，由 (3) 其 $\omega$ 至少为 $c_2 A$。这些分支对每个 $h$ 互离，且 $R$ 在上述固定倍数区间内，故所计 $h$ 的总和由 $C_\lambda\int d\omega$ 上盖。
* 含原段端点或闭包碰该端点的分支，每个 $h$ 至多两个，付 $O(h_*)$。
* 其余分支至少碰上界 $2h/\lambda$。把每个这样的分支配给一只 $\{R>2h\}$ 中到达 $2h/\lambda$ 的连通分支 $I$。具体取所计分支中从 $2h$ 到上界之间的一段，按任一方向。每个 $I$ 至多被配两次，因为一段须从 $I$ 的一端走到从该端看首次碰上界。$I$ 若接触全段端点，每个 $h$ 仍只付 $O(h)$。否则置 $A_I=\max_{\overline I} R$。两端均为 $2h\le\lambda A_I$，按 (3) 只需在 $I$ 内 $R\ge\lambda A_I$ 处计费，
$$
      h\le c_2^{-1}\frac h{A_I}
                        \int_{I\cap\{R\ge\lambda A_I\}}d\omega
               \le c_2^{-1}\int_{I\cap\{R\ge\lambda A_I\}}
                                            \frac hR\,d\omega .
$$
    每个固定 $h$ 时这些 $I$ 互离。故即便同一时刻被不同档读出，总系数也至多常数乘 $\sum_{2h<R(t)}h/R(t)\le1$。

对 (5) 求和并用 (4) 以及 $\int d\omega\le2/H$，得到 (1)。第二条估计使用真实的两端费用，故不须事先保证每次达到最大值时的速度已经高于截断误差。
