# 从平面平方半径按点选出圈的局部密度

**研究推导，待复核。** 取三维最近邻零场球面，固定有限 $N\ge3$。在[偶周期磁化率端点](../../continuity/endpoint.md)先取偶周期热力学极限，按 W 及可积二荷纪录取[独立余张量](../frequency/residual.md#等式)和[连续无色圈表](../coloring/limit.md)的共同子列。这里把[牛顿核下的密度选择](../nullcone/projection.md)换成任意正 Yukawa 混合，另给一个直接用局部半径、保持非负的格点实现。它允许在给定平面半径后的角图上做选择。

## 两份局部读数

固定第一、二色平面，记
$$
 T=\operatorname{diag}(1,1,-2/(N-2),\ldots,-2/(N-2)),\qquad
 D=D_{11-22}+\mathrm i D_{12+21},\qquad
 P=(X_1+\mathrm i X_2)/\sqrt2.
$$
则格点 $D=z^2/b_R,\ P=z/\sqrt{g_R}$，$z=s^1+\mathrm i s^2$。格点 $D_T$ 是 $(N|z|^2-2)/((N-2)b_R)$。取非负光滑径向概率密度 $\eta$，支在单位球内，令 $\eta_r(x)=r^{-3}\eta(x/r)$。记
$$
 \begin{aligned}
 S_r&=\int \eta_r(x)G(x)\,dx,\qquad k_r=\eta_r/(2\alpha S_r),\\
 A_r(x)&=(k_r*D_T)(x),\qquad F_{\gamma,r}(x)=(k_r*L_\gamma)(x).
 \end{aligned}                                                       \tag{1}
$$
格点用同一固定窗，空间积分改用 $R^{-3}$ 倍计数。只在格距极限后送 $r\to0$。对于任一紧盒 $K_*$，记
$$
      d\lambda_*=\mathbb P(d\omega)\sum_\gamma
               L_\gamma(K_*)\mathbf1_{K_*}(x)L_\gamma(dx)\,\delta_\gamma ,
$$
$\omega$ 只包含无色圈的占用表。取嵌套穷竭盒即可。

因 $G(x)\le C|x|^{-\rho}$ 于单位球，$\rho<3/2$，固定 $\rho<\sigma<3/2$，可取任意小的 $r$ 满足
$$
           G(l)\le (r/l)^\sigma G(r)\qquad (0<l\le r),              \tag{2}
$$
只须在趋于零的一系列闭区间 $[0,s]$ 上取 $l^\sigma G(l)$ 的最大值点，零处延拓为零。下文只用这类半径。于是 $S_r\asymp G(r)$，且 $G(r)\to\infty$。

## 结论

取 $F_{\gamma,r}$ 在各 $L^2(\lambda_*)$ 中的任一共同弱聚点 $F_\gamma(x)$。这样的聚点存在，非负。可取同一批趋零半径上的有限凸组合 $A_j=\sum_r d_{jr} A_r$，使下列结论成立。给颜色 $\xi_\gamma$ 独立均匀，按[对角染色](../coloring/limit.md#无色表与独立染色)实现 $D_T$。在按 $\lambda_*$ 取点时，将选中圈 $\gamma$ 的颜色固定为第一色，其余圈保持独立均匀。则
$$
            \boxed{\qquad A_j(x)\longrightarrow F_\gamma(x)
                      \quad\text{在该有限测度的二阶范数下}.\qquad}    \tag{3}
$$
其中第一色换成第二色不变。该式不要求有任一半径上的逐圈收敛。

对有界连续实函数 $\psi$ 及光滑紧支实窗 $v$，作格点读数
$$
               D_{\psi,j}(v)=R^{-3}
                 \sum_i v(i/R)\psi(A_j(i/R))\,D(i).
$$
在连续极限的二阶范数中，$j\to\infty$ 时有极限 $D_\psi(v)$，且
$$
  \boxed{\begin{aligned}
     \Re D_\psi(v)
        &=\sum_\gamma
           (\mathbf1_{\xi_\gamma=1}-\mathbf1_{\xi_\gamma=2})
                                   L_\gamma(v\,\psi(F_\gamma)),\\
     \mathbb E D_\psi(v)\overline{D_\varphi(w)}
        &=\frac4N\,\mathbb E\sum_\gamma
                L_\gamma(v\,\psi(F_\gamma))L_\gamma(w\,\varphi(F_\gamma)).
   \end{aligned}}                                                    \tag{4}
$$
$\psi\ge0$ 时，格点每处乘的都是**给定平面半径后确定的非负数**。读取 $A_j(x)$ 只需 $x$ 周围半径趋零的一座小球。[磁腿下的同一选择](arm.md)将保留这些非负数不变。

## 一圈和两圈的估计

有 $\int F_{\gamma,r}^p\,d\lambda_*\le C_*^{p+1}p!$，所有固定正整数 $p$ 及 (2) 的半径均可用。这是[单圈的局部时间 (4)](../nullcone/tree.md#局部时间与柱内时间)，因
$\int_{|x|\le r}G(x)\,dx\asymp r^3 G(r)$。故可取共同弱聚点。再记
$$
        B_{\gamma\ell}=
               \int_{K_*} F_{\ell,r}(x)\,L_\gamma(dx).
$$
则
$$
     \mathbb E\sum_{\gamma\ne\ell} B_{\gamma\ell}^2=o(1),\qquad
     \int\sum_{\ell\ne\gamma} F_{\ell,r}(x)^2\,d\lambda_*\le C_* .
                                                                    \tag{5}
$$
只需在两枚不同圈各标两点。给它们的位置依次编号 $x,y$ 和 $x',y'$。该测度的密度至多
$$
             C G(|x-y|/3)^2 G(|x'-y'|/3)^2.
$$
事实上[电阻界 (1)](../nullcone/tree.md#逐表的树和)中，四点完全图上任一对 $x,y$ 间的有效电阻至少为 $c/G(|x-y|/3)$。只用长度严格小于 $|x-y|/3$ 的边时，至多三条边的简单路不能从 $x$ 到达 $y$，用 $x$ 所在分量作割即可。给定各圈两处的循环次序直接用两条平行边，故有上述密度界。固定阶传递到积分按[无色圈表的标记矩](../coloring/limit.md#给定颜色)，不另加对角项。

对 (5) 第二式，先在紧盒积掉 $y$，$G^2$ 局部可积。再对 $x',y'$ 各乘一份 $k_r$ 平移，按 (2) 缩放，近距离核的平方指数 $2\sigma<3$，故有界。第一式中 $x',y'$ 分别离 $x,y$ 最多为 $r$。在 $|x-y|\le4r$ 部分，用 (2) 把四个位置一起缩放，$G(Cr)\le G(r)$ 于 $C\ge1$，代价为 $C_* r^3G(r)^2$。在 $t=|x-y|>4r$ 部分，两核分别用 $G(t/6)$ 控制。因 $sG(s)$ 不增，当 $t\ge6r$ 时 $G(t/6)\le6r G(r)/t$，余下区间用 (2)。故代价至多
$$
        \frac{C_*}{G(r)^2}\int_{4r}^\infty G(t/6)^4t^2\,dt
                                      \le C_* r^3 G(r)^2\to0 .
$$

## 按标记取点

在 (3) 的取点测度中，$A_r(x)$ 等于
$$
                F_{\gamma,r}(x)+\sum_{\ell\ne\gamma}
                                  T_{\xi_\ell\xi_\ell}F_{\ell,r}(x).
$$
第二项由 (5) 在二阶范数中有界，并且弱趋零。先取只读无色资料和前 $l$ 枚颜色的有界测试，独立中心化消去所有其余编号。对每个固定 $\ell$，
$$
     \int \mathbf1_{\ell\ne\gamma} F_{\ell,r}(x)\,d\lambda_*
       =\mathbb E\sum_{\gamma\ne\ell} L_\gamma(K_*) B_{\gamma\ell}
       \le \left(\mathbb E\sum_\gamma L_\gamma(K_*)^2\right)^{1/2}
             \left(\mathbb E\sum_{\gamma\ne\ell} B_{\gamma\ell}^2\right)^{1/2}
          \to0 .
$$
再用稠密性即可。因此 $A_r(x)$ 在这些二阶空间里有同一弱极限 $F_\gamma(x)$。在弱收敛列的各尾部取确定性有限凸组合，依次使前 $j$ 座盒的二阶误差均小于 $1/j$，得 (3)。

未作取点时也有 $A_j(x)\to0$ 于 $\mathbb P\times dx|_{K_*}$ 的二阶范数，如果把这一要求一同收入凸组合。确实 $A_r(x)$ 的二阶范数有界，用 $K\le4\alpha^2G^2$ 及 (2) 即知。不同半径 $s$ 固定、$r\to0$ 时，二者的内积因 $1/S_r$ 而趋零，固定平滑的核在紧集有界。故在它们自身张成的闭子空间中弱趋零，也就在整个空间中弱趋零。

## 实际平面半径的正权

固定 $j$ 时，$A_j$ 在紧盒上作为连续函数与其它格点窗联合收敛。平滑核及各固定阶导数只用有限个固定尺度，按[平滑张量的矩](../polar/uniform.md#平滑张量的矩)及平移可控其高阶 Sobolev 范数。故可先用有限个定点值和确定性的光滑分割逼近 $\psi(A_j)$，上确界误差在概率下趋零且一致有界。

将这一误差乘 $vD$ 再作积分时，二阶误差也趋零。事实上给定平方半径，条件角图中 $z_i^2\bar z_k^2$ 的均值非负，按每条边的 Fourier 级数即知。因此条件二阶误差至多为上确界误差的平方乘 $D(|v|)$ 的条件二阶矩，后者的二阶范数由无条件四阶矩控制。换成光滑正包络也可。于是固定 $j$ 的读数可在极限的二阶空间中定义，读实部时只用对角染色耦合中的 $D_{11-22},D_T$。

给定无色表以及每圈是否属于第一、二色，属于者的两个颜色仍独立均匀。$D_T$ 只用是否属于这一份资料。故读数的实部正是
$$
         \sum_\gamma
           (\mathbf1_{\xi_\gamma=1}-\mathbf1_{\xi_\gamma=2})
                  L_\gamma(v\,\psi(A_j)).
$$
先对有限个定点值的平滑分割使用，再按条件二阶范数放开，误差由上确界误差及 $\sum_\gamma L_\gamma(K_*)^2$ 控制。与 (4) 首行之差的二阶矩至多为
$$
       \frac2N\|v\|_\infty^2
           \int \widehat{\mathbb E}\,
               |\psi(A_j(x))-\psi(F_\gamma(x))|^2\,d\lambda_* ,
$$
帽号按 (3) 的取点颜色平均。当 $j\to\infty$ 时该式趋零。旋转平面 $45$ 度交换实部与虚部并保留同一 $A_j$，故虚部也有极限。由这一旋转和反射，复协方差是实部的两倍，给出 (4) 末行。

同一论证允许用可数多个母窗或弱聚点的联合向量。每个有限表按 (4) 估计，再由各 $\lambda_*$ 上连续函数的二阶稠密性可用有界 Borel 选择，若选择非负，逼近函数也可保持非负和同一上界。后续需要跟踪特定取值时，可在作逼近的有限测度上另加对应点的原子。
