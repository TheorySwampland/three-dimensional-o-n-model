# 二访真空圈两向首触面以前的磁预测

**研究推导，待复核。** 采用[两访圈试验](../../insert/palm.md)的 W、$N\ge3$、可积纪录 $1<\rho<3/2$ 和共同子列。令 $K_0=K-2\alpha^2G^2$，见[二荷夹逼](../../tensor/apply.md#结论)。本页在真空圈上同时读两段实际步列，不预设给定整圈后的磁场集中。先取偶周期热力学极限，再取格距极限。

## 读数

取一张坐标面 $S$，两边记为负半空间和正半空间。格点使用最近的整点面及其周期对面。取非负光滑紧支时间窗 $v,w$，分别严格支在负侧和正侧。写 $x,y$ 为格点，用 $a=x/R,\ b=y/R$ 表它们的定标位置。取三根正交实轴 $X,Z,Y$，都含 $\sqrt2$。按以下未归一正测度取一枚有两个标记的实际闭圈
$$
          d\Omega_R=\sum_{y,x}
                \frac{v(b)w(a)}{m_R^2}\,
                    d\Pi_{(y,x),(y,x)} .                            \tag{1}
$$
即从 $y$ 开两条到 $x$ 的普通桥，端点只用格点腿，两条共用实际时间预算。第二条反读即可合圈。按[无根圈的时间切口](../../driven/loop.md#指定圈)，这是单圈权 $\ell_v\ell_w$，即 $\Xi_1$ 在两个时间窗上的混合项。总质量趋于
$\tfrac12\int v(b)w(a)K(a-b)\,db\,da$。

给定两个标记位置，沿两个方向从 $y$ 开始读到各自的第一次触面。可读到达步和到达点，面上停留尚未扣。令 $\mathcal H$ 记这两份完整的格点前缀和标记位置。余下两份路可任意折返。以 $q$ 表**整圈走完以后**的平方半径，$Y$ 在 $q$ 上重抽。令 $J$ 为一根 $Y$ 轴上的固定磁窗多项式，也允许再乘一个实磁指数，$\mathcal G(J)$ 为协方差 $G$ 的高斯期望。

若 $K_0=0$，则对 $1\le p<\infty$，
$$
   \boxed{\quad
        \int\left|\mathbb E_{\Omega_R}
             [\langle J(Y)\rangle_q\mid\mathcal H]-\mathcal G(J)\right|^p
                                                          d\Omega_R
                              \longrightarrow0 .
       \quad}                                                       \tag{2}
$$
条件期望按质量正规化以后计算，零质量项略去。特别给定**整份**已读前缀及两处精确格点位置以后，末图的同窗方差条件均值仍趋原值。可换面、反向，或再按这份资料任意筛选。没有将绝对值移入对尚未读的两段路的条件平均。

还有一个不加磁腿的比较。在右端点 $a$ 附近取光滑非负概率密度 $\eta_{\epsilon,a}$，按固定紧支光滑密度平移伸缩，支在半径 $\epsilon$ 的球内。取如下开桥测度
$$
  \begin{aligned}
       d\widetilde\Omega_{R,\epsilon}
          &=\frac\alpha{R^3}\sum_x w(a)\,
                 d\mu_{\eta_{\epsilon,a},\,\eta_{\epsilon,a}}(\gamma)
                    \ v(b)\,ds ,\\
              &\hspace{20mm}0<s<T_\gamma,\quad b=I_s/R .
  \end{aligned}                                                     \tag{3}
$$
这里 $s,T_\gamma$ 为按 $m_R$ 定标的实际时间，$I_s$ 是该时刻的格点。两端用磁窗单位。保留与 (1) 相同的 $a,b$ 及从 $b$ 朝两头各自首触 $S$ 以前的真实步列和时间。则
$$
   \boxed{\quad
        \lim_{\epsilon\downarrow0}\limsup_R
           \left\|(\Omega_R)_{\mathcal H}
                    -(\widetilde\Omega_{R,\epsilon})_{\mathcal H}
                 \right\|_{\rm TV}=0 \qquad(K_0=0).
          \quad}                                                     \tag{4}
$$
总变差允许随格距改变的任意筛选，尤其不只比较连续曲线的极限。

## 同一张面上的向量

用 $D_y=X_y Z_y/b_R$。固定 $a$ 及任意 $\mathcal H$ 可测的 $|A_R|\le1$。先令 $J=J_-J_+$，两因子为各自在一侧紧支的磁多项式。给定两张面上的真自旋 $\xi$，在负侧从 $y$ 读两份前缀，第一份为 $X$、第二份为 $Z$。如[两面间的首触向量](../../reservoir/prefix.md#面上的向量)，记其在面上的到达点为 $u_1,u_2$，用裸步权与裸停留积分乘扣除负侧已读时间后的条件配分比，含径向幂。再乘
$$
       b_R^{-1} A_R\,\xi^X_{u_1}\xi^Z_{u_2}
                         \langle J_-\rangle_{{\rm 负侧余图},\xi}.
$$
对前缀积分，并以 $R^{-3}v(b)$ 对 $y$ 求和，记所得面函数为 $U_R^a$。它允许依赖精确的 $x$ 和 $y$。则
$$
    \int A_R\,\langle J\rangle_q\,d\Omega_R
       = R^{-3}\sum_x w(a)\,
             \mathbb E\left[U_R^a\,\mathbb E[D_x J_+\mid\xi]\right].
                                                                    \tag{5}
$$
这是逐步的配分消去。面端到正侧的两根腿颜色不同，各自必须接 $x$ 的同色腿，$Y$ 不与它们配对。面端以后的停留全部由剩余图读取。故即使后段又进入负侧，重拼的仍是原图上两条完整路。$R^{-3}/b_R=1/m_R$。

关于 $a,A_R$ 一致有
$$
                         \limsup_R\mathbb E|U_R^a|^2\le C_{v,J_-}.
                                                                    \tag{6}
$$
把第二份前缀反射到正侧，扣量仍各在本侧。拼接后面端的 $X$ 腿只会接另一份面端的 $X$ 腿，$Z$ 同样。各完整桥从两头读首触即可唯一恢复已取的前缀，故没有按步数计的额外重数。放开筛选时先在余图对两侧 $Y$ 读数的乘积取绝对值，再用两份平方的一半上界。由此可用原图上
$$
           \mathbb E[D(v)D(\theta v)(J_-^2+(\theta J_-)^2)]/2,
       \qquad D(v)=R^{-3}\sum_y v(b) D_y
$$
上控。这是有界的物理磁、张量矩，见[平滑张量的矩](../../polar/uniform.md#平滑张量的矩)。两色分开使这里即使筛选同时读取两臂也有正的拼接权。

## 在不可见的一侧把一枚标记换成两枚磁窗

令
$$
        Q_{a,\epsilon}=\alpha X(\eta_{\epsilon,a})Z(\eta_{\epsilon,a}).
$$
在 (5) 右端以 $Q_{a,\epsilon}$ 替代 $D_x$，所得恰是
$\int A_R\langle J\rangle_q\,d\widetilde\Omega_{R,\epsilon}$。事实上两份未完成的路分别接到两枚普通磁端，负侧的 $X_y,Z_y$ 按[一枚实际切口](../../tensor/cut.md)合并即可。各头从这枚切口向外读，筛选 $A_R$ 完整保留。

令 $\theta$ 表镜像。固定充分小的 $\epsilon$，所付正侧误差的平方为
$$
 \begin{aligned}
     &\big\|\mathbb E[(D_x-Q_{a,\epsilon})J_+\mid\xi]\big\|_2^2\\
     &\qquad=\mathbb E[(D_x-Q_{a,\epsilon})
                  (D_{\theta x}-\theta Q_{a,\epsilon})
                                    J_+\,\theta J_+] .
 \end{aligned}                                                      \tag{7}
$$
对 $a$ 在 $w$ 的支撑上，先取格距极限，式 (7) 的极限为
$$
 \begin{aligned}
 &\mathcal G(J_+\theta J_+)\left\{\frac12 K(a-\theta a)
    -2\alpha^2[G(a,\theta\eta_{\epsilon,a})]^2
    +\alpha^2[G(\eta_{\epsilon,a},\theta\eta_{\epsilon,a})]^2\right\}.
 \end{aligned}                                                      \tag{8}
$$
第一项是两根不同色的真空二点，另外两项由[磁链公式](../../tensor/apply.md#结论)及普通 Wick 配对。$Y$ 轴与这两根正交，故 $J_+$ 的因子完全提出。这里的收敛包括沿格点中心的移动子列。确实 $x,\theta x$ 之间有固定正间隙，各项最多有两枚固定二次标签，普通窗可经过它们，由[普通窗经过标记](../../offdiagonal/window.md#排除一枚磁腿碰到二次标记)去掉碰撞。非对角 $X Z$ 通过在其平面上转动 $45$ 度成为两色差。有号窗先拆非负再用物理矩上界。固定 $\epsilon$ 时移动的平滑窗有紧的光滑参数族，可沿子列取中心极限。反射面的小平移不影响这些界。

故 (7) 在两重极限中只剩
$\tfrac12 K_0(a-\theta a)\mathcal G(J_+\theta J_+)$。与 (6) 合用，有
$$
 \begin{aligned}
  &\limsup_{\epsilon\downarrow0}\limsup_R\sup_{|A_R|\le1}
     \left|\int A_R\langle J\rangle_q\,
                        (d\Omega_R-d\widetilde\Omega_{R,\epsilon})\right|\\
  &\quad\le
       C_{v,J_-}^{1/2}\mathcal G(J_+\theta J_+)^{1/2}
                       \int w(a)\sqrt{K_0(a-\theta a)/2}\,da .
 \end{aligned}                                                      \tag{9}
$$
两项的 $q$ 都按自己完成的整份路径表计算。这个形式也用于未假设 $K_0=0$ 时，准确给出这一处替换的代价。$J=1$ 即给 (4)。

## 末图磁矩

固定 $\epsilon$，在 (3) 上可用[给定普通桥后的末图集中](../center.md#结论)。$a$ 在紧集上时全部端窗可用同一份非负大窗盖住，额外一访只多付真实时间的二阶界。故
$$
      \sup_{|A_R|\le1}
        \left|\int A_R(\langle J\rangle_q-\mathcal G(J))
                                  d\widetilde\Omega_{R,\epsilon}\right|
                    \longrightarrow0 .
$$
在 $K_0=0$ 时与 (9) 合并，得到 (2) 的一次范数。任意磁窗可在两侧分开，先去掉面附近的薄带，按普通高斯磁窗能量逼近。对此步只需 (1) 上未筛选的 $Y$ 磁矩，恰是原图 $\mathbb E[D(v)D(w)J]$，用固定高阶界和 Cauchy 即可。乘固定实磁指数时，以同一未筛选物理矩和次高斯界截断指数的 Taylor 级数，再放开截断。条件 Jensen 和相同高矩给所有有限次范数，完成 (2)。

在牛顿平台上，还可由 (4) 和[真实轨迹](../zero.md#牛顿平台)读出两份前缀的联合弱极限。标记位置密度为
$$
                         \alpha^2 v(b)w(a)G(a-b)^2\,db\,da .
$$
给定 $a,b$，两份前缀为相互独立、由 $b$ 至 $a$ 的参考桥各自停在首次触及 $S$。确实固定 $\epsilon$，(3) 的整桥有布朗极限，实际时间取点可由连续曲线积分和局部时间总量的高矩截断传递。给定切点的两弧按热核半群分开。各臂终点按 $\eta_{\epsilon,a}$ 乘到 $b$ 的势核取样。两臂的首次触面映射在参考律下几乎处处连续，因各端有正距且布朗运动首次到面后即穿入对侧。最后令 $\epsilon\downarrow0$，可用正侧端点在 $z$ 时首达分布相对始于 $b$ 的布朗运动首达分布的密度 $G(B_{\tau_S},z)/G(b,z)$，它对这些端点一致有界且连续。周期远面在固定 $\epsilon$ 时由整桥的外逃界略去。
