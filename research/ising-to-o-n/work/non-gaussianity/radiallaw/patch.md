# 缩窗同号对的逐腿界和真实镜面预测高矩

**研究推导，待复核。** 取[两头分别缩小](window.md)的三维最近邻、磁化率端点、W、固定有限 $N\ge3$、二进可积牛顿纪录 $r\ll s$，$sg_s/(rg_r)\to1$。只在这个匹配区间工作。以非负光滑紧支的质量一母窗及其格点对称像为
$p_r(x)=p(x/r)/(r^3\sqrt{g_r})$，记 $Z_u=z_{\tau_u p_r}$，$\tau_u$ 表平移。记号
$$
        D(d)=\sqrt{g_{r\vee d}/g_r},\qquad B(d)=b_{r\vee d}/b_r
                   \quad(1\le d\le s),\qquad
        \theta=D(s)^2,\quad \tau=B(s).
$$

## 结论

取固定 $n$ 个中心 $u_j\in Q_{Cs}$，每个中心用 $Z,\bar Z$ 中的一个作单标签或平方标签。记 $C(P)$ 为乘积的期望，$d_j$ 为最近其它中心的最大范数距离，下限一、上限 $s$，允许逐个再向下缩短。则
$$
    \boxed{\qquad
      0\le C(P)\lesssim_{n,C,p}
               \prod_{\text{单标签}}D(d_j)\prod_{\text{平方}} B(d_j).
           \qquad}                                                  \tag{1}
$$

取[整面预测](align.md)的 $M,D$ 矩阵记号，这里的矩阵 $D$ 与上面有自变量的函数区别。对任意固定 $1\le q<\infty$ 有
$$
         \boxed{\qquad
                 \limsup_s\big(\|M\|_q+\|D\|_q\big)<\infty .
                \qquad}                                             \tag{2}
$$
**不要求 $\tau/\theta$ 有正下界。** 特别在 $\tau/\theta\to\lambda>0$ 时，[强收敛 (1)](align.md#结论)中的 $\mathbf F_j$ 可直接换成真实 $M$，并将收敛加强到任意固定有限次范数。

## 各尺度的输入

由[两个端点的推论](bound.md#两个端点已足以保证中间尺度的条件)，$[r,s]$ 内任意二进尺度 $l$ 都是同一常数的可积二荷纪录，$l g_l/(r g_r)\to1$，且有共同的牛顿极限。轴向单调与固定倍数的换算给
$$
           D(d)^2\asymp\frac r{r+d},\qquad
           \frac{B(d)}{B(s)}
                         \lesssim \left(\frac s{r+d}\right)^\rho ,
                        \qquad 1<\rho<3/2 .                         \tag{3}
$$
$D(d), B(d)$ 各自在固定比例下可比。

单标签之间的 $V(u,v)=\langle Z_u\bar Z_v\rangle$ 在 $|u-v|_\infty\asymp d\gg r$ 时 $\asymp D(d)^2$，且两根同号标签作为一块时
$$
           \langle Z_u^2\bar Z_v^2\rangle\asymp B(d)^2 .
$$
第一式由普通二点，第二式用[两头小窗 (1)](window.md#结论)在 $d$ 附近的二进尺度即可。对 $d=O(r)$ 只用普通上界，此时两种权都有正下界。故在镜距为 $l$、支撑半径远小于 $l$ 时，单标签反射范数至多 $C D(l)$，平方标签至多 $C B(l)$。多种允许的窗形按有限种取常数。

## 辅助偶极

使用[多点逐腿权](../../large-charge/tensorhardy.md#从标签交换到逐腿权)。验明该递推所需输入。固定 $L$ 充分大，常数依赖 $n$。取 $\kappa>0$ 充分小，若 $d_i\ge C_\kappa r$，选 $l_i=\lfloor\kappa d_i\rfloor$，$v_i=u_i+l_i e_1$，在 $v_i$ 也放同形平移窗。令 $D_i=C D(d_i)$，普通两点的固定上界常数吸收入 $C$。则
$$
          A_i=V(u_i,v_i)\asymp D(l_i)^2\ge L D_i^2,\qquad
                       B'_i=B(l_i)\lesssim_\kappa B(d_i).
$$
递推中的短中心 $d_i<C_\kappa r$ 直接用常数权拆成两个普通标签。任意两中心之间，包括辅助点，二点至多 $D_iD_j$。只在两长中心之间需要小量 $L^{-1}\sqrt{A_iA_j}$。是故[多个偶极的分母 (10)](../../large-charge/tensorhardy.md#多个辅助偶极的分母)的上下界直接成立，每个偶极都是两枚窗标签。该证明仅用普通配对、两种二点界和冻结后的四标签不等式。

对一枚长平方标签连同两枚距该中心至少 $l_i$ 的普通标签 $u,v$，有
$$
        \langle Z_{u_i}^2\bar Z_u\bar Z_v\rangle
           \lesssim B'_i D(|u-u_i|_\infty)D(|v-u_i|_\infty).
                                                                    \tag{4}
$$
此处函数自变量超过 $s$ 时按 $s$ 截断。若 $u,v$ 各有同一符号坐标占自身距离的固定正比例，在该坐标上用离 $u_i$ 为 $l_i$ 的充分小固定比例的坐标镜面。平方标签用前述反射范数，两个同号标签的反射平方用普通配对，所有腿必须跨面。其它方位在 $u_i$ 的 $l_i$ 壳上插入有界个过渡窗，使相邻对各有同号主坐标。相邻两轴方向可插一个同时具备这两个坐标的过渡窗，相反两轴经任一垂轴绕行。过渡窗与 $u_i$ 的二点 $\asymp A_i$。用[一访矩阵三点式 (3)](../traceaxis/active.md#换端时的两项)逐次连接，或按[一平方两普通 (8)](../../large-charge/tensorhardy.md#一个双荷与两个普通端)除以两份普通上界的平方根再相加，得到 (4)。

对两处长平方标签各带一枚反号辅助腿时，
$$
 \langle Z_{u_i}^2\bar Z_{v_i}\bar Z_{u_j}^2 Z_{v_j}\rangle
                     \lesssim B'_i B'_j \sqrt{A_i A_j}.
$$
这是[辅助三腿的反射 (9)](../../large-charge/tensorhardy.md#反射一对带辅助腿的双荷)，在每个中心距 $2l_i$ 处作反射，分母为本中心到自己镜像的普通窗二点 $\asymp A_i$。六点不等式的右侧用 (4) 及镜像平方标签的二点即可。

以上全部输入对窗标签合法，因每枚标签是非负线性代入，重合的标签可逐个编号并按需冻结。故[逐腿权递推](../../large-charge/tensorhardy.md#从标签交换到逐腿权)给未带辅助腿的长平方标签费用 $B'_iD_i/\sqrt{A_i}\lesssim_\kappa B(d_i)$，长单标签付 $D_i$，短中心的固定费用可按 (3) 放回。于是得到 (1)。

## 用高阶消矩核预测

对 $1\le h\le s$ 及 $\psi$ 支在 $Q_h$，$|\psi|\le C h^{-3}$，(1) 给任意固定 $q<\infty$ 下
$$
  \left\|\sum_u\psi(u)\,\frac{Z_u^2}{\tau}\right\|_q
      +\left\|\sum_u\psi(u)\,\frac{Z_u}{\sqrt\theta}\right\|_q
                        \lesssim_q (s/h)^\rho .                    \tag{5}
$$
取不小于 $q$ 的偶数次，按[最近距离图的求和](../../large-charge/tensorhardy.md#求和与预测)，每个中心付 $(s/h)^\rho$ 后，所余最近邻核 $(h/(1+|u-v|_\infty))^\rho$ 的平方按归一体积求和有界。仅因 $2\rho<3$，树叶和二圈均可求和，中心重复也允许。旋转复平面和取实线性组合，可将这两个读数换成 $D,M$ 对应的未投影局部读数。

固定消矩阶 $m\ge1$，$h\le s/(100m)$ 二进。取 $Q_h$ 上均匀平移算子 $A_h$，置 $T_h=I-(I-A_h)^m$。其中无单独的恒等项，卷积核支撑在 $Q_{mh}$，绝对值至多 $C_m h^{-3}$。以下 $Y$ 表 $D$ 或 $M$，$T_hY$ 表将各局部读数先平移再投影至**同一张**镜面。于是
$$
         \|T_hY\|_{2q}\lesssim_{m,q}(s/h)^\rho,\qquad
         \|Y-T_hY\|_2\lesssim_m(h/s)^m .                            \tag{6}
$$
前项由 (5) 与条件 Jensen。说明后项，在距起窗约 $s/4$ 的同向镜面，起窗按本页单位除后的反射范数有界。余下 $3s/4$ 的传播，在[空带的联合谱](../../continuity/prediction.md#跨空带的微分)上给乘子 $e^{-(3s/4+O(1))E}$，任一 $|u|_\infty\le h$ 的平移给 $e^{u_1 E+\mathrm i p\cdot u_\perp}$。故
$$
   |1-e^{u_1 E+\mathrm i p\cdot u_\perp}|
           \lesssim h E\, e^{h E}
$$
由谱锥 $|p|_\infty\lesssim E$ 即得。连取 $m$ 次差，乘回传播，算子范数至多 $C_m(h/s)^m$。整面反射范数就是该镜面上的预测二阶范数，得到 (6)。

取 $q>2$，在二次和 $2q$ 次之间插值，记 $\delta=1/(q-1)$。由 (6)
$$
        \|T_hY-T_{2h}Y\|_q
                \lesssim_{m,q}(h/s)^{m\delta-\rho(1-\delta)} .
$$
在 $h=1$ 时用 $Y-T_1Y$ 也成立，因为 (1) 给未平滑时的粗界 $O_q(s^\rho)$。取 $m$ 使指数严格为正，沿二进 $h$ 求和，最粗一项直接用 (6)。这就证明 (2)。

上述谱论证在全格反射内积上作。需要同时读取有限偶周期的两张真实镜面时，每个固定尺度、消矩阶、阶次和卷积半径只有有限多项反射平方，可先使有限图的每项任意接近全格值，再用条件 Jensen 及同一插值。无需有限周期满足同样的无穷体积谱尾。
