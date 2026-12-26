# 每个小胞至多两处的横向矩

**研究推导，待复核。** 三维最近邻零场单位球面、偶周期磁化率端点、固定有限 $N\ge4$、W、可积二荷纪录及主窗极点磁场，先热力学后格距。用[三腿谱估计](spectral.md#结论)的格盒、剂量及参考测度 $\omega_i=R^{-3}$，横向同一平面中任取普通腿与二荷，按 $1/\sqrt g,1/b$ 归一。

## 结论

取内支盒中有限个紧集，两两距离有固定正下界。每个标记只在其指定的紧集上取位置，每个紧集最多分配两枚标记，允许实际格点相同。则[标记的乘积矩](radius.md#结论)满足
$$
       \boxed{\qquad
          \mathcal M_R
              \quad\text{在这些位置上关于 }\omega^{\otimes r}
                            \text{ 一致可积} .
             \qquad}                                               \tag{1}
$$
这里 $r$ 为固定标记数，格距极限取在所有紧集的选择之后。不删除点或点对。本页使用[分离处的横向界](../harmonic/paint.md)，不同紧集的点间只须以下低阶量一致有界。

## 二点费用

用[平移单腿](shift.md#只平移两处各一根腿)中的记号，写
$$
 v_{ij}=1+V_{ij}(t)/g,\quad u_{ij}=1+B_{j|i}(t)/(\sqrt g\,b),
 \quad l_{ij}=1+l_{ij}(t)/b^2,\quad k_{ij}=K_{ij}(t)/b^2 .
$$
$u_{ij}$ 第一指标为二荷位置。对任何两个不同标号，置
$$
       T_{ij}=v_{ij}^2+v_{ij}(u_{ij}+u_{ji})
                    +u_{ij}u_{ji}+v_{ij}l_{ij}+k_{ij}.
$$
则 $T_{ij}$ 一致可积。确实 $v^2$ 用[横向磁二点](../harmonic/strong.md#两次正分解)，$u_{ij}u_{ji}$ 和 $k$ 用[转置乘积](spectral.md#排除转置乘积和二荷的集中)，$vl$ 用[带权误差 (10)](../harmonic/energy.md#两次访问的带权误差)。交叉项 $vu$ 由 $v^2$ 一致可积、$u^2$ 有界于一次范数及 Cauchy 控制，最后一项输入用[逐列界 (6)](spectral.md#三腿核分成两项)。

写
$$
     a_i=V_{if}(t),\quad D_{ij}(t)=\tfrac12\langle z_i z_j\bar z_f^2\rangle_t,
       \qquad S_{ij}=1-D_{ij}(t)/(a_i a_j).
$$
有 $a_i\asymp\sqrt g$，由[同号交错](trace.md#主窗上的应用)。此外
$$
                   0\le t^2 a_i a_j S_{ij}\le2V_{ij}(t).            \tag{2}
$$
确实中间项恰是横向二点减纵向协方差，见[三根空轴中的两臂亏损](../largefield/separate.md#三根空轴中的两臂亏损)。二者相加逐项非负，因为除以二就是将场转到第一轴后[两组荷源的异组混合对数导数](../continuation/decay/one.md#两种荷源独立变化)。此处两组分别对第 $i,j$ 点微分，异组符号的证明仍成立，用反演后的实稳定 Rayleigh 式即可。

## 同胞一对可以自行补足分母

对同一紧集被分配了两枚标记的情形，称为一组 $\{i,j\}$，给两个位置相同的数 $h_i=h_j=v_{ij}$。单个标记自成一组，取 $h_i=1$。给每个位置一个实参数 $c_i$，用[虚边界多项式](factor.md#每个位置保留相邻的两种腿数)的
$$
        q_i=z_i+c_i^2\bar z_i+2\mathrm i c_i s_i^3,\qquad
        y=\bar z_f,\qquad \Delta_{ij}=(c_i-c_j)^2 .
$$
在一对满足 $S_{ij}>1/2$ 时，按既定次序让 $c_i,c_j$ 分别在 $[1,2]/\sqrt{h_i}$ 和 $[-2,-1]/\sqrt{h_j}$ 中取值。由 (2)，此时 $h_i=h_j\gtrsim t^2$。其余位置让 $c_i$ 在 $[-\kappa,\kappa]/\sqrt{h_i}$ 中取值，$0<\kappa\le1$。

可固定 $\kappa$ 足够小，使对所有充分大的 $R$、所有上述选择及任意标号子集 $H$，存在 $0\le d\le |H|$ 使
$$
        \left\langle y^d\prod_{i\in H}q_i\right\rangle_t
                                \ge c\,g^{|H|/2}.                    \tag{3}
$$
只须证这些量分别除以 $d!\,g^{|H|/2}$ 后的和有统一正底。这正是[相邻多仿式](factor.md#每个位置保留相邻的两种腿数)的 $R_{\mathbf1_H}(-1)$，只用普通标签。

若不成立，取 $\kappa\to0,\ R\to\infty$ 的违例，固定 $H$ 和各组类型。所有普通标签子表的多项式系数均有界。确实对同组两处 $\Delta_{ij}v_{ij}\le16$，不同组磁二点在 $g$ 单位下一致有界，且 $\langle q_i y\rangle_t=a_i$，故可[与空表交换](../largefield/bound.md#只用主窗作辅助腿)逐次抽出普通配对。取所有多项式的共同系数极限。跨组 $\Delta_{ij}\to0$，由 (2) 也有 $S_{ij}\to0$。因此跨组的两枚单腿多项式极限恰为两个单点极限的乘积。用[最小不同表](factor.md#最小不同表)的跨组论证，全部子表的极限按组分解。此处每个位置只取零腿或一腿，多仿式的常数项为一，故对每个 $s>0$ 都可用 Rayleigh 式，最后延拓到 $s=-1$。无需在这个负值点主张稳定性。

单个位置在 $s=-1$ 时为 $a_i/\sqrt g\gtrsim1$。同组的两处给
$$
          \big(D_{ij}(t)+\Delta_{ij} V_{ij}(t)\big)/g .
$$
若 $S_{ij}\le1/2$，第一项已有正底。否则第二项有正底，因为 $\Delta_{ij}\ge4/v_{ij}$ 且 $v_{ij}\gtrsim t^2$。故乘积也有正底，矛盾。这证明 (3)。

## 每组只付一次二点费用

对每个两位置组给出 $d_i,d_j\ge1$，使
$$
 \begin{aligned}
     d_i&\ge u_{ij}/v_{ij},\qquad d_j\ge u_{ji}/v_{ij},\\
     d_i d_j&\ge\max\{l_{ij}/v_{ij}, k_{ij}/v_{ij}^2\},\qquad
           h_i h_j d_i d_j\le T_{ij}.
 \end{aligned}                                                       \tag{4}
$$
先各取单独下界和一的最大值，再将乘积增至所需大小即可。单个标记取 $d_i=1$。由于组间 $v,u,l,k$ 一致有界，而组内 $\Delta_{ij}\le16/v_{ij}$，对所有不同标号有
$$
     \Delta_{ij}v_{ij}\lesssim1,\qquad
     \Delta_{ij}u_{ij}\lesssim d_i,\qquad
     \Delta_{ij}l_{ij}+\Delta_{ij}^2 k_{ij}\lesssim d_i d_j .
$$
于是对 $q_i$ 付 $\sqrt g$，$q_i^2$ 付 $b d_i$，$y$ 付一，任一子表加固定数目的 $y$ 腿后，其矩都由这些价格之积乘固定常数控制。

具体沿用[冻结每个二荷一腿](../largefield/bound.md#只用主窗作辅助腿)的归纳，但当前二荷位置集合 $H$ 的辅助表按 (3) 选取 $y$ 的数目。普通标签按与空表交换处理。一处二荷时，辅助表仍为 $q_i y$，因为只有一枚 $y$ 才能给正值。所需 $q_i^2 y q_j$ 和 $q_i^2 y^2$ 分别用三腿费用及 $b_i(t)\lesssim b$。两处二荷时，唯一不降阶的交换是两根余腿同时转入辅助表。若辅助表有两枚 $y$，用 $\langle q_i^2 q_j^2 y^2\rangle_t=4\Delta_{ij}l_{ij}(t)$。若没有 $y$，则用 $\langle q_i^2 q_j^2\rangle_t=\Delta_{ij}^2 K_{ij}(t)$。上述价格均足够。三处以上两张输出表的二荷数均下降。每步在两表冻结每个二荷的一根共同腿后，该处的三根腿始终分为单腿和双腿，故价格恰好相乘，除去 (3) 的费用即得所称界。

在上面指定的区间内独立均匀取 $c_i$。同[分配角参数](radius.md#分配角参数)，每个配对的每条边有
$$
          \mathbb E\log \Delta_{ij}
                      \ge -C_\kappa-\tfrac12\log(h_i h_j).
$$
由 Jensen 及指定配对非负，恢复原平面标签每个位置至多多付 $C_\kappa h_i$。由 (4) 得
$$
                 \mathcal M_R\le C\prod_{\{i,j\}\text{ 两位置组}}T_{ij} .
$$
各因子的变量不交，因此乘积一致可积，证明 (1)。常数可依赖固定的胞间距，后续在格距极限后使用[分离核界](radius.md#结论)去掉该依赖。
