# 四分量的纵横响应下界

**研究推导，待复核。** 取 [纵横响应](../axis/comparison.md#结论) 的有限图和记号，但令 $N=4$。写 $s_i=(X_i,Y_i,Z_i,W_i)$，外场 $h_i X_i$ 和单点项 $u_i X_i^2$ 非负，边为 $J_e X_i X_j+K_e(Y_iY_j+Z_iZ_j+W_iW_j)$，$0<l\le K_e\le J_e\le L$。场与单点系数至多 $L$，最大度至多 $D$。对任意纵向单项式 $F=\prod_i X_i^{n_i}$ 置
$$
 B_i=\partial_{u_i}\langle F\rangle,\qquad
 A_e=\partial_{J_e}\langle F\rangle,\qquad
 T_e=-\partial_{K_e}\langle F\rangle .
$$
则对每条边 $e=ij$，
$$
 \boxed{\qquad B_i\ge0,\qquad
    A_e\ge \tfrac13 T_e\ge c(B_i+B_j).\qquad}                         \tag{1}
$$
常数只依赖 $l,L,D$。证明只用两块圆周，无须三分量的两键符号。下文未证明 $A_e$ 与 $T_e$ 对 $B_i$ 的上界。

## 两块圆周

令 $a_i=Z_i^2+W_i^2$。相对于 $(0,1)$ 上均匀先验的乘积，$a$ 的分布 $\lambda$ 正比于两块条件圆周的配分之积。$ZW$ 块的半径为 $\sqrt{a_i}$，$XY$ 块为 $\sqrt{1-a_i}$。给定 $a$ 后两块独立。后一块的边按差角、和角展开，非负系数分别为 $(J_e+K_e)/2$、$(J_e-K_e)/2$ 乘两端半径，见 [两次投影](../axis/comparison.md#两次投影)。两块各自对半径的混合对数偏导非负，故 $\lambda$ 满足 FKG 格条件。任一 $a_i$ 给定其余值后的密度一致介于两个正数之间，这是因为受影响的指数项至多有 $D+2$ 个，且都一致有界。

记 $g(a)=\langle F\mid a\rangle$。它递减，因为纵向单项式在角度上为非负系数的余弦和，可用圆周 Ginibre。球面约束及横向三轴对称给出
$$
 B_i=-\tfrac32\operatorname{Cov}_{\lambda}(g,a_i)\ge0.
$$
又 $X_iX_j+Y_iY_j$ 与 $F$ 的条件协方差非负，且两者条件均值均递减，故
$$
 A_e-\tfrac13T_e=\operatorname{Cov}(F,X_iX_j+Y_iY_j)\ge0 .
$$

令 $C_e$ 为 $ZW$ 块边 $e$ 上的角差余弦均值，$H_e=\sqrt{a_i a_j}C_e$，则 $T_e=-\tfrac32\operatorname{Cov}_\lambda(g,H_e)$。由 Ginibre，$C_e$ 递增且
$$
 C_e\ \ge\ \frac{I_1(K_e\sqrt{a_i a_j})}{I_0(K_e\sqrt{a_i a_j})}
                   \ \ge\ c_1\sqrt{a_i a_j}.
$$
最后一步用 $I_1(x)\ge x/2$ 及 $I_0(x)\le e^L$。保持其余坐标不变，将 $a_i$ 由 $t$ 增为 $s>t$，$H_e$ 至少增加
$$
             c_1(\sqrt s-\sqrt t)\sqrt s\,a_j
                     \ge \tfrac12c_1(s-t)a_j .
$$
给定 $a_i$ 的余表随机增加，且 $\lambda(a_j\mid a_i)\ge c_2>0$，故 $\lambda(H_e\mid a_i)-c_3 a_i$ 递增。给定 $a_i$ 后，$-g$ 与 $H_e$ 仍有非负协方差。保留条件均值间的协方差，得到
$$
              -\operatorname{Cov}_\lambda(g,H_e)
                    \ge -c_3\operatorname{Cov}_\lambda(g,a_i).
$$
交换 $i,j$ 后相加，证明 (1)。

## 传递单点易轴

三维齐次参数、任意 $\beta>0$ 及 $0\le t\le1$ 下，
$$
 \begin{aligned}
 m_X(\beta+t,\beta+\kappa t,0)
   &\ge m_X(\beta,\beta,c(1-3\kappa)t)
                 &&(0\le\kappa\le1/3),\\
 m_X(\beta,\beta-t,0)
   &\ge m_X(\beta,\beta,c t)
                 &&(t\le \beta/2).
 \end{aligned}                                                       \tag{2}
$$
取 $c>0$ 充分小，在 $\beta$ 的任一正紧区间内可统一选择。确实在偶环面取 $0\le h\le1$，以 $F=X_0$ 用 (1)。从右端参数直线走到左端，$\langle F\rangle$ 的导数非负。对场积分，在体积极限取零场压强右导数即可，右导数与最大平移不变纵向均值的等同见 [斜向有序](../axis/comparison.md#斜向有序)。

还可把 [条件矩比较](../axis/power.md#模型) 中用于提高矩次的 $v$ 换成 (2) 的右端单点量，再把比较所得的一阶矩用 (1) 送到相应的增键或减键模型。此处允许每点有非负纵场，且改变参数时保持这些场不变。以上均未证明 $\beta\in\mathcal D_4$ 时右端的严格正性。
