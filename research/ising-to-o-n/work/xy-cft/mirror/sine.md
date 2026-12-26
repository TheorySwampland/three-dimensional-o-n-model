# 真正弦流的无对数复指数

**条件定理，研究推导待复核。** 取[改键与相位](counts.md)的三维临界自由 XY 及标准柱曲率界，$Y$ 为与活动区有固定正比例距离的完整外角或其私有通道。对 $Q_R$ 内任意复键表 $\|b\|_\infty\le T/R$，记
$$
      J(b)=\sum_e b_e J_e\sin D_e\theta,\qquad
      G_Y(b)=E[\exp\{J(b)-\tfrac12 E J(b)^2\}\mid Y].
$$
这里 $J_e=\beta_\chi$ 是键强。则对固定 $T,p<\infty$，$p\ge1$，有
$$
 \boxed{\quad
    \|G_Y(b)\|_p\le C,\qquad
    \|G_Y(b)-D_{0,Y}(-b)\|_p\le C R^{-\delta},
    \qquad
    \|G_Y(b)^{-1}\|_p\le C\quad (b\text{ 实}).
       \quad}                                                       \tag{1}
$$
前两式允许复表。$D_{0,Y}$ 是原图真实相位经整数流方差补偿后的读数，$\delta>0$ 只依赖模型。第一、二式可对任意固定个参数作任意固定阶导数。于是对未除以对数的任意体积真角流，二次项取原始方差即足够，允许相位粗糙到逐格任选方向。外部须留固定正比例的余量。

## 分解

沿[二荷指数矩](../channel/nematic.md)记号有
$$
                  b_R/R^2=(Y_R/R)^{1/2}\le C R^{-\delta}.
$$
确实，$e^{2\mathrm i\theta_x}$ 为半周偶且均值零，按[半周偶双端估计](../channel/character.md)，相距 $d$ 时其两点至多 $C(1+d)^{-2-4\epsilon}$，缩小 $\epsilon$ 即可。

$R$ 足够大时逐边在原点取解析分支
$$
             c_e=\tfrac12\log(1+b_e^2),\qquad a_e=-\arctan b_e .
$$
于是 $e^{J(b)}=W_c(a)$，$\|c\|_\infty\le C_T/R^2$，
$\|a+b\|_\infty\le C_T/R^3$。原图配分二次微分给
$$
             E J(b)^2=\sum_e m_e b_e^2 - V(b),
             \qquad m_e=J_e E\cos D_e\theta .
$$
由 $0\preceq V\preceq\operatorname{diag}(J_e)$ 及
$\|a-b\|_2=O_T(\sqrt R)$，$\|a+b\|_2=O_T(R^{-3/2})$，得
$$
         c\cdot m-\tfrac12 V(a)-\tfrac12 E J(b)^2=O_T(1/R).
$$
所以 $G_Y(b)=e^{O_T(1/R)}D_{c,Y}(a)$。由[二荷尺度改键 (1)](counts.md)，在 $L^p$ 中撤去 $c$ 的费用至多 $C_T b_R/R^2$。由[相位的全纯界 (1)](exterior.md)，将 $a$ 换成 $-b$ 再付 $O_T(R^{-2})$，在 $a+b$ 的方向作单变量 Cauchy 估计即可。得前两式及导数结论。

## 实轴的倒数

先给定完整外部。当 $b$ 实时，$c$ 实且改键后为真实铁磁图。令 $\rho$ 为改键后归一律，按[真实改键下的整张壁](counts.md#真实改键下的整张壁)，
$$
            G_Y(b)=e^{O_T(1/R)}D_{c,Y}(0)\,H(Y),\qquad
     H(Y)= e^{V(a)/2} E_\rho[W_c(a)/W_c(0)\mid Y].
$$
$D_{c,Y}(0)$ 及其倒数在原全格下有全部固定阶矩，由[一份流的计数 (2)](counts.md#一份流的计数)的同一估计及条件 Jensen。改键全钉壁方差与 $V(a)$ 只差常数，所以对 $H^{-1}$ 和 $H$ 均可在 $\rho$ 下用[外角凸性](exterior.md#给定外角的两种符号)，按改键的实轴配分比较得到任意固定阶矩。由
$d\rho_Y/d\pi_Y=D_{c,Y}(0)/D^\pi_c(0)$
及 Hölder 传回原律。再给私有通道可用 Jensen。有限小 $R$ 直接用有界实读数即可。
