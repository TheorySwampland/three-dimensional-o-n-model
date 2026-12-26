# 四阶加权的离点和与角平均

**原格推导，待复核。** 沿用[两动量差](difference.md)的 $N,U,K,\sigma,d$，取任意 $0<\beta\le\beta_\chi$。以下常数对温度一致。和式中的格点位移都按相应的键中点格，张量配对逐矩阵元完成。

## 结论

对 $R\ge1$ 有
$$
 \boxed{\qquad
   \sum_{|x|\le R}|x|^4 |K_{ij}(x)|\le C R^4 d(R).
 \qquad}                                                           \tag{1}
$$
直接对[点态界 (2)](difference.md#结论)分壳求和会损失一个对数。另有一条极限推论。若 $R\to\infty$，$\sup_R R d(R)<\infty$，令 $T$ 为任意光滑紧支矩阵测试，在零点至三阶的导数全为零，且
$$
      \int_{O(3)} O^{\mathsf T}T(Ox)O\,dO=0.
$$
则
$$
          \lim_R R\sum_{x,i,j} K_{ij}(x) T_{ij}(x/R)=0 .            \tag{2}
$$
因此格点碰撞即使留下四次项，也不会留下各向异性的四次项。

## 整层与有权选尺度

写 $r_j=2^j$，先取 $R=2^n$，$0\le j\le n$。记
$$
 P(s)=-\sum_{y\in\mathbb Z^2} K_{11}(s,y),\qquad
 w_j=r_j^7 N(r_j),\qquad W=\sum_{j=0}^n w_j,\qquad b=R^4d(R).
$$
$P$ 是正转移矩，按[整层公式 (4)](difference.md#一层只漏掉库仑项)，对每个固定 $t>0$，有
$$
            \sum_{j=0}^n r_j^5 P(\max(1,\lfloor t r_j\rfloor))
                        \le C_t b .                                \tag{3}
$$
对于 $r_j$ 足够大，每个被积核由 $C_t r_j^5 \tanh(E/2)e^{-t r_j E/2}$ 上盖，$v=e^{-E}$。当 $E\le1$ 时求和得 $C_t\min(R^4,E^{-4})$，受 $C_t R^4(x_R/(x_R+\lambda))^2$ 控制。$E>1$ 时，从 $t r_j\ge 8$ 开始的和至多 $C_t e^{-2E}$，仍有同一上盖。有限个其余半径可用 $P(s)\le C$ 和 $b\gtrsim1$。这就证明 (3)。

取 $0<\epsilon<1$。引入权
$$
 m_j=\sum_{i=0}^n 2^{-\epsilon|i-j|} w_i
                         +2^{-\epsilon(n-j)} b .
$$
有 $\sum m_j\le C_\epsilon(W+b)$。若 $m_j\le A w_j$ 且 $w_j>0$，将 $L=r_j$、$a=L^3N(L)$ 代入[选尺度紧性](difference.md#反设后的选尺度)。此处只用其反射和差分论证。对 $1\le s\le R$ 按二进单调、对 $s\ge R$ 用 $s^3 N(s)\le C d(R)$，得到
$$
       \frac{L^3}{a}N(s)\le C A
              \begin{cases}
               (L/s)^{7+\epsilon},&1\le s\le L,\\
               (L/s)^{7-\epsilon},&L\le s\le R,\\
               (L/s)^{3-\epsilon},&R\le s .
              \end{cases}                                          \tag{4}
$$
例如第三行用 $b/w_j\le A(R/L)^\epsilon$ 和 $s\ge R$。一般方向可用固定倍率较小距离的 $N$，故在 $L\to\infty$ 时，离原点重标核 $L^3K(\lfloor Lz\rfloor)/a$ 局部一致预紧。所有聚点按[第八谐波消元](angular.md)全旋转协变。只需最弱外幂 $3-\epsilon>2$ 即能传递每个非零时间的平面和。

## 四阶和

反设 $W/b\to\infty$。按 $w_j/W$ 在 $0,\ldots,n$ 选 $j$。先固定充分大的 $A$，则 $m_j\le A w_j$ 的概率至少为 $3/4$。任意固定数目的最初和最后下标的总概率都趋零。前者由 $N(s)\le C$ 和 $W\to\infty$，后者由 $w_j\le C b$，即[点态界](difference.md)和 $d(r_j)\le C(R/r_j)^4 d(R)$。又由 (3)，对每个有理 $t>0$，
$$
        \frac{r_j^5}{w_j}P(\max(1,\lfloor t r_j\rfloor))
                       \ \longrightarrow\ 0
                    \qquad\text{依概率}.
$$
故可沿再取列选定 $j$，满足 (4)、$j,n-j\to\infty$，且上述读数在全部正有理数同时趋零。取一个离零聚点 $B$。它有 $B_{00}(e_0)=1$，由 (4) 在所有 $|z|\ge1$ 有 $O_A(|z|^{-7+\epsilon})$ 的衰减，因为每个固定倍距离最终都在 $R$ 内。整层读数为零，先在有理 $t>0$ 用 (4) 支配，再由连续性延拓到全正半轴。按[整层消元 (5)–(6)](difference.md#一层只漏掉库仑项)，只可能剩 $\mathcal N(t)=t^{-3}$，与上述远端幂冲突。故
$$
                              W\le C b .                            \tag{5}
$$

取一般 $R$ 时向上补至最近二进数只付常数倍。对距离 $\asymp r_j$ 的壳，按中面反射和轴向比较，左边 (1) 的贡献至多为 $C w_{j-h}$，其中 $h$ 是固定正整数。有限个初始壳合计 $O(1)$。使用 (5) 即得 (1)。

## 角平均

取非负光滑径向分割 $\sum_{j\in\mathbb Z}\zeta(x/r_j)=1$ 于 $x\ne0$，$\zeta$ 支在 $1/2<|x|<2$。把 $T$ 的支撑半径乘 $R$ 后再补到足够大的二进数 $R'=2^n$，令 $R'\asymp_T R$，使所有所需壳下标均不超过 $n$。下面用 $R'$ 定义 $b,w_j,m_j$。有 $b\lesssim_T R^3$。有限个初始格步上的 (2) 左边贡献为 $O_T(R^{-3})$，原点严格为零。

对其它壳，$|T(x/R)|\le C_T(r_j/R)^4$，故该壳总贡献的模至多
$$
                   C_T R^{-3} w_{j-h}
                         \le C'_T R^{-3}m_j .
$$
只删去 $m_j>A w_j$ 的项时，后一写法本身不足以使代价小。因此下文将好坏标签放在**支配该壳的较小半径** $i=j-h$ 上。满足 $m_i>A w_i$ 的那些壳合计至多 $C_T R^{-3}\sum m_i/A\le C'_T/A$。$w_i=0$ 的被支配项自动为零。

对余项固定 $A$。以 $L=r_i$ 归一，在壳内用 $z=x/L$。测试
$$
          \zeta(2^{-h}z)(R/L)^4 T(Lz/R)
$$
在固定离零紧集光滑预紧，因 $T$ 在原点消失至三阶且 $L/R$ 有界。每个极限的正交平均仍然为零。由 (4) 的紧性和全旋转，每个这样的壳在 $i\to\infty$ 时贡献为 $o_{A,T}(1) R^{-3}w_i$，且余量一致。确实除去后两个因子，剩下的是 $L^3K/a$ 对上式测试的格距 $1/L$ Riemann 和，任何再取极限均为零。固定有限个 $i$ 的贡献先送 $R\to\infty$，余下用 (5) 求和，再送 $A\to\infty$。这证明 (2)。
