# 按一条桥偏置后低剂量横向报告的精确极限

**研究推导，待复核。** 在[一次截断](window.md)下另取 W 和[磁链子列](../../tensor/apply.md#结论)。$D$ 取固定实心宏观盒在格点上的放大，$f$ 来自固定光滑非负宏观窗 $f_{\rm mac}$，按 $f_i=f_{\rm mac}(i/R)/(R^3\sqrt g)$。保留 $D$ 到磁窗的正空带。以下用 $C=G_{DD}$ 记**格点**普通二点，用 $\mathcal G$ 记极限核在宏观盒上的积分算子，$X_*=R^3g\asymp X$。$G_{if}$、$r_i^0$ 表示同一量。$Y_i$ 仍是只读的一个实横色，$q=b/g$。不要求 $q$ 有正下界。令
$$
              S(t)=C(I+t C)^{-1},\qquad
                 y^{\rm lin}=S(t)O(t).
$$

## 结论

对某个固定的充分小 $u_*>0$，在 $t=u/X_*$，$0<u\le u_*$ 时，
$$
 \boxed{\quad
     \mathbb E\frac{|\widehat{R_i Y_i}
          -\alpha q\,\widehat R_i\, y_i^{\rm lin}|^2}{\widehat I_i}
              =o(b),\qquad
      \frac{B_D(t)}{b}\ \longrightarrow\
        \frac{\alpha}{|D_{\rm mac}|}
           \operatorname{tr}\!\left(u\mathcal G^2(I+u\mathcal G)^{-1}\right).
       \quad}                                                       \tag{1}
$$
首式一致于 $i\in D$。第二式的 $|D_{\rm mac}|$ 是宏观体积，$B_D(t)$ 定义见[截断积分](window.md)。只需 $G^2$ 在有界区可积，不涉及纯张量余核的取值。下节先给一个带报告密度的较强版本。

## 固定阶系数的二阶收敛

置 $p_i=(G_{\rm lim}*f_{\rm mac})(i/R)$，它在 $D$ 上有正下界。按[磁链 (2)](../../tensor/apply.md#结论)，一致于 $i\in D$ 有
$$
        r_i^0/\sqrt g=p_i+o(1),\qquad
                      I_i^0/b=\alpha p_i^2+o(1).
$$
令 $Z\sim\mathcal N(0,C)$，其指标为 $D$ 的格点。对任意固定整数 $k\ge0$ 有
$$
 \begin{aligned}
  \left\|\mathbb E\big[(R_i/r_i^0)Y^{\otimes k}\big]
                             -\mathbb E Z^{\otimes k}\right\|_2
       +\left\|\mathbb E\big[(I_i/I_i^0)Y^{\otimes k}\big]
                             -\mathbb E Z^{\otimes k}\right\|_2
                   &=o(X_*^{k/2}),\\
  \left\|\mathbb E[R_iY_iY^{\otimes k}]
                 -\alpha q r_i^0\,\mathbb E[Z_i Z^{\otimes k}]\right\|_2
                   &=o(b X_*^{k/2}).
 \end{aligned}                                                      \tag{2}
$$
范数对 $k$ 个自由的位置取计数测度。第二行只在奇数 $k$ 有内容，不能直接对 $Z_i$ 取格点二阶范数代替其与其它标签的配对。

确实，在所有端点分离时，$R_i$ 那一对磁腿必须互配。$I_i$ 插入 $X_i Z_i^{\rm spin}X_f Z_f^{\rm spin}$，其中 $Z^{\rm spin}$ 指未观测的另一真实颜色，根的两条异色腿只能各接到 $f$。$R_iY_i$ 插入一枚换色二荷和一根 $X_f$，后者必须接到该根，二荷的另一条腿接一枚 $Y$。这些正是分离点公式给出的全部项。用的是[分离核解析图](../../tensor/domain.md)上固定构形及其小扰动的收敛。同一个单独无迹张量和任意普通磁腿均在该论证覆盖之内。特别一枚换色标签为 $X_iY_i/b$，和两根定标磁腿的三点常数是 $\alpha$。

说明从分离点到 (2) 的去对角。先把 $f$ 腿也作为自由位置，除去每根普通腿的 $\sqrt g$ 和每枚二荷的 $b$，在固定倍大盒上用格距体积测度取二阶范数。按[保留一枚二荷的积和式 (1)](moment.md#算一枚二荷时保留三点)和该文 (3) 的实色合并，逐项只需控制普通核 $G_{jk}/g$、单根 $G_{ij}/g$ 及一枚 $A^i_{jk}/(bg)$。每项的各个自由标签只在其中一个因子出现。前两者有 $C(\max(R^{-1},|j-k|/R))^{-\rho}$ 型界。第三种核可按两步处理。

* 当 $j,k$ 都距 $i$ 至少 $\epsilon R$，该核一致有界，由[分离根的三点 (3)](../../twoplane/regular.md#结论)，不需要 $j,k$ 相隔。若只有 $k$ 距 $i$ 至少 $\epsilon R$，则有 $C_\epsilon(\max(R^{-1},|j-i|/R))^{-\rho}$ 上界。
* 同时落在距 $i$ 至多 $\epsilon R$ 时，用[一访矩阵的范数](moment.md#一只盒上的范数)，在这个小盒上取子矩阵。以分离大窗 $f$ 测试正方向，$A^i f$ 在小盒上的计数二范数平方至多 $C b^2 X_*\epsilon^{3-2\rho}$。故该子矩阵的 Hilbert–Schmidt 范数至多 $C b X_*\epsilon^{3-2\rho}$。换回定标单位和体积测度后是 $C\epsilon^{3-2\rho}$。

这给各因子平方的一致可积性，乘积因自由标签不交也一致可积。先固定小盒后缩去其余对角即可。$f$ 腿最终用 Cauchy 收缩回去。由此得 (2)，允许取移动的 $i/R$。同样有
$\|H\|_2=o(X_*)$，因为 $H_{ab}=\operatorname{Cov}(V,Y_aY_b)/2$ 的分离核定标后为零。

## 整只盒的高斯报告

用[参考噪声密度](moment.md#相对独立噪声的低剂量密度)的 $L$ 及标准高斯 $W$。令 $L_{\rm G}$ 为将报告信号换成 $Z$ 的密度，$O=\sqrt t\,W$。在参考噪声下，
$$
     \frac{L_{R_i}}{r_i^0},\quad
     \frac{L_{I_i}}{I_i^0},\quad L_1
                   = L_{\rm G}+o_{L^p}(1),\qquad
     L_{R_iY_i}=\alpha q r_i^0 L_{\rm G}(S(t)O)_i+o_{L^p}(b).
                                                                    \tag{3}
$$
左边前三项各满足所写估计。这里及下文只需要有限个充分大的 $p$，预先用其中最大者选择 $u_*$。确实分别用 (2) 的各固定阶和[系数上界 (3)](moment.md#含一条普通桥的高阶系数)的几何尾。高斯的各阶系数直接用配对以及 $\|C_{i\cdot}\|_2\lesssim\sqrt{gX_*}$。第二式中高斯报告的分子等于其密度乘高斯回归，正是所写的线性算子。$L_{\rm G}$ 的正、负有限阶矩也有界，使用同样的超收缩和反向超收缩即可。

从 (3) 除以相应分母，使用[负矩控制 (4)](moment.md#相对独立噪声的低剂量密度)。得到对真实报告，在所需固定范数下有
$$
    r_i/r_i^0=1+o(1),\quad \iota_i/I_i^0=1+o(1),\qquad
                y_i^i=\alpha q\,y_i^{\rm lin}+o(q\sqrt g).
                                                                    \tag{4}
$$
还对任意确定行 $a$ 一致有
$$
      \|a\cdot(y^i-y^{\rm lin})\|_{4}
                               \le o(\sqrt{X_*})\|a\|_2 .            \tag{5}
$$
为证 (5)，在 (2) 首式的 $k+1$ 阶把一枚标签与 $a$ 缩并，误差至多 $o(\sqrt{X_*} X_*^{k/2})\|a\|_2$，再用 (3) 同样的积分与除法。(5) 本身不足以得到 (4) 最后一项。将 (4) 代回得到 (1) 首式，并且
$$
   B_D(t)=\frac{\alpha b}{g n_D}
             \sum_{i\in D}\mathbb E|y_i^{\rm lin}|^2+o(b).
$$
真实报告和高斯报告的协方差完全相同，故右侧求和等于
$\operatorname{tr}(t C^2(I+t C)^{-1})$。格距体积嵌入下 $C/X_*$ 在 Hilbert–Schmidt 范数趋于 $\mathcal G$，由 $\rho<3/2$ 和分离二点即可。平方在迹范数收敛，正半定预解一致有界，得 (1) 次式。
