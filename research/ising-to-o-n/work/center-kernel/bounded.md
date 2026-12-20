# 单点条件一致有界仍允许固定中心的交换差

## 结论

固定 $N\ge2$、$\beta>0$。在自由方形横截面 $B_L=[-L,L]^2$，取层先验 $\sigma$ 为单位球面均匀概率的乘积。取原来的层间作用
$$
       C_B(x,y)=e^{\beta\sum_{i\in B_L}x_i\cdot y_i},\qquad
              T=U C_B U,\qquad b=U.
$$
同一横截面上的全部层使用相同的 $U$，同一横截面的所有长度也使用相同的 $T,b$。容许 $U$ 是不局限于最近邻的层内权。

**定理。** 存在严格正光滑且整体 $O(N)$ 不变的 $U=U_L$，具有以下性质。

* 存在与 $L$ 无关的 $C$，使任一格点上单独改动自旋时，$\log U$ 的改变量绝对值至多 $C$。因此在整柱任何格点，给定全部其它自旋后的条件密度相对球面均匀概率有统一正上下界。
* 令 $\lambda=\|T\|$，$\Omega$ 为单位正首向量，$Z_n=\langle b,T^n b\rangle$。对每一整数 $n\ge2$，
  $$
        0\le q_n:=\log\frac{Z_n}{\lambda^n\langle b,\Omega\rangle^2}
              \le C\frac{|B_L|}{n}\log^2(2n),
        \qquad q_{2L}\le C(1+\log^2\log L) .                         \tag{1}
  $$
  关于 $\log\log L$ 的式子只对充分大的 $L$ 使用。
* 两端距离为 $2L$，用 $X_j$ 记第 $j$ 层，编号从零开始。令 $a(x)=x_0\cdot x_{e_1}$，只读层内固定相邻两点。则
  $$
       \liminf_L\mathbb E a(X_{L-1})>1/2,\qquad
       \limsup_L\mathbb E a(X_L)<-1/2 .                              \tag{2}
  $$
  因而中心相邻两层联合律不趋于交换对称。

这把[轨道例子](orbit.md)中的单点条件下界改为一致的正数。所构造的层内权含有作用于许多远点的约束，允许每个截面另作选择。**尚未给出真实层内最近邻模型的反例。** 这个区分很重要，因为原模型 $N\le4$ 时已有[精确中心平移定理](../ising-ii/center.md#两到四分量的无对数结果)。

## 一　层内测度的选择

把单点层间核除以 $e^\beta$，并用 $U^2$ 乘入层参考律。于是以可能不归一的 $\mu=U^2\sigma$ 为参考，核为
$$
              K(x,y)=\exp\{-\beta\sum_{i\in B_L}(1-x_i\cdot y_i)\},
$$
端向量为一。公共正缩放不改变 $q_n$ 和路径律。除一个独立均匀点外，将格点两两配对，使用[两点特征](symbol.md#一正核特征与转移)的张量积。独立点的单点核行和恒定，所以其所有 $q_n$ 为零，下文省略它。标志对固定为 $0,e_1$，其它点对的位置任取。

用[分组路径 (1)](route.md#设定)的记号。主要部分使用 $(L-1)nD+1=o(L^2)$ 个点对，由[频数分组](gate.md)与标志组成。记 $\sigma_i$ 为对应 $A_i$ 的层内测度，即将该式各因子的测度作乘积。再令
$$
        \sigma_{\rm a}=\sum_{i=0}^{L-1} d_i\sigma_i,\qquad
        \sigma_{\rm b}=(h_R\,\pi_R)^{\otimes(L-1)}
                          \otimes(h_{\rm out}\,\mu_{\rm out}),
        \qquad h_R(x)=\langle\psi_x,v_R\rangle .
$$
这里 $x$ 和特征向量 $\psi_x$ 用相应整组，$\pi_R$ 是 $R$ 对应的测度。由[首向量表示](symbol.md#一正核特征与转移)，
$$
           A_{\sigma_{\rm a}}=D_L,\qquad
           b_{\sigma_{\rm b}}=\varphi .
$$
两个测度总质量均至多 $\exp[O(L nD)]=e^{o(L^2)}$，由频数分组的质量界和 $0<h_R,h_{\rm out}\le1$ 即得。故两个特征算子及两个特征均值的范数也有同一上界。

取余下 $m\asymp L^2$ 个点对为辅助部分。用[辅助测度](symbol.md#三选择端部辅助测度)的 $\rho,\tau,H,J,v,a_*,A,B$，其中 $A>10B\ge0$。这里 $A,B$ 只表示该文两个对数。取 $\alpha=A/2$，令
$$
 \boxed{\qquad
              \mu=\sigma_{\rm a}\otimes\rho^{\otimes m}
                 +e^{-\alpha m}\sigma_{\rm b}\otimes\tau^{\otimes m}.
 \qquad}                                                            \tag{3}
$$
两项**每层都在**。下文将证明第二项几乎只在两个端点出现。

所有因子有严格正光滑密度，保持整体旋转对称。对固定两点测度的乘积及其正组合，单点改变时的密度比有固定上下界。对于 $h_R$ 也有这一结论，因 $v_R=b_{h_R\pi_R}$，故
$$
                  h_R(x)=\int K(x,y)h_R(y)\,d\pi_R(y).
$$
改变 $x$ 中一个格点，只使 $K$ 乘 $e^{\pm2\beta}$ 之间的因子。$h_{\rm out}$ 同理。因此 (3) 密度的平方根 $U$ 满足定理的单点条件，尽管同一组的条件律可以依赖全部这些点的构形。

## 二　分开中间作用与端向量

用 $\mathcal T=A_\mu$，将特征均值 $b_\mu$ 除以 $e^{-\alpha m} a_*^m$ 记作 $b'$。置
$$
       \mathcal T_0=D_L\otimes H^{\otimes m},\qquad
       b_0=\varphi\otimes (b_\tau/a_*)^{\otimes m}.
$$
由 (3) 和两种辅助测度的归一化，
$$
 \begin{aligned}
   \|\mathcal T-\mathcal T_0\|
      &=e^{-\alpha m}\|A_{\sigma_{\rm b}}\otimes J^{\otimes m}\|
                                        \le e^{-\alpha m+o(m)},\\
   \|b'-b_0\|
      &\le e^{(\alpha-A)m+o(m)},\qquad
        \|b_0\|=e^{B m}.
 \end{aligned}                                                       \tag{4}
$$
由于 $A>10B$，两行的微扰即使乘上 $\|b_0\|^2$ 仍指数小。按[分组路径](route.md#四首态重叠)选择 $P_0$ 足够大，$\|\mathcal T_0\|\le1+O(2^{-p})$ 且 $L^2\,2^{-p}\to0$。用矩阵幂的望远镜和即有某个 $c>0$ 使
$$
 \left|
   \langle b',\mathcal T^{j} b'\rangle
              -\langle b_0,\mathcal T_0^{j} b_0\rangle
       \right|\le e^{-cm}\qquad(0\le j\le 2L).                       \tag{5}
$$

右边比较的试验量中，特征均值只取第二项，全部 $j$ 个中间测度只取第一项。因积分核和各测度都为正，(5) 所估的差其实是非负的遗漏权重。在 $j=2L-1$ 时，保留权重为
$$
    \langle\varphi,D_L^{2L-1}\varphi\rangle
           \left[\langle b_\tau/a_*,H^{2L-1}b_\tau/a_*\rangle\right]^m
                         \ \ge\ c\, c_L^2 ,
$$
其中 $c_L\ge e^{-C L\log^2 L}$ 是[分组路径 (3)](route.md#设定)中的量。方括号至少为一，因为 $H$ 半正定，且 $b_\tau/a_*$ 在单位首向量 $v$ 上的投影系数恰为一。因此 (5) 的相对误差趋零。按路径中各层选择 (3) 两项之一的联合正权，概率趋于一地，两端选第二项、内部全选第一项。

在这个条件下，辅助部分完全分开。其余编号路径的分布恰是[分组路径](route.md)，所以进一步以概率趋于一得到该文 (2) 的整条路径。给定它，标志对沿时间只在中心层用 $\mu_{\rm in}$，其余内层用 $\mu_{\rm out}$，两端用 $h_{\rm out}\mu_{\rm out}$。积分掉第 $L-1,L$ 层之外的标志，首向量关系给出两层律
$$
       dP(x,y)\propto h_{\rm out}(x)k(x,y)h_{\rm out}(y)
                             \,d\mu_{\rm out}(x)d\mu_{\rm in}(y).
$$
由[固定标志的选择](symbol.md#四标志读数)，其两个内积均值分别严格大于 $1/2$ 和严格小于 $-1/2$，而标志有界，故得 (2)。

## 三　保留全部长度的端部上界

$\mathcal T$ 和 $\mathcal T_0$ 均保持每组自己的子组置换不变空间，$b',b_0$ 在此空间中。正首向量也在其中，因为原层空间严格正核的首向量单纯且在这些置换下不变，特征表示交织该作用。在此不变空间中 $\mathcal T_0$ 的单位首向量为
$$
                  \Omega_0=\Omega_D\otimes v^{\otimes m}.
$$
由 $H$ 的固定谱隙及[分组路径的首态估计](route.md#四首态重叠)，次谱有统一间隔。因而 (4) 使 $\mathcal T$ 在此空间内的次谱与首值 $\lambda'$ 之比至多为某个固定 $\theta'<1$，首向量投影改变 $O(e^{-\alpha m+o(m)})$。例如把特征方程投到 $\Omega_0^\perp$ 后用谱隙求逆即可。记 $\Omega'$ 为其单位正首向量，利用 (4) 及 $\langle v,b_\tau/a_*\rangle=1$ 得
$$
            \langle \Omega',b'\rangle
                    =\langle\Omega_D,\varphi\rangle+O(e^{-c m})
                    \ge c' c_L .
$$
另有 $\lambda'\ge\|\mathcal T_0\|\ge1$，因第二项算子半正定。

由特征算子的表示，对 $n'\ge1$ 有
$$
         e^{q_{n'}}=
             \frac{\langle b',\mathcal T^{n'-1}b'\rangle}
                  {(\lambda')^{n'-1}\langle\Omega',b'\rangle^2}.
$$
这正是原端部量，因为 $\mathcal T=W_\mu W_\mu^*$，原转移在吸入端权并去掉共同常数后为 $W_\mu^*W_\mu$。正首向量在 $W_\mu$ 下映成 $\sqrt{\lambda'}\Omega'$，而 $W_\mu 1=b_\mu$，公共端向量缩放相消。

对 $2\le n'\le2L$，用 (5) 及 $H$ 的次谱上界 $\theta_H<1$，
$$
    1\le\langle b_\tau/a_*,H^{n'-1}b_\tau/a_*\rangle
                      \le1+C\theta_H^{n'-1},
        \qquad
    q_{n'}\le C L\log^2 L+C m\theta_H^{n'-1}.
$$
在 $n'=2L$ 时，保留[分组路径 (3)](route.md#设定)的精确上界，第一项还可换成 $C(1+\log^2\log L)$，因为分母有 $c_L^2$ 下界。对 $n'>2L$，
$$
               e^{q_{n'}}-1
                    \le(\theta')^{n'-2L}\big(e^{q_{2L}}-1\big).
$$
在 $2L<n'\le4L$ 只用 $q_{n'}\le q_{2L}$，更大长度直接用指数尾。结合 $m\asymp L^2$ 和 $n'/\log^2(2n')$ 最终递增，就有 (1)。有限多个不够大的截面可另取 $U=1$。

以上反例即使在每点只用两个自旋的内积标志上都可测得，端向量也没有单独选择。层内权虽然是固定两点权的正组合再作全层混合，混合本身却可以协调很远的自旋。原立方体的固定层内最近邻势仍是实质性的额外条件。
