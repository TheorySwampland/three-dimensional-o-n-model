# 保留真实强度多项式的空间漂移

**研究推导，待复核。** 三维自由 XY 在 $\beta_\chi$ 假设 W。采用[白报告实际漂移](../gradient/drift.md)的两次加噪构造，以下在任一有界域给出只用 W 的版本。常数允许按域的直径和强度增长。无需标准柱曲率或单盒恢复。

## 任意测量子表

先取单位盒 $D$，读 $Y=b\Phi+W$，$b$ 为任意有界可测的逐点实矩阵，$U=2+\|b\|_\infty$，输出维数固定。允许读其任何正交投影。取实光滑速度 $v$ 和标量权 $c$，只对信号作无穷小运动 $\mathcal D\Phi=v\cdot\nabla\Phi+c\Phi$。写 $S$ 为报告密度在运动参数零处的对数导数。对任意固定 $2\le p<\infty$ 有
$$
 \boxed{\quad
    \|S\|_{L^p(\text{真实报告})}
      \le C_p U^C\left(\|v\|_2+\|c\|_2+
                  \|J\|_{L^2(D^2)}\right),\qquad
   J(x,z)=\tfrac12(\mathcal D_x+\mathcal D_z)G(x-z).
    \quad}                                                         \tag{1}
$$
其中 $G(x)=|x|^{-q}$，$q=2\Delta$。$J$ 的二阶范数至多为
$$
   C\left(\|c\|_2+
      \left[\iint_{D^2}\frac{|v(x)-v(z)|^2}{|x-z|^{2q+2}}dx\,dz
      \right]^{1/2}\right).
$$
若为共形速度且 $c=\Delta\operatorname{div}v/3$，则 $J=0$。将直径为 $R\ge1$ 的盒缩到单位盒时，只替换 $U$ 为 $2+R^{3/2-\Delta}\|b\|_\infty$，速度和权按坐标拉回，因而也只有 $R$ 的固定幂。

## 一份共同的强报告

在稍大的固定盒 $D'$ 读取 $Z=2U\Phi+N$，$N$ 为新标准白噪声。写 $m=E[\Phi\mid Z]$，$n=E[N\mid Z]$，
$$
             r=m-2U\int_{D'} G(\,\cdot-z)n(dz).
$$
在[噪声补偿](noise.md)中可将截断取成在整个差集 $D'-D'$ 上恒为一，故 $r$ 在 $D$ 上的一阶位置导数及本身有实际的 $C_p U^C$ 上界。取独立标准白噪声 $\xi$，$Q=I-bb^*/(4U^2)\succeq3I/4$，按
$$
        Y=bZ/(2U)+Q^{1/2}\xi,\qquad
        T(x)=v(x)\cdot\nabla r(x)+c(x)r(x)
                             +2U\int_D J(x,z)n(dz)
$$
实现同一报告。则
$$
       S(Y)=E[\xi(Q^{-1/2} bT)\mid Y] .                            \tag{2}
$$
投影报告再作一次条件预测。确实对于光滑紧支测试的柱函数，真实分子在零处的微分与 $D\!F(Y)$ 对 $b\mathcal D\Phi$ 的配对期望一致。先取 $b=I$，后用测试的二阶连续性和独立噪声降级传到一般 $b$。给定 $Z$ 后可把 $\Phi$ 换成 $m$。在 $m-r$ 上的分部积分只作用于 $N$，给出的两位置核只与 $F$ 的对称二阶导数配对，故可把 $\mathcal D_x G$ 换成 $J$，另一位置落在 $D$ 外时为零。此处先在 $x$ 上用光滑测试，因为 $\nabla G$ 局部可积，未假设它平方可积。这个步骤和子表传递见[两次加噪的公式 (5)–(6)](../gradient/drift.md#白报告上的得分公式)，把其中的 $2$ 改成 $2U$ 即可。最后对 $\xi$ 分部积分得 (2)。$n$ 是真实白噪声的预测，故按 Jensen 和 (1) 中的核范数，$\|T\|_{L^p(L^2(D))}$ 有相同类型的上界。给定 $Z$ 时 $\xi$ 的积分是一个高斯数，得 (1)。

## 对小事件作任意阶实参数插值

固定由 $K_e$ 生成的特殊共形一参数群 $g_t$，$t$ 在零附近实区间内，盒与极点保持正距。令
$$
          \Phi_t(x)=\Omega_t(x)^\Delta\Phi(g_t x),
           \qquad p_t=d\mathcal L(b\Phi_t+W)/d\gamma,
                   \qquad d\mu_t=p_t\,d\gamma ,
$$
$\gamma$ 为纯噪声律。对每个 $P\ge2$，式 (1) 给 $\|\partial_t\log p_t\|_{L^P(\mu_t)}\le C_P U^C$ 一致成立。事实上先按 $g_t$ 换元，白噪声作酉推前，实际振幅变为 $\Omega_t^{\Delta-3/2} b$ 的推前，在稍大的固定盒上应用 (1)；因是一参数群，速度仍为同一 $K_e$。小区间可适当缩短。于是对任意固定事件 $A$，
$$
          \left|\mu_t(A)^{1/P}-\mu_0(A)^{1/P}\right|
                            \le C_P U^C |t| .                      \tag{3}
$$
这是对 $\mu_t(A)$ 微分并用 Hölder 的结果。

下述推论沿用[指定根的小事件估计](../gradient/point.md#在小概率事件上比较两个参数)，此处可取任意 $P$。对 $L^1(\gamma)$ 值的光滑族 $Q_t$ 假设
$$
 \begin{aligned}
     \|Q_t/p_t\|_{L^r(\mu_t)}&\le C_r U^{C_r} h^\kappa
                                                  &&(2\le r<\infty),\\
     \|\partial_t^l Q_t\|_{L^1(\gamma)}
                      &\le C_l U^{C_l}           &&(l\ge0).
 \end{aligned}                                                       \tag{4}
$$
其中 $0<h\le1$，$\kappa\ge0$。则对任意 $\epsilon>0$ 和固定整数 $j\ge0$，
$$
      \boxed{\quad
            \|(\partial_t^j Q_t)/p_t\|_{L^p(\mu_t)}
                     \le C U^C h^{\kappa-\epsilon}
                                \qquad(2\le p<\infty).
        \quad}                                                       \tag{5}
$$
$h=1$ 时自然没有指数损失。

只须在 $t=0$ 证明。写 $a=\mu_0(A)>0$，取 $r,P$ 充分大，使 $\xi=1/r+j/P<1/p$。令 $u=\epsilon/(j+1)$，整数 $l>j$ 满足 $l-j>P$ 及 $u(l-j)>\kappa$。在步长 $b_0=c_l U^{-C_P'}a^{1/P}h^u$ 的 $l$ 个等距插值点上，由 (3) 得 $\mu_t(A)\le C_P a$。按 (4) 第一行，
$$
           \int_A|Q_t|d\gamma\le C U^C h^\kappa a^{1-1/r}.
$$
求 $j$ 阶导数只付 $C_l b_0^{-j}$，余项按第二行在全空间付 $C_l U^{C_l} b_0^{l-j}$。故 $\int_A|\partial_t^j Q_0|d\gamma\le C U^C h^{\kappa-\epsilon} a^{1-\xi}$。取被估计函数的上水平集，按 $p<1/\xi$ 积分即证。若 $j=0$，直接用已给界。

特别对任意固定 $j,p$ 有
$$
         \|p_t^{-1}\partial_t^j p_t\|_{L^p(\mu_t)}\le C U^C .
                                                                    \tag{6}
$$
取 $Q_t=p_t$，第二行用[密度实轴插值](../gradient/fisher.md#从密度总质量到-fisher-信息)即可。该插值在纯噪声高阶粗界 $\exp(CU^C)(Cl)^{Cl}$ 和一致的真实 $L^1$ 上界之间作实多项式逼近，任何固定阶的 $L^1$ 导数都只付 $U$ 的多项式。这里用 (5) 时只需对每个 $l$ 分别成立。
