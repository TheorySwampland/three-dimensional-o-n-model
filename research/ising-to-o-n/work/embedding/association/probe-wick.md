# 保持一个实内积的随机 Wick 泛函与简单路界

设 $\zeta_1,\ldots,\zeta_r$ 为独立标准圆复高斯，单坐标密度为 $e^{-|z|^2}d^2z/\pi$。对全纯多项式采用内积
$$
                   \langle F,G\rangle
              =\mathbb E_\zeta\big[\overline{F(\zeta)}G(\zeta)\big].
$$
下面先构造随机线性泛函，再给出其对[两个复高斯探针](two-probe.md)中单点乘积的应用。构造只涉及有限维随机变量和多项式。

## 一个指定的实内积

**引理。** 给定两个全纯多项式 $f,g$，存在随机向量 $\mu,\omega\in\mathbb C^r$，满足 $\mu$ 的所有绝对矩有限，$|\omega_j|\le1$。定义随机线性泛函
$$
        \lambda(F)=
              \left[\exp\left(\tfrac12\sum_{j=1}^r
                        \omega_j\partial_j^2\right)F\right](\mu),
              \qquad \partial_j=\partial/\partial z_j .
$$
则对所有全纯多项式 $F,G$，
$$
              \mathbb E\,\overline{\lambda(F)}\lambda(G)
                                     =\langle F,G\rangle.              \tag{1}
$$
对指定的 $f,g$ 还在几乎处处有
$$
              \operatorname{Re}\big(\overline{\lambda(f)}\lambda(g)\big)
                                  =\operatorname{Re}\langle f,g\rangle. \tag{2}
$$
泛函的概率律可以依赖指定的一对 $f,g$。例如将 $g$ 换成 $\mathrm i g$ 就可固定相应的虚部。这里不要求沿同一条随机分支同时固定多个内积。

### 逐步选相位

固定正整数 $N$。每个坐标使用 $N$ 步，按预先指定的次序共 $rN$ 步。对剩余步数向量 $m$ 定义半正定形式
$$
 [F,G]_m=
 \sum_{\alpha\le m}\left(\prod_{j=1}^r
                 \binom{m_j}{\alpha_j}N^{-\alpha_j}\right)
          \overline{\partial^\alpha F(0)}\,\partial^\alpha G(0).
$$
当 $m=0$ 时只有在零点取值的一项。当 $m=(N,\ldots,N)$ 且 $N\to\infty$，各固定多项式的形式趋于 $\langle F,G\rangle$，因为极限权为 $1/\alpha!$，而圆复高斯下不同单项式正交，$z^\alpha$ 的模平方均值为 $\alpha!$。

若本步使用第 $j$ 个坐标，记 $m'=m-e_j$，则
$$
        [F,G]_m=[F,G]_{m'}+\frac1N[\partial_j F,\partial_j G]_{m'} .
$$
在此步对所有多项式同时作用
$$
                  T=1+\epsilon\rho N^{-1/2}\partial_j,
$$
其中 $|\rho|=1$，$\epsilon$ 是独立于此前步骤的公平符号。先按已有分支选择 $\rho$，再读 $\epsilon$。有
$$
   [TF,TG]_{m'}
       =[F,G]_m+\frac{\epsilon}{\sqrt N}
            \big(\rho [F,\partial_j G]_{m'}
                       +\bar\rho [\partial_j F,G]_{m'}\big).
$$
在右侧取 $F,G$ 为 $f,g$ 经此前步骤作用后的多项式。括号的实部是 $\rho$ 的两个实坐标的实线性式，可以选单位 $\rho$ 使之为零。即使线性式恒为零，也可任取固定单位相位。如此对指定的一对，每条分支沿途都保持实部。对所有其余的 $F,G$，仍由条件平均保持整个复内积。

记按上述相位将全部算子相乘、最后在零点求值的泛函为 $\Lambda_N$，$m^0=(N,\ldots,N)$。由逐步的等式，
$$
 \begin{aligned}
 \mathbb E\,\overline{\Lambda_N(F)}\Lambda_N(G)&=[F,G]_{m^0},\\
 \operatorname{Re}\big(\overline{\Lambda_N(f)}\Lambda_N(g)\big)
                                         &=\operatorname{Re}[f,g]_{m^0}.
 \end{aligned}                                                        \tag{3}
$$

### 取极限

沿一条分支记第 $\ell$ 步所用的坐标为 $j(\ell)$，令
$$
 t_\ell=\epsilon_\ell\rho_\ell N^{-1/2},\qquad
 (\mu_N)_j=\sum_{\ell:j(\ell)=j}t_\ell,\qquad
 (\omega_N)_j=-\sum_{\ell:j(\ell)=j}t_\ell^2.
$$
有 $|(\omega_N)_j|\le1$。每个 $(\mu_N)_j$ 的实部和虚部都是条件对称、绝对值至多 $N^{-1/2}$ 的 $N$ 个增量之和。用 $\cosh t\le e^{t^2/2}$ 逐步取条件平均，各自的实指数矩在参数 $s$ 处至多为 $e^{s^2/2}$。因此 $(\mu_N,\omega_N)$ 紧，且各阶绝对矩一致有界。取一条弱收敛子列，以 $(\mu,\omega)$ 表示极限律上的坐标。

沿每条分支，各个微分算子都是常系数，故交换。对固定次数上限 $m_*$ 的多项式，取乘积的形式对数，得
$$
       \prod_\ell (1+t_\ell\partial_{j(\ell)})
        =\exp\left(\sum_j(\mu_N)_j\partial_j
                    +\tfrac12\sum_j(\omega_N)_j\partial_j^2
                    +R_N\right),
$$
其中 $R_N$ 只有三阶及以上的导数，最高只需保留到 $m_*$ 阶。每个 $\partial_j^k$ 在 $R_N$ 的系数的绝对值至多为 $N^{1-k/2}/k$，故为 $O(N^{-1/2})$。没有解析对数的选支问题，因为所有正阶导数在此空间上生成幂零代数。

因此对每个固定多项式 $F$，
$$
 \Lambda_N(F)=
       \left[\exp\left(\tfrac12\sum_j(\omega_N)_j\partial_j^2\right)
                          F\right](\mu_N)+o_{L^p}(1)
                    \qquad (1\le p<\infty).
$$
确实，余项由 $O_F(N^{-1/2})(1+|\mu_N|)^{\deg F}$ 控制。沿已取的子列，主项的任意固定联合矩都收敛，因为它是 $(\mu_N,\omega_N)$ 的多项式，且有更高阶的一致矩界。将 (3) 第一式传极限即得 (1)。第二式可对两边之差取均方再传极限，得到 (2)。所取子列只由随机参数决定，适用于所有固定多项式。

## 单点乘积的路径估计

**命题。** 有限指标集 $S$ 上令
$$
    \xi_i=\sum_{\ell=1}^r A_{i\ell}\zeta_\ell,\qquad
    A_{i\ell}\ge0,\qquad C=AA^{\mathsf T}.
$$
这种分解允许 $C$ 奇异，通常称为完全正矩阵的分解。任取复数 $h_i$ 和复向量 $d,e$。先将 $\xi_i$ 视作独立形式变量，置
$$
 \begin{aligned}
   p_B&=\prod_{i\in S\setminus B}(\xi_i+h_i),\qquad p=p_\varnothing,\\
   u&=D_d p,\qquad v=D_e p,\qquad w=D_dD_e p,\qquad
                  D_d=\sum_{i\in S}d_i\partial_{\xi_i}.
 \end{aligned}
$$
求导后再代入 $\xi=A\zeta$。用 $\lambda$ 表示上节为任意一对指定多项式构造的泛函。按普通不重复顶点的有向路定义
$$
       K_{ij}=\sum_{\gamma:i\to j}
         \left(\prod_{ab\in\gamma}C_{ab}\right)
                                  \mathbb E_\zeta |p_{V(\gamma)}|^2.
$$
删集包括两端，$i=j$ 时只取顶点 $i$ 自身，边权空积为一。则
$$
 \boxed{\qquad
     \mathbb E\big|\lambda(p)\lambda(w)-\lambda(u)\lambda(v)\big|
                       \le\sum_{i,j\in S}|d_i|\,|e_j|\, K_{ij}.
 \qquad}                                                              \tag{4}
$$

### 一次实现后的匹配

固定 $\mu,\omega$。令
$$
           b_i=h_i+(A\mu)_i,\qquad
           Q=A\operatorname{diag}(\omega)A^{\mathsf T}.
$$
则 $|Q_{ij}|\le C_{ij}$，这里用了 $A$ 逐项非负。记 $Z_B=\lambda(p_B)$。它是在 $S\setminus B$ 上以 $b_i$ 为单点权、$Q_{ij}$ 为无向边权的匹配总和。事实上，作用在 $\xi=A\zeta$ 的多项式上，指数中的二阶算子为
$\frac12\sum_{ij}Q_{ij}\partial_{\xi_i}\partial_{\xi_j}$，每个单点因子至多微分一次。一次匹配的两种边序及各条边的排列正好抵消分母。这一步是代数等式，不要求 $b,Q$ 为实。

记 $Z=Z_\varnothing$。对不同的 $i,j$，有
$$
           Z Z_{\{i,j\}}-Z_{\{i\}}Z_{\{j\}}
             =\sum_{\gamma:i\to j}
                (-1)^{|\gamma|+1}\left(\prod_{ab\in\gamma}Q_{ab}\right)
                                              Z_{V(\gamma)}^2,          \tag{5}
$$
其中 $|\gamma|$ 是边数。将左侧每个乘积看成两色匹配。第一项中第二色缺 $i,j$，第二项中两色分别缺 $i$ 和 $j$。从 $i$ 开始沿匹配边交替前进。若没有走到 $j$，交换该交替路上的两色，连同所在端点的单点及缺点记录一起交换。空路也允许这样交换，得到两项间的保权相消。若走到 $j$，这必是普通简单路。奇长度时只来自第一项，偶长度时只来自第二项。去掉整条路后，剩下两份匹配任意，故余权为相同总和的平方。这就证明了 (5)。

现在 $\lambda(p)\lambda(w)-\lambda(u)\lambda(v)$ 中，$d_i e_j$ 的系数在 $i\ne j$ 时正是 (5) 左端，在 $i=j$ 时为 $-Z_{\{i\}}^2$。逐项取绝对值，用 $|Q_{ab}|\le C_{ab}$，最后按 (1) 把 $\mathbb E|Z_{V(\gamma)}|^2$ 换成 $\mathbb E_\zeta |p_{V(\gamma)}|^2$，即得 (4)。

## 协方差的范围

若 $C=B^{-1}$，其中 $B$ 实对称正定且非对角元非正，所需的非负分解总存在。具体地，Cholesky 分解 $B=LL^{\mathsf T}$ 中 $L$ 的对角元正、严格下三角元非正。逐列消元时，每个 Schur 补仍正定，非对角元又只减去非负数，故这个符号由归纳得到。三角回代给 $L^{-1}$ 逐项非负。于是取 $A=L^{-\mathsf T}$ 即可。取主子矩阵或按点重复为任意数目的克隆，只需选择或重复 $A$ 的行。因此[径向矩逼近](vertex-disk.md#高斯径向矩)中的协方差及其克隆均适用。

本页没有以逐项非负和半正定替代非负分解。若只给出一般实分解 $C=AA^{\mathsf T}$，同样论证只能把 (4) 中的路权边因子改为 $(|A|\,|A|^{\mathsf T})_{ij}$，其中 $|A|$ 是逐项绝对值。
