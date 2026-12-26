# 同一角图的许多连接段，按生成树上仍分离的点计费

**研究推导，待复核。** 沿用[公共短步链](shell.md)的三维零场最近邻铁磁单位球面、有限整数 $N\ge3$、偶周期磁化率端点 $\beta_*$ 及周期极限态。未使用 W。写 $d(i,j)=1+|i-j|_\infty$，假设普通二点 $G(i,j)\lesssim d(i,j)^{-\lambda}$，$1<\lambda\le2$。给定第一平面平方振幅表 $a$，用含实际半径的条件 XY 二点 $g_a$。先对固定半径及次数在充分大偶周期图上计算。

## 一批可任意选择的端点

取大盒 $Q_{CR}$ 内 $2m+2$ 个有编号的点，允许重合。固定一种两两配法，写
$$
    F=\prod_{ij\text{ 为一对}}g_a(i,j).
$$
在有编号点的完全图上以距离 $d$ 取最小生成树，$s\ge1$，定义
$$
          U=\sum_{b\in{\rm tree}}\log d_b,\qquad
          V=\sum_{b\in{\rm tree}}\log\min(d_b,s).
$$
固定正整数 $n$ 和常数 $A>0$。除去 $O(R^{-A})$ 的振幅概率，在全部点表、配法、$s$ 上同时有
$$
              \boxed{\quad
       F\ \le C_m R^{(A+5)/n^2}
           \exp\!\left[\frac{3U}{n^2}
                       -\frac{\lambda}{n}(V-m\log s)\right].
                   \quad}                                          \tag{1}
$$
常数可再依赖 $A,n$。重合位置使树上相应的 $d_b=1$，无需按不同点另作假设。固定有限多个 $m$ 可以共用同一份好表。

逐对用[角二点平方数阶 (3)](../continuation/budget/response.md#同一张角图上的递推)得 $g_a(i,j)^{n^2}\le C_n\widehat{z_i^n\bar z_j^n}$，其中帽号表示给定 $a$ 的角期望。再用同一角图的 Ginibre 上控积，积分回原图，每项在每一编号处有 $n$ 根同号腿。令 $d_i$ 是第 $i$ 号到其它编号的最小距离。与真空逐对抽取，每根腿至少付 $d_i^{-\lambda/2}$，故
$$
                     \mathbb E_a F^{n^2}
                        \lesssim_{m,n}\exp(-n\lambda\sum_i\log d_i/2).
$$
半径 $t\in[1,s]$ 时，只连 $d\le t$ 的边，连通分量数为 $1+\#\{b:d_b>t\}$。非单点的每个分量至少占两个编号，故单点数至少为 $2\#\{b:d_b>t\}-2m$。对 $dt/t$ 积分得
$$
                     \sum_i\log d_i\ge 2 V-2m\log s .
$$
先对上式以前、用 $\sum_i\log d_i$ 给出的更强门槛取 Markov，不用对 $s$ 求并。固定树形及其边长二进档，由一枚根点沿树数位置，至多 $C_m R^3 e^{3U}$ 种。这里 $U$ 在档内只相差 $O_m(1)$，树形及配法只有有限种。以 $R^{A+5}e^{3U}$ 支付并集及 $O_m((1+\log R)^{2m+1})$ 档，得到 (1)。

## 交错的长段和连接段

给上述有编号的点排成
$$
                z_0,x_1,z_1,\ldots,x_m,z_m,y .
$$
每个 $x_i\to z_i$ 是长段，$l_i=d(x_i,z_i)\ge s$。每个 $z_{i-1}\to x_i$ 及最后的 $z_m\to y$ 是连接段，指标均 $\le C s^{1/\omega}$，$0<\omega<1$。置 $L=\sum_i\log l_i$，$F$ 取连接段角核的乘积。另给一棵经过所有**不同位置**的树 $\mathcal P$。定义
$$
                   W=\prod_{ij\in\mathcal P} d(i,j)^{-\lambda}
                                    \prod_{i=1}^m l_i^{-\lambda}.
$$
令 $u=3-\lambda$。对全部点位间距的固定二进档、相等关系及两棵树的形状，给定 $s$，则位置求和满足
$$
 \begin{aligned}
      \sum W F&\lesssim_m R^3
            \exp[-(\lambda-u)L+u(m+1)\log s/\omega],               \tag{2}\\
      \sum W F&\lesssim_m R^{3+(A+5)/n^2}
                 s^{-m\Gamma+(u+3/n^2)/\omega},
          \qquad
            \Gamma=\lambda(1+1/n)-(u+3/n^2)(1+1/\omega).
                                                                    \tag{3}
 \end{aligned}
$$
(2) 无需例外，(3) 使用 (1) 且取 $\lambda>u+3/n^2$。两式中的 $L$ 可取档内任一实际值。

确实将 $\mathcal P$ 用零对数长度的边补成全部编号的树，故 $\sum_{\mathcal P}\log d(i,j)\ge U$。按生成树数位置，只留下 $C_m R^3\exp(u U-\lambda L)$。另一方面，交错的长段、连接段也是一棵编号树。逐个门槛看连通分量数，最小生成树在该门槛以上的边数至多为这棵树相应的边数。因此
$$
       U\le L+(m+1)\log s/\omega+O_m(1),\qquad
       U-V\le L-m\log s+(m+1)(1/\omega-1)\log s+O_m(1).
$$
只用 $F\le1$ 和首式即得 (2)。代入 (1) 以后，需估计
$$
         (u+3/n^2)U-\lambda L-(\lambda/n)(V-m\log s).
$$
先用次式下控 $V$，此后 $U$ 的系数 $u+3/n^2-\lambda/n$ 非负时用首式上控。得到
$$
        -(\lambda-u-3/n^2)L+
             (m+1)\big[(u+3/n^2)/\omega-\lambda/n\big]\log s+O_m(1).
$$
若 $u+3/n^2-\lambda/n<0$，则需另加条件。这里其实总有 $u\ge1$ 且 $\lambda/n-3/n^2\le\lambda^2/12\le1/3$，系数为正。最后 $L\ge m\log s$ 即得 (3)。

例如 $\lambda=99/50$，$u=51/50$，$\omega=461/500$，$n=6$，则 $\Gamma>1/200$。在 (3) 仅有 $\log s$ 与 $\log R$ 可比、且长段数充分多时才可吸收全盒求并的 $R^{(A+5)/n^2}$。[逐次降低门槛](quantitative.md)将分别使用 (2) 和 (3)。
