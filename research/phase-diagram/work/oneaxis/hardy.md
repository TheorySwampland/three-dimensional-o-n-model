# 单位区间上的端点预算

**研究推导，待复核。** 采用[四轴单位坐标](unit.md#费用)，写 $p,q,m$ 为给定 $D$ 后的第一、第二平面偏移律及普通律。$X\sim p,Y\sim q$ 取**二次代价**最优计划，$Y=T(X)\le X$，$S$ 为逆映射，$\delta=X-Y$，$W_s=X-s\delta$。期望包括共同资料的实际边缘 $\gamma_t$。$n$ 为体积，$\mathbb E_\circ$ 再平均一个点。设
$$
  B_2=\mathbb E_\circ\delta_i^2,\qquad
  B_1=\frac1n\mathbb E\left[
             \delta\cdot(\nabla\log p(X)-\nabla\log q(Y))\right].
$$
$B_1$ 记的是两端斜率与位移的交量。它总非负，以下估计不假定能用 $B_2$ 控制它。

## 端点与内插

任取 $0<\eta<1/4$，有
$$
 \boxed{\quad
    \mathbb E_\circ\left[\frac{\delta_i^2}{X_i^2}
                       +\frac{\delta_i^2}{(1-Y_i)^2}\right]
       \le C\log^2(2/\eta)\,(B_1+B_2+\eta)=:K_\eta .
    \quad}                                                         \tag{1}
$$
同时将 $W_s,D$ 的联合律记为 $\rho_s$，联合零偏移律记为 $\mu$。则
$$
 \boxed{\begin{aligned}
  &n^{-1}\int_0^1 \mathbb E\|D^2 f_s(W_s)\|_{\rm HS}^2\,ds
                      \le B_1,\qquad \nabla f_s(W_s)=\delta,\\
  &n^{-1}D_{\rm KL}(\rho_s\Vert\mu)
             \le C\left[t^2+\log(2/t)\,K_\eta\right].
 \end{aligned}}                                                     \tag{2}
$$
$f_s$ 是[直段上的梯度势](../centerstep/velocity.md#直段上的速度)，这里 $c(z)=z^2/2$，所以在最优图上不截断速度。

固定 $D$。由[最优输运的格条件](../centerstep/order.md#最优输运的一条格条件)，$DT$ 几乎处处对称正定，$DS(Y)=(DT(X))^{-1}$。沿各坐标的单调版本分部，两个端点的一阶项满足
$$
  \begin{aligned}
   \mathbb E[\delta_i\partial_i\log p(X)\mid D]
      &=\mathbb E[\partial_i T_i(X)-1\mid D]+a_i,\\
  -\mathbb E[\delta_i\partial_i\log q(Y)\mid D]
      &=\mathbb E[\partial_i S_i(Y)-1\mid D]+b_i .
  \end{aligned}                                                     \tag{3}
$$
这里 $a_i,b_i\ge0$。第一行包括沿 $X_i$ 的分布导数 $dT_i$ 奇异部分对密度 $p$ 的积分，以及 $X_i=1$ 的 $\delta_i p$ 迹，再对其余坐标积分。$X_i=0$ 的项因 $0\le T_i\le X_i$ 消失。第二行同理。因为
$(DS(Y))_{ii}\ge1/(DT(X))_{ii}$，故 $B_1$ 控制这两种奇异项和边界项的总平均，也控制
$$
               \mathbb E_\circ \Psi(\partial_i T_i(X)),\qquad
              \Psi(v)=v+v^{-1}-2
$$
及逆映射的同一量。对全迹用[直段积分](../centerstep/velocity.md#直段上的速度)即得 (2) 第一行。

## 条件密度下的 Hardy 估计

固定 $X_{\ne i}$。沿第 $i$ 个坐标 $x=X_i$，条件密度与
$$
                 \sum_{k\ge0} c_k x^k,\qquad
                 c_k\ge0,\quad\sum_{k\ge0}\frac{c_k}{k+1}=1
$$
一致双向可比。事实上偏移的第一平面角配分按该处到访数展开，半径平方 $d_i x$ 的幂系数非负。第二平面普通配分随这一个坐标变动的比值有固定上界和正下界。对 $q$ 取 $1-Y_i$ 时同理。

在该直线上写 $g(x)=x-T_i(x)$，$0\le g\le x$，$dT_i=v\,dx+dT_i^\perp$。对 $k\ge1$ 和 $L=\log(2/\eta)$，
$$
 \begin{aligned}
 \int_0^1 x^k(g/x)^2\,dx
     \le {}&\frac{\eta^{k+1}}{k+1}
        +C L^2\left[
           \int_0^1 x^k(g^2+\Psi(v))\,dx+\int_0^1 x^k\,dT_i^\perp
                 \right].                                         \tag{4}
 \end{aligned}
$$
常数不依赖 $k$。在 $x<\eta$ 用 $g\le x$，在 $x\ge1/2$ 用 $g/x\le2g$。其余取 $0\le\chi\le1$ 为光滑截断，在 $[0,1/2]$ 等于一，在 $[3/4,1]$ 等于零。取
$$
          H(x)=\int_\eta^x u^{k-2}\,du,\qquad
              0\le H(x)\le L x^{k-1}\quad(\eta\le x\le1).
$$
对 $\int_\eta^1\chi g^2\,dH$ 分部，命中 $\chi$ 时至多付 $CL\int x^k g^2$。其余的正贡献来自 $g$ 的下降，奇异部分至多 $2L\int x^k\,dT_i^\perp$，跳点用两个迹都不超过 $x$。在 $v\ge2$ 时用 $(v-1)_+\le2\Psi(v)$ 和 $g\le x$，在 $v<2$ 时用 $(v-1)_+^2\le2\Psi(v)$，以 Cauchy 吸收一半截断积分。这证明 (4)。在 $k=0$ 时直接用
$\int(g/x)^2\,dx\le4\int(1-v)_+^2\,dx$，由 $-1/x$ 分部，奇异部分和上端项非正。

乘 $c_k$ 加总并用条件密度的双向可比，余量至多 $\eta$，其余由 (3) 控制。在另一端用 $1-Y_i$ 和逆映射，得到 (1)。

## 不另估普通梯度差的内插熵

写 $F(d x),F_t(d x)$ 为第一平面在平方半径 $d_i x_i$ 下的普通和偏移对数配分。由[固定表角增压界](../center/exchange.md#半径平方的单纯形)，
$$
          |\log(p/m)|+|\log(q/m)|\le C n t^2
$$
逐表成立。先取 $0<s\le1/2$。由内插映射的换元公式，
$$
 D_{\rm KL}(\mathcal L(W_s\mid D)\Vert p)
    =\mathbb E\left[
      \log p(X)-\log p(W_s)-\log\det((1-s)I+sDT(X))
                                                        \mid D\right].
$$
$\log p$ 去掉常数等于 $F_t(d x)+F(d(1-x))$。两项按各自的对数半径平方作切平面。第一项以 $N_i^t$ 记在 $X$ 表上偏移图的到访均值，用 $-\log(1-z)\le z+C z^2$ 于 $z=s\delta_i/X_i\le1/2$。第二项的普通到访均值至多 $C(1-X_i)$，用 $z-\log(1+z)\le C z^2/(1+z)$ 于 $z=s\delta_i/(1-X_i)$。于是
$$
 \log p(X)-\log p(W_s)
     \le s\,\delta\cdot\nabla\log p(X)
        +C\sum_i\left[N_i^t(\delta_i/X_i)^2
                             +(\delta_i/(1-Y_i))^2\right].
$$
第二个余项用到 $1-X_i+s\delta_i\ge s(1-Y_i)$。按[到访尾 (4)](../centerstep/transfer.md#例外位置与费用)把 $N_i^t$ 截至 $C\log(2/t)$，其余按点平均至多付 $Ct^2$。又对 $\lambda>0$ 有
$$
       -\log(1-s+s\lambda)
                \le -s(\lambda-1)+C\Psi(\lambda),
$$
由 $s\le1/2$ 的对数余项或分 $\lambda\le2$ 和 $\lambda>2$ 即得。因此由 (3) 第一行，线性项的均值恰余 $s\sum_i a_i$，而对数行列式余项的平均由 $B_1$ 控制。$s\ge1/2$ 时从另一端看，交换两平面、反转单位坐标即可。改回 $m$ 并加上共同资料的熵 $O(nt^2)$，即得 (2)。
