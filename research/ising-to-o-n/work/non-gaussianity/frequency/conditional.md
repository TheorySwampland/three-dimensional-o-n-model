# 两种局部旋转与条件角图差的梯度检验

**研究推导，待复核。** 本页从另一方向检验牛顿平台。使用[条件二维角图的正半定差](../insert/excess.md#差矩阵)；在那里测试量为逐点乘法，这里由两种局部转动生成一份含邻点差分的测试。下文先给任意有限铁磁图的等式。外场为零，$N\ge3$，不需要振幅 FKG。

## 有限图

取 $X,Z$ 两轴组成平面 $A$，$Y$ 是正交补 $B$ 内的一个坐标，三者都用 $\sqrt2$ 乘过。作用写为
$\sum_{i<j} k_{ij}(X_i X_j+Y_iY_j+Z_iZ_j+\cdots)$，
即 $k_{ij}=J_{ij}/2$。固定 $f_i\ge0$，记 $X_f=\sum_i f_i X_i$。给定 $B$ 的全部坐标后，条件 $A$ 律只依赖
$a_i=(X_i^2+Z_i^2)/2$。记
$$
 R_i=E[X_iX_f\mid a],\quad
 Q_{ij}=E[X_i X_f Z_j Z_f\mid a],\quad
 S_{ij}=E[Y_iY_j\mid a],\quad
 D=R R^{\mathsf T}-Q .
$$
这里 $R$ 在有限图公式中表示列向量。$D$ 在每张条件图上逐项非负且半正定，见所引[差矩阵 (1)](../insert/excess.md#差矩阵)。该性质只需 $A$ 是二维，不使用对 $B$ 的维数下界。

取实表 $\phi,v$，置
$$
 \begin{aligned}
     (L_\phi)_{ji}&=k_{ij}(\phi_i-\phi_j),&
     \eta(\phi,v)&=L_\phi Y+\operatorname{diag}(v)Y,\\
     W_X(\phi,v)&=Y_{\phi f}+X_f\sum_i X_i\eta_i(\phi,v),&
     W_Z(\phi,v)&=Y_{\phi f}+Z_f\sum_i Z_i\eta_i(\phi,v).
 \end{aligned}
$$
两者给定 $B$ 坐标后的预测均为
$\widehat W=Y_{\phi f}+R^{\mathsf T}\eta$。有
$$
 \boxed{\quad
    E[\eta^{\mathsf T}D\eta]= E\widehat W^2-E[W_X W_Z],
       \qquad E[\eta^{\mathsf T}D\eta]
           =E\operatorname{tr}\!\big(D(L_\phi+\operatorname{diag}v)
                                S(L_\phi+\operatorname{diag}v)^{\mathsf T}\big).
        \quad}                                                       \tag{1}
$$
第一式只用条件乘积展开，第二式再按 $a$ 给定 $B$ 中的角度分布作平均。

写 $G_{ij}=E[X_iX_j]$，$r=G f$。对逐点项的线性配对另记 $P_{ij}=E[X_f X_iY_iY_j]$。则
$$
 \begin{aligned}
    E[\widehat W Y_g]&=\sum_i \phi_i r_i g_i+
                                     \sum_{ij} v_i P_{ij}g_j,\\
    E[W_X W_Z]
       &=\sum_i\phi_i^2 f_i r_i+\tfrac12
                    \sum_{ij}k_{ij}(\phi_i-\phi_j)^2 E Q_{ij}\\
       &\hspace{8mm}{}+2\sum_i \phi_i v_i E Q_{ii}
               +E\left[X_f Z_f\sum_i v_i X_i Y_i\sum_j v_j Z_jY_j\right].
 \end{aligned}                                                       \tag{2}
$$
$g$ 允许有号。确实设 $\delta_X$ 在各点作
$\delta_X X_i=\phi_i Y_i,\ \delta_X Y_i=-\phi_i X_i$。
作用导数为 $\sum_j X_j(L_\phi Y)_j$。故
$$
            E[W_X(\phi,0)H]=-E[X_f\delta_X H].
$$
依次取 $H=Y_g,\ Z_f\sum_i v_i Z_iY_i,\ W_Z(\phi,0)$。最后一次产生
$\sum \phi_i^2 f_i r_i$ 和
$\sum k_{ij}(\phi_i-\phi_j)\phi_i E Q_{ij}$，后者按对称性取半和。这与[相邻切口的两次转动](../steep/crossing.md#两次局部旋转)所用分部积分相容，但保留了两根旋转轴各自的条件均值。

特别地，取 $v=0$，用全部线性 $Y_g$ 测 $\widehat W$，得
$$
 \boxed{\quad
    E\operatorname{tr}(D L_\phi S L_\phi^{\mathsf T})
       \ge -\tfrac12\sum_{ij}(\phi_i-\phi_j)^2
                \left[(G^{-1})_{ij} r_i r_j+k_{ij}E Q_{ij}\right].
       \quad}                                                       \tag{3}
$$
因为第一项的未展形式为
$(\phi r)^{\mathsf T}G^{-1}(\phi r)-\sum \phi_i^2 f_i r_i$。有限温度的球面律有满支撑，$G$ 可逆。没有为逆矩阵的非对角项假设符号。
