# 平移参考律与单带的有限读数

**研究推导，待复核。** 采用[高斯多项式表示](lift.md)及[二次参考](reference.md)的单带，只读真实角度，通道振幅为一。取固定正的物理间隔，沿磁场收敛及分带边界收敛的一列。记 $P_-$ 为给定切面和真过去的投影，$Q_0$ 为本带的二次参考律。对实磁窗多项式 $F$，取在切面未来一侧，可与取样区重叠，定义条件有号测度
$$
             \mu_F(dy)=P_-[F\,;\,y_I\in dy].
$$
任意给定 $\epsilon>0$，有固定有限个未来体磁窗多项式 $F_{j,R}$，固定有限个紧支于极限带内部的光滑测试的报告积分 $Z_R$，以及这些积分的有界 Lipschitz 函数 $H_j$，使
$$
  \limsup_R
  \left\|\,\left\|\mu_F-\sum_j c_{j,R}(P_-F_{j,R})H_j(Z_R)\,Q_0
            \right\|_{\rm var}\right\|_{L^2(\rm past)}
                                                               <\epsilon .    \tag{1}
$$
$c_{j,R}$ 为有界确定系数，$\|\cdot\|_{\rm var}$ 为有号测度的变差质量。各路的报告积分为 $\sqrt v\sum_i f(x_i/R)\cdot w_i$，$v=(l/R)^3$，$w_i=\sqrt2s_{x_i}$。带内只读固定的长方体并或取趋于此形状的平面切分，边界零体积。这里不需独立 Haar 下全密度的一致可积性。

## 平移后的有号角核

设 $\lambda$ 是取样位置上的实双分量向量，满足 $\|\lambda\|_2\le C$、$\|\lambda\|_\infty=O(\sqrt v)$。记
$$
    d=Q\lambda,\qquad D=(I+B)^{-1} d,\qquad
    E_\lambda(X)=\exp(\lambda\cdot X-\tfrac12\lambda^\top Q\lambda).
$$
$Q=I+\eta^{-2}W$，$B=\eta^2 U=W+\eta^2\kappa I$，单带取得充分薄，使 $B$ 的绝对行和小于 $1/2$。于是 $d,D$ 同样有上述两界。对于所有模至多一的角多项式 $f$ 一致有
$$
 \int T_\eta f\, E_\lambda\,d\Gamma_Q
       =\int f(y)\exp(\eta w\cdot D-\tfrac12\eta^2 d\cdot D)\,dQ_0(y)
          +o(1).                                                       \tag{2}
$$
证明只需改变[参考律](reference.md)中向量 $M$ 的均值。左端是把 $M$ 换成 $\mathcal N(d,U)$ 并对角变量用有号核 $\prod k(M_i,y_i)$ 作积分。以 $Q_d$ 表把这一平移用于正参考的结果，特别是先验的归一常数也用新均值计算。用 $\mathbb E_d$ 表平移的高斯期望。

对于 $0\le s\le1$，有
$$
   \mathbb E_{sd} V\lesssim N\kappa^3+\sum_i |d_i|^6=o(1),
     \qquad
   \operatorname{Var}_{sd} H\le C\|U\|\,\mathbb E_{sd} V=o(1).
$$
第二式用高斯 Poincaré 和 $\|\nabla H\|^2\le C V$。由[参考律的指数估计](reference.md)，任意预先选好的固定常数 $C_1$ 下，$C_1V$ 与 $\pm C_1(H-\mathbb E_{sd} H)$ 的指数矩有界，只须预先使 $\|U\|$ 足够小。原证明逐字适用于平移，因为梯度与协方差不变。此选择只依赖下文固定的核常数，与 $\lambda$ 范数的固定上界无关。由此 $e^{-H}/\mathbb E_d e^{-H}$ 与一之差在 $L^1$ 趋零。再由
$$
   |\mathbb E_d H-\mathbb E_0 H|
              \le C\|d\|_2\sup_{0\le s\le1}(\mathbb E_{sd} V)^{1/2}
              =o(1)
$$
知 $\mathbb E_d e^{-H}/\mathbb E_0 e^{-H}\to1$。

若所有 $|M_i|\le a$，相对正核 $\prod r$，核 $\prod k$ 的 $\chi^2$ 距离至多 $e^{CV}-1$，故平均变差趋零。在某个 $|M_i|>a$ 时，单点有号核的变差至多 $C e^{C |M_i|^2}$，由特征标的绝对和即得。整表核的变差因而至多 $e^{C_a V}$。此坏事件概率为 $o(1)$，其平均贡献仍趋零。结合先验可知左端与 $\int f\,dQ_d$ 一致相差 $o(1)$。显式积分给
$$
        \frac{dQ_d}{dQ_0}
          =\exp(\eta w\cdot D-\tfrac12\eta^2 d\cdot D)
                          \frac{\mathbb E_0 e^{-H}}{\mathbb E_d e^{-H}} .
$$
这里积分前 $r$ 的单点归一常数均与先验中的 $I_0$ 抵消，剩余为高斯上的线性、二次式。此即 (2)。

## 从指数到报告窗

在 $Q_0$ 下，对任意实向量 $c$，
$$
                     \mathbb E_{Q_0}e^{c\cdot w}
                                        \le C e^{C\|c\|_2^2}.        \tag{3}
$$
给定 $M$ 时，减去条件均值的各项独立有界，由 Hoeffding 即得。条件均值 $\sum_i c_i\cdot\int w\,r(M_i,\cdot)\,d\nu$ 是 $M$ 的奇函数，Lipschitz 常数至多 $C\|c\|_2$，因为微分给有界的单点协方差。先在未倾斜的中心高斯下用浓缩，再对先验密度比用 Cauchy 及前段指数估计即可。特别地，固定长度上界内，将 $D$ 作 $\ell^2$ 小改动使 (2) 右侧的指数在 $L^1(Q_0)$ 中变化一致小。可由 (3) 作用于归一化的差向量及 Cauchy 得出。

由[单带表示 (1)](lift.md)及其固定阶逼近，将 $g_F$ 在平均平方下逼近为有限个 $P_-F_{j,R}$ 与固定多个高斯位置积分多项式的乘积之和。对 $|f|\le1$，其作用误差在过去的 $L^2$ 中按同一精度控制，同时对所有这类 $f$ 取上确界仍然成立，因为[张量压缩 (2)](reference.md)给 $\|T_\eta f\|_{L^2(\Gamma_Q)}\le C$。有号测度的变差只需在可数稠密角多项式上取上确界。

各多项式又可按任意给定精度在高斯 $L^2$ 中用有限个 $E_\lambda$ 的线性组合逼近，其中 $\lambda$ 为 $\sqrt v$ 乘固定有界位置测试。事实上对 Wick 多项式作矩母函数在零点的有限差分即可，协方差一致有界保证余项一致。普通多项式与 Wick 多项式的变换只引入有界确定系数。此时用 (2)。按格胞嵌入，$Q$ 与 $(I+B)^{-1}$ 在这些位置测试上收敛，后者也可由 Neumann 级数逐项看出，见[单带表示末段](lift.md)。故 $D$ 可按 $\ell^2$ 范数由 $\sqrt v$ 乘固定的带内光滑紧支窗逼近，多路时每路分别取窗。再由 (3) 截断指数为有界 Lipschitz 函数，得到 (1)。
