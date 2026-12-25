# 先分开两次访问的位置，再作条件角图的比较

**研究推导，待复核。** 对三维最近邻铁磁单位球面、任意固定有限整数 $N\ge3$、[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变态，先送热力学极限。[跨距下界](distant.md#结论)中的内端二荷条件可以由可积的平方放宽到指数严格小于二的纪录。证明不用 W。关键是按两个标记间距保留一份几何平均，即使二荷盒和主要来自很近的位置，同一条真实桥的两个时间也不必同时落在这些位置。

## 结论

沿用 $z=s^1+\mathrm i s^2$，$g_l=\langle z_0\bar z_{le_1}\rangle$，$b_l^2=\langle z_0^2\bar z_{le_1}^2\rangle$，$X_l=\sum_{Q_l}\langle z_0\bar z_x\rangle$。设 $r\le s$ 为充分大的二进半径，
$$
              b_l\le C_0(r/l)^\rho b_r \quad (1\le l\le r),
                 \qquad X_s\le C_1 s^3 g_s,\qquad 3/2<\rho<2 .
$$
对任一固定 $\eta>0$，
$$
        \boxed{\qquad b_s\gtrsim_\eta b_r(g_s/g_r)^{2+\eta} .\qquad} \tag{1}
$$
所用常数另可依赖 $C_0,C_1,\rho,N$ 和模型。对于 $N=3,4$，[逐项积的比较](../reconnect/product.md#任意两尺度的二荷下界)仍更强。

## 有限图上保留位置对

在[一色团簇比较](../reconnect/cluster.md#三个量用同一份团簇)的有限图和单位下，写
$$
 \begin{aligned}
      B_{ij}&=\langle X_i X_j Y_i Y_j\rangle
                             =\tfrac12\langle z_i^2\bar z_j^2\rangle,\\
      D_{ij}&=\langle X_i X_j Y_i Y_W Z_j Z_W\rangle
                             =\tfrac12\int T_iT_j\,d\mu_{WW},\\
      A&=\sum_i\lambda_i\langle X_f X_i Y_i Y_W\rangle .
 \end{aligned}
$$
这里 $X,Y,Z$ 是三根实轴乘 $\sqrt2$，$z=(Y+\mathrm i Z)/\sqrt2$，$\lambda,f,W$ 非负。第二个等式用于任意位置对，包括 $i=j$，由引文 (3) 对 $\lambda$ 极化得到。设 $V(W,W)>0$。则
$$
 \boxed{\quad
     A^2\lesssim V(f,f)\sum_{i,j}\lambda_i\lambda_j
                   \left(\sqrt{V(W,W)B_{ij}D_{ij}}+D_{ij}\right).
       \quad}                                                      \tag{2}
$$

给定各点 $|X|$ 及 $Y,Z$ 平面以外的其余轴绝对值。符号 $X$ 与平面角条件独立。以帽号表示角图，置
$$
       u_i=\widehat V(i,W),\qquad L=\widehat V(W,W),\qquad
       d_{ij}=\widehat{\langle Y_iY_W Z_j Z_W\rangle}
                        =\tfrac12\widehat{\langle z_i z_j\bar z_W^2\rangle}.
$$
等式由平面 $O(2)$ 不变性及两枚 $W$ 相同得到。在[双角比较 (2)](../reconnect/cluster.md#固定半径的两窗双角比较)中保留 $i,j$ 不和，对另两枚 $W$ 的位置用 Cauchy，得
$$
    (u_i u_j)^2\le
       2d_{ij}\widehat{\langle z_i\bar z_j |z_W|^2\rangle}
       \le 2 d_{ij}\big(\widehat V(i,j)L+u_i u_j\big).
$$
末步是[四标签比较](../../large-charge/labelexchange.md#三角不等式)，也可按两个配对分别读第一条桥，用角图删量单调性上控另一条。解二次不等式给
$$
              u_i u_j\le\sqrt{2 d_{ij}\widehat V(i,j)L}+2d_{ij}.
$$

在 Cauchy 中以 $h=(L+V(W,W))^{1/2}$ 改权，则
$$
       A^2\le\mathbb E[h X_f^2]\,
                   \mathbb E\left[h^{-1}\left(
                                      \sum_i\lambda_i X_i u_i\right)^2\right].
$$
第一项由实轴四阶矩上界至多 $\sqrt{6 V(W,W)}\,V(f,f)$。第二项展开平方后，$X_i X_j$ 可先换成非负的条件符号二点，再代入上面的比较。由 $h\ge\sqrt L$ 及 $h\ge\sqrt{V(W,W)}$，对含根号的一项再用一次 Cauchy 即得 (2)。这样不需要估计角图条件二点自身的高矩。

## 从外窗出发后在内盒的访问矩

用[内外磁窗](distant.md#内外磁窗)的 $\lambda,f,W$。即 $\lambda,f$ 分别为 $Q_r,Q_{C r}$ 上的均匀概率，$W$ 为 $3s e_1+Q_{\delta s}$ 的均匀概率除以 $\sqrt{g_s}$。以下只需 $s/r$ 大于某个固定常数。沿用该页的 (2)、(4) 及一访混合下界，有
$$
       V(W,W)\lesssim 1,\qquad V(f,f)\lesssim g_r,\qquad
       A\gtrsim b_r\sqrt{g_s},\qquad
       \int T(\lambda)\,d\mu_{WW}\lesssim b_s.                       \tag{3}
$$
此处还没有使用该页对二荷盒和的假设。

令 $\delta'=3-\rho$。对 $Q_r$ 内边长可比 $l$ 的任意子胞 $J$，$1\le l\le r$，$T_J=\sum_{i\in J}T_i$，固定充分大整数 $p$，有
$$
              \int T_J^p\,d\mu_{WW}
                            \lesssim_p [(l/r)^{\delta'}r^3 b_r]^p . \tag{4}
$$
以下先固定全部半径再送热力学极限。涉及高阶时间矩的上界可以取上极限。

证明 (4) 时，先在边长 $d\le C r$ 的胞中只读 $p$ 个间距至少 $d/H$ 的位置 $i_1,\ldots,i_p$，$H$ 为固定大整数。用[时间矩的配对](distant.md#一访与固定高矩)，在第一个实轴上取两端 $W$，放入 $p$ 个张量 $(s^1)^2-(s^2)^2$。全部指定标记落在开路上的项就给真实时间矩，其余项非负。每个张量再写成两个二荷的平均，按[分离多点界 (1)](../twoplane/envelope.md#分离多点)有
$$
       \int T_{i_1}\cdots T_{i_p}\,d\mu_{WW}
                    \lesssim_{p,H}[(r/d)^\rho b_r]^p .
$$
事实上，两普通腿离全部标记有 $s$ 级距离。普通腿位置 $x,y$ 的距离可截短到 $1\vee |x-y|_\infty$，普通腿的乘积只付 $g_{\lfloor(1\vee |x-y|_\infty)/4\rfloor}$，按两份 $W$ 平均至多 $C X_s/(s^3g_s)\lesssim 1$。其余每处的二荷包络上界正是 $C_H(r/d)^\rho b_r$。

在边长 $d$ 的胞中，按桥时间独立取 $p$ 个位置。若分离事件的概率不到一半，则某一对以至少 $1/[p(p-1)]$ 的概率接近到 $d/H$ 内。在下级 $H^3$ 枚子胞中有一枚含总时间的至少 $c_p$ 比例，$c_p$ 与 $H$ 无关。于是本胞的 $p$ 次矩至多是
$$
           C_{p,H}[(d/r)^{\delta'}r^3 b_r]^p
                  + C_p\sum_{\text{子胞}}\int T_{\text{子胞}}^p\,d\mu_{WW}.
$$
取 $p\delta'>3$ 再取 $H$ 使 $C_p H^{3-p\delta'}<1/2$，按[分格递推](../offdiagonal/separate.md#先处理固定桥数和纵场)得 (4)。底层 $d\asymp_H1$ 只用逐点总时间不超过一和 $r^\rho b_r\gtrsim b_1$。可用实数边长的半开胞并在格点上读数。

## 按距离合计

写 $E_l$ 为 $i,j\in Q_r$ 且 $l\le1\vee |i-j|_\infty<2l$ 的点对，$l$ 取二进，$l\le2r$。令 $t=l/r$，则
$$
           \sum_{E_l}\lambda_i\lambda_j B_{ij}
                        \lesssim t^{3-2\rho} b_r^2 .                 \tag{5}
$$
只用轴向上界及纪录。取至多 $C t^{-3}$ 个边长可比 $l$ 的胞覆盖 $Q_r$，每个 $i$ 的 $2l$ 邻域至多遇到常数个胞，取相交处时间的最大值为 $T_*^{(l)}$。由 (4) 得
$$
           \|T_*^{(l)}/r^3\|_{L^p(\mu_{WW})}
                             \lesssim_p b_r t^{3-\rho-3/p}.
$$
另一方面取 $\theta=(p-2)/(p-1)$，由 (3)、(4) 插值得
$$
           \|T(\lambda)\|_{L^{p/(p-1)}(\mu_{WW})}
                             \lesssim_p b_s^\theta b_r^{1-\theta}.
$$
因此
$$
          \sum_{E_l}\lambda_i\lambda_jD_{ij}
                \lesssim\int T(\lambda)\frac{T_*^{(l)}}{r^3}\,d\mu_{WW}
                \lesssim_p b_s^\theta b_r^{2-\theta}
                                    t^{3-\rho-3/p}.                 \tag{6}
$$

对 (2) 的根号项只在同一个 $E_l$ 内作 Cauchy，再合并 (5)、(6)。这里的幂为
$$
                    (6-3\rho-3/p)/2 ,
$$
在 $p$ 充分大时为正。故全部尺度的和由最大尺度的上界控制。用 $b_s\le b_r$ 也吸收 (2) 的末项，有
$$
            b_r^2g_s\lesssim A^2
                       \lesssim_p g_r b_r^2(b_s/b_r)^{\theta/2}.
$$
取 $p$ 使 $2/\theta\le 2+\eta$ 即得 (1)。
有界的 $s/r$ 直接用[宽纪录的固定倍率比较](../twoplane/envelope.md#二荷纪录处的普通轴值)。以上方法在 $\rho=2$ 时即使让固定阶 $p$ 很大也不能使所列幂为正。
