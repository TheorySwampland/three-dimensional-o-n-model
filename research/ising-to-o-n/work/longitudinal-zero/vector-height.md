# 向量高度与任意实场的角响应变分

这是[标量高度公式](variational.md)的推广。分部积分只用各点球面上两种旋转，不需要计算依赖自旋的换元 Jacobian。高度变量可在每点带不同方向的实场。除一个四项非负的变分式外，条件横核还给出一个没有散度余项的显式试验场。

## 结论

在有限连通图上取 $N\ge d+2$，$d\ge1$，单位自旋
$$
 s_i=(T_i,Y_i,Z_i,U_i),\qquad Z_i\in\mathbb R^d,\qquad U_i\in\mathbb R^{N-d-2}.
$$
边作用为 $J_{ij}s_i\cdot s_j$，$J_{ij}\ge0$，$J$ 对称、无自环，连通性只计正边。单点场为
$$
              h_i T_i+k_i\cdot Z_i+u_i\cdot U_i
$$
其中 $h_i\ge0$，$k_i,u_i$ 是任意实向量。记 $K_{ij}=\mathbb E Y_iY_j$，给定整个 $Z=z$ 后写
$$
 m_i=\mathbb E[T_i\mid Z],\qquad
 M_{ij}=\mathbb E[T_iT_j-Y_iY_j\mid Z],\qquad D=mm^\top-M .
$$
条件图的半径平方是 $1-|z_i|^2$，故 $m,M,D$ 只依赖这些数，且如[四项非负性](variational.md#四个非负量)，
$0\le m_i\le1$，$0\le M_{ij}\le m_i m_j$，$D\succeq0$。

给定确定向量 $\lambda_i\in\mathbb R^d$，令
$$
      G=\sum_i h_i\lambda_i\cdot Z_i,\qquad
      \Gamma=\sum_i h_i\,\mathbb E m_i\,|\lambda_i|^2
                                         -\operatorname{Var}G .
$$
若每个 $\lambda_i$ 都垂直于所有 $k_j$，则由共同旋转及 $\mathbb E m=K h$，
$$
            \Gamma=\tfrac12\sum_{ij} h_i h_j K_{ij}|\lambda_i-\lambda_j|^2.
$$
一般实场时 $\Gamma\ge0$ 也可由[留空轴的协方差支配](../continuity/real-wick.md#被标记的一条路)直接得到。以下给它的变分表示。

在每点的闭单位球取光滑向量场 $w_i=w_i(z)\in\mathbb R^d$，允许读全部坐标。$\nabla_i$ 关于 $z_i$ 求导，$\partial_{i\alpha}$ 表示其第 $\alpha$ 个分量。置
$$
 \begin{aligned}
  g_i(w)&=\operatorname{div}_i w_i+k_i\cdot w_i+
                              \sum_j J_{ij}(w_i-w_j)\cdot z_j,\\
  q(w)&=\sum_i h_i z_i\cdot w_i,\qquad R(w)=G-q(w)+m^\top g(w),\\
  \mathcal E(w)&=\mathbb E\bigg[
      \sum_i h_i m_i|\lambda_i-w_i|^2
          +\sum_{i<j}J_{ij}M_{ij}|w_i-w_j|^2\\
       &\hspace{33mm}+\sum_{ij}M_{ij}\|\nabla_i w_j\|_{\mathrm{HS}}^2+
                     g(w)^\top Dg(w)\bigg] .
 \end{aligned}
$$
则
$$
 \boxed{\begin{aligned}
  \mathcal E(w)&=\Gamma+\operatorname{Var}R(w)
     +\tfrac12\mathbb E\sum_{i,j,\alpha,\beta} M_{ij}
           |\partial_{i\alpha}w_{j\beta}-\partial_{j\beta}w_{i\alpha}|^2 ,\\
  \Gamma&=\inf_w\mathcal E(w)=\inf_\psi \mathcal E(\nabla\psi).
 \end{aligned}}                                                      \tag{1}
$$
两个下确界都只用光滑试验，后一梯度针对全部 $d|V|$ 个坐标。

## 两个一阶公式

任给光滑测试 $P(z)$ 及光滑向量场 $w$，有
$$
 \begin{aligned}
 \mathbb E[(q(w)-m^\top g(w))P]
       &=\mathbb E\sum_i m_i w_i\cdot\nabla_i P,\\
 \mathbb E[(m_j q(w)-(M g(w))_j)P]
       &=\mathbb E\sum_i M_{ij} w_i\cdot\nabla_i P .
 \end{aligned}                                                       \tag{2}
$$
对第一式，在每个 $i,\alpha$ 作单点旋转 $\mathcal R Z_{i\alpha}=T_i,\ \mathcal R T_i=-Z_{i\alpha}$，应用于 $w_{i\alpha}P$。相互作用的导数为
$$
       T_i(k_{i\alpha}+\sum_l J_{il}Z_{l\alpha})
                        - Z_{i\alpha}(h_i+\sum_l J_{il}T_l).
$$
求和并给定 $Z$ 即得。第二式先把相同的测试乘以 $T_j$，再减去用 $Y$ 代 $T$ 的旋转、测试乘以 $Y_j$ 所得的式子。$i=j$ 时旋转落在 $T_j$ 和 $Y_j$ 上的贡献相消。$Y$ 轴无场，故留下的场项恰为 $m_j q(w)$。

由第一式 $\mathbb E R=\mathbb E G$，并且
$$
     \mathbb E[G(q(w)-m^\top g(w))]
                    =\mathbb E\sum_i h_i m_i w_i\cdot\lambda_i .
$$
对第二次计算，先在 (2) 两式分别取 $P=q(w)$ 和 $P=g_j(w)$，将后一式对 $j$ 求和后相减，得
$$
 \begin{aligned}
 &\mathbb E[(q(w)-m^\top g(w))^2-g(w)^\top D g(w)]\\
 &\qquad=\mathbb E\sum_{i,\alpha} w_{i\alpha}
       \left[m_i\partial_{i\alpha}q(w)
                   -\sum_j M_{ij}\partial_{i\alpha}g_j(w)\right] .
 \end{aligned}                                                       \tag{3}
$$
注意
$$
 \begin{aligned}
 \partial_{i\alpha}q(w)&=q(\partial_{i\alpha}w)+h_i w_{i\alpha},\\
 \partial_{i\alpha}g_j(w)&=g_j(\partial_{i\alpha}w)
                                         +J_{ij}(w_{j\alpha}-w_{i\alpha}).
 \end{aligned}
$$
对含试验向量场 $\partial_{i\alpha}w$ 的部分再用 (2) 第二式，测试改成 $w_{i\alpha}$。于是 (3) 右侧等于
$$
 \mathbb E\left[
 \sum_i h_i m_i |w_i|^2+\sum_{i<j}J_{ij}M_{ij}|w_i-w_j|^2+
 \sum_{i,j,\alpha,\beta}M_{ij}
                     \partial_{i\alpha}w_{j\beta}\partial_{j\beta}w_{i\alpha}
 \right].
$$
代入 $\operatorname{Var}R$ 的展开即证 (1) 首行。

## 像的稠密性

只需考虑 $h$ 非零。写 $Z$ 相对独立均匀球面投影的密度为 $p$，相对 Lebesgue 测度的密度为
$$
           \rho=p(z)\prod_i c_{N,d}(1-|z_i|^2)^{(N-d-2)/2}.
$$
与标量情形相同，$p$ 及 $a_i=m_i/(1-|z_i|^2)$ 都光滑至闭球，$p$ 在闭球上严格正，$a_i$ 在内部严格正。由 (2) 第一式，
$$
       R(\nabla\psi)=G-\mathscr L\psi,\qquad
       \mathscr L=-\rho^{-1}\sum_i\operatorname{div}_i(\rho m_i\nabla_i).
$$

把每个 $z_i$ 提升为一个辅助 $S^{N-1}$ 上前 $d$ 个坐标的投影。对每点选全部混合转动生成元 $D_{i,\alpha b}$，其中 $\alpha$ 为前 $d$ 个坐标之一，$b$ 为余下 $N-d$ 个坐标之一。在球面乘积的均匀概率上，
$$
      A=-\sum_{i,\alpha,b}D_{i,\alpha b}(p a_i D_{i,\alpha b})
$$
在只读投影的函数上等于 $p\mathscr L$。确实在分部后的能量式中，转动对应的余下坐标平方和为 $1-|z_i|^2$。此处不能再把前 $d$ 个坐标之间的转动也加进来。

若 $v$ 在 $L^2(\rho\,dz)$ 中垂直于 $\mathscr L$ 的光滑像，将其提升为只读投影的函数，则 $A v=0$ 为分布等式。任一光滑测试可先在各点按余下坐标的正交群平均，此平均与 $A$ 对易且为闭球上的光滑投影函数。边界附近可取球面坐标为前 $d$ 个分量的单位方向与余下分量的向量。平均后的函数关于后一个向量只读长度平方且光滑，由限制到直径上的光滑偶函数即知。

[标量式的双重交换子估计](variational.md#逼近极小值)仅用每个转动保持球谐次数、其在总次数 $k$ 的块上范数为 $O(1+k)$ 及系数光滑，故对这里的 $A$ 原样适用。用同一截断 $S_r$ 得
$$
      \langle S_r v,A S_r v\rangle
         =-\tfrac12\langle v,[S_r,[S_r,A]]v\rangle\longrightarrow0 .
$$
$S_r$ 也保持只读投影的性质。因此投影内紧集上 $\nabla_i S_r v$ 的二阶范数都趋零，$v$ 必为常数。由此存在光滑 $\psi_n$ 使 $\mathscr L\psi_n\to G-\mathbb E G$，从而 (1) 第二行成立。

## 按条件横核选择速度

记 $\widehat K_{ij}(z)=\mathbb E[Y_iY_j\mid Z=z]$，令
$$
        a_i^\lambda(z)=\frac{\sum_j \widehat K_{ij}(z)h_j\lambda_j}{m_i(z)} .
$$
下文用 $a^\lambda$ 表示这一向量场，区别于上一节的系数 $a_i$。因 $m_i=\sum_j\widehat K_{ij}h_j$ 且 $\widehat K$ 逐项非负，它在内部是各个 $\lambda_j$ 的凸组合。先假定 $h_i>0$ 对所有点成立，则分子、分母都有因子 $1-|z_i|^2$，除去以后分母在闭球上严格正。因而 $a^\lambda$ 光滑至边界。

对任意光滑 $P(z)$，作整体 $Y,Z_\alpha$ 平面旋转，生成元满足 $\mathcal R Z_{i\alpha}=Y_i,\ \mathcal R Y_i=-Z_{i\alpha}$。将它用于
$P(z)\sum_i h_i\lambda_{i\alpha}Y_i$，求和得到
$$
 \mathbb E[GP]
    =\mathbb E\sum_i m_i a_i^\lambda\cdot\nabla_i P+
                   \mathbb E\bigg[P\sum_i m_i k_i\cdot a_i^\lambda\bigg].
$$
故由 (2)，
$$
 \boxed{\qquad R(a^\lambda)=\sum_i m_i k_i\cdot a_i^\lambda .\qquad}  \tag{4}
$$
对于仅部分 $h_i$ 为正的情形，(4) 在内部继续成立，令 $h$ 加上小的正常数即可。此时 (1) 用在这个试验上的全局等式如需使用，应先在正场图上作运算再控制边界极限。

例如所有 $\lambda_i=\lambda_i^0 e$，$e$ 垂直于全部 $k_j$，则 $R(a^\lambda)=0$。写 $a_i^\lambda=A_i e$，$t_i=1-|z_i|^2$，$A_i$ 只读 $t$。在各处正场时，(1) 给出
$$
 \begin{aligned}
 \Gamma=\mathbb E\bigg[&
       \sum_i h_i m_i|\lambda_i^0-A_i|^2+
       \sum_{i<j}J_{ij}M_{ij}(A_i-A_j)^2+g(a^\lambda)^\top Dg(a^\lambda)\\
       &+4\sum_{ij}M_{ij}(e\cdot Z_i)(e\cdot Z_j)
                        (\partial_{t_i}A_j)(\partial_{t_j}A_i)\bigg],
 \end{aligned}                                                       \tag{5}
$$
此处 $e$ 是单位向量。末项只有交叉导数，没有其绝对值平方的一般上界。特别在[互补半径](../infrared/radius.md)的两平面分解中，$A_i$ 可以取为给定一份半径后的左端预测，另一平面的场沿垂直于 $e$ 的方向。虽然 (4) 此时无余项，仍不能将 (5) 最后一项当作非负项。
