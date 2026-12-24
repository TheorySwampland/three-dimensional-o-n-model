# 给定平面半径后同步多份实振幅差

**研究推导，待复核。** 在[前后分组的预测式](../plateau/split.md)内，将第一块取为一座平面。把其振幅差的整个条件分布按从当前点到磁窗的响应加权。对应的分部式有一个符号明确的余项，检验函数须对**概率测度**凸。可以同时读任意固定多份条件独立的振幅差。下面也写出两份时的原始边项及它与[共用半径](../plateau/circle.md)的关系。

## 固定图的记号

任意有限连通图，零场铁磁单位球面，$N\ge3$，边权 $J_{ij}$，置 $w_{ij}=J_{ij}/2$。实轴取 $X,Z,Y$，都乘 $\sqrt2$。先给定
$$
              r_i=(X_i^2+Z_i^2)/2,\qquad d_i=(X_i^2-Z_i^2)/2 .
$$
下文 $\mu$ 指 $r$ 的边缘律，$\nu=\nu_r$ 指给定整表 $r$ 后 $d$ 的律。取非负非零磁窗 $f$，写
$$
 \begin{aligned}
   a_i^+&=\mathbb E[X_iX_f\mid r,d],&
   a_i^-&=\mathbb E[Z_iZ_f\mid r,d],\\
   a_i&=\mathbb E[X_iX_f\mid r],&
   b_i&=\mathbb E[Y_iY_f\mid r].
 \end{aligned}
$$
以上均非负，且 $\nu(a_i^+)=\nu(a_i^-)=a_i$。在开立方体内 $a_i,b_i>0$。给任意固定 $0\le p\le1$，置
$$
 \begin{gathered}
      A_i=p a_i^++(1-p)a_i^- ,\qquad
      C_i=p a_i^+-(1-p)a_i^- ,\\
      \nu_i(\phi)=\frac{\nu(A_i\phi)}{a_i},\qquad
      \omega_i(\phi)=\frac{\nu(C_i\phi)}{a_i},\qquad
                      |\omega_i|\le\nu_i .
 \end{gathered}
$$
$\nu_i$ 是概率。$p=1$ 时 $\omega_i=\nu_i$。$p=1/2$ 时 $\nu_i$ 在全表 $d\mapsto-d$ 下不变，$\omega_i$ 则改变符号。

## 概率测度上的凸函数

取有限列光滑实测试 $\Phi(d)$，在整个闭立方体 $[-1,1]^{\mathcal V}$ 的邻域定义。写 $u=\nu(\Phi),\ u_i=\nu_i(\Phi)$。以 $h$ 表它们值域的凸包邻域内的一阶连续可微实函数，
$$
       B_h(y,x)=h(y)-h(x)-\nabla h(x)\cdot(y-x).
$$
则
$$
 \boxed{\begin{aligned}
   &\int \sum_i f_i[a_i h(u_i)-b_i h(u)]\,d\mu\\
   &\quad+\int \left[
      \sum_{ij} w_{ij} b_i a_j B_h(u_j,u_i)
                  +\sum_i f_i b_i B_h(u,u_i)\right]d\mu\\
   &=\int \sum_i b_i a_i\,
               \nabla h(u_i)\cdot\omega_i(\partial_{d_i}\Phi)\,d\mu .
 \end{aligned}}                                                     \tag{1}
$$
双重求和用有向点对。若 $H(\rho)=h(\rho(\Phi))$ 关于概率测度 $\rho$ 凸，则第二行的整份余项非负。无需 $\Phi$ 的坐标函数凸。

给出推导。用[平方半径配分](../plateau/split.md#两组条件二点) $B_j$。置 $x=(r+d)/2,\ z=(r-d)/2$，则 $B_2(r)\,\nu_r$ 在 $d$ 上的密度为 $2^{-|\mathcal V|} B_1(x) B_1(z)$。对 $X$ 臂的单组式为
$$
             \partial_{x_i}(B_1(x)a_i^+)
                         =B_1(x)(f_i+\sum_j w_{ij}a_j^+).
$$
$Z$ 臂同理。以 $\partial_{x_i}=\partial_{r_i}+\partial_{d_i}$ 及 $\partial_{z_i}=\partial_{r_i}-\partial_{d_i}$ 作分部，得到
$$
  \partial_{r_i}(B_2(r)a_i u_i)=
       B_2(r)\left[f_i u+\sum_j w_{ij}a_j u_j
                                +a_i\omega_i(\partial_{d_i}\Phi)\right].
                                                                    \tag{2}
$$
可先将 $x_i,z_i$ 密度延拓为负半轴上的零，对 $r_i$ 的紧支测试用弱导数。两条单组式分别在被微分的端面消失，因为 $B_1(x)a_i^+=O(\sqrt{x_i})$，$B_1(z)a_i^-=O(\sqrt{z_i})$。其余端面的负半次幂可积。开区间内也可按 $x_i/r_i$ 变量的固定积分区间直接验证光滑性。

在 (2) 中先取常数一，再相减给
$$
   a_i\partial_{r_i}u_i=
       f_i(u-u_i)+\sum_j w_{ij}a_j(u_j-u_i)
                                 +a_i\omega_i(\partial_{d_i}\Phi).
                                                                    \tag{3}
$$
写 $\mu'$ 为密度，则[两组分部式 (5)](../plateau/split.md#时间方向和空间方向)给
$$
  \partial_{r_i}(\mu'a_i b_i)
       =\mu'\left[f_i(b_i-a_i)+\sum_j w_{ij}(b_i a_j-b_j a_i)\right].
$$
将 $\partial_{r_i}(\mu' a_i b_i h(u_i))$ 积分求和，代入 (3)，边项中交换一次 $i,j$ 即得 (1)。两个端面没有边界项，$\mu'a_i b_i$ 分别按 $O(r_i)$、$O((1-r_i)^{(N-2)/2})$ 消失。展开后所有积分由密度乘有限图的有界量控制。

## 多份样本

例如 $H(\rho)=\int F(d^1,\ldots,d^k)\prod_{\alpha\le k}d\rho(d^\alpha)$，$F$ 为固定光滑对称函数。此时 (1) 中的梯度项换成
$$
    k\int \partial_{d_i^1}F(d^1,\ldots,d^k)\,
              d\omega_i(d^1)\prod_{\alpha=2}^k d\nu_i(d^\alpha),
$$
$B_h$ 换成
$$
    B_H(\tau,\rho)=H(\tau)-H(\rho)
        -k\int F(d^1,\ldots,d^k)\,
                       d(\tau-\rho)(d^1)\prod_{\alpha=2}^k d\rho(d^\alpha).
$$
先取有限个分离变量的乘积即可用 (1)。一般情形在闭立方体上将函数及一阶偏导一致多项式逼近，再对称化。这里也可直接在每一份变量上使用 (2) 并取乘积法则。$k$ 只需固定，不同次数的式子允许相加。

特别 $k=2$ 时边项为
$$
    B_H(\nu_j,\nu_i)=
        \iint F(d,e)
        \left(\frac{A_j(d)}{a_j}-\frac{A_i(d)}{a_i}\right)
        \left(\frac{A_j(e)}{a_j}-\frac{A_i(e)}{a_i}\right)
                                                  d\nu(d)d\nu(e).   \tag{4}
$$
只须 $F$ 对总质量零的测度为半正定核，就有非负的余项。例如 $F(d,e)=-\|g(d)-g(e)\|^2$ 时 (4) 是 $2\|(\nu_j-\nu_i)(g)\|^2$。在 $p=1/2$ 时验符号只需用分别关于 $d,e$ 偶对称的部分。微分项对应给两份样本同步的半径速度 $b_i a_i(A_i(d)/a_i)(A_i(e)/a_i)$，再分别以 $C_i/A_i$ 倍为各自振幅差的速度，其绝对值都不超过半径速度。式 (1) 没有用到把这一速度延拓成过程。

另一个例子是任何一组非负系数乘 $\rho(g)^{2l}$ 的和，$l$ 为正整数。此时对测度的凸性直接成立，即使 $g$ 带号。相反，只知道 $F$ 的一阶偏导数都小，并不能确定 (4) 的符号。

## 三维中的逼近与符号障碍

三维最近邻、固定有限 $N\ge3$、[周期磁化率端点](../../continuity/endpoint.md)、W、[可积二荷牛顿纪录](../plateau/selector.md)。$m_R=R^3b_R$，每个实磁窗用普通单位 $1/(R^3\sqrt{g_R})$。$f$ 取非负非零光滑母窗，$v$ 非负非零且光滑紧支在有界开盒 $K$ 中。

取同一 $r$ 上的两份条件独立振幅差 $d,e$。有对称光滑函数 $F_R(d,e)$，只读 $i/R\in K$ 的坐标，满足
$$
 \begin{gathered}
         \sup_i(|\partial_{d_i}F_R|+|\partial_{e_i}F_R|)
                                        \le \epsilon/m_R,\\
         F_R(d,e)\longrightarrow T(v),\qquad
                   T=P_X+P_Z,\quad P_X=\tfrac12{:X^2:}
 \end{gathered}                                                      \tag{5}
$$
的任意精度逼近，$\epsilon$ 任意小。第二行在共同格距极限中取任意固定阶均方或高矩逼近，下文只须二阶。可沿任意联合收敛的子列使用，柱函数先在该极限选好再送格距。

确实，置 $D^1=\lim\sum d_i\delta_{i/R}/(\alpha m_R)$，$D^2$ 同理，$\alpha=1/\sqrt2$。按[共同半径的平方收缩 (5)](../plateau/circle.md#共同半径下的有限套对比)，两份的 $S(D^j)$ 都是同一份 $T$，$S(D^1+D^2)=2T$。每一份有[所有中心上的界](../thickness/recovery.md#对所有中心的共同控制)，相加即可用于和。故[两份测度相减的证明](extension.md#两个实分量的平方差)原样给出 $T$ 在这两份输入同时相差有限变差时不变。该证明中对混合式只需按固定的二进尺度先用均方收敛选共同的几乎处处收敛子列。再用[有限窗逼近](extension.md#有限窗和小斜率)，将所选函数对两份变量交换作平均即得 (5)。不需假设两份振幅差在极限中独立。

若能在 (5) 额外使 (4) 及相应终点余项非负，并确保
$$
     \liminf_R \int\sum_i f_i a_i
                     \big[H_R(\nu_i)-H_R(\nu)\big]d\mu\ge0 ,
               \qquad H_R(\rho)=\rho^{\otimes2}(F_R),              \tag{6}
$$
就可排除这一分支。为精确表述，(6) 可以只要求在选取的逼近中下极限的负部随逼近误差一起趋零。事实上 (1) 右边的绝对值为 $O(\epsilon)$，因 $\int\sum_{i/R\in K}a_i b_i\,d\mu=O(m_R)$，同[一访单位的估计](ward.md#三维必要条件)。而
$$
        \int \sum_i f_i(a_i-b_i)H_R(\nu)\,d\mu
                    \quad\text{可任意逼近}\quad \int v(G*f)^2>0 .
$$
这是给定 $r$ 后的条件独立及 Wick 收缩。具体地 $\sum_i f_i(a_i-b_i)$ 是 $X_f^2-Y_f^2$ 的条件均值，二阶有界。$T(v)$ 用[给定整份半径后的读数](../plateau/circle.md#共同半径下的有限套对比)逼近即可，因此可先按条件 Jensen 用 (5)，再以实际磁平方取限。若 (6) 和余项符号都成立，(1) 两侧矛盾。

当前 (5) 单独并未给出这两项。特别 $\nu_i$ 的一份读数已作了响应加权，同一位置上两份独立加权的乘积与一般的 $\nu^{\otimes 2}$ 不同。
