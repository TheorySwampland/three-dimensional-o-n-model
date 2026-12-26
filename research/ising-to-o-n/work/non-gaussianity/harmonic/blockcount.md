# 保留一根未读轴时的分组整数局部极限

**研究推导，待复核。** 在[一组实轴的整数极限](integer.md)中，若只剩一根轴，(4) 的 Beta 密度可能在上端点发散。此页给报告加一个离零有间隔的连续测试，使这个边界不再出现。并且可先在已读子空间中再转一次标架，逐组指定整数计数。

三维最近邻零场单位球面，固定有限 $N\ge3$，在偶周期磁化率端点先取周期热力学极限，沿 W 和可积二荷纪录及共同子列。将 $k<N$ 根实轴分为 $b$ 个非空块 $A_j$，维数为 $k_j$，其余 $n=N-k\ge1$ 轴记为 $B$。这里暂不要求 $k_j\le2$。记
$$
       H_j=\langle Y^{A_j},(Y')^{A_j}\rangle,\qquad
       H=\sum_{j=1}^b H_j,\qquad W=\langle Y,Y'\rangle.
$$
$\mathbb Q_N,\overline M=(M+M')/2,\Delta=M-M',T,x$ 等同[该页 (2)](integer.md#二次型的一根大特征值)。

## 结论

给定 $\beta\ge0$、非负连续径向函数 $\chi$ 在 $\mathbb R^n$ 上支于固定环 $0<c\le|y|\le C$，另取独立高斯 $Z$ 的协方差 $I_n/(2(1+\beta))$，置
$$
                   \chi_R=\mathbb E_Z
                           \chi\big(\eta(\overline M^B+Z)\big).
$$
取任意整数列 $2\tau m_j\to s_j>0$，记 $s=\sum_j s_j$。有
$$
 \boxed{\begin{aligned}
       &\frac1{(2\tau)^b Z_N}\mathbb E\left[
                \prod_j\frac{H_j^{2m_j}}{(2m_j)!}
                       e^{W-H+(1-\beta)|\Delta^B|^2/4}\chi_R\right]\\
       &\qquad\longrightarrow
          \left(\frac2{1+\beta}\right)^{n/2}
             \left[\prod_j\frac{\pi^{k_j/2}s_j^{k_j/2-1}}
                                        {\Gamma(k_j/2)}\right]
             \frac{\int_{\mathbb R^n}\chi(y)
                              \mathcal L((\sqrt s,y))^2dy}{I_N^*}.
 \end{aligned}}                                                     \tag{1}
$$
若 $n\ge2$，还可以取 $\chi=1$。正紧计数区间上的误差对所有这些整数一致，右端的 $s_j$ 此时用当前值 $2\tau m_j$。

## 先固定整个子空间

如[一组的旋转积分](integer.md#在共同旋转中积分)，在原图上各给第二层的 $A_j$ 反号，将 $H_j$ 全部限成正数，乘 $2^b$。因此 (1) 的左边为
$$
     \mathbb E_{\mathbb Q_N}
          e^{(1-\beta)|\Delta^B|^2/4}\chi_R
                       \prod_j\rho_{j,R}(\tau H_j),\qquad
       \rho_{j,R}(t)=
           \frac{\mathbf1_{\{t>0\}}(t/\tau)^{2m_j}e^{-t/\tau}}
                    {\tau(2m_j)!}.
$$
这些密度各有 $O(\tau^{-1/2})$ 的上界且集中在各自的 $s_j$，离开固定小邻域后的上界指数小。故可只在每个 $t_j$ 的该邻域处理。由[任意阶的余项 (2)](integer.md#二次型的一根大特征值)，可限于
$\|T-xx^{\mathsf T}\|_{\rm op}\le\tau^{c_0}$，其中 $c_0>0$ 固定且充分小。坏事件概率至多为 $\tau$ 的任意固定幂，足付密度乘积和差模式的 Hölder 费用。

作一次共同正交旋转。先取已读的 $k$ 维子空间 $E$，令
$$
         t=\operatorname{tr}(\Pi_E T)=\sum_j t_j.
$$
在上面的限制下，$|t-|\Pi_E x|^2|\le k\tau^{c_0}$。可先把 $\chi_R$ 中的高斯限在 $|\eta Z|\le c/2$，因为补集概率指数小。故 $\chi_R$ 非零时，
$$
             \lambda-t\ge |x|^2-t-\tau^{c_0}
                          \ge c^2/4-(k+1)\tau^{c_0},
$$
其中 $\lambda$ 为 $T$ 的最大特征值。这就保证[一组的密度式 (4)](integer.md#在共同旋转中积分)中的 $1-q$ 有固定正下界。确实 $1-q=(\lambda+r_0-t)/(\lambda-r)$，$r,r_0$ 趋零且 $t$ 有界。于是即使 $n=1$ 也有统一的密度上界。$n\ge2$ 时，$\chi=1$ 的情形已在该文处理。

## 在已读子空间再旋转

给定 $E$，设 $T_E$ 为压缩到 $E$ 的算子。可写
$$
          T_E=\lambda_E u u^\top+D_E,\qquad
              |\lambda_E-t|+\|D_E\|=O_k(\tau^{c_0})
$$
其中 $u$ 为首单位特征向量，因为 $T_E$ 接近秩一且 $t$ 有正下界。在 $E$ 再取均匀标架。若 $D_E=0$，逐块投影的平方长度
$p_j=|\Pi_{A_j}u|^2$ 有参数 $(k_1/2,\ldots,k_b/2)$ 的 Dirichlet 分布。故给定 $E$，前 $b-1$ 个 $t_j$ 的条件密度在所需邻域中应为
$$
        t^{1-b}\frac{\Gamma(k/2)}{\prod_j\Gamma(k_j/2)}
                        \prod_j(t_j/t)^{k_j/2-1},
                  \qquad t_b=t-\sum_{j<b}t_j .
                                                                    \tag{2}
$$
$b=1$ 时费用为一。以下说明非零 $D_E$ 下实际密度与 (2) 之差一致趋零。

先把 $u$ 在随机标架下的坐标写成 $v(p)=(\sqrt{p_j}\theta_j)_j$。各 $\theta_j$ 为相应块内独立均匀单位向量，与 $p$ 独立。给定这些方向，令 $v_*=(b^{-1/2}\theta_j)_j$。先由一个独立的均匀剩余标架把 $u$ 送到 $v_*$，再作用
$$
             2 w(p)w(p)^\top-I,\qquad
             w(p)=\frac{v_*+v(p)}{|v_*+v(p)|}.
$$
最后一个正交变换恰将 $v_*$ 送到 $v(p)$，且分母一致有正下界。由条件 Haar 概率，这样选取的整个标架分布正确。固定所有辅助变量后，从 $(p_j)_{j<b}$ 到 $(t_j)_{j<b}$ 的映射为
$$
                   (t_j)_{j<b}=t(p_j)_{j<b}+r(p).
$$
在整个单纯形上 $\|r\|_\infty\lesssim_k\tau^{c_0}$。因各 $t_j$ 限在正紧区间，所有原像都在单纯形的固定内部区域 $p_j\ge a>0$。在那里上式的正交矩阵有一致有界的一阶导数，所以 $\|\nabla r\|\lesssim_{k,a}\tau^{c_0}$。故映射在该凸区域上单射，每个所需点在稍放大的内部区域有唯一原像，后一项由对 $p=t^{-1}[(t_j)_{j<b}-r(p)]$ 用压缩映射即得。原像与 $(t_j/t)_j$ 相差 $o(1)$，Jacobian 行列式为 $t^{b-1}+o(1)$。对原 Dirichlet 密度换元，便得到所称一致收敛。

## 合并

由 $(t,t_1,\ldots,t_{b-1})$ 到 $(t_1,\ldots,t_b)$ 的 Jacobian 绝对值为一。$\chi_R$ 与差模式因子只用 $E$，不读其内部标架。故可把上面的第二次换元与第一次的迹密度相乘，再对 $\rho_{j,R}$ 积分。密度一致有界，差模式权由 $e^{|\Delta|^2/4}$ 控制，有严格高于一次的矩。沿 $T\to U U^\top,\ \Delta\to G$ 的联合极限，用[一组的极限步骤](integer.md#在共同旋转中积分)，各 $t_j$ 等于 $s_j$，$\chi_R$ 趋于 $\chi(\Pi_B U)$，独立差模式权给 $(2/(1+\beta))^{n/2}$。当 $n=1$ 时，由 $\chi$ 的支撑已去掉第一次密度的奇性。当 $n\ge2,\chi=1$ 时可能的边界 $|U|^2=s$ 为零测集。此时留下的是密度 $\mathcal L(U)^2/I_N^*$ 下前 $b$ 个块长平方在指定点的密度，保留了 $\chi$ 权。逐块极坐标正是 (1)。
