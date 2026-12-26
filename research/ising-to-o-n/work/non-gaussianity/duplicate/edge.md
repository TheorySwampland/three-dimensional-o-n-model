# 角曲率差的端点测度和磁能量密度

**研究推导，待复核。** 在[旋转平面](lock.md#结论)的三维最近邻模型中，固定有限 $N\ge3$，零场偶周期磁化率阈值及该温度的周期热力学极限。按 W 和可积二荷纪录取主窗子列，$t d^{1/4}$ 在正紧区间，取表时沿第一色给 $t X_1$ 场。固定 $0<c\le1$，平面内实际场为 $m=\sqrt c\,t$。表固定后允许改成 $m g$ 倍主窗的纵场。

## 记号

用[横向协方差的预解式 (1)](lock.md#结论)及[角流的跳跃项](jump.md#跳跃项)，在 $L^2(\pi)$ 中记
$$
 L=P^{-1}-I,\quad R_g=L+M_g,\quad
 T_g=R_g^{-1},\quad P_\lambda=\lambda T_\lambda,\quad
 \mathcal E(v,w)=\langle L^{1/2}v,L^{1/2}w\rangle_\pi .
$$
$\lambda>0$ 是常数纵窗。取实 $q=P h$，$h$ 为闭主窗盒 $D$ 上连续函数，$Lq=h-q$ 有界连续。沿任一随机条件压强极限 $A_*$，置
$$
   C_g(q)=-\partial_2^4 A_*(g,0)[R_g q]^4,\quad
   B(q)=C_1(q)/3-\|R_1^{1/2}q^2\|_2^2,\qquad
   J(q)=4\langle q^3,Lq\rangle_\pi-3\mathcal E(q^2,q^2).
$$
$J(q)$ 表连续四次跳跃量，和下面有路径下标的角曲率差 $J_\gamma$ 分开。由[实角及纯虚角 (1)](hyperbolic.md#实角和纯虚角同时检验四次系数)，对每个严格正的连续 $g$ 有
$$
          C_g(q)/3=\|R_g^{1/2}q^2\|_2^2+B(q).
$$
这里保留 $B(q)$ 的随机性。

## 两端响应

在每个有限图上，按[余图角曲率差](ray.md#两端和一条路)的 $J_\gamma$ 取正测度
$$
        \mathcal R_{a,g;q}(dx\,dy)=
             \int_{\gamma:x\to y}J_\gamma(\phi_q)\,d\mu_a(g,g),
                  \qquad \phi_q=R_g q/g .
$$
$x,y$ 用定标后的端点。测度对 $x,y$ 对称，对 $q$ 是半正定二次型。先固定 $g$，取与 $A_*$ 相同的共同极限，记 $\mathcal R_{g;q}$。则有
$$
 \boxed{\begin{aligned}
   \mathcal R_{g;q}(dx,D)
        &=g(x)\big[T_g(g\phi_q^2)(x)-q(x)^2\big]\,\pi(dx),\\
   \frac12\iint(\phi_q(x)-\phi_q(y))^2\,d\mathcal R_{g;q}
        &= B(q)+\|R_g^{1/2}\{T_g(g\phi_q^2)-q^2\}\|_2^2 .
 \end{aligned}}                                                      \tag{1}
$$
第一边缘完全确定，联合律未必。由 Jensen，边缘密度非负，亦可由原测度的非负性直接得到。

确实，[有限图 (5)](ray.md#一根真实端腿的边缘)及预解式的一次微分给出第一行，连同总量收敛于确定常数，故可在正测度弱拓扑取上述聚点。用[同页 (4)、(6)](ray.md#一根真实端腿的边缘)得到第二行左端为
$$
        \langle g\phi_q^2,T_g(g\phi_q^2)\rangle_\pi
                       -2\int g\phi_q^2 q^2\,d\pi+C_g(q)/3 .
$$
代入 $C_g(q)$ 的式子配方即证。所有固定窗的期望也可传递，因 (5) 中总质量是一阶导数的组合，[正规性](profile.md#条件压强的正规性)给出所有固定阶一致矩界。

## 放大纵窗

现在取 $g=\lambda\to\infty$，此时 $\phi_q=q+Lq/\lambda$。可在正测度弱拓扑再取共同分布极限，记为 $\mathcal R_q$。对任意固定有限组 $q$ 可同时取，保留二次性。令 $\Gamma_q$ 为能量测度，即下式中的第一边缘。则逐样本有
$$
 \boxed{\begin{aligned}
      \mathcal R_q(dx,D)&=\Gamma_q(dx),\\
      \int w\,d\Gamma_q
        &=2\langle qw,Lq\rangle_\pi-\mathcal E(w,q^2),
               \qquad w\in C(D)\cap\operatorname{dom}L^{1/2},\\
      \frac12\iint(q(x)-q(y))^2\mathcal R_q(dx\,dy)&=B(q).
 \end{aligned}}                                                      \tag{2}
$$
特别是 $\Gamma_q(D)=2\mathcal E(q,q)$。

对第一边缘，令 $L_\lambda=\lambda(I-P_\lambda)$，(1) 中的密度展开为
$$
      - L_\lambda q^2 +2P_\lambda(q Lq)
                            +\lambda^{-1}P_\lambda((Lq)^2).
$$
$P_\lambda$ 依谱演算强趋于一，$L_\lambda$ 的二次型收敛到 $\mathcal E$。对 $w=1$ 得总质量有界；对所述测试得到极限。为看到这些测试足以定测度，$P C(D)$ 属于其中，含常数且分开点。后一点由 $P(x,dy)=G(x-y)F(y)\,dy/p(x)$ 在不同 $x$ 有不同的奇点得到，$F$ 在主窗盒上有正下界。又 $P_\lambda$ 是对称 Markov 核，用
$$
        \langle w,L_\lambda w\rangle
       =\tfrac{\lambda}2\iint(w(x)-w(y))^2\pi(dx)P_\lambda(x,dy)
$$
即见有界的有限能量函数构成代数，包括 $q^2$，故所述连续测试一致稠密。

再看 (1) 的平方误差。由 $\|R_\lambda^{1/2}P_\lambda\|\le\sqrt\lambda$，可把 $\phi_q^2$ 换为 $q^2$，开根误差 $O(\lambda^{-1/2})$。余下的平方范数在谱变量 $l$ 上是对 $q^2$ 的谱测度积分 $l^2/(\lambda+l)$，由有限能量趋零。故 (2) 最后一式成立。上述两次抽取可先取整数 $\lambda\ge1$ 的共同列，再送 $\lambda$ 到无穷，所有等式在任意所取聚点使用。

若沿某列 $B(q)>0$，则 $\mathcal R_q$ 给分离端点正质量。反之，如果对所有所取 $q$ 这些正测度都集中在对角线上，则所有横向方差的首阶涨落只剩[磁线性投影 (3)](jump.md#跳跃项)。这给出一个保留真实桥配对的检验。

## 两个不同的角

在共同聚点中写
$$
      I(q,k)=\tfrac12\iint (k(x)-k(y))^2\mathcal R_q(dx\,dy).
$$
$k=P h'$，$h'$ 也实连续。则
$$
 \boxed{\begin{aligned}
     I(q,k)&=I(k,q)\ge0,\qquad I(q,q)= B(q),\\
     I(q,k)&\le 2\min\{\int (k-c_1)^2d\Gamma_q,\
                            \int (q-c_2)^2d\Gamma_k\}
                  \qquad (c_1,c_2\in\mathbb R).
 \end{aligned}}                                                      \tag{3}
$$
首式由[交换对称 (1)](ray.md#两端和一条路)，用到 $\phi_k\to k$ 一致；次式直接按第一边缘估计。特别是同一测度对 $\Gamma_q$ 的两个边缘都不能随意选择。

将 $J$ 的全对称极化仍记作 $J$，将 $I$ 按前后两对分别极化。则在任意有限组测试的对称张量平方上还有
$$
                  J-I\succeq0,\qquad J-3\operatorname{Sym}I\succeq0 .
                                                                         \tag{4}
$$
确实，[有限图 (3)](ray.md#两份配对的方差)中 $Q$ 在固定 $\lambda$ 的格距极限为
$$
      \tfrac{\lambda}2\iint
          (\phi_q(x)-\phi_q(y))^4 \pi(dx)P_\lambda(x,dy)
$$
及其极化。这里仅用 $T_\lambda$，因积分的每一项都是两端测试的乘积。$\phi_q-q$ 在此四次范数下为 $O(\lambda^{-3/4})$，余下由[跳跃量的极限 (2)](jump.md#跳跃项)得 $J(q)$。配合 $I$ 的收敛即得 (4)。因此 $0\le B(q)\le J(q)/3$ 也可直接由真实桥曲率差证明，在下界中不用另外的随机矩母函数。

## 在原纵窗处

取 $g=1$，$q=P h,\ k=P h'$。记
$$
 \begin{aligned}
   I_1(h,h')&=\tfrac12\iint(h'(x)-h'(y))^2\mathcal R_{1;q}(dx\,dy),\\
   V(h)&=H(h^2)-U(h,h).
 \end{aligned}
$$
$H,U$ 为同一平面表的[纵向磁化和横向方差涨落](response.md#两个读数)。前者是中心高斯，后者均值零，均按平面实际场强 $m$ 作定标。则
$$
      \boxed{\qquad
              \mathbb E I_1(h,h')=
                    \mathbb E[V(h)V(h')]\ \ge0 .
             \qquad}                                                 \tag{5}
$$
这里右边保留两个不同的 $h,h'$，不用四次型的全对称化。特别地，(5) 的均值核在分别极化后为协方差，因而在对称张量平方上半正定。

事实上，[物理取表恒等式 (7)](ray.md#回到物理取表律)中的第二项乘 $m^2$ 后为 $O(t^2 d)=o(1)$，因为 $Y,Z$ 是两根物理横轴，由轴反号及[有号强场累积量 (1)](../continuation/response/ising.md#单层与实场)可用四阶项。第一项即给出 $\mathbb E[U(h,h)U(h',h')]$。由[有限图 (6)](ray.md#一根真实端腿的边缘)，其余三项极限分别为
$$
       K(h^2,(h')^2),\qquad
       -\int(h')^2 q^2\,d\pi,\qquad -\int h^2 k^2\,d\pi .
$$
这恰是展开右侧的另三项，由[纵向配对](lock.md#从负导数取等到全部预解式)得到。故得 (5)，非负性由原图 $J_\gamma\ge0$。这里没有把物理取表律换到任意 $\lambda$，因而未断言 (3) 中的 $I$ 在对称张量平方上也有相同的协方差表示。
