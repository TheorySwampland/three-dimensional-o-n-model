# 两项对数代价下的整段二荷传递

**研究推导，待复核。** 采用[两区间通量](../reconnect/flux.md)的三维最近邻、固定有限 $N\ge2$、[周期磁化率端点](../../continuity/endpoint.md)及其零场平移不变态，先送热力学极限。这里把相邻层的绝对可和费用送入任意长度的区间。不能直接去掉远反射上界中的半径比。办法是在每个分割处暂时去掉若干项，让这些短区间在整棵树上互不相交。

## 结论

记 $z_i=s_i^1+\mathrm i s_i^2$，$V(p,f)=\langle z_p\bar z_f\rangle$。令 $L=-\Delta_{\rm lat}$，$\chi$ 为固定光滑径向函数，在单位球内为 $1/2$，在半径二外为零。用整数下标 $j$ 表示二进尺度，
$$
 \begin{aligned}
     w_j&=L[\chi(\cdot/2^j)],\\
     [f,g]_p&=2V(p,f)V(p,g)-\tfrac12
                                  \langle z_p^2\bar z_f\bar z_g\rangle,
                &q_p(f)^2&=[f,f]_p .
 \end{aligned}
$$
$p$ 为非负格点概率，$f,g$ 可带号。对充分大的 $a$、整数 $b>a$，有一列只依赖固定几何和模型的 $\mu_j\ge0$，$\sum_j\mu_j<\infty$，使任意固定 $M>0$ 下
$$
 \boxed{\qquad
   \sup_{\operatorname{supp}p\subset Q_{2^a/1000}}
        q_p(w_b-w_a)^2
       \le C_M \log^2(2+b-a)
                  \left[\sum_{j=a}^{b-1}\mu_j+(1+b-a)^{-M}\right].
     \qquad}                                                        \tag{1}
$$
因 $V(p,f)^2\le q_p(f)^2$，还控制
$|\langle z_p^2(\bar z_{w_b}-\bar z_{w_a})^2\rangle|$。这里的对数作用于区间包含的**二进步数**。单步由[同尺度结论](../arrival/side.md#覆盖整个环带)给出，长段允许总费用乘这两项对数，不能据此直接对任意增长的步数得到趋零。

## 两个输入

按[通量比较](../reconnect/flux.md#结论)取
$$
       \mu_j=d_{2^j}+E_{2^j}^2+E_{2^{j+1}}^2+
                              F(2^j)-F(2^{j+1}).
$$
其中 $d$ 为固定大盒体积磁窗的四阶亏损，$E$ 为带几何尾的二点 Laplace 反射范数，$F$ 为不增非负的横向零动量差分。所需的固定常数可以一次选定。由[体积窗](window.md)、[格点 Laplace](laplacian.md)及[单桥通量](../reconnect/prefix.md#结论)可和。

对半开整数段 $I=[s,t)$，记
$$
       X_I=w_t-w_s,\qquad x_I=q_p(X_I),\qquad
                   \mu(I)=\sum_{j=s}^{t-1}\mu_j .
$$
空段的各量为零。由[固定正源半范数](../reconnect/trace.md#只用非负的固定正荷源)，$[\ ,\ ]_p$ 半正定，故有三角及 Cauchy。对 $[a,b)$ 内一切子段有
$$
 \begin{aligned}
      x_{[i,i+1)}^2&\le C\mu_i,\\
      |[X_I,X_J]_p|&\le C\big(x_I+2^{-g/2}\big)
                                               \sqrt{\mu(J)}
 \end{aligned}                                                       \tag{2}
$$
第二式要求 $I$ 先于 $J$ 且二者间空出 $g\ge9$ 个整数。确实在[有号反端通量 (1)](../reconnect/flux.md#结论)取 $\delta=X_I,\ u=3\cdot2^t$。有 $\|\delta\|_1\lesssim u,\ V(p,|\delta|)\lesssim1$，且 $3\cdot128<2^9$。该式直接允许左侧的 $q_p$ 内积。

## 只在每个分割点丢一次短段

置 $n=b-a,\ m=\mu([a,b))$，取
$$
             g=\left\lceil 10+(M+3)\log_2(1+n)\right\rceil .
$$
将整段按每 $g$ 项切成小组，最后一组可以较短。向右以空组补到组数是二的幂。第零层为小组，每层把相邻的两段合并，最高层记为 $h$。令
$$
      A_k=\sum_{I\text{ 在第 }k\text{ 层}} x_I^2,
                 \qquad B^2=\max_{0\le k\le h} A_k+m+(1+n)^{-M}.
$$
第零层由三角及 Cauchy 有 $A_0\le Cg m$。

从第 $k$ 层到下一层时，对每对非空的左右子段 $I,J$，取出 $I$ 的最后一小组 $G$，记 $I'=I\setminus G$。$J$ 非空保证 $G$ 有 $g$ 项。若 $I'$ 非空，用 (2) 处理它和 $J$，再用三角 $x_{I'}\le x_I+x_G$。若 $I'$ 空，只须处理 $G$。总有
$$
        |[X_I,X_J]_p|
        \le C(x_I+x_G+2^{-g/2})\sqrt{\mu(J)}+x_G x_J .               \tag{3}
$$
设 $m_k$ 为本次取出的各组 $\mu(G)$ 之和。每个可能的分割点只在一层用到，且切割都在原始小组边缘，故
$$
             \sum_{k<h}m_k\le m,\qquad
                  \sum_{G\text{ 在本层取出}}x_G^2\le Cg m_k .
$$
对 (3) 分项求和，用 $A_k^{1/2}\le B,\ \sqrt m\le B$ 及 $\sqrt{n2^{-g}}\le B$ 得
$$
            A_{k+1}-A_k\le C B\left(\sqrt m+\sqrt{g m_k}\right).
$$
加到最大值所在层并再用一次 Cauchy，
$$
       B^2\le C(g+1)m+(1+n)^{-M}
                        +C B\left(h+\sqrt{gh}\right)\sqrt m .
$$
因为 $h\lesssim\log(2+n),\ g\lesssim_M\log(2+n)$，吸收一次项即证 (1)。这里给短段记账时若每一层都付全部 $\mu$，会再多一项对数。
