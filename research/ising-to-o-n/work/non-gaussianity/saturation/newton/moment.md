# 留下一枚二荷的积和式及报告密度

**研究推导，待复核。** 使用[仿射磁源](affine.md)中 $R_i,I_i,Y$ 的记号。报告只看一个实横色，下文将它写为 $Y_i$。给定全部横色所定义的 $R_i,I_i$ 不变。本页对 $N\ge3$ 无须 W。

## 算一枚二荷时保留三点

任一有限零场铁磁球面图，写
$z=(X+\mathrm iY)/\sqrt2$，
$G_{jk}=\langle z_j\bar z_k\rangle$，
$A^i_{jk}=\tfrac12\langle z_i^2\bar z_j\bar z_k\rangle
                  =\langle X_i Y_i X_j Y_k\rangle$。
$A^i$ 逐项非负，且至多有一个正特征值，由[一访矩阵 (1)](../../traceaxis/active.md#一访的矩阵)。于是对 $n\ge2$ 有
$$
  0\le
   \left\langle z_i^2\prod_{j=3}^n z_{x_j}\prod_{j=1}^n\bar z_{y_j}\right\rangle
     \le \frac{n^n}{n!}\,[v_1\cdots v_n]\,
        A^i(y(v),y(v))\prod_{j=3}^n G(x_j,y(v)),
        \qquad y(v)=\sum_{a=1}^n v_a\delta_{y_a}.
                                                                    \tag{1}
$$
所有标签允许重合，$[\ ]$ 取系数。特别地不把 $A^i$ 放大为两个 $G$ 的积。

事实上用[同平面积和式](../../discovery/charge.md#带重数的两端)的同一单侧 Rayleigh 论证，把两枚 $z_i$ 首先一起微分，其余每枚正腿再逐次取进来。对固定 $v>0$，
$$
       \frac1{n!}\left\langle z_i^2\prod_{j=3}^n z_{x_j}
                                            \bar z_{y(v)}^n\right\rangle
        \le A^i(y(v),y(v))\prod_{j=3}^n G(x_j,y(v)).
$$
右端仍是齐次实稳定多项式或恒零。确实其二次因子若非零，在严格正的虚部 $u$ 上 $A^i(u,u)>0$，此处已把变量拉回到标签。若 $A^i(v+\mathrm i u,v+\mathrm i u)=0$，则 $A^i(v,u)=0$ 且 $A^i(v,v)=A^i(u,u)>0$，与至多一个正方向矛盾。故可用所引文的[逐次取一次项](../../discovery/charge.md#取出每个变量的一次系数)，得 (1)。

## 一只盒上的范数

取三维周期磁化率端点，$b_R,g_R,X_R$ 按[二荷纪录](../../twoplane/regular.md)。假设对某固定 $1<\rho<3/2$ 有 $b_r\lesssim(R/r)^\rho b_R$，$1\le r\le R$。令 $D$ 为边长 $\asymp R$ 的盒，$n_D=|D|$，$b=b_R$，$g=g_R$，$X=X_R\asymp n_D g$。取非负磁窗 $f$ 支于固定倍大盒，$f_i\lesssim1/(n_D\sqrt g)$，使每个 $i\in D$ 都有
$$
         \mathbb E R_i=G_{if}\asymp\sqrt g,\qquad
                 \mathbb E I_i=A^i(f,f)\asymp b .
$$

以下要求 $f$ 的支撑到 $D$ 距离 $\gtrsim R$。例如用[固定倍率壳 (2)](../../twoplane/regular.md#结论)的内半径比例 $\epsilon$，取 $D$ 在原点附近、直径小于 $\epsilon R/4$，让 $f$ 在所有 $i\in D$ 平移过去的壳上都是 $1/(n_D\sqrt g)$，再在略大但仍分离的壳内光滑收尾。所需 $\mathbb E I_i$ 下界正是该壳平均，上界用同文 (3)，普通量也有相应上下界。

按 $D$ 内计数测度取向量二范数、矩阵 Hilbert–Schmidt 范数，均记为 $\|\cdot\|_2$。有
$$
 \begin{aligned}
      \|G_{DD}\|_2&\lesssim X,&
      \|G_{iD}\|_2&\lesssim\sqrt{gX},&
      \|G_{fD}\|_2&\lesssim\sqrt X,\\
      \|A^i_{DD}\|_2&\lesssim bX,&
      \|A^i_{fD}\|_2&\lesssim b\sqrt X,&
      A^i(f,f)&\lesssim b .
 \end{aligned}                                                       \tag{2}
$$
第一行用[普通盒和增长 (3)](../../twoplane/budget.md#包络和磁化率)，即 $X_r/X_R\lesssim (r/R)^{3-\rho}$，按壳求和。对第二行中间一项，令 $s=1\vee |j-i|_\infty$，用[一远一近的两腿 (3)](../../twoplane/regular.md#结论)给
$A^i(f,j)\lesssim \sqrt g\,b(R/s)^\rho$。确实该处包络用任意固定 $3/2<\rho'<3$，有 $B(s)\lesssim b(R/s)^\rho$。按壳求平方和即可。再由非负矩阵 $A^i$ 至多一个正方向，
$$
    \|A^i_{DD}\|_2\le\sqrt2\,\lambda_{\max}(A^i_{DD}),\qquad
               A^i\preceq \frac{(A^i f)(A^i f)^\top}{A^i(f,f)} .
$$
首式用迹非负，次式在 $A^i(f,\cdot)$ 的核上作正交分解。代入中间一项和 $A^i(f,f)$ 的下界即得 (2)。所有这些界都可在固定 $R$ 取足够大周期图上使用。它们只需要有限多个低阶矩的逼近。

## 含一条普通桥的高阶系数

记 $Y^{\otimes k}$ 为 $D$ 上有序 $k$ 个横色读数的乘积张量，$k=0$ 时为一。则
$$
 \boxed{\begin{aligned}
   \|\mathbb E[R_i Y^{\otimes k}]\|_2
                  &\le C^{k+1}\sqrt{k!}\ \sqrt g\,X^{k/2},\\
   \|\mathbb E[I_i Y^{\otimes k}]\|_2
                  &\le C^{k+1}\sqrt{k!}\ b\,X^{k/2},\\
   \|\mathbb E[R_iY_i Y^{\otimes k}]\|_2
                  &\le C^{k+1}\sqrt{k!}\ b\,X^{k/2}.
 \end{aligned}}                                                       \tag{3}
$$
第一、二行只需偶数阶，第三行只需奇数阶。为证第二行，先将
$X_i X_f Z_i Z_f$ 中的 $Z$ 两腿都换成 $Y$。这逐项只增加非负贡献，因为原先这两根 $Z$ 只能互配。现在第二、三行都含 $X_iY_i$，等于 $(z_i^2-\bar z_i^2)/(2\mathrm i)$。把余下腿逐一写成 $z,\bar z$ 的线性组合，系数绝对值至多一。对配平的词用 (1)，第一行用[无二荷积和式](../../discovery/charge.md#带重数的两端)。于是普通腿两两用 $G$，第二、三行还各有恰好两腿被同一枚 $A^i$ 接走。第一行的 $i$ 是单根普通腿。

每个报告位置标签只出现一次，故每种配对的张量范数是各因子范数的乘积。普通腿的每枚报告标签按 (2) 付 $\sqrt X$，每枚 $f$ 付常数，第一行的根付 $\sqrt g$。第二、三行的 $A^i$ 额外付 $b$。具体地第三行若 $A^i$ 直接接 $f$ 和一枚报告则付 $b\sqrt X$。若接两枚报告则付 $bX$，另有 $f$ 接一枚报告。这两种均给所述幂次。所有颜色选择、配对及 (1) 的常数总共至多 $C^{k+1}\sqrt{k!}$，因为普通标签不超过 $k+2$ 枚。第二行合并同色时多出的 $Y_i$ 已计入 $X_iY_i$。这就证明 (3)。

## 相对独立噪声的低剂量密度

记 $L_F(t)$ 是带读数 $F$ 的报告密度，参考系是独立标准正态 $W$，
$$
        L_F(t,W)=\mathbb E\left[
               F\exp\!\left(\sqrt t\,W\cdot Y-t|Y|^2/2\right)\right].
$$
因此真实报告 $O(t)/\sqrt t$ 的密度是 $L_1$，$\widehat F=L_F/L_1$。对任意固定 $p\ge2$，取 $tX\le c_p$ 充分小。在标准正态范数下，写 $r_i^0=\mathbb E R_i$、$I_i^0=\mathbb E I_i$，则
$$
 \begin{aligned}
   \left\|\frac{L_{R_i}}{r_i^0}-1\right\|_p+
   \left\|\frac{L_{I_i}}{I_i^0}-1\right\|_p&\lesssim_p tX,\\
   \left\|\frac{r_i^0}{L_{R_i}}\right\|_p+
   \left\|\frac{I_i^0}{L_{I_i}}\right\|_p&\lesssim_p 1,\\
   \left\|L_{R_iY_i}-
            \sqrt t\sum_j \mathbb E[R_iY_iY_j] W_j\right\|_p
                                  &\lesssim_p b\,(tX)^{3/2}.
 \end{aligned}                                                        \tag{4}
$$
另外对任意实向量 $a$，
$$
          \|L_{R_i\, (a\cdot Y)}\|_p
               \lesssim_p \sqrt{gX}\,\|a\|_2\,\sqrt{tX}.            \tag{5}
$$
确实第 $k$ 个实 Hermite 层的范数平方是
$t^k\|\mathbb E[F Y^{\otimes k}]\|_2^2/k!$，由指数生成函数直接得到。超收缩到 $p$ 次范数只多 $(p-1)^{k/2}$。用 (3) 按奇偶求和得 (4) 第一、三行，(5) 用第一行矩界多一枚标签与 $a$ 缩并。真空 $L_1$ 满足同样的低剂量范数界，由不带根的普通积和式。最后，正密度在剂量从 $t_*$ 减至 $t$ 时经过相关系数 $\sqrt{t/t_*}$ 的高斯噪声算子。先在小固定 $t_* X$ 用 (4) 第一行的二阶估计给出归一密度平方根的一阶范数下界，再用[反向超收缩](../../transport/density.md#把分母从匹配高斯换成真报告)，即得第二行。
