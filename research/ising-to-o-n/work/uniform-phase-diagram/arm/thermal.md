# 全分量数的正场键能方差与零场热导数

取有界度数的有限简单图，非零普通边强 $J_e$ 在正紧区间内，单位球面自旋 $s_i$，$2\le N<\infty$。各点同轴实场 $h_i X_i$，$0<h\le h_i\le1$。写 $C_{ij}=s_i\cdot s_j$，$m_i=\mu X_i$。以下为研究证明，待复核。

## 结论

对任意有符号边权，
$$
       \boxed{\qquad
           \operatorname{Var}_\mu\sum_{e} b_e C_e
                       \le C h^{-2/3}\sum_e b_e^2 .
          \qquad}                                                    \tag{1}
$$
常数只依赖分量数、度数及边强范围。特别在三维最近邻齐次模型，令 $p(\beta,h)$ 为每点体压强，$e_\beta(h)=\partial_\beta p(\beta,h)$，$M_\beta(h)=\partial_h p(\beta,h)$ 在零场指右导数。则在所有正紧逆温范围内一致有
$$
 \boxed{\begin{aligned}
     |e_\beta(h)-e_\beta(0)|
                         &\le C h^{1/6}\sqrt{M_\beta(h)},\\
     |e_{\beta'}(0)-e_\beta(0)|
                         &\le C|\beta'-\beta|^{1/5},\\
     |\sqrt{M_{\beta'}(h)}-\sqrt{M_\beta(h)}|
                         &\le C h^{-5/6}|\beta'-\beta|,
                                      \qquad 0<h\le1 .
 \end{aligned}}                                                      \tag{2}
$$
这使零场体压强在逆温度上全局地具有局部 $C^{1,1/5}$ 正则性，有序开集内部仍可用[更强的局部界](../ordered/temperature.md)。这里不假定零场磁化随逆温度单调。

## 一　一般半径的平方公式

沿用[圆周径向证明](radial.md)，先取一组匹配 $I$。将新增变量换成 $N$ 维标准高斯，仍以 $x_i=|G_i|^2/2$ 记录。直接场从各自原值减去 $c a_i h$，因 $h_i\ge h$ 仍非负。记 $\lambda=N/2$。实际新增点先验变为 $x_i^{\lambda-1}e^{-x_i}/\Gamma(\lambda)$ 乘单位球面均匀概率。给定 $x$，用第一、第二坐标构成复数，均指带半径的读数。$m_i$ 在下文表示条件均值，$M_{ij}$ 为两复坐标之积的条件均值，$D=mm^{\mathsf T}-M$。由[球面上对角下界 (1)](lift.md#结论)，径向证明中的 (2) 原样成立。

为验证分部公式，设 $H=c h e_X+a_i(s_{u_i}+s_{v_i})$，$H_+=H_1+\mathrm i H_2$。对 $R=\sqrt{2x}$ 固定其余自旋，在新点积分，次数 $q=0,1,2$ 给出
$$
 I_q(x,H)=\int R^q(s_1+\mathrm i s_2)^q e^{RH\cdot s}\,d\sigma(s)
       =\sum_{n\ge0}
            \frac{x^{q+n} H_+^q (|H|^2/2)^n}{n!(\lambda)_{q+n}} .
$$
这里 $(\lambda)_k$ 是升阶乘。零次用球面矩，其余用 $\partial_{H_1}+\mathrm i\partial_{H_2}$，两次作用时导数不会落在 $H_+$ 上。因而
$$
      \partial_x\left[x^{\lambda-1}I_q(x,H)\right]
            =x^{\lambda-1} H_+ I_{q-1}(x,H)\qquad (q=1,2).
$$
所以[两次分部及平方 (3)–(5)](radial.md#二长度变量的两次分部)不变。像稠密性用每处一个 $\mathbb R^N$ 坐标提升，提升的 Lebesgue 密度与 $p(x)/\prod_i x_i^{\lambda-1}$ 成正比。径向算子仍是 $-p^{-1}\sum_i\partial_i(p m_i\partial_i)$，因为径向体积恰补回该因子。系数 $m_i/(2x_i)$ 在紧集光滑严格正，同一截断证明适用。

## 二　两个条件矩

仍去掉新增点 $i$ 及其两条边，置 $b_*=\langle H_+\rangle_-,\ d_*=\langle H_+^2\rangle_-$。给定头两轴外的投影后，$|H|^2=H_+\overline{H_+}+\sum_{j\ge3}H_j^2$ 关于头两轴圆周角有非负 Fourier 系数。$H_+^q$ 也如此。故每一项的余角均值非负。由[同点谐波下界](lift.md#结论)于两个原端点及 $ch$ 项，
$$
                    d_*\ge c'\max\{h b_*,b_*^4\}.
$$
同[径向证明第三节](radial.md#三一维积分)，归一化常数仍为 $\langle e^{|H|^2/2}\rangle_-$。二次谐波保留首项，一次谐波仍用反射耦合，因为 $\operatorname{Re}(H_+)|H|^{2n}$ 在 $ch=0$ 时对第一坐标反号为奇，且 $|H|$ 有界。由此
$$
       p_i M_{ii}\ge c' e^{-x}x^{\lambda+1}d_*,
       \qquad
       p_i m_i\le C e^{-x+C\sqrt x}x^\lambda b_* .
$$
一维能量的权换成 $e^{-x}x^{\lambda+1}$，对 $w$ 的点态估计中 $x^{-1/2}$ 换成 $x^{-\lambda/2}$，仍可积。于是同文 (8) 及新增点长度之和的方差界保持。最后给定原自旋的 $x_i$ 均值只将常数一改为 $N/2$。原图纵向协方差的绝对值逐项由[横向核](../../continuity/real-wick.md#被标记的一条路)支配，后者非负且与各点场强相乘后行和为 $m_i\le1$。所以线性项的方差估计也成立，按匹配求和即得 (1)。

## 三　温度方向

在偶周期立方体上记每点压强为 $p_L$，纵磁化为 $M_L$。由 (1) 和纵横比较，
$$
      0\le\partial_\beta^2 p_L\le C h^{-2/3},\qquad
      0\le\partial_h M_L\le M_L/h,\qquad
      |\partial_\beta M_L|\le C h^{-5/6}\sqrt{M_L} .
$$
第三式是两种导数作协方差 Cauchy。对 $\partial_h\partial_\beta p_L$ 从零积到 $h$ 时，$M_L$ 可换成上端的值。对 $\partial_\beta\sqrt{M_L}$ 在两个温度间积分用第三式。最后以同一正场比较两温度的键能，取 $h=|\beta'-\beta|^{6/5}$，如[两分量的证明](../ordering/circle.md#一沿场积分)，即得 (2)。上述步骤均可先在有限周期图上积分再送体极限，因为[态分类](../../continuity/sphere.md)确定各处的每点键能，正场还确定每点纵磁化。

特别在 $m_\beta=0$ 处若用 $M_\beta(h)\le C h^\alpha$，则由 (2) 选 $h=|\beta'-\beta|^{6/(5+3\alpha)}$，
$$
                  m_{\beta'}\le C|\beta'-\beta|^{6\alpha/(5+3\alpha)} .
                                                                        \tag{3}
$$
这里 $\alpha$ 可取[圆周指数](../ordering/circle.md)或[更高分量指数](../ordering/power.md)，两温度的次序任意。
