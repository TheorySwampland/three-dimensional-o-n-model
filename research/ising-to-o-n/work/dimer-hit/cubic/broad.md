# 球面模型上广支撑的实场与秩一增边

## 有符号窗口的迹协方差

取整数 $N\ge2$。有限图上放单位球面自旋 $s_i$，边强 $J_{ij}=J_{ji}\ge0$，$J_{ii}=0$。外场是 $h_i e$，$e$ 为单位向量，$h_i\ge0$。记 $S_V=\sum_i V_i s_i$，用
$$
 T_h[V]=\tfrac12\big(\mathbb E_h|S_V|^2-|\mathbb E_h S_V|^2\big),
 \qquad
 \partial_a T_h[V]=\left.\frac{d}{dt}T_{h+t a}[V]\right|_{t=0} .
$$
$V$ 为任意实列，$a\ge0$。置
$$
 H_i=1+h_i,\qquad u_i=h_i/H_i,\qquad d_i=a_i/H_i,\qquad
 B_{ij}=J_{ij}(H_i^{-1}+H_j^{-1}).
$$

**定理。** 有仅依赖 $N$ 的常数 $\epsilon_N,c_N>0$。若逐点满足
$$
                 Bm\le\epsilon_N m\qquad
                 (m=\mathbf1,\ u,\ d,\ ud),                           \tag{1}
$$
其中 $ud$ 为逐点积，则
$$
              \boxed{\quad
                 -\partial_a T_h[V]
                    \ge c_N\sum_i \frac{a_i h_i V_i^2}{(1+h_i)^3}.
                     \quad}                                          \tag{2}
$$
常数不依赖顶点数或度数。这里的条件控制外场幅度与空间变化，允许各边强本身很大。例如，若 $h_i\ge1$ 且 $a=h$，则只要 $\max_i\sum_j B_{ij}\le\epsilon_N/4$ 即可。


特别地，若 $f,a$ 都逐项正，两列各自最大值与最小值的比均不超过 $K$，则
$$
               \max_i\sum_j J_{ij}\le\frac{\epsilon_N}{2K^3}          \tag{3}
$$
足以在 $h=t f$ 的整条射线 $t\ge0$ 上给出 (2)。事实上 $t>0$ 时 $u,d,ud$ 的最大最小比依次至多为 $K,K^2,K^3$。在零场记
$G(V,W)=\mathbb E_0[S_V\cdot S_W]$，则
$$
 \boxed{\quad
    \frac2N G(V,f)G(V,a)
             -\operatorname{Cov}_0(|S_V|^2,S_f\cdot S_a)
                \ge 2N c_N\sum_i f_i a_i V_i^2 .
        \quad}                                                       \tag{4}
$$
只须在 (2) 除以 $t$ 并取极限。由共同旋转，
$$
   \lim_{t\downarrow0}\frac{-\partial_a T_{t f}[V]}{t}
        =\frac{G(V,f)G(V,a)}{N^2}
                 -\frac{\operatorname{Cov}_0(|S_V|^2,S_f\cdot S_a)}{2N}.
$$
(3) 针对广支撑的两列 $f,a$，不允许把它们直接换成两个分离点。下文还会在 $f=a$ 且 $V\ge0$ 时沿 $f$ 加入任意强的秩一铁磁作用。


## 单点和复场邻域

记 $X_i=e\cdot s_i$，$Y_i=s_i-X_i e$。单点场 $h e$ 下令 $m(h)=\mathbb E_h X$。有
$$
                   m(h)m'(h)\ge c'_N h/(1+h)^3
                                                                     \tag{5}
$$
其中 $c'_N>0$。确实 $m(0)=0,\ m'(0)=1/N$，且 $m'(h)=\operatorname{Var}_h(X)>0$。在无穷处
$m(h)\to1,\ h^2 m'(h)\to(N-1)/2$。为说明极限和下文所需的界，记 $\beta=(N-1)/2$。当 $h\ge1$，$v=h(1-X)$ 的密度正比于
$$
             e^{-v} v^{\beta-1}(2-v/h)^{\beta-1},
                        \qquad 0<v<2h .
$$
在 $v\le h$ 上可用 Gamma 密度的常数倍支配，余下积分连同任意固定次多项式及 $e^{v/2}$ 至多是多项式乘 $e^{-h/2}$，因为端点幂可积。由此得上述极限，且
$$
         \sup_{h\ge0}\mathbb E_h e^{D/4}<\infty,\qquad
                               D=(1+h)(1-X).
$$
$h\le1$ 时直接用有界性。各点独立时，(5) 正好给出 (2) 中的单点贡献。


每点固定尺度 $H_i$，把外场增加
$H_i\zeta_i e+\sqrt{H_i}\,\omega_i$，$\omega_i\perp e$，允许复参数。相对原单点律作指数重权，在归一化以前减掉常数 $H_i\zeta_i$。当 $|\zeta_i|,|\omega_i|\le\rho_N$ 时，指数改变量的绝对值至多
$\rho_N(D_i+\sqrt{2D_i})$，其中 $D_i=H_i(1-X_i)$。由指数矩界，选仅依赖 $N$ 的小 $\rho_N>0$，单点归一化因子与一之差不超过 $1/2$。记归一后的复单点测度为 $\mu_i$，其全变差满足
$$
                   \int(1+D_i)^j |d\mu_i|
                               \le C_N^{j+1}j!\qquad(j=0,1,\ldots).   \tag{6}
$$
当 $h_i\le1$，亦允许把基点改为 $s h_i e$，$0\le s\le1$，同时保持 $H_i,D_i$ 的原定义，(6) 仍成立。这用于小场段的抵消。

## 连通展开和树的计数

把边因子除以常数 $e^{J_{ij}}$，写成 $1+g_{ij}$，
$$
          g_{ij}=\exp[-J_{ij}|s_i-s_j|^2/2]-1\in[-1,0].
$$
去掉单点配分后，剩下的是互不相交的顶点集合 $P$ 的权重乘积之和 $Z$。每个 $|P|\ge2$ 的权 $w_P$ 是对 $P$ 上所有连通简单图的 $\prod g_{ij}$ 求和，再按 $\prod_{i\in P}\mu_i$ 积分。


在取积分前，连通图之和的绝对值不超过所有树的 $\prod |g_{ij}|$ 之和。事实上给边取固定全序，每张连通图按这个次序贪心选最小生成树。固定树后，可自由加入的边正是比树中相应两端路径上的每条边都靠后的边。故每个树类给树边乘积再乘若干 $1+g_{ij}$，后者均在 $[0,1]$ 中。

又
$$
   |g_{ij}|\le2 J_{ij}[(1-X_i)+(1-X_j)]
                     \le 2 B_{ij}(1+D_i)(1+D_j).
$$
由 (6)，可取只依赖 $N$ 的 $C$，在上述复参数邻域均有
$$
 |w_P|\le w_P^*:=C^{|P|}
       \sum_{\mathcal T\text{ 为 }P\text{ 上的树}}
             \prod_{i\in P}(\deg_{\mathcal T}i)!
                    \prod_{\{i,j\}\in\mathcal T} B_{ij}.              \tag{7}
$$

写 $m(P)=\sum_{j\in P}m_j$。对任意指定的 $\eta>0$，把 (1) 的 $\epsilon_N$ 取足够小，则
$$
 \sum_{P\ni i}2^{2|P|-1}w_P^*
       \big(1,\ u(P),\ d(P),\ u(P)d(P)\big)
                              \le\eta(1,u_i,d_i,u_i d_i)            \tag{8}
$$
逐坐标成立。为核对，在 $i$ 处给树取根，若各点子数为 $k_j$，给子点排序共有 $\prod_j k_j!$ 种方法。因此改用平面有根树后，度数阶乘的额外因子为
$\prod_{j\ne i}(k_j+1)\le2^{|P|-1}$。


含 $l$ 点的平面树形至多 $4^{l-1}$ 种，用深度优先遍历的往返字编码即可。对每种树形和至多 $l^2$ 种顶点权位置，从叶子向根求和，放开标签互异要求，每条边用一次 (1)。两个权合并以后用 $ud$ 的条件。因此在 (8) 中只须使
$$
             \sum_{l\ge2} 2^{2l-1} C^l 8^{l-1} l^2\epsilon_N^{l-1}
                         \le\eta .
$$
这是选择 $\epsilon_N$ 的全部规模要求。

## 三阶导数

使用[对数级数的带权界](strong-field.md#对数级数的带权界)。其中 (7) 的递推只用到成分以顶点互斥，以及乘上 $2^{|P|}$ 后的四个根和界。这里正由 (8) 给出，取 $\eta\le2^{-24}$。具体地，对 $\log Z$ 中的每个单项式 $\Gamma$，令 $\omega_\Gamma$ 为其系数绝对值乘对应的 $\prod_{P\in\Gamma}w_P^*$，$I_\Gamma$ 为各 $P$ 的并集，$m(\Gamma)=\sum_{j\in I_\Gamma}m_j$。则有
$$
    \sum_{\Gamma:\ i\in I_\Gamma}
       \omega_\Gamma |I_\Gamma| u(\Gamma)d(\Gamma)
                                  \le8\eta u_i d_i .                 \tag{9}
$$
该界的证明允许零点权，且同时给出复邻域内的绝对收敛。


$T_h[V]$ 是向量场沿 $V$ 的 Hessian 的迹除以二，作用于对数配分。对 $\log Z$ 的每个单项式，在复邻域使用 Cauchy 导数界。两次 $V$ 导数在纵向给顶点因子 $|V_i|/H_i$，横向给 $|V_i|/\sqrt{H_i}$，故一律以 $w_i=|V_i|/\sqrt{H_i}$ 为界。沿 $a$ 的导数给 $d_i$。若 $I_\Gamma$ 中某个 $u_i\ge1/2$，可在上界多乘 $2u(\Gamma)$。否则各 $h_i\le1$，把这些点的实场改为 $s h_i$。同时反转全部自旋使每个 $w_P$ 于零实场为偶函数，故三阶导数在 $s=0$ 为零。沿 $s$ 积分一次四阶导数，额外因子正是 $u(\Gamma)$。因此两种情况下，单项式对 $\partial_a T_h[V]$ 的贡献绝对值均不超过
$$
                     C'_N\omega_\Gamma u(\Gamma)d(\Gamma)w(\Gamma)^2 .
$$
$C'_N$ 只使用固定至四阶的导数和 $N$ 个分量求和。由
$w(\Gamma)^2\le |I_\Gamma|\sum_{j\in I_\Gamma} w_j^2$ 和 (9)，总误差至多
$8 C'_N\eta\sum_i a_i h_i V_i^2/H_i^3$。先选 $\eta$ 使 $8 C'_N\eta\le c'_N/2$，再按 (8) 选 $\epsilon_N$。用 (5) 即得 (2)，可取 $c_N=c'_N/2$。


## 秩一增边，包含圆自旋

现在固定 $f\ge0,\ V\ge0$，在原图增加作用 $\lambda|S_f|^2/2$，$\lambda\ge0$。假设原图对每个 $t\ge0$ 满足
$$
            -\frac{d}{dt}T_{tf}[V]\ge
                  c\,t\sum_i f_i^2 V_i^2/(1+t f_i)^3                 \tag{10}
$$
其中 $c\ge0$。特别地，在 (3) 的广支撑条件下可取 $c=c_N$。记 $B_*=\max_i f_i,\ M_*=\sum_i f_i$，并令
$$
        R_\lambda=1+B_*+B_*\big((N+2)/2+M_*\big)\lambda .
$$
则在增边后的零场图上，
$$
  \boxed{\quad
   \frac2N G_\lambda(V,f)^2-
      \operatorname{Cov}_{\lambda,0}(|S_V|^2,|S_f|^2)
                \ge\frac{2Nc}{R_\lambda^3}\sum_i f_i^2 V_i^2 .
        \quad}                                                       \tag{11}
$$
(11) 的输入 (10) 用到同一列 $V$。下文证明热方程中的源项符号对不同的两条非负腿及 $N=2,3$ 也成立，因而[同向场保持定理](trace-ray.md#一个保持定理)中 $N\ge4$ 的前提可去掉。

为见这一点，令 $x=t^2$，对非负腿 $U$ 写
$$
 \mathbb E_{\lambda,t f} S_U=t F_U(x)e,\qquad
                 L_U=F_U+2x F_U' .
$$
固定 $\lambda$，沿用[同向场的 Stieltjes 形式](trace-ray.md#同向场的-stieltjes-形式)，$F_U$ 由非负的简单分式和逼近，包括各阶导数。于是
$$
                 P=L_U L_V+(N-1)F_U F_V
                \qquad\text{满足}\qquad P'\le0.                    \tag{12}
$$
因为此式对两份简单分式双线性，只需各取一项。取
$F_U=1/(x+a),\ F_V=1/(x+b)$，置 $p=x/(x+a),\ q=x/(x+b)$。在 $x>0$ 有
$$
 \frac{xP'}{F_U F_V}=
       p(4p-3)(1-2q)+q(4q-3)(1-2p)-(N-1)(p+q).
$$
若 $p,q$ 均不大于 $1/2$，前两项非正。若均不小于 $1/2$，前两项分别至多为 $p,q$。余下由对称性取 $p\le1/2\le q$。此时整个式子至多
$$
          3p(2q-1)+q(1-2p)-(p+q)=4p(q-1)\le0.
$$
再取极限即可。

对 (11) 取 $U=V$，令 $D(x,\lambda)=-\partial_x T_{t f,\lambda}[V]$，其中 $T$ 在加权图上计算。由[径向热方程](trace-ray.md#径向热方程)，
$$
 \partial_\lambda D=
       2x D''+(N+2+2x F_f)D'+2(F_f+xF_f')D-\tfrac12 P'.
$$
(12) 给末项非负，又 $F_f+xF_f'\ge0,\ \sqrt x\,F_f\le M_*$。所以
$$
        d(x,\lambda)=
           \frac{(c/2)\sum_i f_i^2 V_i^2}
                  {(R_\lambda+B_*(\sqrt{1+x}-1))^3}
$$
是下解。确实 (10) 给初值比较，且 $d''\ge0$，而
$\partial_\lambda d\le(N+2+2x F_f)d'$ 由
$(N+2+2xF_f)/(2\sqrt{1+x})\le(N+2)/2+M_*$ 得到。用所引热方程的同一最大值原理，$D\ge d$。在 $x=0$ 取值，将两边乘 $4N$，得到 (11)。
