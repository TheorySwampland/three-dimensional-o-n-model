# 一份角流的随机散度和源端对数

**研究推导，待复核。** [角电荷表](coherent.md)可以从一份实际 XY 图抽到。给每根边副本一个独立签名，取散度的一半即可。对给定该记录的源端匹配，有一个实稳定的条件生成函数，它的两个因子是同一电荷表上的两次换源。再用两份独立的这样的抽样，可以直接接上[合并边数的平方比较](../rotation/rate.md)。

## 给定全部无向重数

先固定任意有限非负耦合 XY 图、各点平面半径及同向实源。设 $z_i=r_i w_i,\ w_i=e^{\mathrm i\phi_i}$。向外加一个角度为零的场点，物理作用是
$$
             \sum_e j_e(w^{d_e}+w^{-d_e}),\qquad j_e\ge0 .
$$
每边取定向，$d_e$ 是去掉外点行的有向关联向量，源边在内点的分量取 $+1$。一条原边的 $j_e=J_{ij} r_i r_j/2$。若场是 $t(Z_f+Z_f^-)$，按[磁窗记号](dynamics.md#条件极限)，则各源边 $j_e=t b_i$。

将指数展开并积分角度，抽到每边重数 $k_e$，副本各自编号，条件于 $k$ 后按所有平衡方向 $\sigma$ 均匀抽样。准确地说，
$$
    \Pr(k,\sigma)\ \propto\
                 \prod_e\frac{j_e^{k_e}}{k_e!}\,
                   \mathbf1_{\{\sum_b \sigma_b d_{e(b)}=0\}} .
$$
$b$ 是边副本号，$e(b)$ 为相应的边。按[真实源桥的角配对](../rotation/edge.md#合并并暂时忘掉配对)在每个内点将入边与出边均匀配对。给定无向接合，源桥与闭圈的方向分别独立公平，桥 $\gamma$ 的两个源端 $b_\gamma,c_\gamma$ 符号相反。于是给所有源端各用一个变量 $u_b$，
$$
   H_k(u)=\mathbf E\left[\prod_{b\text{ 为源端}}(1+u_b\sigma_b)
                                      \,\middle|\, k\right]
         =\mathbf E\left[\prod_\gamma(1-u_{b_\gamma}u_{c_\gamma})
                                      \,\middle|\, k\right].          \tag{1}
$$
这里包括同点的两个不同源端。

$H_k$ 为实稳定多仿射多项式。为证，给内点各置变量 $x_i$，每根内边副本用 $x_i+x_j$，在 $i$ 的源端 $b$ 用
$$
                         (1+u_b)+(1-u_b)x_i .
$$
将每点的 $x_i$ 次数取成该点总度数的一半，再除以 $u=0$ 的系数即得 (1)，因选到 $x_i$ 的边为该点负号的边。所有变量位于开上半平面时，$(1+u_b)/(1-u_b)$ 也在那里，因此乘积无零。求导、置零及 Hurwitz 给出实稳定性。

## 只给散度

给每边指定 $0\le\alpha_e\le1$，允许读半径，不读刚才的样本。在每个副本上独立另抽 $\epsilon_b=\pm1$，正号概率为 $\alpha_{e(b)}$，与原来的方向和接合条件独立。记
$$
    n=\tfrac12\sum_b \epsilon_b d_{e(b)},\qquad
    C_n=[w^n]\exp\sum_e j_e
                     \big(\alpha_e w^{d_e}+(1-\alpha_e)w^{-d_e}\big).
$$
$n$ 是整数表。令 $\mathcal B_1$ 为 $\epsilon_b=\sigma_b$ 的副本集合，余下为 $\mathcal B_2$。由原来流平衡，
$$
     n=\sum_{b\in\mathcal B_1}\sigma_b d_{e(b)}
       =\sum_{b\in\mathcal B_2}(-\sigma_b) d_{e(b)} .
$$
故 $\Pr(n)\propto C_n^2$。更具体地，第一份保留方向，第二份将方向反过来。给定 $n$ 后，两份有向重数独立，都按 $C_n$ 中的正项归一抽取。确实每边从 $k_e$ 个编号中划分各类的多项系数恰分解原来的阶乘。这也说明允许取确定性的定向。比如二分图上所有内边和源边都按同一二分定向时，$n_i$ 恰为每点总度数的一半乘确定符号，此例要求源只落在二分的一侧。

把 $C_n$ 中各源边的两个系数分别乘 $1+u_i,1-u_i$，所得系数除以原来的 $C_n$ 记为 $R_n(u)$，只在 $C_n>0$ 的表使用。源端变量取相应内点的 $u_i$。由上面的条件独立和 (1)，
$$
   \boxed{\quad
       H_n^*(u)=\mathbf E\left[\prod_\gamma
                  (1-u_{i(b_\gamma)}u_{i(c_\gamma)})\,\middle|\, n\right]
                  =R_n(u)R_n(-u) .
        \quad}                                                      \tag{2}
$$
因给定 $k$ 后 $n$ 不用 $\sigma$，(1) 在再给 $n$ 后依然适用。式 (2) 并未要求原来的每条桥都在同一份中。

$R_n(u)$ 是实稳定多项式的局部一致极限。将每个指数按 $(1+\cdot/M)^M$ 逼近，当 $u_i$ 在开上半平面、$w_i$ 在开下半平面时，三个乘子 $(1+u_i)w_i,(1-u_i)/w_i,w_i/w_j$ 都不会是严格负实数。按[上下半平面的取系数](coherent.md#二阶核与无零点)即得。$R_n(-u)$ 由共轭有同样结论。因 $R_n(0)=1$，可丢掉逼近中最初的零式。

## 一个区域内的配对数

给定 $k$ 或 $n$，记相应的条件期望为 $\mathbf E_*$。给各源端非负权 $h_b\le1$，给定 $n$ 时要求只依位置，取 $h_b=h(i_b)$。令
$$
         b_\gamma'=h_{b_\gamma}h_{c_\gamma},\qquad
         B_h=\sum_\gamma b_\gamma',\qquad
         B_{h^2}=\sum_\gamma (b_\gamma')^2.
$$
则有一列 $0\le\lambda_j^2\le1$，$\sum_j\lambda_j^2<\infty$，使
$$
   \boxed{\quad
       \mathbf E_*\prod_\gamma(1+v b_\gamma')
                   =\prod_j(1+v\lambda_j^2) .
         \quad}                                                     \tag{3}
$$
给定 $k$ 时这列数有限，给定 $n$ 时 $\lambda_j$ 是 $R_n(u h)$ 的非零实根的负倒数，按重数开列。于是对每条实际源桥再按 $b_\gamma'$ 的概率独立保留，条件于 $k$ 或 $n$ 后，所留桥数的分布就是参数 $\lambda_j^2$ 的独立 Bernoulli 之和。特别 $h$ 取指标时得到两个端点同在该集合中的桥数。

确实将所有变量取成 $u h_b$，(1) 的左边为偶实根式，(2) 的右边为实根式与其反向的乘积。两边都在 $|u|<1$ 的实轴严格正。取 $v=-u^2$ 即得有限乘积的情形。对 (2)，多项式逼近也在上述开线段严格正。根倒数的平方和是 $v$ 的一次系数，在逼近中有界。按大小递减抽取子列，得到 (3) 右边至多再乘一个 $e^{c v}$，$c\ge0$。理由是尾部因子的对数与一次项之差在固定紧集上至多为常数乘尾部最大参数乘全部平方和。有限图上 $|R_n(u h)|\le C_n' e^{C|u|}$，直接在单位环面取系数即可。因此在正 $v$ 上增长至多为 $C_n''e^{2C\sqrt v}$，迫使 $c=0$。比较 (3) 对数前两项得
$$
    \sum_j\lambda_j^2=\mathbf E_* B_h,\qquad
    \sum_j\lambda_j^4=\mathbf E_* B_{h^2}-\operatorname{Var}_*B_h .   \tag{4}
$$

## 与真实振幅的条件投影

回到[电荷的连续时间转移](dynamics.md#条件极限)所取的三维最近邻、周期磁化率端点、固定有限 $N\ge3$、W 及可积二荷牛顿纪录。先送热力学体积和格距，随后 $t\to\infty$。固定 $q$ 实光滑紧支于 $\{f>0\}$，$L=-\Delta/(4\pi)$。令
$$
   \theta=\frac{L(pq)}{f},\qquad A=f\theta^2,\qquad
   d=2\theta q-q^2,\qquad u=L(pq^2),\qquad
   E=G(u,u),\qquad \Sigma=G(A,A).
$$
在 $f=0$ 处比例取零。以下 $B_\theta$ 允许实带号测试，仍取端点乘积的和，不要求 (3) 的实根结论。对 (1) 或 (2) 的任一记录 $\mathcal F$，先给定全部平面外坐标 $y$，再读记录，记
$$
   D_\theta=\frac{\mathbf E[B_\theta\mid y,\mathcal F]}{t^2},
                 \qquad
   \widehat D_\theta=\frac{\mathbf E[B_\theta\mid y]}{t^2}
                      = 2\widehat{(\operatorname{Im} Z_{f\theta})^2}.
$$
帽始终表示给定 $y$。末式用[源端乘积式](../rotation/edge.md#端点对的条件生成式)的单份版本，须将该页的场强换成 $\sqrt2 t$，因其中单实轴含 $\sqrt2$。若 $\mathcal F=n$，由 (2)，
$$
         D_\theta=-t^{-2}
                 \left.\partial_z^2\log R_n(z\theta)\right|_{z=0}.
$$
特别在源边均为对称分配时，这正是[单步估计](dynamics.md#取像及单步)中的 $D_\theta$。

由[真实横向响应 (2)](../rotation/projection.md#两个非负误差)，在上述取限次序有
$$
    \boxed{\quad
       t^2\operatorname{Var}\widehat D_\theta\ \longrightarrow\ E/2,
        \qquad
       E/2+o(1)\ \le\ t^2\operatorname{Var}D_\theta\
                                        \le\ \Sigma+o(1).
       \quad}                                                       \tag{5}
$$
对上界，未给 $y$ 时按真实平面旋转的同一源端乘积式，
$$
      \mathbf E\prod_\gamma(1+v\,\theta_{b_\gamma}\theta_{c_\gamma})
       =\left\langle e^{2t\sqrt v\,\operatorname{Im}Z_{f\theta}}\right\rangle_t .
$$
固定 $t$ 在格距极限后右边的前两阶系数与 $e^{v t^2 G(f\theta,f\theta)}$ 相同，故 $\operatorname{Var}B_\theta-\mathbf E B_{\theta^2}\to0$。再将 $\theta$ 换为 $\theta^2$ 得 $\mathbf E B_{\theta^2}\to t^2\Sigma$。这给 (5) 的上界。$\theta\ge0$ 时，按 (4) 还得到
$$
        \lim_R\left(t^2\operatorname{Var}D_\theta
                    -t^{-2}\mathbf E\sum_j\lambda_j^4\right)=0 ,
$$
若 $\theta$ 大于一，按一次齐次恢复 $\lambda_j$ 的尺度。该式对每个固定 $t$ 成立。因而 (5) 的下界正是由真实振幅读到的这份四次根矩的贡献。

## 两张表相加以后

给定 $y$ 后抽两份独立的同一角图及同一规则的标记。取 $\mathcal F=k$ 时记 $\mathcal S=k_1+k_2$，取 $\mathcal F=n$ 时记 $\mathcal S=n_1+n_2$。令 $N_j(d)$ 为第 $j$ 份在各源端上的 $d$ 权和，$\widehat N(d)=\mathbf E[N_j(d)\mid y]$。则
$$
 \boxed{\quad
 \limsup_R\left\|
     \mathbf E\left[\sum_{j=1}^2
       \left(t(D_{\theta,j}-\widehat D_\theta)
                        -\frac{N_j(d)-\widehat N(d)}{2t}\right)
                          \,\middle|\, y,\mathcal S\right]\right\|_2
                       \le C_\theta/t\qquad(t\ge1).
 \quad}                                                             \tag{6}
$$
确实投影到 $y,\mathcal S$ 时，可将每份 $tD_{\theta,j}$ 换回 $B_{\theta,j}/t$。给定全部合并重数 $K=k_1+k_2$ 后，$n_1+n_2$ 只用各个边副本独立的共同标记抽样，不再读取哪些副本属于哪份。于是只需在 $y,K$ 上证明 (6)。由[给定合并边数 (1)](../rotation/edge.md#端点对的条件生成式)，
$$
          2\mathbf E[B_{\theta,1}+B_{\theta,2}\mid y,K]
                          =N_K(\theta^2)-V_K(\theta)
$$
其中 $V_K$ 是合并边数上重新按平衡方向抽出的源端流方差。因 $\theta^2-d=(\theta-q)^2$，(6) 左端正好受[放大后仍有界的误差 (2)](../rotation/rate.md#固定场强的平方等式)中给定振幅的计数标准差除以 $2t$ 控制。

在 $\mathcal F=n$ 时，记源边偏置 $m_i=2\alpha_i-1$，$\mathcal U_j$ 为第 $j$ 份取像。若某些 $C_n=0$，按原定义只读正质量的表，这时等距改成二阶收缩。按两个有向重数表的条件独立，
$$
   \frac{\mathbf E[N_j(d)\mid y,n_j]}{2t}
         =\mathcal U_j\left(\operatorname{Re} Z_{fd}
                  +\mathrm i\operatorname{Im}Z_{fmd}\right).
$$
第一项与 $\widehat N(d)/(2t)=\widehat{\operatorname{Re} Z_{fd}}$ 的二阶距离按[纵向预测 (2)](dynamics.md#条件极限)为 $O(1/t)$。故 (6) 内的计数项可直接换成 $\mathcal U_j(\mathrm i\operatorname{Im} Z_{fmd})$，不变更误差阶。特别若源边公平标记，得到
$$
    \limsup_R\left\|
       \mathbf E\big[t(D_{\theta,1}+D_{\theta,2}-2\widehat D_\theta)
                              \mid y,n_1+n_2\big]\right\|_2
                           \le C_\theta/t .
$$
这里未把条件去掉。一份记录上的同阶误差仍可能被两份独立记录相加所消去。
