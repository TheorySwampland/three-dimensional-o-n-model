# 同一平面的四阶端角响应

固定有限铁磁球面图，$N\ge2$。给定一组端点的自旋
$$
                  \sigma_i(\theta)=
                       (\cos\theta_i,\sin\theta_i,0,\ldots,0),
$$
其余点按独立均匀先验积分。记所得配分为 $Z_N(\theta)$，$F_N=\log Z_N$，零外场，允许任意非负边强。以下各导数均在 $\theta=0$ 处取，$u,v$ 为端点上的任意实列。

**结论。** 对所有 $N\ge2$，
$$
                           D^4F_N[u,u,u,u]\ge0 .                     \tag{1}
$$
对 $N=2,3,4$，有更强的
$$
                           D^4F_N[u,u,v,v]\ge0 .                     \tag{2}
$$
对两端角核 $k(x)$，$x$ 为两方向点积，记 $g=\log k$，则
$$
                        -g''(1)\le g'(1)/3                         \tag{3}
$$
对全部 $N\ge2$ 成立。因为 $g(\cos t)$ 在零点的四阶导数恰为 $g'(1)+3g''(1)$。若两个端点由各自的端点组锁定，也适用同一结论。

## 圆周上的两副本

先取 $N=2$，简记配分为 $Z$。在第一份取端角 $A+B$，另一份取 $A-B$，内部各点以两份独立均匀角之和、差作变换。则
$$
       Z(A+B)Z(A-B)=
          \sum_{m\ge0}\prod_a\frac{(2J_a)^{m_a}}{m_a!}
                                    I_m(A)I_m(B),
 \qquad I_m(A)=\int\prod_a\cos(\Delta\theta_a)^{m_a}\,d\theta_{\rm int}.
                                                                    \tag{4}
$$
右侧端角固定为所写变量。积分的 Fourier 展开是非负系数之和，由每条边副本独立定向、要求内部散度为零得到。因此 $I_m(0)=0$ 时整项为零，余下的 $I_m(A)/I_m(0)$ 是某个对称整数端口荷 $Q$ 的特征函数。记
$$
        B_m(u,v)=\mathbb E_m[(Q\cdot u)(Q\cdot v)] .
$$
以下用 (4) 在 $A=B=0$ 的各项除以 $Z(0)^2$ 作为 $m$ 的概率。对 (4) 取对数，先在 $A$ 上分别沿 $u,v$ 微分，再在 $B$ 上也分别沿 $u,v$ 微分，得
$$
             2D^4F_2[u,u,v,v]=\operatorname{Var}_m B_m(u,v).
                                                                    \tag{5}
$$
因为各小因子为偶函数，一次导数全为零，故二加二的对数混合项正是两次二阶导数的协方差。这里还用到了角四阶张量的完全对称性。特别地，把各自的两个方向都取相同，也有
$\operatorname{Cov}_m(B_m(u,u),B_m(v,v))=\operatorname{Var}_m B_m(u,v)$。
逐项微分由指数级数的一致收敛得到。

还要用圆周模型的扭转单调。对每条边 $e$ 有
$$
         Z(0)^2\partial_{J_e}\frac{Z(A)}{Z(0)}
              =-2\sum_m\prod_a\frac{(2J_a)^{m_a}}{m_a!}
                   \left(\int \sin(\Delta\theta_e)
                              \prod_a\cos(\Delta\theta_a)^{m_a}
                                      d\theta_{\rm int}\right)^2
                   \le0 .                                          \tag{6}
$$
积分的端角为 $A/2$。证明在 (4) 两份中分别取 $A,0$ 端角，插入两份边点积的差即可。因而
$$
                     D_J(u)=-D^2\log Z(0)[u,u]
$$
关于每个圆周边强不减，取 $A=t u$ 的二次项即可。(6) 也允许任意实边相位，同时把其中各边角差加上相应相位的一半，左侧分母仍用无扭转图。

## 球面图的正混合

对 $N\ge3$，固定内部所有平面外坐标，令平面半径为 $r_i$，端点取一。条件下是圆周图 $J^r_{ij}=r_ir_j J_{ij}$。按零端角的真实概率平均，就有
$$
  \frac{Z_N(\theta)}{Z_N(0)}
       =\mathbb E\!\left[\frac{Z_{2,J^r}(\theta)}{Z_{2,J^r}(0)}\right].
$$
写 $D_r(u,v)=-D^2 F_{2,J^r}[u,v]$，则
$$
 \begin{aligned}
 D^4F_N[u,u,v,v]={}&
       \mathbb E D^4 F_{2,J^r}[u,u,v,v]\\
     &+\operatorname{Cov}(D_r(u,u),D_r(v,v))
                          +2\operatorname{Var}D_r(u,v).             \tag{7}
 \end{aligned}
$$
取 $u=v$，便由 (5) 证明 (1)。取不同方向时，不能单靠正混合删去中间协方差。

若 $N=3,4$，各 $r_i^2$ 的联合律满足 FKG 格条件。给定这些长度，平面内是带齐向端点的圆周图，另一块是无场 Ising 或圆周图。相应长度律的密度相对独立 Beta 先验正比于两个配分的积。其对数在不同点的混合导数均非负，可按[振幅格条件](../../os/vector/cluster.md#振幅单调差与正链权)计算，齐向端点可并为场腿。也可先限制在各区间内部再取极限。由 (6) 两个对角响应关于每个 $r_i$ 都不减。因此 (7) 的协方差同样非负，得到 (2)。若已知 $N-2$ 维图在所有半径缩放下的边正关联，同一论证适用于那个 $N$。

## 四分量下正交两平面的反号

取 $N=4$ 与 $0<\alpha<1$。端点取
$$
       \sigma_i(t,s)=\big(\sqrt\alpha\cos(tu_i),\sqrt\alpha\sin(tu_i),
              \sqrt{1-\alpha}\cos(sv_i),\sqrt{1-\alpha}\sin(sv_i)\big).
$$
记配分的对数为 $H(t,s)$。则
$$
                       \partial_t^2\partial_s^2 H(0,0)\le0 .         \tag{8}
$$
确实，给定各点前两坐标的长度平方，两平面的角系统独立。混合项等于各自的角二次响应在未转端角的长度律下的协方差。前者随这些长度平方不减，后者不增，而 FKG 格条件仍成立。

给出 (2)、(8) 对一般传递判据的具体含义。把固定端点积分记成端点 Gram 元 $c_{ij}$ 的函数，并在全同向处取对数导数。可直接按球面偶矩收缩得到一个在全一矩阵附近解析的延拓，因为固定边强的指数级数即使给每个 Gram 因子再乘一个固定上界仍绝对收敛。置
$$
 \lambda_{ij}=\partial_{c_{ij}}\log Z,\quad
 T(a,b)_{ij}=(a_i-a_j)(b_i-b_j),\quad
 \mathcal D(X,Y)=-D^2_{c}\log Z[X,Y].
$$
在 $\lambda$ 上用非对角无序点对，不重复计。由 (8) 与 (2)，
$$
 \begin{gathered}
           \mathcal D(T(u,u),T(v,v))\ge0,\\
           \mathcal D(T(u,u),T(v,v))+2\mathcal D(T(u,v),T(u,v))
                \le \sum_{i<j}\lambda_{ij}(u_i-u_j)^2(v_i-v_j)^2 .
 \end{gathered}                                                      \tag{9}
$$
而[低温逐列法](cold-star.md#四次传播核的符号)在一般外图中需要的是
$$
 \sum_{i<j}\lambda_{ij}(u_i-u_j)^2K_v(ij)
 -\frac n2\mathcal D(T(u,u),T(v,v))
 -\mathcal D(T(u,v),T(u,v))\ge0,\qquad n=N-1 .
                                                                    \tag{10}
$$
(9) 不直接推出 (10)。只有两个端点时 (3) 已经足够，因为
$K_v(ij)\ge(n+1)(v_i-v_j)^2/4$ 且 $(n+1)/4>(n+2)/6$ 对 $n>1$ 成立。这样即使外图带圈且内部强度任意，它在两个端口上仍给严格的四次传递，只要 $\lambda_{ij}>0$。这里没有把该结论推广到任意多个端口。
