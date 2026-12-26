# 真实升温列上李杨边和磁化率的共同极限

**条件定理，研究推导待复核。** 取[热磁远尾 (1)](sharp.md#结论)的全部假设，真实升温剂量为每一方向 $t\ge0$，$b_R(t)=\beta_\chi-t/T_R$。记
$$
 \begin{aligned}
   \mu(t)&=\mathfrak m(t),&
   \chi_R^{\rm sc}(t)&=\chi(b_R(t))/X_R,&
       \mathcal A_R(t)&=R^3v_R\alpha_{b_R(t)} ,\\
   \Psi_t(H)&=\lim_R R^3\big[P_\infty(b_R(t),H/(R^3v_R))
                            -P_\infty(b_R(t),0)\big],&
   \chi_t&=\int_{\mathbb R^3}G_t(|x|)\,d^3x .
 \end{aligned}
$$
两份磁化率都用点积。$\alpha_b$ 是[原格热力学李杨边](slit.md)，在 $\beta_\chi$ 置零。以 $\mathcal A(t)$ 记极限磁增压关于 $H$ 在零处的解析半径，零处不实解析时取零。

## 结论

在每个剂量紧段上，
$$
           \boxed{\qquad
         \mathcal A_R(t)\longrightarrow\mathcal A(t),\qquad
         [\chi_R^{\rm sc}(t)]^{-1}\longrightarrow\chi_t^{-1}
                    \qquad\text{一致}.
               \qquad}                                               \tag{1}
$$
无穷的倒数按零。两个极限都是有限连续函数，同在 $\mu(t)=0$ 时取零，其余处都严格正。即使还不知道某个剂量开隙，也能在整条热列上读出真实端点。这里的 $\mathcal A(t)$ 与下面的 $\chi_t$ 各由纯磁律确定。未证明 $\mathcal A(t)$ 随剂量单调。

取[热磁远尾](sharp.md)允许的任一 $a<3$，则对 $0<\mu=\mu(t)\le1/2$，
$$
 \boxed{\begin{aligned}
      c\,\mu^{-(3-a)}&\le\chi_t\le C\,\mu^{-(3-2\Delta)},\\
      c\,\mu^{3-\Delta}&\le\mathcal A(t)\le
                  C\,\mu^{(3-a)(3-\Delta)/(3-2\Delta)} .
 \end{aligned}}                                                       \tag{2}
$$
常数在剂量紧段可共用。这不是精确的质量临界指数。若另有[全部格距上的热放缩](../thermal/scale.md)且全部格距磁律也收敛，$T_R$ 正则变化指数记为 $y_*$，则
$$
       \mathcal A(t)=t^{(3-\Delta)/y_*}\mathcal A(1),\qquad
                 \chi_t=t^{-(3-2\Delta)/y_*}\chi_1\qquad(t>0).
                                                                    \tag{3}
$$
允许 $\mathcal A(1)=0,\ \chi_1=\infty$。

## 临界压强

由[极限场读体压强](../thermal/equation.md#结论)和临界磁场伸缩律，
$$
       0<\Psi_t(H)\le\Psi_0(H)
                       =\Psi_0(1)|H|^{3/(3-\Delta)}\qquad (H\ne0).
                                                                    \tag{4}
$$
对任意固定 $\lambda>0$，边长 $L\lambda$ 的立方体磁积分等分布于边长 $L$ 的磁积分乘 $\lambda^{3-\Delta}$。取大体积极限得精确幂律。边长不是整数时，可按包含关系用两相邻整数盒夹住增压，因同向场正关联；这一序在格点已成立。正性和随升温不增来自[同向磁场](../thermal/bulk.md#同向磁场)。同一状态方程还给
$$
               \lim_{H\to0}2\Psi_t(H)/H^2=\chi_t/2 .
$$

## 沿任意移动温度

取 $t_R\to t$。由[真实质量 (4)](../thermal/rate.md#同一升温列的真实质量)和[压强极限 (1)](../thermal/bulk.md#结论和减除)，质量收敛到 $\mu(t)$，增压在每个实磁场紧段上一致收敛到 $\Psi_t$。

若 $\mu(t)>0$，按[正质量下的磁压强](field.md)及[端点的传递](packing.md#极限的支撑)，在 $\Psi_R(t_R,\sqrt x)$ 的导数表示
$$
             \int \frac{d\lambda_{R,t_R}(s)}{1+s x}
$$
中，正测度总质量为 $\chi_R^{\rm sc}(t_R)/4$，支撑上端为 $\mathcal A_R(t_R)^{-2}$。在共同紧区间上，增压实值唯一确定任一测度聚点，因为关于 $x$ 的零点邻域系数给出所有矩。因此整列弱收敛。极限总质量为 $\chi_t/4$，真实端点也收敛至其支撑上端。此端点严格正，否则 $\Psi_t$ 恒为正的二次式，违反 (4) 在大场的上界。用非负幂矩的根极限或[负实端点的发散](edge.md#正质量缩放后无端点逃逸)，知支撑上端恰为 $\mathcal A(t)^{-2}$。

若 $\mu(t)=0$，[长尾下界](sharp.md)给 $\chi_t=\infty$ 且 $\Psi_t$ 没有有限二阶展开。原格同向 Wick 给
$$
            \Psi_R(t_R,H)\le H^2\chi_R^{\rm sc}(t_R)/4.
$$
先送格距再取小实场，得 $\chi_R^{\rm sc}(t_R)\to\infty$。若 $\mathcal A_R(t_R)$ 沿子列有正下界 $\epsilon$，则 $\lambda_{R,t_R}$ 支在 $[0,\epsilon^{-2}]$，在 $H=1$ 由
$\log(1+s)/s\ge(1+s)^{-1}$ 得 $\chi_R^{\rm sc}(t_R)\le4(1+\epsilon^{-2})\Psi_R(t_R,1)$，矛盾。故 $\mathcal A_R(t_R)\to0$。若有 $t_R=0$ 的项，两结论由定义已成立。

这给任意移动温度的两种收敛。对极限函数在任意 $t_j\to t$ 处，逐点选足够大格距使该点原格误差小于 $1/j$，即得连续性。紧集上的一致收敛随即由反证取子列得到。

## 两端幂控制

$\chi_t$ 下界来自 (1) 所引的远尾。上界用真实单磁正谱支撑在 $[\mu,\infty)$，以及来自临界场的 $G_t(L/2)\le C L^{-2\Delta}$。留一半传播时间给指数，有
$$
               G_t(L)\le C L^{-2\Delta}e^{-\mu L/2}.
$$
积分即得第一行。由[横向无零盘 (1)](perpendicular.md#结论)取 $h=0$，换单位后送格距，得到
$$
            \mathcal A(t)^2\chi_t\ge c\mu^3 .
$$
这给第二行下界。在 $H=\mathcal A(t)$ 时，由正测度支撑，$\Psi_t(H)\ge H^2\chi_t/8$。用 (4) 得 $\mathcal A(t)^{(3-2\Delta)/(3-\Delta)}\chi_t\le C$，给第二行上界。

最后在额外的全列条件下，以 $S=\lfloor \lambda R\rfloor$ 作新单位。原逆温 $b_R(t)$ 的新参数为 $t\,T_S/T_R\to t\lambda^{y_*}$。原压强的增量、原格端点和磁化率都是相同的量，只需换算 $v_S/v_R\to\lambda^{-\Delta}$。因而
$$
        \mathcal A(t\lambda^{y_*})=\lambda^{3-\Delta}\mathcal A(t),
           \qquad \chi_{t\lambda^{y_*}}=\lambda^{2\Delta-3}\chi_t .
$$
取 $t=1$ 并重命名参数即得 (3)。
