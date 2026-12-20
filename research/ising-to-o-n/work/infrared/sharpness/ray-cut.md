# 同向场下横向核的割单调性

设整数 $N\ge2$，任意有限零场铁磁单位球面图。向量列 $u\ge0$，场为 $\sqrt t\,e\cdot S_u$，$S_v=\sum_i v_i\sigma_i$。记 $K_t[v,w]$ 为 $S_v,S_w$ 在一条与 $e$ 正交的轴上的协方差。记 $L_t$ 为沿 $e$ 的纵向协方差。

**定理。** 对任意实列 $v$，支撑在 $u>0$ 的位置，有
$$
      \boxed{\quad
        -\partial_t K_t[v]\le -\partial_t K_t[u,v^2/u].
          \quad}                                                       \tag{1}
$$
右侧 $v^2/u$ 逐点计算，在共同零点取零。因而对任意两个非负列 $a,b$，取 $u=a+b$，
$$
      \boxed{\qquad \partial_t K_t[a,b]\le0\qquad (t\ge0).\qquad}      \tag{2}
$$
无需两列支撑不交，亦无坐标比值的限制。这里场方向与两列的和一致，未对固定场的任意一对点得到逐项符号。

用[场射线的记号](ray-response.md#任意同向场射线上的横向与纵向响应矩阵)，即
$$
 \mathcal H=-\tfrac12\partial_t K_t,\quad
 \mathcal L=-\tfrac12\partial_t L_t,\quad
 D[v]=\mathcal H[u,v^2/u],\quad
 d_*(v)=(1+(t/2)\partial_t)\mathcal H[u,v],\quad
                   E_*[v]=d_*(v)^2/d_*(u),
$$
还有同时成立的另一条不等式
$$
                \boxed{\qquad \mathcal L[v]\ge4E_*[v]-D[v].\qquad}    \tag{3}
$$
这在 $u\ne0$ 时使用，$d_*(u)>0$ 见所引场射线证明。零场强处用解析延拓。(1) 是 $\mathcal H\preceq D$。由 $d(v)=\mathcal H[u,v]$ 在非负列上非负，故 (1) 给
$$
       \mathcal H[a,b]=\mathcal H[u,a]-\mathcal H[a]
                         \ge d(a-a^2/u)=d(ab/u)\ge0 ,
$$
这就证明了 (2)。对 $u=0$ 时各式的零导数可直接处理。

## 根的连续参数

先取有限平方标记的高斯模型，使用[齐次反演和根前缀 (4)](root-prefix.md#齐次反演)与[非零场的恒等式 (5)](ray-response.md#有限标记模型)。特别，方向在平移坐标中已归一化为全一列，$V$ 是相应测试列，$0<s_1<\cdots<s_n$ 为根参数。定义
$$
  \sigma_\nu=\sum_i q_{\nu i}V_i^2-b_\nu^2\ge0,\qquad
  S(t)=\sum_\nu\frac{\sigma_\nu}{(s_\nu+t)^2}=D_2-B_2 .
$$
将根处 Hessian 的前缀写成分段常矩阵
$$
       -\sum_{s_\nu<z}\nabla^2 s_\nu
                  =\begin{pmatrix}A(z)&C(z)\\ C(z)&B(z)\end{pmatrix}
                  \succeq0 .
$$
矩阵在 $(s_1,s_n)$ 外为零，端点值不影响积分。本页的 $A,B,C$ 只表示此矩阵的三个实标量。于是
$$
        P_j=j\int_0^\infty\frac{A(z)}{(t+z)^{j+1}}\,dz,\quad
        C_j=j\int_0^\infty\frac{C(z)}{(t+z)^{j+1}}\,dz,\quad
        J_j=j\int_0^\infty\frac{B(z)}{(t+z)^{j+1}}\,dz.
$$
仍有 $0\le P_1(t)\le S(t)$，这是 $H(-t)$ 逐项非负的 Rayleigh 不等式。由 (5)，
$$
    \mathcal H[V]=B_2+C_2-P_1+t P_2,\qquad
    \mathcal L[V]=-B_2+4(B_2-tB_3)+C_2+P_1-tP_2 .
$$
在上述模型里 $D[V]=D_2$ 且 $B_2-tB_3\ge E_*[V]$。故 (1)、(3) 的共同充分条件是
$$
                |C_2|\le S(t)+P_1-tP_2 .                            \tag{4}
$$
由前缀矩阵半正定，
$$
          |C_2|\le
                   \int_0^\infty \frac{z A(z)+B(z)/z}{(t+z)^3}\,dz .
                                                                         \tag{5}
$$
核心是用反演后两个对角元之间的精确关系比较 (4)、(5) 右侧。

## 反演后的二阶导数

用 $p,v$ 表示齐次多项式的两套源，$s_\nu$ 的两个参数对应 $p=x\mathbf1+aV,\ v=\mathbf1+bV$。在原点有
$$
             s_{\nu,bb}=s_\nu^2 s_{\nu,aa}-2s_\nu\sigma_\nu.         \tag{6}
$$
事实上 $P(p,v)=\prod_i v_i\,\Phi(p,-1/v)$，$\Phi$ 关于两套变量对称且每个单项式两套次数相等。因而
$$
         P(x\mathbf1,\mathbf1+bV)
             =\prod_i(1+bV_i)\,P(x/(\mathbf1+bV),\mathbf1).
$$
写 $\lambda_\nu(W)$ 为 $P(x\mathbf1+W,\mathbf1)$ 中第 $\nu$ 个根参数的解析延拓。由上式在根 $x=-s_\nu(0,b)$ 处代入，得到
$$
    s_\nu(0,b)=
       \lambda_\nu\left(s_\nu(0,b)
                   [bV-b^2 V^2+O(b^3)]\right).
$$
在零处 $\partial_{W_i}\lambda_\nu=q_{\nu i}$，故一次项为 $s_\nu b_\nu$，再取二次项即 (6)。按 $s_\nu<z$ 求和并分部，
$$
       B(z)=z^2 A(z)-2\int_0^z y A(y)\,dy
                          +2\sum_{s_\nu<z}s_\nu\sigma_\nu .          \tag{7}
$$

现在得到精确余项
$$
 \begin{aligned}
   S(t)+P_1-tP_2-\int_0^\infty
                          \frac{z A(z)+B(z)/z}{(t+z)^3}\,dz
       &=\int_0^1 v^2[S(vt)-P_1(vt)]\,dv\\
       &\ge0 .                                                       \tag{8}
 \end{aligned}
$$
说明计算。左侧先合并为
$S(t)-\int_0^\infty[t A(z)+B(z)/z](t+z)^{-3}\,dz$。代入 (7) 后，用有符号测度
$$
                  d\omega(y)=\sum_\nu \sigma_\nu\,d\delta_{s_\nu}(y)
                                         -A(y)\,dy .
$$
左侧恰是下式对 $\omega$ 的积分，
$$
 \frac1{(t+y)^2}-2y\int_y^\infty\frac{dz}{z(t+z)^3}
     = y\int_y^\infty\frac{dz}{z^2(t+z)^2}
     = \int_0^1\frac{v^2\,dv}{(y+tv)^2}.
$$
第一步用分部积分，第二步用 $v=y/z$。测度支撑在 $[s_1,s_n]$，交换积分无收敛问题。再用 $S(vt)\ge P_1(vt)$ 即证 (8)，从而 (4) 成立。

## 余项在原图上的形式

还可保留 (8) 中的非负项。令
$$
    G_t=(K_t-L_t)/(4t),\qquad
    \mathcal D_t[v]=G_t[u,v^2/u]-G_t[v].
$$
零处用连续延拓。$G_t$ 逐项非负，且 $G_t[u,v]=\mathcal H_t[u,v]$。前者可由两种荷源的 Rayleigh 不等式，后者也可由整体旋转读出。故 $\mathcal D_t$ 为非负二次型。实际成立
$$
  \boxed{\qquad
    D[v]-\mathcal H_t[v]\ge\int_0^1 y^2\mathcal D_{yt}[v]\,dy,\qquad
    \mathcal L_t[v]+D[v]-4 E_*[v]\ge\int_0^1 y^2\mathcal D_{yt}[v]\,dy .
    \qquad}                                                         \tag{9}
$$
在标记模型的平移坐标中，$G_t=H(-t)$，因为两个轴向的自由高斯项相同，故 $\mathcal D_t[V]=S(t)-P_1(t)$，上述两式直接由 (4)–(8) 及 (5) 的两个符号得到。场与测试转回原坐标后，$G_t$ 作非负矩阵的合同，故仍逐项非负。右侧的对角补项应使用平移坐标中的 $V^2$，与左侧 $D$ 同一规则。

取[固定半径极限](ray-response.md#取极限与混合项)，场列先取严格正，所有核与其导数在紧 $t$ 区间一致收敛，平移坐标的 $V^2$ 对应测试列趋于 $v^2/u$。这就给出原图 (9)，含重根情形可在固定标记数下先作单根扰动。再按 $u+\epsilon\mathbf1$ 取极限包含零坐标。对于不交支撑的 $a,b$，$u=a+b$，取 $v=a$ 时 $\mathcal D_t[a]=G_t[a,b]$，故 (2) 有定量形式
$$
                -\partial_t K_t[a,b]\ \ge\
                  \frac1{2t^3}\int_0^t s(K_s-L_s)[a,b]\,ds .
$$
