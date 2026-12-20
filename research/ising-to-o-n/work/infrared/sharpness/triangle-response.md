# 三角形的一端拆成若干端口

设 $N\ge3$，$n=N-1$。在三角形的三条边上放 $r,s,t>0$。把第一点拆成方向 $e,f$，令
$$
 H(r,s,t,c)=\log\int
          e^{r e\cdot X+s f\cdot Y+t X\cdot Y}\,dX\,dY,\qquad c=e\cdot f ,
$$
$X,Y$ 表示独立单位球面先验变量。未写 $c$ 的导数一概计算于 $c=1$。置
$$
              \lambda=H_c,\quad d=-H_{cc}/\lambda,\qquad
                           m_x=H_r,\quad m_y=H_s .
$$
本页的比较常数可依赖 $N$ 与包含 $r,s,t$ 的给定紧正区间。

给定任意一组端口，其方向为 $\sigma_i$，将 $e,f$ 分别换成
$\sum_i p_i\sigma_i,\sum_i q_i\sigma_i$，$p,q$ 为任意两个非负概率列。所得对数积分记为 $\Phi$，并记 $\pi=(p+q)/2$。这里两组方向都允许分散，同一端口可同时有 $p_i,q_i>0$。取 $u_i,v_i$ 为实数，定义
$$
 \begin{aligned}
 U&=\operatorname{Var}_p u,\qquad V=\operatorname{Var}_q u,\qquad
        a=\bar u_p-\bar u_q,\qquad \bar u_p=\sum_i p_i u_i,\quad
                                  \bar u_q=\sum_i q_i u_i ,\\
 K_v(ij)&=\tfrac n2(v_i^2+v_j^2)-v_i v_j .
 \end{aligned}
$$

## 三角形的几个标量

有
$$
            H_{rr},H_{ss},H_{tt},H_{rs},H_{st},H_{tr}>0,\qquad
              \lambda,\lambda_r,\lambda_s,\lambda_t>0.             \tag{1}
$$
说明一个统一证明。球面卷积算子核 $e^{z X\cdot Y}$ 在次数 $l$ 的球谐上的特征值记作 $a_l(z)$，维数为 $d_l$。由球谐加法公式，
$$
      e^{H(r,s,t,c)}
           =\sum_{l\ge0} d_l a_l(r)a_l(s)a_l(t)P_l(c),
           \qquad P_l(1)=1 .
$$
$P_l$ 为归一化轴对称球谐。为核对所用特征值，可对齐次调和多项式 $Y_l$ 展开
$\int e^{\xi\cdot X}Y_l(X)\,dX$。球面偶矩配对中 $Y_l$ 的两条指标不能相连，因调和性。其余配对给正系数乘 $Y_l(\xi)|\xi|^{2k}$，故 $a_l$ 在零点首项为正倍数 $z^l$，对 $z>0$ 严格正。又因对 $\xi$ 作 Laplace 算子不改变积分，径向方程为
$$
       (z^n a_l')'=z^n\big(1+l(l+n-1)/z^2\big)a_l .
$$
相邻两式相乘相减，得
$z^n(a_{l+1}'a_l-a_{l+1}a_l')$ 从零严格增加。因此 $a_l'/a_l$ 随 $l$ 严格增加。各球谐和的逐项微分可以从指数级数的阶乘尾得到，因为次数低于 $l$ 的多项式没有该球谐分量，而 $d_l$ 与所需端点导数只按固定幂增长。

令 $\omega$ 为权 $d_l a_l(r)a_l(s)a_l(t)$ 归一化的概率，置
$$
   k_l=\frac{l(l+n-1)}{n},\qquad
   P_l'(1)=k_l,\qquad P_l''(1)=\frac{n}{n+2}k_l(k_l-1).
$$
后两式由 $(1-c^2)P_l''-ncP_l'+n k_lP_l=0$ 得到。于是 $\lambda=\mathbb E_\omega k_l$，不同参数间的混合导数是两个严格递增列的协方差。这证明 (1)，同一参数的二阶导数直接是方差。下文及[两端同时拆分](triangle-different.md)还会用到
$$
                \operatorname{Var}_\omega k_l
                     =\lambda+\tfrac2n\lambda^2
                                      -\tfrac{n+2}{n}d\lambda .     \tag{2}
$$

## 同向二次式和单个额外读数

使 $\sigma_i$ 沿同一平面转过角 $\theta u_i$，在零点取二阶亏损。$\Phi$ 的该读数为
$$
         D(u)=-\left.\partial_\theta^2\Phi\right|_0
                        =r m_x U+s m_y V+\lambda a^2 .               \tag{3}
$$
这是因为两个合成向量的长度在二阶的减少分别为 $U,V$，单位方向间的余弦在二阶的减少为 $a^2$。二次式的点积边权为
$$
   \lambda_{ij}=r^2 G_{xx}p_i p_j+s^2 G_{yy}q_i q_j
                        +\lambda(p_i q_j+p_j q_i)
                         \asymp \pi_i\pi_j \qquad(i<j),             \tag{4}
$$
其中 $G_{\alpha\beta}$ 是 $X,Y$ 在同一横轴上的二点，指标分别为 $x,y$。这里用了
$$
   r m_x-\lambda=r^2G_{xx},\quad
   s m_y-\lambda=s^2G_{yy},\quad\lambda=rsG_{xy},
$$
见[两条腿的转角公式](fisher.md#两条腿合并)。这些等式也可由 (3) 比较各项直接导出。

若另读 $X\cdot Y$，条件均值的二阶亏损为
$$
       \partial_t D=r H_{rt}U+s H_{st}V+\lambda_t a^2
                                  \asymp\operatorname{Var}_\pi u .  \tag{5}
$$
若另读 $\sigma_i\cdot X$，对该边独立增量求导。把 $\xi_i=u_i-\bar u_p$，则二阶亏损为
$$
     D_{xi}=rH_{rr} U+s H_{rs}V+
                    m_x\xi_i^2+2(\lambda/r)a\xi_i+\lambda_r a^2
                           \asymp \sum_l\pi_l(u_l-u_i)^2 .          \tag{6}
$$
确实，增加强度改变 $r,p$，$\partial(rU)=\xi_i^2$ 且
$\partial\bar u_p=\xi_i/r$。最后的二元二次式由[直达边的导数](fisher.md#两端核)严格正定，其余用 (1)。同理，
$$
     D_{yi}=r H_{rs}U+s H_{ss}V+
                    m_y\zeta_i^2-2(\lambda/s)a\zeta_i+\lambda_s a^2,
                        \qquad \zeta_i=u_i-\bar u_q .
$$

## 四次传播

令 $R_z(\theta)$ 是从北极向切轴 $z$ 作角 $\theta$ 的旋转。对两根单位切轴 $z,w$ 作
$$
                  \sigma_i=R_z(\theta u_i)R_w(\varphi v_i)\mathbf e_0 .
$$
置 $T_\parallel=\partial_\theta^2\partial_\varphi^2\Phi|_0$ 于 $z=w$，$T_\perp$ 为两轴正交时的值。定义
$$
         B_\Phi(u,v)=\tfrac n2
                         \left(\tfrac1n T_\parallel
                                   +\tfrac{n-1}n T_\perp\right).
$$
这就是[逐列旋转](cold-star.md#四次余项的传递)中要用的核。四次混合系数是混合导数的 $1/4$，传播核还要乘 $2n$。下证
$$
      B_\Phi(u,v)\asymp
                    \sum_{i<j}\pi_i\pi_j(u_i-u_j)^2 K_v(ij).        \tag{7}
$$

先看 $T_\parallel$。两个角在同一平面相加，[四阶端角 (7)](angle-four.md#球面图的正混合)给非负。对 $N>4$ 也能用该式，因为平面外的方向系统仅有 $X,Y$ 两点，所有耦合缩放上的边正关联只需自身方差非负。

下面估计 $T_\perp$。令
$$
      c_1=\sum_i p_i v_i,\quad c_2=\sum_i q_i v_i,\qquad
                  b=(r c_1,s c_2)^{\mathsf T}.
$$
上面二点矩阵 $G$ 也可在第一平面的两场方向不对齐时定义，所取坐标始终为第二根切轴，垂直于整个场平面。于是它依赖两场强度和夹角余弦三个参数。先求 $\varphi$ 的两次导数，第一项是各边因子减少的均值，第二项是新增垂直场的方差。再对 $\theta$ 求两次导数得
$$
 \begin{aligned}
 T_\perp={}&r\sum_i p_i v_i^2 D_{xi}
           +s\sum_i q_i v_i^2 D_{yi}\\
        &-b^{\mathsf T}(r U G_r+s V G_s+a^2 G_c)b .                 \tag{8}
 \end{aligned}
$$
矩阵导数在原 $r,s,t,c=1$ 处取。这里第二项中的场方向在第一次变动时恒为 $w$，因为 $R_z$ 固定 $w$，所以没有额外的转轴项。

在 (8) 中先看 $rU$ 的系数，
$$
      rH_{rr}\mathbb E_p v^2+sH_{rs}\mathbb E_q v^2-b^{\mathsf T}G_r b .
$$
分开两组方差，剩余的二元均值部分为
$$
          m_x c_1^2+2(\lambda/r)c_1(c_2-c_1)
                              +\lambda_r(c_1-c_2)^2 .                \tag{9}
$$
这是对 $m_x=rG_{xx}+sG_{xy}$、$\lambda=rsG_{xy}$ 求导得到。由 (6) 同一严格性，(9) 控制 $c_1^2+c_2^2$，而方差项的系数由 (1) 为正。故 $rU$ 的系数控制 $\mathbb E_p v^2+\mathbb E_q v^2$。$sV$ 同理。

余下依次将 (6) 末三项与相应的 $y$ 项对 $\xi_i,\zeta_i$ 配方。令
$$
    \rho_x=\lambda_r-\frac{\lambda^2}{r^2m_x}>0,\qquad
    \rho_y=\lambda_s-\frac{\lambda^2}{s^2m_y}>0 .
$$
去掉完全平方后，$a^2$ 的系数为
$$
              r\rho_x \mathbb E_p v^2+
                s\rho_y\mathbb E_q v^2-b^{\mathsf T}G_c b .
$$
扣去两组方差的正项，余下在 $c_1,c_2$ 上的矩阵为
$$
             \lambda
                \begin{pmatrix}
                    1-\lambda/(r m_x)-d & d\\
                    d &1-\lambda/(s m_y)-d
                \end{pmatrix}.                                     \tag{10}
$$
为核对，场方向余弦为 $c$ 时有
$$
    G_{xy}=\frac{H_c}{rs},\qquad
    G_{xx}=\frac{H_r}r-\frac{cH_c}{r^2},\qquad
    G_{yy}=\frac{H_s}s-\frac{cH_c}{s^2}.
$$
这是向两个场分别添加同一垂直方向的无穷小分量后取二次项。对 $c$ 求导即得 (10)。矩阵严格正定恰由[角曲率界 (2)](fisher.md#两端核)保证。

所有严格常数在所给紧区间上一致。因此在配方之前还可以先留下固定小正倍
$\sum_i(p_i\xi_i^2+q_i\zeta_i^2)v_i^2$，只改变 (10) 和 $\rho_x,\rho_y$ 一个任意小的量。由 (8) 于是得到
$$
 T_\perp\ \ge\
    c\left[(U+V+a^2)\big(\mathbb E_p v^2+\mathbb E_q v^2\big)
                  +\sum_i(p_i\xi_i^2+q_i\zeta_i^2)v_i^2\right].
$$
这与 (7) 右侧同阶，因为 $K_v(ij)\asymp v_i^2+v_j^2$，并且
$U+V+a^2\asymp\operatorname{Var}_\pi u$。

为得上界，可以直接对 $\Phi$ 在端口处作 Taylor 展开。取 $\pi_h$ 最大的 $h$ 为参照，按[径向势的差分分组](cold-star.md#提取二次部分)，在 $D\cup\{h\}$ 的每项受
$C\prod_{i\in D}\pi_i$ 控制。确实每个端口微分都带一个 $rp_i$ 或 $sq_i$。对 $\theta$ 求两次导数时可先减去 $u$ 在支撑上的任一共同值，因第一层旋转在乘积外侧。故每项的混合系数受
$$
    C\prod_{i\in D}\pi_i
            \max_{i,j\in D\cup\{h\}}(u_i-u_j)^2
            \max_{l\in D\cup\{h\}}v_l^2
$$
控制。把 $u_i-u_j$ 在实现后一最大值的 $l$ 处分开，且任意不同两点 $a,b$ 都有 $\prod_{i\in D}\pi_i\le C\pi_a\pi_b$，求和就给出 (7) 上界。证明完成。
