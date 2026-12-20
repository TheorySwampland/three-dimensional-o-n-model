# 真实层上逐窗预测任意反对称多项式

## 一　结论

在三维最近邻铁磁单位球面自由柱中取 $N\ge2$、$0<\beta<\infty$。记沿柱方向依次三层为 $U,X,Y$，距中心分别为 $j-1,j,j+1$，$2\le j<L$。在横截面 $\Lambda$ 中取若干窗口 $I$，两两不交，任意两个之间没有水平边，各窗口大小至多 $m$。记它们的并为 $A$。先给出真实中层的 $X_{\Lambda\setminus A}$，此后每步从未读窗口中选一个 $I$，给出 $X_I$。选取次序允许依赖已有记录，$\mathcal F_{<I}$ 记读取 $I$ 前的记录。

对每个窗口从已有记录选择实多项式 $D_I(u,x,y)$，次数和系数一致有界，要求
$$
                    D_I(y,x,u)=-D_I(u,x,y).
$$
用 $p,r$ 表示 $U,Y$ 的整层边缘，核 $T$ 及 $S$ 按[层边缘变分](action.md)。有
$$
 \boxed{\quad
 \sum_I\mathbb E\left|
      \mathbb E[D_I(U_I,X_I,Y_I)\mid\mathcal F_{<I}]\right|^2
    \le C S_{T^2}(p,r)
    \le C(\Delta_j+\Delta_{j+1}).
 \quad}                                                             \tag{1}
$$
$C$ 只依赖 $m,N,\beta$ 和多项式界。第二个不等式见[两步核](../center-plane/contraction.md#少用一个实层)，也可用
$$
      S_{T^2}(p,r)
          =a_j+a_{j+1}-\tfrac12[V_{T^2}(p)+V_{T^2}(r)]
          \le a_j+a_{j+1}-R_{j-1}-R_{j+1}.
$$
这比[逐点切向预测](triangular.md)多了非切向的读数。例如可直接取 $X_i\cdot(U_i-Y_i)$，或给定其余已读自旋后再选择一个固定次数的两侧读数。与[读高斯中点的条件估计](chain.md)不同，这里已读的是物理中层的自旋值本身。

## 二　一个窗口内的积分恒等式

记 $E=(S^{N-1})^I$，参考律为球面均匀概率的乘积 $\sigma_I$。在给出 $X_{\Lambda\setminus A}$ 后，$X_I$ 的水平权记为 $w(x)$，即所有碰到 $I$ 的水平边的指数权乘积。这些边的另一端只可能在 $I$ 或已给出的补集。对所有这些水平外部构形，$w$ 有统一正上下界，各阶导数也有统一上界。置
$$
          \psi_u(x)=e^{\beta u\cdot x}\sqrt{w(x)} .
$$
对任一上述 $D=D_I$，存在实函数 $b(u,x)$，其一致范数只依赖 (1) 所列常数，使所有 $u,y\in E$ 均有
$$
       \int b(u,x)\psi_u(x)\psi_y(x)d\sigma_I(x)
           =\int D(u,x,y)\psi_u(x)\psi_y(x)d\sigma_I(x).
                                                                        \tag{2}
$$
特别地，左侧若将 $b(u,x)$ 改为 $b(y,x)$，就只改一个负号。

下面验证 (2)。按有限和只需先处理 $D=f(u)h(x)g(y)$。设 $L$ 是核 $e^{\beta y\cdot x}$ 的积分算子，$M_g$ 是乘以 $g$。令
$$
              R_u(x)=w(x)e^{\beta u\cdot x}h(x),\qquad
              \widetilde R_u=L^{-1}M_g L R_u .
$$
若 $\widetilde R_u$ 定义良好且一致有界，取
$b(u,x)=f(u)\widetilde R_u(x)/(w(x)e^{\beta u\cdot x})$ 即得 (2)。

单点 $\ell$ 次球谐在 $L$ 的单点因子下的特征值为
$$
       \lambda_\ell=(\beta/2)^\ell
                \sum_{k\ge0}\frac{(\beta^2/4)^k}{k!\,(N/2)_{\ell+k}} .
$$
记 $(a)_n=a(a+1)\cdots(a+n-1)$。把球谐写成对称无迹张量的收缩并展开指数，即得此式。确实只有 $\ell+2k$ 次项有贡献，所有 $\ell$ 根张量指标都要配到指数的指标，余下 $2k$ 根互配，球面矩的分母为 $2^{\ell+k}(N/2)_{\ell+k}$。上式的和在 $1/(N/2)_\ell$ 与 $e^{\beta^2/4}/(N/2)_\ell$ 之间。于是若 $|\ell-\ell'|\le d$，两特征值之比至多是 $C_{d,N,\beta}(1+\ell)^d$。

给 $I$ 上的次数向量 $\mathbf l$ 记球谐张量积投影为 $P_{\mathbf l}$，乘积特征值为 $\lambda_{\mathbf l}$。若 $g$ 次数至多 $d$，$P_{\mathbf l'}M_gP_{\mathbf l}$ 只在每个坐标的次数差至多 $d$ 时非零。这用多项式的球谐分解和 $M_g$ 自伴性即可。因此
$$
  \widetilde R_u=
      \sum_{\mathbf l,\mathbf l'}
          \frac{\lambda_{\mathbf l}}{\lambda_{\mathbf l'}}
                         P_{\mathbf l'}M_gP_{\mathbf l}R_u
$$
一致绝对收敛。事实上特征值之比只付固定多项式，$\|P_{\mathbf l}R_u\|_2$ 按任意幂衰减，可对球面乘积 Laplace 算子反复分部积分。将 $P_{\mathbf l'}$ 子空间上的二范数换成一致范数，至多再乘其维数的平方根，由正交投影核对角恒定得到。维数是固定多项式量级，次数向量的计数也只付多项式。所有估计都一致于 $u$ 和已给出的自旋。该构造由一致收敛也给出对记录的可测依赖。

## 三　两个端点的反向微扰

记 $\alpha_p,\alpha_r$ 为 $T^2$ 的两份自耦合配平测度。真实三层律相对有限测度
$$
          d\mathcal L=T(u,x)T(x,y)
                        \,d\alpha_p(u)d\sigma(x)d\alpha_r(y)
$$
的广义相对熵恰为 $S_{T^2}(p,r)$。这是因为给定 $U,Y$ 后的 $X$ 用相同的桥，且两端是 $T^2$ 的最优耦合。以下把 (2) 中的函数逐窗记为 $b_I$。选取 $\mathcal F_{<I}$ 可测的实系数 $z_I$，其绝对值均小于某个统一小常数。定义
$$
     A_\pm(u,x)=T(u,x)\prod_I
            (1\pm z_I b_I(u_I,x_I)) e^{-c z_I^2}.
$$
系数和 $b_I$ 的选择只看真实中层中先前给出的自旋，因此对同一个 $x$，不同端输入的选择完全相同。因 $b_I$ 一致有界，取足够小的系数界后两种因子都为正。取 $c$ 足够大，则对任意两端 $u,u'$，
$$
           \int A_\pm(u,x)A_\pm(u',x)d\sigma(x)
                         \le T^2(u,u').                              \tag{3}
$$
事实上按 $T(u,x)T(x,u')$ 权给定 $x_{\Lambda\setminus A}$，各窗条件独立。正在读取的窗口 $I$ 的条件密度正比于 $\psi_{u_I}(x_I)\psi_{u'_I}(x_I)$。根据 (2) 的反对称性，乘入的两个线性因子相乘后一次项的条件均值为零。二次项绝对值至多 $C z_I^2$，由 $e^{-2c z_I^2}$ 吸收。所以逐步乘这些修正的条件期望不增。自适应次序也满足这个论证。

由 (3) 对两份配平测度分别积分，$\int A_+(u,x)d\alpha_p(u)$ 和 $\int A_-(y,x)d\alpha_r(y)$ 在 $L^2(\sigma)$ 中的范数至多一。因此将 $\mathcal L$ 中两个 $T$ 改成上述两个相反符号的因子后，所得测度总质量仍至多一。对它使用真实三层律的相对熵非负性，展开对数得
$$
 S_{T^2}(p,r)
    \ge \mathbb E\sum_I z_I[b_I(U_I,X_I)-b_I(Y_I,X_I)]
                         - C'\mathbb E\sum_I z_I^2 .
$$
在真实律中给定 $U,Y$ 及先前记录时仍有同样的窗口条件律，所以右侧一次项由 (2) 恰为 $2\sum_I\mathbb E[z_I D_I(U_I,X_I,Y_I)]$。取 $z_I$ 为 (1) 内条件期望的统一小正倍数，得 (1)。

(3) 并不要求对高阶球谐上的无界算子取指数。只需要作用在这里的指数核向量后得到有界函数，再用二次修正控制两份自耦合。对一般连续读数可先取固定精度的多项式逼近，但在 (1) 的整个平方和中这么做会另付与窗口数有关的误差，故 (1) 只声明固定多项式界的结果。
