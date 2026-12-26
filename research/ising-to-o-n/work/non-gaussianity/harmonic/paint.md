# 随机染色给出的单桥四次矩与分离点增量

**研究推导，待复核。** 在[极点场内区的设定](point.md#结论)下，固定有限 $N\ge4$，三维最近邻铁磁单位球面，在偶周期磁化率端点 $\beta_*$ 先取周期热力学极限。取 W、可积二荷纪录 $b_r\lesssim b_R(R/r)^\rho$，$1<\rho<3/2$，正主磁窗 $f$，$g=g_R,\ b=b_R$。初图的 $M=\sqrt2 s_f^4$ 方差为一，$\tau^2=1-\langle M^4\rangle_0/3$，$t>0$，$t^2\tau$ 在固定正紧区间。使用相应的充分大偶周期逼近。$\mu^t$ 是一条 $f\to f$ 指定普通桥的未归一测度，带场只在余表保留。

## 结论

沿用[横向核记号](../duplicate/shift.md#只平移两处各一根腿)，$z=s^1+\mathrm i s^2$，$B_{i|j}(t)=\langle z_i z_f\bar z_j^2\rangle_t/2$，$l_{ij}(t)$ 为同一桥在 $i,j$ 的双访。对任意固定内支紧盒 $I\Subset D$ 和 $c>0$，有
$$
  \boxed{\begin{aligned}
     \sup_{\substack{i,j\in RI\\ |i-j|_\infty\ge cR}}\bigg(
            \frac{|B_{i|j}(t)-B_{i|j}(0)|}{\sqrt g\,b}
             +\frac{|l_{ij}(t)-l_{ij}(0)|}{b^2}
             +\frac{|W_{ij}(t)-b_i(0)b_j(0)|}{b^2}
                              \bigg)&\lesssim t^{-a},\\
     \sup_{\substack{i,j\in RI\\ |i-j|_\infty\ge cR}}
          \left(\frac{V_{ij}(t)}g+\frac{B_{i|j}(t)}{\sqrt g\,b}
             +\frac{l_{ij}(t)+K_{ij}(t)}{b^2}\right)&\lesssim_c1
  \end{aligned}}                                                       \tag{1}
$$
某个 $a>0$。这里 $W_{ij}$ 是两条指定桥各一访，$b_i$ 是一条桥的一访。第一行的距离门槛可降至 $R t^{-\delta_0}$，其中 $\delta_0>0$ 充分小。下文给出该范围的距离权。关键是对任意确定的 $0\le v_i\le R^{-3}/b$，支在主窗格盒中，写 $S=\sum_i v_i T_i$ 为桥的实际时间和，则
$$
        \boxed{\qquad
                \int S^4\,d\mu^t\lesssim (1+\log t)^2 .
             \qquad}                                                \tag{2}
$$
下面的估计在上述剂量范围一致。若用固定倍大盒的支撑，(2) 的证明还需要该盒上横向二荷二阶矩有界。

## 对桥颜色概率求一次系数

用带 $\sqrt2$ 的实色 $X,Y,Z$，$X$ 为场轴，写
$$
     Q=\tfrac12\sum_i v_i(Y_i^2-Z_i^2),\qquad
      L=\sum_i v_i X_i(Y_i-Z_i)/\sqrt2 .
$$
沿 $tX_f$ 施场。按[主窗盒的积分界 (3)](energy.md#结论)，$\langle Q^2\rangle_t\lesssim1$。且有一致的
$$
                        \langle e^{c|L|/t}\rangle_t\lesssim1          \tag{3}
$$
对某个 $c>0$。这是[小剂量的双向指数矩](energy.md#用较小的实剂量补高矩)用于 $X,(Y-Z)/\sqrt2$ 构成的平面。取外尺度 $R$，$m_R\asymp1$，用两枚相反小角的差。引文中的盒指标可换为本页 $v$，零场小指数矩按非负荷展开由盒指标上控，所需固定阶磁混合矩只用 Hölder 和同一上界，一访的均值误差也只需盒指标的零场双访。

令 $0\le r\le1$，将磁源转到 $t(\sqrt{1-r}\,X+\sqrt{r/2}\,Y+\sqrt{r/2}\,Z)_f$。在这份场下测量 $Q$。从两方面计算其四次矩。

* 以 $(Y+Z)/\sqrt2$ 和 $X$ 张成的平面作旋转，$(Y-Z)/\sqrt2$ 不动。回到原来的场，读数变成 $\sqrt{1-r}\,Q+\sqrt r\,L$。
* 展开全部旧场桥，记其未染色律为 $\mathcal B(t^2/2)$。每条桥独立以 $1-r,r/2,r/2$ 三种概率分给 $X,Y,Z$ 三根轴，因为每对同色端点的磁系数给该方向余弦的平方。给定旧桥，余表上再抽一次零场自旋，用实际半径定义 $Q_*$。由[同一普通链的染色 (2)](../traceaxis/color.md#一份公共的底层测度)及[逐轴分块](../larger/divide.md#一访趋零时二荷的方向不变)，带场读数等分布于
$$
                       Q_*+\sum_\gamma \epsilon_\gamma S_\gamma ,
$$
其中 $S_\gamma$ 为该条旧桥的 $S$，$\epsilon_\gamma$ 分别为 $0,1,-1$。这些号独立于余表上抽取的自旋。确实每根轴的物理平方振幅恢复时正好加回分给该轴的桥时间。

两式的奇项因对称而消失。比较四次矩的 $r$ 一次系数，有有限图恒等式
$$
     2\langle Q^4\rangle_t
       +\mathbb E\sum_\gamma S_\gamma^4
       +6\mathbb E\bigg[ Q_*^2\sum_\gamma S_\gamma^2\bigg]
                      =6\langle Q^2 L^2\rangle_t .                  \tag{4}
$$
在第二种计算中，两条不同的桥各带二次幂时系数是 $r^2$。只有同一桥的四次幂留在一次系数。可先对每个旧桥数计算后求和，各项可积，因为每点总时间不超过一。在场展开中指定任一条桥即得
$$
                  \mathbb E\sum_\gamma S_\gamma^4
                                      =(t^2/2)\int S^4\,d\mu^t ,
$$
同[指定桥求和](../largefield/star.md#总量的上界)。

在 $|L|\le C t(1+\log t)$ 时，(4) 右边至多 $C't^2(1+\log t)^2$。其余部分用 $6Q^2 L^2\le Q^4+9 L^4$。取 $C$ 充分大，由 (3) 知该处 $L^4$ 积分有界，左边吸收 $Q^4$ 即得 (2)。这也给 $\langle Q^4\rangle_t\lesssim t^2(1+\log t)^2$，未要求横向二荷有一致的四次矩。

## 双访的一次误差

记 $\omega_i=R^{-3}$。由[单桥换序及两实场的亲和度](../largefield/row.md#在主窗上先读一条新桥)，$\mu^t=R_t\mu^0$，
$$
               \int(\sqrt{R_t}-1)^2\,d\mu^0\le t^2\tau^2/2\lesssim t^{-2}.
$$
取 $v$ 为主窗盒指标乘 $\omega_i/b$。这时 $\int S^4d\mu^0\lesssim1$，用同一引文的独立染色及零场张量小指数矩。将绝对值移到桥内，用 (2) 及 Cauchy 得
$$
  \sum_{ij}\omega_i\omega_j\frac{|l_{ij}(t)-l_{ij}(0)|}{b^2}
         \le\int S^2|R_t-1|d\mu^0\lesssim \frac{1+\log t}{t}.      \tag{5}
$$
同理，$S$ 一次项的上界为 $C/t$，故
$$
  \sum_{ij}\omega_i\omega_j
      \frac{|B_{i|j}(t)-B_{i|j}(0)|}{\sqrt g\,b}
     +\sum_j\omega_j |b_j(t)-b_j(0)|/b\lesssim1/t .
$$
第一项用真端窗 $\omega_i/\sqrt g\lesssim f_i$。再由[两条桥各一访](sharp.md#两条桥各一访)的方差计算，$W(t)-b(t)\otimes b(t)$ 除以 $b^2$ 的一次范数为 $O(t^{-2})$，因而换成与 $b(0)\otimes b(0)$ 比较时为 $O(1/t)$。

## 分离点的变换

用[两点的极点展开](point.md#一份可在极点尺度展开的量)，保留其零方向 $A_i(u)$ 及角参数 $d=(1-u\cdot v)/2>0$。该页已经包含 $V(t),K(t),l(t)$，同一式取 $d$ 的常数项即给 $W(t)$。一枚单荷和一枚二荷时使用
$$
    \frac{\langle A_i(u) A_j(v)^2\rangle_t}{\sqrt2\,t}
           =d B_{i|j}(t)+\tfrac14 t^2 C_{i|j}(t) .                 \tag{6}
$$
这是[保留一根端腿](../duplicate/field.md#保留只有一根腿的端点)中的同一接法。一个 $i,j$ 间配对给 $d$，全部接场的项与 $d$ 无关。按 $j,j,i$ 的次序加腿，原点重数为 $0,1,2,1$，去掉末式原点的一次幂后至多留一枚额外分子因子。$t=1$ 时用[局部界 (4)](local.md#大窗和局部尺度)控制 $d=1$，其余角直接用非负系数。故按 $x=t^2$ 展开仍可把归一后的 (6) 截为对数个主磁腿，误差为任意固定的 $t$ 负幂。$B(0),l(0)$ 则是带原点幂时分别取一次与二次磁系数，再取 $d$ 的一次项，不混入纯 $K$。$b_i(0)$ 只用两枚同号腿的二次磁系数。

说明哪些步骤容许最近距离缩到 $r_*=R t^{-\beta}$。取 $0<\beta\le 1/10$，再取 $0<\eta<1/10$。对以上各归一核，点距至少 $r_*$ 时，在任一坐标上都可取宽度 $H=\lfloor r_* t^{-\eta}\rfloor$，次数 $C_{A,\eta}\log t$ 的格上多项式逼近，误差 $O(t^{-A})$，$A$ 任意固定。对 $b_i(0)$ 允许只有一枚标记。具体作如下修改。

* [内区插值](chart.md#固定数目的真点和任意多的体窗腿)的 (2)、(3) 只需把距离和投影带宽按 $r_*/R$ 同比缩小。读数的总幅度多出 $t^{C\beta}$，其中 $C$ 只依赖固定数目的真点。构造截断的第 $k$ 阶差分多出 $(R/r_*)^k$，主磁窗仍按原内区估计。故该页 (5) 变成 $t^{C\beta}(CL_*)^{CL_*}(H/r_*)^p$。面对角外推同样用 $r_*$ 作为分离距离，节点数仍充分，因 $t\lesssim R^{9/4}$，$\beta+\eta<1/5$。单标记只用目标坐标的两侧空带，不需外推。
* [极点展开 (2)](point.md#一份可在极点尺度展开的量)的额外代价也只有 $t^{C\beta}$，来自 $t=1$ 的分离估计。因此先增大磁腿截断的对数倍数，再增大插值精度即可。通过 (6) 和相同的角多项式取系数，结论对 $B(t),W(t)$ 也成立。对 $b_i(0)b_j(0)$ 只依次在一个坐标插值，另一因子除以 $b$ 有界。

由此对 (5) 及其后的一次误差，在[六坐标消矩](point.md#把积分界用于六个坐标)中只付 $C t^{6(\beta+\eta)}(1+\log t)^{12}$。对磁核之差另用[平方范数的幂速率](strong.md#两次正分解)，只付 $C t^{3(\beta+\eta)}(1+\log t)^{12}$。取 $\beta=\delta_0$ 和 $\eta$ 充分小即可得 (1) 第一行，且在同一范围有
$$
       \frac{|V_{ij}(t)-V_{ij}(0)|}{g}
        +\frac{|D_{ij}(0)-a_i a_j|}{g}\lesssim t^{-a},              \tag{7}
$$
其中 $a_i=V_0(i,f)$，$D_{ij}(0)=\langle z_i z_j\bar z_f^2\rangle_0/2$。第二项用[初图两臂亏损的正性](strong.md#一张有限图上的比较)，以 $f_i f_j$ 求和恰为 $\tau^2$，并用上述固定两磁腿插值。$a_i$ 用一枚单荷标记及一根体窗腿即可。

## 距离权

写 $r=(1\vee|i-j|_\infty)\wedge R$，$m_r=D(r)^2/g,\ B(r)=b(R/r)^\rho$ 如[局部尺度](local.md#大窗和局部尺度)。在 $r\ge R t^{-\delta_0}$ 上，
$$
 \boxed{\begin{aligned}
        V_{ij}(t)&\lesssim g m_r,&
        B_{i|j}(t)&\lesssim\sqrt g B(r),\\
        l_{ij}(t)&\lesssim B(r)^2/m_r,&
        K_{ij}(t)&\lesssim B(r)^2 .
 \end{aligned}}                                                       \tag{8}
$$
前三式由 (1) 第一行和 (7) 的增量，零场用轴向反射、[三腿上界](../duplicate/trace.md#主窗上的应用)和[双访点界 (6)](local.md#大窗和局部尺度)。误差可吸收，因 $1\lesssim m_r\lesssim (R/r)^\rho$。由 (7) 和[两臂同号交错 (2)](../duplicate/shift.md#用原场的磁根控制系数)有 $D_{ij}(t)\gtrsim g$，再用[优化平移量 (1)](../duplicate/trace.md#平移量可随点对选取)
$$
          K_{ij}(t) D_{ij}(t)\lesssim l_{ij}(t)V_{ij}(t)
                                             +B_{i|j}(t)B_{j|i}(t)
$$
即得末式，亦完成 (1) 第二行。
