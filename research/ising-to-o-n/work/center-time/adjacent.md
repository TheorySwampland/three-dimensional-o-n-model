# 再深一层的切面把单点角频降到对数尺度

使用[锥形切面](stepped.md)的模型及记号，$0<d<\eta<1$，$K=\lfloor L^\eta\rfloor$，$M=C\log^2(2L)$，$m=\lceil C_\eta(\log L)\log\log L\rceil$，其中 $C_\eta$ 可依赖 $d$、$\eta$ 和模型，取充分大。以下只需单点球谐的次数
$$
               n=\left\lceil C_1\,\frac{M}{\log(2+M)}\right\rceil .   \tag{1}
$$
相比[直接用短端截断](stepped.md#只检验有限个角频的一阶矩)，这里去掉了与切面深度同阶的因子。证明不要求高阶逆步算子有界。推导待复核。

## 逐层扩大的锥

固定横向窗口 $S$，置
$$
 h_k(x)=\min(0,-k+\operatorname{dist}(x,S)),\qquad 0\le k\le K.
$$
对每个 $k\ge1$，在 $h_{k-1}$ 与 $h_k$ 间选一串只降一处高度的允许切面。例如依横点到 $S$ 的距离从大到小降高，相邻两距离至多差一，故始终允许。每段至多 $C_S K^2$ 步。$B_p,B_q^0$ 及 $U_{p,h}=\mathbb E(B_p\mid\mathcal F_h)$ 按[原定义](stepped.md#只留锥形区域)取同一个 $K$，即 $B_p$ 始终给在第 $-K$ 层。

对 $1\le p,\ q\ge0,\ p+q<m$ 定义
$$
                  A_k=\mathbb E\big[\,|B_q^0|\, |U_{p,h_k}|\,\big].
$$
由条件 Jensen，$A_k$ 不减。每个中间单步 $h\to h'$ 在横点 $x$ 从 $t+1$ 降至 $t$ 时，用[单点公式 (6)](stepped.md#正交的单点增量)记
$$
     X=s_{x,t},\quad Y=s_{x,t+1},\quad
     g(Y)=U_{p,h},\quad g'(X)=U_{p,h'},\quad
     d_l=\|\Pi_l[(Ca)(g-\bar g)]\|_{L^2(\sigma)} .
$$
$C(u,v)=e^{\beta u\cdot v}$，单点先验 $\sigma$，$c_l$ 为 $l$ 次球谐本征值。$\mathcal W$ 由 $\mathcal F_h$ 去掉 $Y$ 后的其余变量生成。给定 $\mathcal W$，$(X,Y)$ 的密度为 $c\,a(u) C(u,v)b_1(v)$，其中 $a,b_1$ 各自积分一，$c,a,b_1$ 及倒数均有固定界。$\bar g=\mathbb E(B_p\mid\mathcal W)$。设
$$
          D_k=\max_{h\to h'\ {\rm in}\ [h_{k-1},h_k]}
                      \sum_{l\le n}\mathbb E[\,|B_q^0|\, d_l\,],
                       \qquad 1\le k<K .
$$
这里 $D_k$ **不含** $c_l^{-1}$。所有 $A_k,D_k$ 也都随 $p,q$ 改变。

**充分条件。** 若对每个固定 $S$ 能选上述一组顺序，使所有充分大 $L$ 及全部所列 $p,q,k$ 均有
$$
             \boxed{\quad
      D_k\le\exp\!\left[(p+q)(L^d+Mk/m)\right],
             \quad}                                                 \tag{2}
$$
则普通自由柱中心的每个局部聚点在柱方向平移不变。因此三根方向分别满足即得普通自由立方体精确中心的收敛。

## 本层高次部分由下一层读数控制

固定 $k<K$ 及其中一步。由于 $t=h_k(x)<0$，有
$$
                     h_{k+1}(x)=t-1 .
$$
因而在写 $g,g'$ 的条件期望时，可以把源 $B_p$ 换成 $U_{p,h_{k+1}}$，而后者作为切面函数不读 $X,Y$。这里用的是两层不同的事实。由 $\mathcal F_{h'}\subset\mathcal F_{h_{k+1}}$ 可以换源，由切面下侧与上侧的条件独立才知道这个新源不读已经给出的 $X,Y$。

给定 $\mathcal W$，把其它尚未给定的变量记为 $z$。则
$$
        a(u)\big(g'(u)-\bar g\big)=
              \int e^{u\cdot H(z)}
                \big(U_{p,h_{k+1}}(z)-\bar g\big)\,d\nu(z),
                     \qquad |H(z)|\le5\beta .
$$
这里 $H(z)$ 为 $X$ 除 $Y$ 外的邻居场，$\nu$ 已含 $a$ 的归一因子；各量可以依赖 $\mathcal W$。对 $l\ge1$ 从指数减去 $l-1$ 阶 Taylor 多项式，这不改变 $l$ 次球谐投影。由于 $(Ca)(g-\bar g)=C(a(g'-\bar g))$，
$$
     c_l^{-1}d_l \le \frac{C^{l+1}}{l!}
                          \mathbb E(|U_{p,h_{k+1}}|\mid\mathcal W).
$$
再给定 $Y$，新源的绝对值条件均值至多改变固定倍数，因为它不读 $Y$，而给出 $Y$ 时只对下侧乘一个有界且有正下界的场权。$B_q^0$ 对 $(\mathcal W,Y)$ 可测，所以
$$
       \boxed{\quad
       \sum_{l>n}c_l^{-1}\mathbb E[\,|B_q^0|\,d_l\,]
                     \le \left(\sum_{l>n}\frac{C^{l+1}}{l!}\right) A_{k+1}.
       \quad}                                                       \tag{3}
$$
这个估计保留了更深切面内已经发生的符号抵消。

## 解出增长不等式

由[单步一阶矩 (9)](stepped.md#只检验有限个角频的一阶矩)，每步加给 $A$ 的量至多为
$$
                 C\sum_{l\ge0}c_l^{-1}\mathbb E[\,|B_q^0|\,d_l\,].
$$
$l\le n$ 时 $c_l^{-1}\le e^{C' M}$，由[单点次数比](pairing.md#端点处的角频抵消)的阶乘界及 (1)；$C'$ 允许依赖 $C_1$。取 $C_1$ 充分大，(3) 的系数连同 $C_S K^2$ 步的代价至多 $e^{-6M}$，因为 $n\log n\sim C_1 M$ 且 $\log K=o(M)$。所以
$$
             A_k\le A_{k-1}+e^{C''M} D_k+e^{-6M}A_{k+1}
                     \qquad(1\le k<K).                              \tag{4}
$$
把 (4) 从一加到 $k$，用 $A_j$ 不减及 $\log K=o(M)$，得到
$$
         A_k\le A_0+e^{C''M}\sum_{j=1}^k D_j+e^{-5M} A_{k+1}.
$$
两端直接用真实转移的范数界，
$$
          A_0\le p!q!\,e^{2M},\qquad
          A_K\le \mathbb E|B_p B_q^0|
                \le p!q!\,e^{M(K+2)} .
$$
右端是将两端绝对值向量用 $T^K$ 配对，参见[远端估计](stepped.md#只检验有限个角频的一阶矩)。

记 $a=p+q$，$1\le a<m$。迭代上式并代入 (2) 得
$$
 A_k\le
   2A_0+K e^{C''M+a(L^d+Mk/m)}\sum_{s=0}^{K-k-1}e^{-4Ms}
               +e^{-5M(K-k)}A_K .
$$
这里用了 $a/m<1$。若 $k\le K/2$，末项趋零，其余给
$$
                    A_k\le \exp\!\big[a(2L^d+Mk/m)\big]             \tag{5}
$$
对大 $L$ 一致。$C'' M+\log K$ 及 $\log(p!q!)$ 都远小于 $L^d$。

在[两层配对 (3)](stepped.md#与任一近处两层读数配对)中，第 $-k,-k+1$ 层测试 $D_{-k}$ 已由 $\mathcal F_{h_k}$ 给出。因此可将 $B_p$ 换成 $U_{p,h_k}$，按 (5) 估计。$p=0$ 时直接用第零层二阶范数。所有 $1\le a<m$ 的 Taylor 系数因而至多为 $C_D e^{a(3L^d+Mk/m)}$。从第 $m$ 项起使用原先的半径一圆周估计，得
$$
         |f(\pm(k-1/2)+iy)|\le C'_D,\qquad
         |y|\le \exp[-3-3L^d-10M(k+1)/m],\qquad 1\le k\le K/2 .
$$
从半径 $K/4$ 应用[同一分层采样](stepped.md#与任一近处两层读数配对)，取 $C_\eta$ 充分大即得结论。

## 低次检验的另一写法

若 $Y_{l,a}$ 是实标准正交球谐基，则
$$
 d_l^2=
      c^{-2}\sum_a
       \left|\mathbb E\left[
            (U_{p,h}-\bar g)\frac{Y_{l,a}(Y)}{b_1(Y)}
                               \,\middle|\,\mathcal W\right]\right|^2 .
$$
故只需旧切面上某个单点的低次角矩，其余变量按条件期望处理。此处角矩总数为 $(1+n)^{O_N(1)}$，没有用整个横层的角频截断。式 (3)–(4) 不能单独证明 (2)。它们容许许多中间切面上已存在较大的低次角矩。
