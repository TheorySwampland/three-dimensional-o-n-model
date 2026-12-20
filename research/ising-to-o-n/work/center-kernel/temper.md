# 在原来的两张相邻实层上平滑似然

[半柱首层](posterior.md)及[任意深度](depth.md)先从真实的高斯中点做后验复制，再在复制律下控制相对熵和梯度。以下改为在**原柱相邻两张实层的真实联合律**下测量同一中点的对数似然。先取四分之一次幂再做高斯平均即可得到小梯度。

## 一　任意相邻边缘的条件指数矩

设 $T=AA^*$，使用[中点平分熵](../center-plane/geodesic.md#平分熵)的正分解，允许向核中乘入两个相同的单侧权，常数按首值一归一。取实层边缘 $p,q$ 的最优耦合 $(X,Y)$，再给定两端按原分解抽取 $H$，整体律记为 $P$。设其密度关于 $\sigma\otimes\tau\otimes\sigma$ 为
$$
              a(x)A(x,h)A(y,h)b(y),\qquad
       l(h)=(A^*a)(h),\quad u(h)=(A^*b)(h).
$$
中点边缘 $\rho$ 相对 $\tau$ 的密度为 $l u$。先在严格正连续的紧空间情形，或下文的有限球面层高斯分解中使用，取严格正连续的实层密度。记
$$
 \begin{aligned}
     \xi(h)&=\log(u(h)/l(h)),\\
     J_{x,y}(t)&=\log\mathbb E_P[e^{t\xi(H)}\mid x,y]
                            -t\mathbb E_P[\xi(H)\mid x,y].
 \end{aligned}
$$
则
$$
 \boxed{\quad
        \mathbb E_P[J_{X,Y}(1/2)+J_{X,Y}(-1/2)]\le S_T(p,q).
 \quad}                                                              \tag{1}
$$
左侧按真实两层取平均，两项都非负。$\xi$ 可加任意常数。

**证明。** 保持 $(X,Y)$ 联合律不变，任意更换 $H$ 给定它们的条件核，得到 $P'$ 和新中点边缘 $\rho'$。记 $L_q(P)$ 为 $Y,H$ 在原律下的中点平分熵。按其[展开 (4)](../center-plane/geodesic.md#平分熵)，
$$
 \begin{aligned}
 L_q(P')-L_q(P)
     &=D(P'_{Y,H}\Vert P_{Y,H})-\tfrac12D(\rho'\Vert\rho)
                            -\tfrac12(\rho'-\rho)\xi .
 \end{aligned}                                                       \tag{2}
$$
具体地，$L_q$ 是 $Y,H$ 的联合律相对于
$\alpha_q(dy)A(y,h)\tau(dh)$ 的广义熵减去中点相对 $\tau$ 的熵的一半，$\alpha_q$ 是自耦合的配平测度。展开两次熵差，除仅依赖 $y$ 的一项外，线性项的系数为
$\log l-\tfrac12\log(lu)=-\xi/2$。仅依赖 $y$ 的项因同一边缘而抵消，得到 (2)。

用 $L_q(P')\ge0$ 并放宽到 $D(P'\Vert P)$，得
$$
                \tfrac12(\rho'-\rho)\xi-D(P'\Vert P)\le L_q(P).
$$
对每个 $x,y$ 以 $e^{\xi/2}$ 倾斜并归一，左侧即为 $\mathbb E_P J_{X,Y}(1/2)$。在 $X,H$ 一侧用 $-\xi$，再用 $L_p(P)+L_q(P)=S_T(p,q)$ 即证。在有限球面层上两个实层端密度的比值有正上下界，所以 $\xi$ 有界，尽管常数允许依赖卷积面积。上面两次指定倾斜的各项均有限。

## 二　原柱上的一个光滑函数

取[原柱端向量](exchange.md#一交换两段尾部)，$1\le n<L$，$X=X_n,Y=X_{n+1}$，$a=d_n,\ b=a_{n+1}$，$p=p_n,\ q=p_{n+1}$。用对称高斯分解，使
$$
        H=\sqrt\beta(X+Y)+G,\qquad G\sim\mathcal N(0,I)
$$
且 $G$ 独立。仍记
$$
  z=\frac{Z_{2L+2n+1}}{Z_{2L}},\qquad
  B(h)=\log z+\log\frac{(A^*a_{n+1})(h)}{(A^*d_n)(h)} .
$$
令 $\Pi$ 为长度 $2L+2n+1$ 的真实自由柱，中央两层与原柱的第 $n,n+1$ 层按同方向对齐，两柱负端相同。给二者补相同的中点高斯核。则 $B(H)$ 正是原柱 $P$ 对 $\Pi$ 在读到 $H$ 为止（含此前全部实层）的对数似然。取
$$
 \begin{aligned}
     C(x,y)&=4\log\mathbb E_G e^{B(\sqrt\beta(x+y)+G)/4},\\
     D(x,y)&=\log\mathbb E_G e^{B(\sqrt\beta(x+y)+G)/2}
                                    -\tfrac12 C(x,y).
 \end{aligned}
$$
$D\ge0$ 由 Cauchy。两者对共同内部正交变换不变，且只读 $x+y$。有
$$
 \boxed{\begin{aligned}
      |\nabla C|^2&\le64\beta D,\qquad
               \mathbb E_P D(X,Y)\le s_{n+1},\\
      C(x,y)+2D(x,y)&\le
               \log\mathbb E_G e^{B(\sqrt\beta(x+y)+G)} .
 \end{aligned}}                                                      \tag{3}
$$
第一行的梯度包括两端全部自旋，可取环境梯度或球面切向梯度。证明时，在固定 $x,y$ 下用 $e^{B/4}$ 倾斜高斯并归一。新律相对原高斯的熵至多为 $D$，这是对新律下的对数密度比作 Jensen。其均值向量模平方至多为熵的两倍。对平移高斯的密度微分，$\nabla_x C$ 和 $\nabla_y C$ 都是该均值向量乘 $4\sqrt\beta$，故得梯度界。又 $D\le J_{x,y}(1/2)$，(1) 给期望上界。最后一行仍用 Cauchy。

## 三　任一距离处给定边界

记 $0\le r\le n,\ i=n-r,\ k=2r+1$，则给定 $X_i=x$ 时两份真实条件律记为 $P_x,\Pi_x$，其中位置 $i$ 由 $r$ 确定。两份均从该面向正方向读原来的 Gibbs 规格，只在远端的长度不同。令
$$
    B_i(x)=\log\frac{z a_i(x)}{d_{i+k}(x)},\qquad
                     C_r=C(X_n,X_{n+1})-B_i(X_i).
$$
这里 $B_i$ 是在第 $i$ 层上的对数似然。本页用 $C_r$ 的梯度时不对给定的 $X_i$ 求导。由 (3) 得
$$
 \boxed{\begin{aligned}
    \mathbb E_{P} |\nabla C_r|^2&\le64\beta s_{n+1},\\
    \Pi_x(e^{C_r+2D})&\le1,\qquad
    \Pi_x[\mathbf1_{\{C_r\ge h\}}|\nabla C_r|^2]\le 64\beta e^{-h}
                               &&(h\ge0).
 \end{aligned}}                                                      \tag{4}
$$
事实上 $e^{B(H)}$ 在 $\Pi$ 中给定 $X_i$ 后的均值正是 $e^{B_i(X_i)}$，这是似然鞅。使用 $D\le e^{2D}$ 即得。特别地，在参考律下高水平集的梯度上界不付截面积。

更有
$$
    \boxed{\quad
         \mathbb E_P C_r\ge
           2(nR_n-iR_i)+V_n-p_i\log(d_i/d_{i+k})
                         \ge k H_n .
    \quad}                                                           \tag{5}
$$
确实给定 $(X,Y)$ 时 $C(X,Y)\ge\mathbb E_P[B(H)\mid X,Y]$。由[后验复制 (2)、(3)](posterior.md#二复制一份后验)，
$$
  \mathbb E_P B(H)=2nR_n+V_n+\log z+D(P_{\rm rep}\Vert Q_*),
$$
其中 $P_{\rm rep}$ 是给定 $H$ 后复制 $X$ 得到的三元组律，$Q_*$ 是对实层最优自耦合补上高斯的律。这个等式也可用给定 $X_n$ 的记录熵加上第 $n$ 层的熵直接得到。扣去
$p_i B_i=2iR_i+p_i\log(d_i/d_{i+k})+\log z$，再用[单侧条件下界](depth.md#二只给一侧)同样的估计即可。更精确地，把 (5) 第一个不等号的右侧记作 $M$，则
$$
                  0\le\mathbb E_P C_r-M\le6s_{n+1},
$$
因为 $D(P_{\rm rep}\Vert Q_*)\le2s_{n+1}$，且
$0\le\mathbb E_P(C-B(H))=4\mathbb E_P J_{X,Y}(1/4)\le4s_{n+1}$。

## 四　同时在多种深度上的分离

按[正臂的同一批事件](ray.md#一结论)取普通立方体的固定中心异常假设。对该文给定的方向，固定任意 $a>0$，$L^a\le n<L$。在同一批 $P$ 概率下极限为正的样本上，除去概率 $o(1)$ 的例外，
$$
      \boxed{\qquad
         C_r\ge(2-o(1))\,k\log n\qquad (0\le r\le n)
      \qquad}                                                       \tag{6}
$$
同时成立。给定 $n$ 后，$C(X_n,X_{n+1})$ 对全部深度都是同一个函数。例外可依赖 $n$。

先证指数矩
$$
    \mathbb E_P
        \exp\left(\tfrac12[(2n+1)v_n(X_n)+\log z-B(H)]\right)\le1 .
                                                                    \tag{7}
$$
写 $u=A^*a_{n+1},\ l=A^*d_n$。用 $(X_n,H)$ 在 $P$ 中的密度，左边等于
$$
   \int A^*(e^{v_n/2}\sqrt{p_n})(h)\,\sqrt{l(h)u(h)}\,d\tau(h).
$$
第二因子二阶范数一，第一因子二阶范数至多一，由
$\|T^{1/2}M_{e^{v_n/2}}\|\le1$，见[实层端面收缩](ladder.md#一反向落差的指数矩)。因此得证。另一方面
$\mathbb E_P e^{(B(H)-C(X,Y))/4}=1$，由高斯条件均值的定义。除去概率至多 $2e^{-u_0}$ 的例外，有
$$
        C(X,Y)\ge (2n+1)v_n(X_n)+\log z-6u_0 .
$$
再取 $w_k=k^{-1}\log(\psi/d_k)$。按[同侧反向落差](ladder.md#一反向落差的指数矩)与[条件读数](potential.md#二一个共同的中心读数)，
$$
    i(v_i(X_i)-v_n(X_n))\le u_r,\qquad
    \log(d_i/d_{i+k})(X_i)\le k w_k(X_0)+u_r ,
$$
例外概率至多 $2e^{-u_r}$，首式在 $i=0$ 时取左侧为零。后式使用给定 $X_i$ 后 $d_k(X_0)/\psi(X_0)$ 的均值是 $d_{i+k}(X_i)/d_i(X_i)$。代入并扣去 $B_i$ 即有
$$
             C_r\ge k(v_n(X_n)-w_k(X_0))-6u_0-3u_r .
$$
取 $u_0=\sqrt{\log n}$，$u_r=u_0+2\log(1+r)$，在全部深度求并后例外仍趋零。[共同中心上界](flux.md#二一个共同的中心上界)给
$\max_{k\le2n+1}w_k(X_0)\le v_0(X_0)+u_0$，损失概率为 $o(1)$；该上界允许超过 $L$ 的 $k$，如[长度二阶差](curvature.md#一同一张截面的判据)所述。合并[同一侧的能量下界](ray.md#一结论)即得 (6)。

## 五　两份真实条件律的混合

给定 $X_i=x$ 后置
$$
               \lambda_{r,x}=(P_x+\Pi_x)/2.
$$
它只混合两根柱各自从这一层向正侧的实际 Gibbs 条件律。给定层本身始终按 $p_i$ 平均。取固定光滑函数 $\chi$，在 $(-\infty,1]$ 上为零，在 $[3/2,\infty)$ 上为一，值在 $[0,1]$ 之间。令
$$
                  T_{r,x}=\chi(C_r/(k\log n)).
$$
取第四节的 $n$，则对每个 $0\le r\le n$，
$$
 \boxed{\begin{aligned}
   \int\operatorname{Var}_{\lambda_{r,x}}(T_{r,x})\,dp_i(x)
                    &\ge c,\\
   \int\lambda_{r,x}(|\nabla T_{r,x}|^2)\,dp_i(x)
                    &\le C_\beta\,
                         \frac{s_{n+1}+n^{-k}}{k^2\log^2 n} .
 \end{aligned}}                                                      \tag{8}
$$
事实上由 (6)，$\int P_x(T_{r,x})dp_i(x)$ 有统一正下界，$\Pi_x(T_{r,x})\le n^{-k}$ 由 (4)。每份混合的方差至少为两均值之差平方的四分之一，积分后用 Jensen。能量上界直接来自 (4)。当 $r=0$ 时测试只读首层，参数 $x$ 是紧邻它的已知一层。其余 $r$ 的测试只读距给定边界分别为 $r,r+1$ 的真实两层。这里两份条件律同等加权；若先混合两份无条件律再给出 $X_i$，后验权重一般不同。

若 $n\le L/3$，在[小相对增量](alternate.md#三一个对所有分解都适用的判据)的指标上还有 $s_{n+1}\le C\log^{2-\alpha}L$，任取固定 $0<\alpha<1$。因而 (8) 迫使对应的平均 Poincaré 常数至少为 $c_a k^2\log^\alpha L$。只须对每个充分大的 $L$ 的 $\sum_n 1/n\ge c'\log L$ 的一组 $2\le n\le L/3$，各自找到一个 $0\le r\le n$ 使同一混合的平均 Poincaré 常数至多为 $C k^2\log^\theta L$，固定 $\theta<1$，就能排除原异常。确实可去掉 $n<L^a$ 的指标，取充分小的固定 $a$，再取 $\max(0,\theta)<\alpha<1$ 即矛盾。

上述检验将[只给定一侧时的后验复制](depth.md)中的一种非原柱分量换回了真实柱，但仍有混合。对两份实际条件律分别证明 Poincaré 不等式，不能直接给出 (8) 中混合律两均值之差的控制。
