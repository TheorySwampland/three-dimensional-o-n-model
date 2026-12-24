# 三层乘积与高次谐波的体增压二阶系数

研究推导，待复核。采用[三份磁场的高斯尾](third.md)的三维最近邻铁磁 XY，固定 $0<\beta<\beta_c$，$\mu$ 为零场全格自由态。记 $G(x)=\mu(z_x\bar z_o)$，$K_q(x)=\mu(z_x^q\bar z_o^q)$。令
$$
              W_x=\operatorname{Re}(z_x^{(1)}z_x^{(2)}z_x^{(3)}),
                \qquad U^{(q)}_x=\cos(q\theta_x)
$$
分别是三份独立自旋的乘积实部和单份的第 $q$ 次余弦谐波。对这样的 $U$ 记
$$
        P_U(t)=\lim_{\Lambda}\frac1{|\Lambda|}
                    \log\mathbb E e^{t\sum_{\Lambda}U_x} .
$$
按普通立方体取极限，期望用对应的全格自由态或其直积。

## 结论

对每个固定整数 $q\ge3$ 有
$$
 \boxed{\quad
   P_W(t)=\frac{t^2}4\sum_x G(x)^3+o(t^2),\qquad
   P_{U^{(q)}}(t)=\frac{t^2}4\sum_x K_q(x)+o(t^2).
 \quad}                                                             \tag{1}
$$
两个式子都允许先取任意大的体积，最后才令 $t\to0$。特别是在假设的中间温带中，这给出了高次谐波的实际体响应。由凸性，两个函数的左右导数除以 $t$ 都趋于对应磁化率。单用有限窗的高斯极限一般不控制这个极限次序。

写 $\sigma_U^2=\sum_x\mathbb E U_oU_x$，因此 $W$ 的系数为 $\sigma_W^2/2$。三层独立给 $\mathbb E W_o W_x=G(x)^3/2$。对 $U^{(q)}$ 用旋转不变性及[逐次减荷 (9)](third.md#从乘积到谐波)，有 $\mathbb E U_o^{(q)} U_x^{(q)}=K_q(x)/2\lesssim_q G(x)^3$。由[轴向可和性](../../../ising-to-o-n/work/os/temperature.md#结论)及红外上界，$\sum G^3<\infty$。

## 固定周期的小项

下文也用固定周期、有界、连续的局部势的体增压，允许有限个复制。可沿边长为二次幂的立方体取极限，所用周期均为二次幂。极限存在并与自由盒或环面所得相同。确实对固定的势只须切开拼接处和边界上固定宽度的键及势项，取对数的误差为表面阶。给定外部角时相对自由盒亦只有表面阶的代价。

若在这样的增压中已有趋于零的局部势，再加 $t^2$ 倍的固定周期局部势 $D$，则增压变化是
$$
                         t^2\mathbb E_{\rm av} D+o(t^2).             \tag{2}
$$
这里 $\mathbb E_{\rm av}D$ 是原来零场态中按每点平均的势期望。确实零场每层的平移不变态唯一且为纯态，见[符号替换](../../../ising-to-o-n/work/continuity/resample.md)与[温度分类](../../input/README.md#哪些温度必须分清)。任何固定周期的零场 Gibbs 态按一周期平移平均后，各层边缘必为此平移不变态。由纯性，各个平移前的边缘仍为它，且不同层独立，因为给定其余各层后，一层的条件分布也是该层的 Gibbs 态。因此在趋零势的周期盒上沿周期取平移平均，任一热力学及小参数联合聚点都给出原直积态。按凸性在加项前后夹逼期望即得 (2)。要求势的周期及支撑在这一步固定，不随 $t$ 变大。

## 三层的粗尺度费用

取边长为二次幂的立方体 $\Lambda$，$V=|\Lambda|$。记 $P_r$ 为[分块仿射投影](third.md#分块仿射投影)，$r$ 为固定的二次幂。令
$$
      L_r=\sum_{x\in\Lambda}\operatorname{Re}
                  \prod_{j=1}^3(P_r z^{(j)})_x .
$$
则存在 $\epsilon_r\to0$，
$$
 \begin{aligned}
       \|L_r\|_2&\le \epsilon_r\sqrt V
                         &&(V\ge 2r^3),\\
       \limsup_{t\to0}\limsup_V
                \frac{\log\mathbb E e^{tL_r}}{t^2 V}
              &\le C\epsilon_r^2 .
 \end{aligned}                                                      \tag{3}
$$
具体地，对 $2\le p\le V/r^3$，取二进边长 $l\ge r$，使 $p\le V/l^3<8p$。把 $L_r$ 从 $r$ 到 $l$ 作[三份场的望远镜展开](third.md#三份独立场)。其中各个差项合计的 $p$ 阶范数至多
$$
                 C\sqrt{pV}\left(\sum_{s\ge r}d_s^{4/3}\right)^{1/2} ,
$$
求和取二进边长。确实在所引证明中用常数权 $V^{-1/2}$，各个 $s\le l$ 的格权不超过 $1/p$，故可直接使用 (6)、(8)。最后 $l$ 层保留[格子四次矩 (6)](third.md#分块仿射投影)。用一份分量在格 $B$ 的读数 $Z_B=\sqrt l\,\|P_B X\|_\infty$，该层积的实部取实虚分量展开后，每项的 $p$ 阶范数至多
$$
      C l^{3/2}(V/l^3)^{1/4}
           \left\|\sum_{B:\ r(B)=l} Z_B^4\right\|_p^{3/4}
                  \le C \sqrt{pV}\,d_l .
$$
于是 $\|L_r\|_p\le\epsilon_r\sqrt{pV}$。均值为零，把这个矩界代入偶数阶指数级数到 $V/r^3$ 阶，得 $\exp(C\epsilon_r^2 t^2 V)$ 的上界。更高阶用 $|L_r|\le C V$ 及阶乘，$|t|<c r^{-3}$ 时这些项的和随 $V$ 趋零。$L_r$ 关于零对称，故得 (3)。

## 固定细尺度的体增压

设 $S=\sum_\Lambda W_x$，考察 $S-L_r$。以下先固定 $r$，再用大得多的二进边长 $R$ 平铺 $\Lambda$。每个 $R$ 格在靠外的厚 $r$ 边条作墙，墙上及格内剩余区域都是完整 $r$ 格的并。分别把 $S-L_r$ 在墙及内区的和记为 $B_0,\sum_B F_B$，其中 $B$ 遍历 $R$ 格。

在任意指定的一批完整 $r$ 格 $E$ 上，差项都可写成固定个下列形式的和，
$$
                  \sum_{x\in E} ((I-P_r)X)_x
                                      (P_sY)_x(P_{s'}Z)_x ,        \tag{4}
$$
其中 $X,Y,Z$ 为三份独立场各取一个实分量，顺序可调，$s,s'\in\{1,r\}$。给定 $Y,Z$ 后第一份是实线性和，系数是把有界表投影到 $I-P_r$ 的像。由[高斯支配及投影界](third.md#一阶和零阶矩的消失)，其指数矩对数至多 $C_r t^2 |E|$。这里直接在格内减均值，用一次 Poincaré 的对偶就足以得到逆 Laplace 范数的平方至多 $C r^2$ 倍系数平方和。故
$$
              \log\mathbb E e^{t B_0}\le C_r t^2 V r/R,\qquad
              \|B_0\|_2\le C_r\sqrt{Vr/R}.                         \tag{5}
$$
同样适用于单独一个 $R$ 格的墙。

给定三层墙上及 $\Lambda$ 外全部自旋，记条件信息为 $\mathcal F$，各 $F_B$ 条件独立。令
$$
     H=\sum_B\mathbb E[F_B\mid\mathcal F],\qquad
     D=\sum_B\operatorname{Var}(F_B\mid\mathcal F).
$$
条件矩是固定宽度边界及本格的连续局部函数。每个内区至多问到本格的墙。按 $R$ 固定时的有界变量展开，
$$
        \log\mathbb E[e^{t\sum_B F_B}\mid\mathcal F]
                      =tH+\tfrac12 t^2D+O_R(|t|^3 V).
$$
对右边取指数再取期望、取体增压，由 (2)，其中 $D$ 项的二次系数恰为 $\mathbb E D/(2V)$，至多 $\mathbb E F_B^2/(2R^3)$。从 $R$ 格的 $S$ 减去 $L_r$ 和墙上差项即为 $F_B$，由 (3)、(5) 得
$$
                 R^{-3/2}\|F_B\|_2
                       \le \sigma_W+\epsilon_r+C_r\sqrt{r/R}.
$$
这里用 $W$ 的协方差非负，故原和的归一化二阶范数不超过 $\sigma_W$。

条件平均 $H$ 的增压二次系数在 $R\to\infty$ 时趋零。确实对 (4) 中三份分量各自取条件均值，就得到相应的 $H$ 项。记其为 $\widetilde X,\widetilde Y,\widetilde Z$，各自只依赖本层墙的自旋。固定其余两份，在第一份上用条件 Jensen 把 $\widetilde X$ 换回 $X$，再用 (4) 下面的高斯支配。因为 $P_s,P_{s'}$ 在上确界范数上一致有界，有
$$
          \log\mathbb E e^{tH}
             \le \frac1k\sum_{j=1}^k\log\mathbb E
                    \exp\left(C_r t^2
                       \sum_{x\text{ 在内区}}|\widetilde Y^{(j)}_x|^2
                           \right),
$$
其中 $k$ 为 (4) 所需项数，最后用 Hölder，$\widetilde Y^{(j)}$ 是第 $j$ 项的第二份分量。由 (2)，右边的单位体积二次系数至多为 $C_r$ 乘各层内点条件均值平方的平均。离墙足够远时，此条件均值的二阶范数至多是给定同心大盒外的条件均值的二阶范数，后者由纯性和反向鞅收敛趋零。其余固定宽度边条的体积分数随 $R\to\infty$ 趋零。这就证明了所需结论。

对 $\sum_B F_B$、$B_0$ 和 $L_r$ 的指数依次以权 $1-2a,a,a$ 用 Hölder，先送体积及 $t\to0$，再按顺序送 $R\to\infty$、$r\to\infty$ 和 $a\downarrow0$。由上述估计，
$$
                       \limsup_{t\to0} t^{-2}P_W(t)
                                      \le \sigma_W^2/2 .            \tag{6}
$$

## 一格至多一个标记

对任一所用的 $\Phi=W,U^{(q)}$，在 $r$ 格 $B$ 写 $F_B^\Phi=\sum_{x\in B}\Phi_x$。令
$$
        D_{\Phi,r}(t)=
             \lim_\Lambda V^{-1}
                       \log\mathbb E\prod_B (1+tF_B^\Phi),
                       \qquad |t|<1/(2r^3).
$$
此时各因子严格正。取对数展开，用 (2) 把二次局部修正传到原态，有
$$
       P_\Phi(t)=D_{\Phi,r}(t)+\frac{t^2}{2r^3}
                           \mathbb E(F_B^\Phi)^2+o_r(t^2).          \tag{7}
$$
两个乘积的期望均至少为一，因为每个存活的项需正负标签等数，且其系数非负。令 $r\to\infty$，(7) 给 (1) 的两条下界。结合 (6)，
$$
       \lim_{t\to0}t^{-2}D_{W,r}(t)
                   =\tfrac12\big(\sigma_W^2-r^{-3}\mathbb E(F_B^W)^2\big)
                     \longrightarrow0 \qquad(r\to\infty).
$$

最后在 $U^{(q)}$ 的乘积中按每个入选格子只取一个点，用[三层比较 (9)](third.md#从乘积到谐波)及 $c(A)\le1$。逐项得到
$$
                 0\le D_{U^{(q)},r}(t)\le D_{W,r}(C_q |t|)
$$
对固定 $r$ 和足够小的 $t$ 成立。再用 (7) 即得 (1)。这里比较常数只落在已趋于零的格间部分，没有损失原来二次系数。
