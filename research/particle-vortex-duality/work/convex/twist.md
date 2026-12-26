# 由小正频率控制零频角响应

**研究推导，待复核。** 接[三维迹估计](trace.md)。取其全部条件，仍用固定物理电荷，先在每层送体积，再去细格距。写
$$
        \mu=\sqrt B\,g,\qquad m=\sqrt{2B}\,g=\sqrt{t_h}\,a,
        \qquad r=a/L,\quad V=r^{-3},\qquad n_0=5^h .
$$
$m$ 是用停止格步量的质量，$t_h=2Be^2/a$。固定充分大 $B$ 后令 $h$ 大，$L\ge1$ 任意。以下使用[固定孔相位的角响应](phase.md#在角方向保留二次系数) $K_\alpha$，已减去纯角核，按真实标记和相位边缘取期望。将 $K_\alpha$ 在可变键集 $\mathcal I$ 外的行列置零。写
$$
        k(w)=\mathbb E K_\alpha(\bar w,w).
$$
在复方向上相当于实、虚两个响应之和。本文的估计不要求固定孔形时平移不变。

## 线性相位和结论

选 $\zeta\in C_c^\infty(\mathbb R^3;\mathbb R)$，令 $\lambda_0(x)=r^{-1}\zeta(rx)$，$\chi_0=D\lambda_0$，$u$ 为[压平后的梯度](../current/mask.md#两个格子)。固定一轴 $j$，取实光滑紧支 $f$ 在 $\zeta$ 支撑的固定邻域等于 $x_j$，置 $F_x=f(rx)$，在键上按起点乘。用足够大的周期盒，测试按整数代表延零。定义
$$
      \mathcal D_r=\mathbb E
          [K_\alpha(Fu,Fu)-K_\alpha(u,F^2u)] .
$$
则 $0<p\le c_0m$ 时
$$
      \boxed{\quad
         \mathcal D_r\le
          \frac{r^2}{p^2}\,k(\chi_0 e^{ipx_j})
           + C r^2 V\frac{p^2}{m^3}
           +o_{\rm pow}(1)r^2 V(1+p^{-2}) .
                 \quad}                                           \tag{1}
$$
这里 $p$ 是格动量，$o_{\rm pow}(1)$ 的约定同[逆算子平方](inverse.md#场概率与记号)。只需 $p=\eta m$，$0<\eta\le c_0$ 固定，先取 $h$ 大再令 $\eta$ 趋零。

为将右边局部化，取非零实 $\psi\in C_c^\infty(\mathbb R^3)$，$D_\star\ge1/m$，写
$$
   \psi_z(x)=\psi((x-z)/D_\star),\qquad
   N_\psi=\sum_x\psi_0(x)^2,\qquad w_p(x,i)=\chi_0(x,i)e^{ipx_j}.
$$
用能容纳各支撑的充分大环面。可选 $D_\star=n_0$，也可先取 $D_\star=A/m$ 再令 $A$ 大。有
$$
 \left| k(w_p)-\frac1{N_\psi}\sum_z k(\psi_z w_p)\right|
    \le C_\psi V\left(\frac1{mD_\star^2}+\frac1{m^3D_\star^4}\right).
                                                                  \tag{2}
$$
常数可依赖固定测试，但独立于 $B,h,L$。对固定 $h$，先送体积及细层、再令 $L\to\infty$，可在右式的局部读数中把 $\chi_0(x,i)$ 换为 $\chi_0(z,i)$，误差除以 $V$ 后趋零。使用局部坐标时允许把平面波换成与 $p$ 最接近的周期频率。

## 复参数下的向量方程

用[Neumann 梯度方程](inverse.md#边界上的梯度方程)中的 $M,\mathfrak t$，令 $T$ 表该正型作为切向空间至其对偶的同构。以 $\|v\|_T^2=\mathfrak t(v,v)$ 定义实范数，复化时用实虚部平方之和，公式中的配对作双线性延拓。条件积分已包含在配对内。取 $\chi=\mathbf1_{\mathcal I}\chi_0$。对任意键表 $\xi$ 写 $Y_\xi=\sum_b\xi_b\partial_b S$，$S$ 是实际负对数作用加块惩罚。置 $\varphi=F/r$，
$$
 \begin{aligned}
 E_z&=\operatorname{diag}(e^{iz\varphi_x}),\qquad
 T_z=E_{-z}TE_z,\\
 G(z)&=E_{-z}\partial_Z Y_{\chi e^{iz\varphi}},\qquad
 G=G(0),\quad v=T^{-1}G .
 \end{aligned}
$$
本节 $z\in\mathbb C$ 是参数。$E_z$ 保留圆盘面切向条件，且与标量变量微分及边界型交换。故
$$
       T_z-T=E_{-z}ME_z-M .
$$
这些等式在固定有限体积逐项成立，估计时只用指数的差。因为 $\|\nabla\varphi\|_\infty\le C$，$\|\nabla^2\varphi\|_\infty\le Cr$，由[交换子界 (11)](trace.md#空间乘子的交换)除以 $r$，以及[Hessian 加权二阶矩](inverse.md#场概率与记号)，$|z|\le c_1m$ 时
$$
 \begin{aligned}
     \|(T_z-T)v'\|_{T,*}
        &\le C(|z|+|z|^2/\mu)\|v'\|_{L^2(\pi;\ell^2)},\\
     |\langle v,(T_z-T)v\rangle|
        &\le C|z|^2\|v\|_{L^2(\pi;\ell^2)}^2 .
 \end{aligned}                                                      \tag{3}
$$
一次项 $iz[M,\varphi]$ 反对称，第二行只留二次余项。因 $\mu\|v'\|_{L^2}\le C\|v'\|_T$，取 $c_1$ 足够小有 $\|T_z^{-1}\|_{T,*\to T}\le2$。

源项用[三维迹界 (3)–(4)](trace.md#线性源与三维迹)，得
$$
 \begin{aligned}
  \mathbb E\|G(z)-G\|_{T,*}^2
       &\le C |z|^2 V/\mu ,\\
  \mathbb E\|G(z)+G(-z)-2G\|_{L^2(\pi;\ell^2)}^2
       &\le C |z|^4\ell^6 V .
 \end{aligned}                                                      \tag{4}
$$
第一式的一阶项是 $izG_1/r$，由 $T$ 控制 $H$ 与该页 (4) 得界。余项按 $\exp(iz(\varphi_{b^-}-\varphi_x))$ 取二次余项，[混合导数 (4)](phase.md#固定相位的导数)的固定格步指数尾吸收距离及指数，普通二阶范数平方至多 $C|z|^4\ell^6V$。改为对偶范数平方付 $C\mu^{-2}$，因 $|z|\le c_1m$ 且 $\mu\ell^6=o(1)$，第一式仍成立。这里 $\mathbb E$ 对额外条件量取平均。

对角导数协方差作共轭，得到
$$
       \operatorname{Cov}_\pi(Y_{\chi e^{-iz\varphi}},
                              Y_{\chi e^{iz\varphi}})
             =\langle G(-z),T_z^{-1}G(z)\rangle .
$$
令 $d_z=G(z)-T_zv$。由 $T_z^\mathsf T=T_{-z}$，上式减去 $z=0$ 的值恰为
$$
  \langle G(z)+G(-z)-2G,v\rangle
    -\langle v,(T_z-T)v\rangle+\langle d_{-z},T_z^{-1}d_z\rangle .
$$
由 (3)–(4) 及[逆测试结论 (3)](inverse.md#结论)，各项的平均绝对值都至多 $C|z|^2V/\mu$。直接角二次型已减去纯角项，对称性消去一次项，其指数核给 $C|z|^2(1+\ell^6)V$ 即够。故偶全纯函数
$$
           R(z)=\mathbb E K_\alpha(\chi e^{-iz\varphi},
                                    \chi e^{iz\varphi})-k(\chi)
$$
在上述圆盘有 $|R(z)|\le C|z|^2 V/m$。全纯性也可由有限键求和和[逐键上界](phase.md#固定相位的导数)直接得到。$R$ 的二次系数为 $r^{-2}\mathbb E[K_\alpha(F\chi,F\chi)-K_\alpha(\chi,F^2\chi)]$。取 $c_0<c_1/2$，由 Cauchy 公式这个系数与 $R(p)/p^2$ 相差至多 $C p^2 V/m^3$。

按[梯度改动的估计](trace.md#先去掉梯度的稀疏改动)，二次系数中换回 $u$ 只付 $o_{\rm pow}(1)V$。另有 $k(\chi)\ge-o_{\rm pow}(1)V$。事实上[团角积分后的 Ward 等式](phase.md#共同相位积分后的-ward-等式)给 $k(u)=\mathbb E\operatorname{Var}_{\nu_U}(\partial_u\Psi)\ge0$，因纯角核也消梯度。$u-\chi$ 的预期平方和为 $o_{\rm pow}(1)V$，用[压平的全空间界](../current/mask.md#逐点和全空间误差)和[固定相位逐键尾](phase.md#固定相位的导数)即可换回 $\chi$。因 $\varphi=x_j$ 于 $\chi_0$ 的支撑，(1) 得证。

## 用所有平移作局部化

对周期动量 $q\in[-\pi,\pi]^3$ 的任意一枚，令 $F'_x$ 为 $\cos(q\cdot x)$ 或 $\sin(q\cdot x)$。则
$$
 \left|\operatorname{Re}\mathbb E\big[
     K_\alpha(F'\bar w_p,F' w_p)-K_\alpha(\bar w_p,(F')^2w_p)
                           \big]\right|
       \le C V\left(|q|^2/m+|q|^4/m^3\right).                     \tag{5}
$$
把 $w_p$ 分成实部和虚部。对每一部使用[协方差二次差的证明](trace.md#协方差的二次差)，说明所需改动。

* 未遮挡的确定键表支撑仍在 $D_0$，幅度有界，一阶差分至多 $C(r+p)\le C\mu$。对支撑内的 $e^{ipx_j}$ 可等价地用 $e^{ip\varphi}$。因此[线性源及三维迹](trace.md#线性源与三维迹)里用于 $G$ 的估计仍成立，特别是该处 (9) 中 $\|\nabla\chi_0\|_\infty\le C_f r$ 只需换成 $C\mu$。令 $G_1,G_2$ 中的差由 $F'$ 生成，其界把差的每个 $r$ 换为 $C|q|$，因 $\|\nabla F'\|_\infty\le C|q|$。体积与源的空间尾仍用原来的 $D_0,D_1,V$。
* 交换子估计变为
    $$
           |(z,[M,F']v)|\le C(|q|+|q|^2/\mu)\|z\|_\mu\|v\|_2 .
    $$
    在[补回平坦核](trace.md#空间乘子的交换)时二阶差给 $C|q|^2$，故此处保留第二项，不要求 $|q|\le\mu$。
* 将这两条界代入[二次差 (13)](trace.md#协方差的二次差)，其中 $z_1$ 的能量上界为 $C(|q|^2+|q|^4/\mu^2)V/\mu$。其余项及直接二阶项只付 $C|q|^2 V/\mu$，即得 (5)。

将 (5) 对余弦和正弦相加。全平移平均的系数
$$
         \frac1{N_\psi}\sum_z\psi_z(x)\psi_z(y)
                   =\sum_q p_q\cos(q\cdot(x-y))
$$
中，$p_q$ 为归一的 $|\widehat{\psi_0}(q)|^2$，非负且和为一。由 Parseval 用一次及两次差分，$\sum_q p_q |q|^{2l}\le C_\psi D_\star^{-2l}$，$l=1,2$。所以再按 $p_q$ 求和即给 (2)。这个平均不把一个全体积上界乘以局部盒数。

最后只在 $\psi_z$ 支撑内将 $\chi_0(x)$ 换成 $\chi_0(z)$，上确界差至多 $CrD_\star$。固定 $h,D_\star$，用[逐键的指数界](phase.md#固定相位的导数)及 Cauchy–Schwarz，求和、除以 $N_\psi V$ 后代价至多 $C_h rD_\star$，当 $L$ 足够大时成立，因涉及的中心数至多 $C V$。取周期动量替换 $p$ 时可先将每盒的相位以 $z$ 为原点，常相位在二次配对中相消。最大差只需付 $C D_\star/n$，$n$ 为粗环面边长，在第一次极限趋零。
