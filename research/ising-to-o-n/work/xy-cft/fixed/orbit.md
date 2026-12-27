# 去掉保球运动后仍超过任意振幅幂

**研究推导，待复核。** 在[三次底荷的热调和入口律](../pairball/affine.md)上使用[保球群不变事件的逃逸](../pulse/orbit.md)，包括该页 (6) 的同心热步极限。不要求真壁上已经给出这种非零调和余量。保球权为 $d\rho=W^2dq$，$u=v/W$，$d\mu=u^2d\rho$，$p_b=\xi_b/W$，其中 $v$ 为正单位底态且 $\xi_b=64e^{-C}b^{-3}L_{1/b}h$。记 $\mathcal I$ 为对 $\mathsf G=SO_0(3,1)$ 不变的角事件域，$\sigma=(u\,d\rho)|_{\mathcal I}$。则 $m_b$ 为 $(p_b\,d\rho)|_{\mathcal I}$ 对 $\sigma$ 的密度。

## 不变事件上的自身概率

对每个固定 $L>0$，
$$
        \boxed{\qquad
            \lim_{b\to\infty}\int_{\{m_b\le b^L\}}
                              m_b\,d\sigma=0 .
                 \qquad}                                           \tag{1}
$$
特别是存在只用不变事件的测试，在 $p_b\,d\rho$ 下概率趋一，在 $u\,d\rho$ 下至多为 $b^{-L}$。并且
$$
          \frac{1}{\log b}\int m_b\log m_b\,d\sigma\to\infty .
$$
允许熵本身为正无穷。下文只用一次远距离热步的定性结论，与[正入口路径](../pairball/growth.md)不同，不假定 $m_b$ 在 $\mathcal I$ 上已经是某个定步长半群的入口律。

## 用一次长热步判别增长

令 $P_t$ 为概率空间 $(X,\mu)$ 上的保常数、保正、自伴收缩半群，$P_1$ 二阶紧。取概率密度 $f_b$，只要求对某列固定的 $A\to\infty$，
$$
                \lim_{A\to\infty}\limsup_{b\to\infty}
                       \int(1\wedge P_{\log(b/A)}f_b)\,d\mu=0 .
                                                                    \tag{2}
$$
则
$$
            \lim_{b\to\infty}\int_{\{f_b\le b^L\}} f_b\,d\mu=0
                              \qquad(L>0).                          \tag{3}
$$
固定 $A$，只在 $n=\lfloor\log(b/A)\rfloor$ 步上读同一条链。由保常数性和凹性，(2) 中的重叠在改成 $P_n$ 后只减小。以 $\mathbb Q_0$ 为 $X_0,\ldots,X_n$ 的平稳律，转移为 $P_1$，写
$$
       g_j=P_j f_b,\qquad d\mathbb Q=f_b(X_0)\,d\mathbb Q_0 .
$$
给定 $X_j,\ldots,X_n$ 后，密度在相应事件域上就是 $g_j(X_j)$。故在 $\mathbb Q$ 下按 $j$ 递减读，
$1\wedge g_j(X_j)^{-1}$ 为非负上鞅。这与[从高阈值起不再跌回](../pairball/growth.md#从高阈值起不再跌回)相同，直接约去分母后只剩正支撑指标，再用凹性即可。令 $K>1$，则
$$
      \mathbb Q\{\text{某个 } g_j(X_j)\le K\}
                              \le K\int(1\wedge g_n)\,d\mu .
$$

每个 $E_j=\{g_j>K\}$ 有 $\mu(E_j)\le1/K$。由紧性，
$\delta_K=\sup_{\mu(E)\le1/K}\|\mathbf1_E P_1\|_{2\to2}\downarrow0$。
在 $\mathbb Q_0$ 下同时落入所有 $E_j$ 所需的 $n$ 次乘子和热步的算子范数乘积至多 $\delta_K^n$。因此
$$
      \int_{\{f_b\le b^L\}} f_b\,d\mu
                  \le K\int(1\wedge g_n)\,d\mu+b^L\delta_K^n .
$$
先取 $K$ 使 $e^L\delta_K<1$，固定 $A$ 送 $b\to\infty$，最后送 $A\to\infty$，得 (3)。

## 容许去掉一份位置权

对 $f_b=m_b/u$ 和 $P_t f=e^{3t}u^{-1}e^{-tD}(uf)$ 应用上节，$D$ 按 $\rho$ 图读取。由[远距离热步 (6)](../pulse/orbit.md#一次远距离热步怎样搬动全群平均)，(2) 成立。这里对固定 $A$ 先在 $L^1(\mu)$ 中取极限，所得函数再随 $A\to\infty$ 依概率趋零。截到一即可。热步紧性由[物理热迹](../copy/purity.md)给出。

还要排除 $f_b$ 的大值只来自 $u$ 太小。由[不变事件密度的公式 (3)–(4)](../pulse/orbit.md#在不变事件上计算密度)，取该处的 Haar 归一，置 $\ell_g=1-|g^{-1}0|^2$。对每个 $\delta\in(0,1)$，
$$
 \begin{aligned}
       \int_{\{u<\delta\}} f_b\,d\mu
         &=\int_\mathsf G\left(\int_{\{u<\delta\}} u\, U_g p_b\,d\rho\right)dg\\
         &\le\int_\mathsf G(\delta\wedge\ell_g^3)\,dg
                 \le C\delta^{1/3}.
 \end{aligned}                                                       \tag{4}
$$
两个界各由 $\int U_g p_b\,d\rho=1$ 和 $\int u U_g p_b\,d\rho=\ell_g^3$。末项用 $g^{-1}0=z$ 的像测度 $d^3z/(\kappa(1-|z|^2)^3)$，在 $1-|z|^2=\delta^{1/3}$ 处分开。取 $\delta=1/b$，在余下部分 $m_b\le b^L$ 将给 $f_b\le b^{L+1}$。按 (3)，
$$
        \int_{\{m_b\le b^L\}}m_b\,d\sigma
                =\int_{\{m_b\le b^L\}} f_b\,d\mu\longrightarrow0 .
$$
这就证明 (1)。熵结论按 $m_b>b^L$ 约束其正部，另一部分用 $x\log x\ge-1/e$ 后放开 $L$。没有给出原格能检验的固定不变事件，也没有排除 $m_b$ 的这种增长。
