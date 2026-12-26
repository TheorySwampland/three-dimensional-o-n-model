# 有限窗联合密度的精确大偏差

**条件定理，研究推导待复核。** 用[体磁窗和面磁窗](tail.md)的伸缩磁极限、原格实现列、$a_n,\Delta,p,\rho$ 及标准柱曲率界。取 $D=\mathbb Z^3$ 或一张原格坐标面，维数 $n=3$ 或 $2$。在对应 $\mathbb R^n$ 中取 $k$ 个具有紧支撑的连续实向量窗 $f_j$，按 Lebesgue 测度线性独立，也允许矩形片内连续、边上有界。定义
$$
     \Lambda(\theta)=a_n\int\left|\sum_{j=1}^k\theta_j f_j(u)\right|^\rho\,du,
          \qquad I(x)=\sup_{\theta\in\mathbb R^k}
                              \{\theta\cdot x-\Lambda(\theta)\}.
$$
则 $I$ 连续、严格正于非零点，且 $I(sx)=s^p I(x)$ 对 $s>0$ 成立。设 $q$ 为 $U=(\Phi_n(f_j))_{j=1}^k$ 的联合密度，取[处处正的连续版本](density.md)。则
$$
            \boxed{\qquad \lim_{s\to\infty}s^{-p}\log q(sx)=-I(x)
                        \qquad}                                     \tag{1}
$$
在 $x$ 的每一紧集上一致。单窗时
$$
       I(x)=(\rho-1)\rho^{-p}
                   \left(a_n\int|f|^\rho\right)^{1-p}|x|^p .
$$
这是密度本身的渐近，不用给 $sx$ 加固定宽度的邻域。未求指数前的多项式因子。

## 同时取格距和偏差

让 $l$ 在给定磁实现列中趋于无穷，用点和乘数 $c_l$，见[均匀弱场 (3)](equation.md#结论)。任取原格步数 $N$ 使 $r=N/l\to\infty$，置 $a=r^n$、$U_{l,N}=(c_l/a)\sum_{z\in D}(f_j(z/N)\cdot s_z)_{j=1}^k$。记其联合密度为 $q_{l,N}$。先证
$$
                        a^{-1}\log q_{l,N}(x)\to-I(x)                \tag{2}
$$
在 $x$ 的紧集上一致。下文逐列证明，即可令 $x_{l,N}\to x$。这是对原格偏差尺寸的结论，$N$ 无需走实现列。

由[原格同时压强极限 (7)](equation.md#原格的同时极限)，
$$
           \Lambda_{l,N}(\theta)
              =a^{-1}\log E\exp(a\theta\cdot U_{l,N})\to\Lambda(\theta).
$$
$\Lambda$ 由 $\rho>1$ 和线性独立而严格凸、连续可微，且 $\Lambda\asymp|\theta|^\rho$。故定义 $I(x)$ 的上确界在唯一的 $\theta$ 处达到，此时 $\nabla\Lambda(\theta)=x$。这也给出上述 $I$ 的性质。以下用这个固定的 $\theta$，记相应实指数倾斜律为 $P_\theta$。则
$$
                       E_\theta|U_{l,N}-x|^2\longrightarrow0 .       \tag{3}
$$
确实任一坐标的正负偏差 $\delta>0$ 用 $\theta\pm h e_j$ 控制，取 $h$ 充分小，由 $\Lambda$ 的微分得到严格负的指数上限。对大偏差可固定 $h=1$，再以指数尾积分。

## 从概率上界到密度上界

[整密度估计](density.md#随机条件密度的正性)给自然单位下各阶导数一致有界。现单位与自然单位之比为
$$
             c_l \sqrt{V_N}/a\in [c r^{-n/2},C r^{-1/2}]
$$
由[方差比例](cluster.md#磁量单位)。因此任一固定阶 $j$ 的密度导数至多为 $C_j a^{C_j}$。对任意光滑概率密度 $g$，在 $z$ 处有
$$
       g(z)\le C_j b^{-k}\int_{|y-z|\le b}g(y)\,dy
                             + C_j b^j\|\nabla^j g\|_\infty .
$$
只要用一个支于单位球、积分一且 $1$ 至 $j-1$ 阶矩全零的光滑有号核作 Taylor 平均。核可用球内正隆起乘一多项式，由低阶单项式的正定 Gram 矩阵求得。

取 $g=q_{l,N}$、$z=x_{l,N}$。任一 $b\to0$ 时球内概率的归一对数上极限至多 $-I(x)$，直接用 $\theta$ 指数矩。若 $I(x)>0$，取 $b=\exp[-a I(x)/(k+j)]$，便得归一密度对数上极限至多 $-j I(x)/(k+j)$。令 $j\to\infty$。若 $I(x)=0$，密度的多项式上界已足够。

## 在倾斜后的典型点保留密度

在尺度 $N$ 上作[多尺度内簇分解](reservoir.md)，取 $m=\lceil Kr\rceil$，$K$ 是充分大的固定常数。因 $l\to\infty$ 最终有 $m\le N$。把该页的 $w,b$ 乘以上述单位比，记为 $w',b'$。固定 $K$ 时
$$
    w'=\frac{c_l}{a}\sqrt{V_{\lfloor N/m\rfloor}},\qquad
      c K^{-(2n-1)/2}\le a w'\le C K^{-n/2},\qquad
      (b')^2=m^n(w')^2\asymp_K 1/a .                                 \tag{4}
$$
令 $\mathcal A$ 是内簇分解所给资料，好事件的补集为 $F$。由 Cauchy，
$$
   P_\theta(F)\le
      P(F)^{1/2}
            \exp\big(a[\Lambda_{l,N}(2\theta)/2-\Lambda_{l,N}(\theta)]\big)
               \le C\exp(-c K^n a+C_\theta a).
$$
故可固定 $K$ 使上式趋零，且 $a|\theta| w'\le1/2$。

给定 $\mathcal A$ 后，$P_\theta$ 对保留的独立项恰是实参数 $a\theta$ 的同一指数倾斜。记此时的条件均值为 $B_\theta=E_\theta[U_{l,N}\mid\mathcal A]$。在好事件上，条件密度满足
$$
       q_{\mathcal A,\theta}(B_\theta+y)
                    \ge c_K a^{k/2}\exp(-C_K a |y|^2)
                              \qquad (|y|\le\delta_K),               \tag{5}
$$
其中 $\delta_K>0$ 与 $l,N$ 无关。事实上在[实倾斜与中心密度](reservoir.md#条件实倾斜与中心密度)中再从 $a\theta$ 开始，允许参数增量 $|\lambda|w'\le1/2$。由 (4) 和该文的 Hessian 下界，均值可达半径至少 $c(b')^2/w'\ge\delta_K$，每个可达点仍有同样的中心密度下界。反向重权的费用至多 $\exp(C|y|^2/(b')^2)$，即得 (5)。

取 $0<\eta<\delta_K/3$。由 (3) 和条件 Jensen 好事件且 $|B_\theta-x|<\eta$ 的倾斜概率趋于一。在 $x$ 的 $\eta$ 球中，(5) 给出倾斜后无条件密度的下界 $c_K a^{k/2}\exp(-4C_K a\eta^2)/2$。先在球中作测度比较，再由密度连续性得逐点界。于 $x_{l,N}$ 撤去倾斜，得到
$$
          \liminf a^{-1}\log q_{l,N}(x_{l,N})
                      \ge\Lambda(\theta)-\theta\cdot x-4 C_K\eta^2 .
$$
在 $K$ 固定时送 $\eta$ 到零即证 (2)。

## 传给连续场

对每个固定 $s>0$，先令 $r_*=s^{1/\Delta}$，沿实现列取 $N=\lfloor r_* l\rfloor$。此时
$$
            U_{l,N}\Rightarrow
                r_*^{-n}\big(\Phi_n(f_j(\cdot/r_*))\big)_j
                         \ \overset{\rm law}=s^{-1}U .
$$
最后等式只用给定极限的伸缩律。有界倍数的窗尺度变化和取整可按二点测度作均方逼近。对固定 $s$，单位与尺度 $N$ 的自然单位之比有正上下界，故[磁窗密度的紧性](density.md#随机条件密度的正性)给 $q_{l,N}$ 在紧集上一致趋于 $s^k q(sx)$。后者处处正。

对任意 $s_i\to\infty$、$x_i\to x$，逐个在实现列上取充分大的 $l_i$ 使上述两密度在 $x_i$ 的比值在 $[1/2,2]$ 内。此时 $a_i\sim s_i^p$，可用 (2)。因 $k\log s_i=o(s_i^p)$，即得 (1)。
