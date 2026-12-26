# 至少四个分量时每枚圈的局部密度都等于一

**研究推导，待复核。** 取[局部密度上界](bound.md)的条件，三维最近邻零场单位球面、偶周期磁化率端点、W 和可积二荷纪录。要求固定有限 $N\ge4$，磁核 $G$ 为任意正 Yukawa 混合。用正交轴 $X,Y,Z,W$，局部二荷仍读 $Y,Z$ 平面。

## 结论

对单位球内任意非负光滑概率密度 $\eta$，取
$$
              S_r=\int \eta_r(y)G(y)\,dy,\qquad
              F_{\gamma,r}(x)=\frac{1}{2\alpha S_r}
                                    \int\eta_r(y-x)L_\gamma(dy).
$$
则在每个固定紧盒的[同圈取点测度](read.md#两份局部读数) $\lambda_*$ 下，沿[内侧合格半径](read.md#两份局部读数)有
$$
                \boxed{\qquad
                      F_{\gamma,r}\rightharpoonup1
                             \quad\text{在 }L^2(\lambda_*) .
                        \qquad}                                     \tag{1}
$$
因此[按密度选择的场](tensor.md#结论)对于任一共同弱聚点和有界 Borel 选择都满足 $D^\psi_M=\psi(1)D_M$。这不主张原始单个半径的强收敛。

先设 $\eta$ 支在 $x_1>a>0$。从任一趋零的合格半径列取一份共同弱聚点 $F$，按[单侧小窗](bound.md#单侧小窗与磁核)的方式再选 $r_i$，写
$$
          k_x^{[m]}(y)=\frac1m\sum_{i=m+1}^{2m}
                             \frac{\eta_{r_i}(y-x)}{2\alpha S_{r_i}} .
$$
这次取
$$
         T=I-N e_W e_W^\top,\qquad A_m(x)=D_T(k_x^{[m]}).
$$
它和正势时的矩阵不同，但 $Y,Z$ 两个对角系数仍为一。给定无色表并把按同圈取点的那枚圈固定为 $Y$ 色，$A_m(x)\to F_\gamma(x)$ 于二阶范数。同一选列可用于两种矩阵，因为[未选圈的弱收敛](read.md#按标记取点)只用独立中心化系数。在未取点的原律下 $A_m(x)\to0$ 于二阶范数。

## 真实负势

固定 $\lambda>0$，取足够大的 $m$。在格点上按 $\exp(-\lambda A_m(x))$ 倾斜。用[分层真实指数 (1)](layer.md#结论)，[反向势的判别式 (2)](reverse.md#结论)对 $v=\lambda k_x^{[m]}$ 可用。对 $y_1\le x_1-\delta$、$\delta>0$，真点 $x,y$ 位于小窗以下，故
$$
              K_v(x,y)\le 4\alpha^2 H_m(x,y)^2,\qquad
              H_m=G-\alpha G\sqrt v(I+\alpha\sqrt v G\sqrt v)^{-1}
                                                              \sqrt v G .
$$
配分 $Z_m=\mathbb E e^{-\lambda A_m(x)}\to1$，而在上述紧集上
$$
                          H_m(x,y)\to e^{-\lambda/2}G(x-y).
$$
确实在两端给定的[参考桥计算](bound.md#单侧小窗与磁核)中，$L(k_x^{[m]})$ 在二阶范数下趋于 $1/2$，衰减只需使用有界连续函数 $\exp(-\lambda L)$，也可按同一幂级数计算。

取光滑非负窗 $u,w$，对 $x\in\operatorname{supp}u,\ y\in\operatorname{supp}w$ 有 $y_1\le x_1-\delta$。给定 $Y,Z$ 平面之外的全部真实坐标，$A_m(x)$ 不使用该平面的角，且 $D(x)\bar D(y)$ 的角平均非负。按[同圈取点的真实指数比较 (6)](bound.md#用同圈取点读指数)，只是指数符号相反，得到
$$
      \frac4N\,\mathbb E\sum_\gamma L_\gamma(w)
           \int u(x)\widehat{\mathbb E}
                   \min(M,e^{-\lambda A_m(x)})L_\gamma(dx)
           \le 4\alpha^2\iint u(x)w(y) Z_m H_m(x,y)^2\,dx\,dy .
$$
帽号在所取圈上固定 $Y$ 色。这里 $\mathcal C$ 和补偿纵场均已在反向判别式中撤去。先送 $m\to\infty$，再送 $M\to\infty$，得
$$
         \frac4N\,\mathbb E\sum_\gamma L_\gamma(w)
                    L_\gamma(u\, e^{-\lambda F_\gamma})
                \le 4\alpha^2 e^{-\lambda}(u,w)_{G^2}.
$$
可取任意正整数 $\lambda$，故
$$
           \mathbb E\sum_\gamma
                       L_\gamma(w)L_\gamma(u\,\mathbf1_{\{F_\gamma<1\}})=0.
                                                                    \tag{2}
$$

## 只需另一点在后方

由[同圈二点的绝对连续性](../coloring/limit.md#无色表与独立染色)，给定任意一座紧盒 $K_*$，几乎处处每个 $L_\gamma|_{K_*}$ 向第一坐标的投影无原子。事实上各投影原子质量平方对所有圈的总和，期望就是该二点测度中 $x_1=y_1$ 的质量。对无原子的有限正测度，几乎每个点的严格下方都有正质量。故 (2) 用可数窗穷竭 $y_1<x_1$ 即得 $F\ge1$ 于 $\lambda_*$ 几乎处处。合并[正势的上界 (1)](bound.md#结论)，有 $F=1$。任一弱聚点都如此，故得单侧版本的 (1)。

六个带号方向都可用，按[母窗分割](bound.md#撤去母窗的支撑限制)给一般 $\eta$ 的结论。保留部分的归一比例和趋于一，因为剔除内小球的 $S_r$ 比例也是 $O(\epsilon^{3-\sigma})$。有界选择的结论由[圈表公式](tensor.md#结论)及颜色转动得到。

## 对余核的限制

若有某列合格半径满足[余方差判据 (1)](split.md#判据)，则 (1) 排除该文的零类，所以 $E=0$。特别地
$$
              \boxed{\quad K_0(r)=O(r^{-2})\quad\Longrightarrow\quad
                               E=0,\qquad K=2\alpha^2G^2 .
                      \quad}                                       \tag{3}
$$
更一般地，对该判据所用的 $V_r=(\eta_r,\eta_r)_{K_0}$，若 $E\ne0$，则在合格小半径上必须有 $V_r\gtrsim G(r)/r$。单靠 (1) 仍未排除局部密度一的圈中有额外的二点质量。三分量时，给定一根轴只余一个平面，反向判别式的转动需要的第三根未给定轴还不可用。
