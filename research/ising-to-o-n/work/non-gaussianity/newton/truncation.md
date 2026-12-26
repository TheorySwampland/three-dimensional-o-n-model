# 在内窗作一次转移后只留受原核控制的点对

**研究推导，待复核。** [按真起点筛选](selection.md)里的两种矩阵平方还可用于删去一批点对。这样能把[两尺度比较](cross.md)的内端指数放宽到二以上。内端另付的幂损失可在指数降至二时连续降为零。在指数二恰取等时，损失是两个无量纲比值的对数幂。

## 结论

三维最近邻零场铁磁单位球面模型，固定有限整数 $N\ge3$。在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的周期热力学极限。写
$$
 \begin{gathered}
   z_i=s_i^1+\mathrm i s_i^2,\qquad G(i,j)=\langle z_i\bar z_j\rangle,
   \qquad g_l=G(0,l e_1),\\
   b_l^2=\langle z_0^2\bar z_{l e_1}^{\,2}\rangle,\qquad
                          X_l=\sum_{i\in Q_l}G(0,i).
 \end{gathered}
$$
固定 $2\le\rho<12/5$、$C_0,C_1<\infty$。取充分大的二进半径 $r\le s$，假设
$$
        b_l\le C_0(r/l)^\rho b_r\quad(1\le l\le r),
                           \qquad X_s\le C_1s^3g_s .
$$
记 $u=g_s/g_r,\ v=b_s/b_r,\ Y=b_r/g_r^2,\ \delta=3-6/\rho$。则
$$
 \boxed{\quad
        \frac{b_s}{g_s^2}\gtrsim
             \frac{Y^{\,1-\delta}}{[1+\log(2+Y/u)]^C} .
       \quad}                                                       \tag{1}
$$
常数只依赖模型与上述固定参数。不用 W，外端不要求二荷纪录。这里 $Y\ge1$，因为在给定平面半径的角图上[双角比较](width.md#条件核和停留)给四次界，再用 Jensen。三、四分量直接由[逐项积 (3)](../reconnect/product.md#任意两尺度的二荷下界)得到更强的 $b_s/g_s^2\gtrsim Y$。以下用两张正交圆周，取 $N\ge4$。

当 $\rho=9/4$ 时 (1) 中保留 $Y^{2/3}$，在[外窗比较 (1)](outer.md)的整个适用范围 $2\le\rho<9/4$ 内保留的幂都大于 $2/3$。在 $\rho=2$ 时，[从较早窄纪录出发](../continuation/alternative.md#时间矩和二次幂的端点)的对数代价可以和 (1) 取小。$\rho>2$ 时本证法仍未得到与 $Y$ 无关的 $v\gtrsim_\epsilon u^{2+\epsilon}$。

后来的[无损跨距](../onset/ratio.md)已对全部 $3/2<\rho<3$ 得到无须 W 的 $v\gtrsim u^2$。本页保留逐表截断及同点桥的估计。

## 截去大矩阵元

固定两张条件独立角图，记 $K$ 为第一张的二点，$V$ 为第二张的二点，均用[筛选式](selection.md#两张确定图)的单位。这里还不对给定资料作平均。给非负磁窗 $F$、非负列 $P$、正数 $\tau$，定义
$$
         D_{xx}=\frac{F_x}{K(x,F)+\tau},\qquad
         D_{xy}=0\quad(x\ne y),\qquad
         M=KDK,\qquad H=KDKDK .
$$
则存在绝对常数 $C_*$，使
$$
 \boxed{\quad
   K(P,F)^2
       \le 2\big[K(F,F)+\tau\sum_x F_x\big]
                  \sum_{M_{ij}\le C_* K(i,j)}P_i P_j M_{ij}.
       \quad}                                                       \tag{2}
$$
事实上 $D^{1/2} K D^{1/2}\preceq I$，由[逐项平方与算子平方](selection.md#逐项平方与算子平方)减小对角权即可，$K(x,F)=0$ 而 $F_x>0$ 的位置核行全零。故 $H\preceq M$，而[逐点停报](../onset/clock.md)给 $M_{ij}^2\le C K(i,j)H_{ij}$。取 $C_*=2C$，在舍去的点对上 $M_{ij}\le H_{ij}/2$。因 $H$ 逐项非负，舍去的二次型至多为 $H(P,P)/2\le M(P,P)/2$。最后
$$
        K(P,F)^2\le\big[K(F,F)+\tau\sum_x F_x\big] M(P,P)
$$
由逐点 Cauchy 即得。截去元素后的矩阵不必半正定。

## 分离的内外窗

有界倍率 $s/r$ 用[固定倍率比较](../twoplane/envelope.md#二荷纪录处的普通轴值)即可。以下 $s/r$ 充分大，取[两座窗](cross.md#两座窗和一次换色)的 $D_{\rm in}$、$U$ 和外窗概率。$\lambda$ 是 $D_{\rm in}$ 上均匀概率，$F=U/\sqrt{g_r}$，$W$ 是外窗概率除以 $\sqrt{g_s}$。特别每个 $x\in\operatorname{supp}F$ 距 $D_{\rm in}$ 可比于 $r$。在大偶周期图上给定两个正交平面的平方半径和其余坐标，取前节的 $K,V$。置
$$
      h_i=V(i,W),\qquad L=V(W,W),\qquad
      P_i=\lambda_i h_i,\qquad \tau=\sqrt{g_r},\qquad
      M'_{ij}=M_{ij}\mathbf1_{\{M_{ij}\le C_* K(i,j)\}} .
$$
以 $\mathbb E$ 表振幅资料的原律平均。由 (2) 及 Cauchy，
$$
        \big(\mathbb E K(P,F)\big)^2\lesssim
                       \mathbb E\frac{M'(P,P)}{1+L} .                \tag{3}
$$
这里 $\mathbb E[(1+K(F,F))(1+L)]$ 一致有界，由两窗原磁四阶矩及条件 Jensen 得知。左端取热力学极限后至少为 $c b_r^2 u$，由[内外一访](cross.md#两座窗和一次换色)及[分块染色](../traceaxis/color.md#一份公共的底层测度)。

下面写
$$
  d^W_{ij}=\tfrac12\langle z_i z_j\bar z_W^2\rangle_V,\qquad
  d^x_{ij}=\tfrac12\langle z_i z_j\bar z_x^2\rangle_K .
$$
下标标明用哪一张圆周的坐标。$l$ 取从一开始的二进数，$\Sigma_l$ 表在 $l\le 1\vee|i-j|_\infty<2l$ 上按 $\lambda_i\lambda_j$ 求和，$t=l/r$，可取 $t\le1$。除明确写出的下界外，下文对格点量的上界都指固定半径以后的热力学上极限。记
$$
 \begin{aligned}
    B_l&=\Sigma_l\mathbb E[K(i,j)V(i,j)]
                             \lesssim b_r^2 t^{3-2\rho},\\
    I_l&=\Sigma_l\mathbb E[K(i,j)d^W_{ij}]
                             =\tfrac12\Sigma_l\int T_iT_j\,d\mu_{WW},\\
    J_l(x)&=\Sigma_l\mathbb E[d^x_{ij}V(i,j)]
                             =\tfrac12\Sigma_l\int T_iT_j\,d\mu_{xx}.
 \end{aligned}
$$
三式的配对见[两张平面](../arrival/planes.md#有限图)，第一式只用二荷轴值上界和纪录。将证
$$
 \boxed{\qquad
        I_l\lesssim L_t^C b_r^2 v\,t^{3-\rho},\qquad
        J_l(x)\lesssim L_t^C b_r^3 t^{3-\rho},\qquad
        L_t=1+\log(1/v)+\log(1/t).
      \qquad}                                                       \tag{4}
$$
第二式一致于 $x\in\operatorname{supp} F$。保留同点 $x$ 的两枚同号腿十分重要。

### 两访的阶数

令 $m=r^3 b_r$。分别对 $\mu_{WW},\mu_{xx}$ 记 $a=1,b_r$。对 $D_{\rm in}$ 内直径至多 $C l$ 的任一胞 $E$ 和充分大的奇数 $k$，有
$$
     \int T_E^k\,d\mu\le a(Ck)^{Ck}(m t^{3-\rho})^k,\qquad
     \int T_{D_{\rm in}}\,d\mu\lesssim
                       \begin{cases}m v&(\mu_{WW}),\\ m b_r&(\mu_{xx}).\end{cases}
                                                                    \tag{5}
$$
末式对外桥用[外端反射](cross.md#两座窗和一次换色)，对同点桥用其一访正是二荷二点的一半和距离分离。

首式说明与[阶数可变的时间矩](../continuation/alternative.md#控制阶数增长)的两个差别。对任意分离距离 $d\le r$，该文[多标签界 (3)](../continuation/alternative.md#任意距离表的常数)的 $\max_{h\le d}(h/d)^2 b_h$ 在 $\rho>2$ 时未必可由 $b_r(r/d)^\rho$ 控制。这里将其证明中的包络指数直接换成 $\rho$。在该文 (4) 对短中心的费用为 $O(k^{2\rho})$，长中心从 $h_0\asymp d/k^2$ 作首次倍增，倍增常数取大于 $16^{2\rho}$。故 $B_i D_i/\sqrt{A_i}$ 的费用至多 $C k^{2\rho}\max_{h\le d}(h/d)^\rho b_h$，其余背景比与交换计算只用此界及 $A_i\ge K k^2 D_i^2$。总常数仍为 $(Ck)^{Ck}$。

在边长 $l'$ 的子胞中先看 $k$ 个互距至少 $l'/H_0$ 的标记。按[奇数个时间切口](../twoplane/weak.md#分格自洽)，交替换色使两枚外腿同号，付出的次序与颜色数至多 $(Ck)^{Ck}$。外窗两腿按自身间距付普通权，窗和为 $O(1)$。同点桥的两枚腿组成距其余标记至少 $cr$ 的一枚二荷，故只付 $C b_r$。这给公共因子 $a$。每个标记至多付 $C b_r(H_0r/l')^\rho$。分格比取二进 $H_0\asymp(Ck)^{C'}$，$C'$ 充分大。分离比例不足一半的路径有一个直接子胞占至少 $c/k^2$ 的时间，故按 $(l'^3 b_r(r/l')^\rho)^k$ 归一后递推系数和至多
$$
                (Ck^2)^k H_0^{3-k(3-\rho)}\le1/2 .
$$
取二进胞、半开分割并与 $D_{\rm in}$ 相交即可。$l'< H_0$ 时用 $T_E\le l'^3$，且同点桥另用 $\int T_E\,d\mu_{xx}\lesssim l'^3 b_r^2$ 保住因子 $a$。因 $r^\rho b_r\gtrsim1$，底层只需 $(Ck)^{Ck}$。由此得 (5)。

用 $T_*$ 表边长 $l$ 的各胞向外加厚 $2l$ 后与 $D_{\rm in}$ 的交集时间的最大值。其 $k$ 次矩按 (5) 另付 $C t^{-3}$。在 $\Sigma_l$ 用 $\sum' T_iT_j\le T_{D_{\rm in}}T_*$，这里撇号表示未乘权的壳和。对 $T_{D_{\rm in}},T_{D_{\rm in}}^k,T_*^k$ 用权 $(k-2)/(k-1),1/[k(k-1)],1/k$ 作 Hölder，再除以 $|D_{\rm in}|^2$。对外桥得到 $(Ck)^C b_r^2 v^{(k-2)/(k-1)}t^{3-\rho-3/k}$，对同点桥得到 $(Ck)^C b_r^3 t^{3-\rho-3/k}$。取奇数 $k\asymp L_t$，下端取得充分大，得到 (4)。

## 两处截断的交接

首先 $M'_{ij}\le C_* K(i,j)$。另由[双角比较](../arrival/apart.md#有限图上保留位置对)保留 $x$ 为单点，
$$
         K(i,x) K(j,x)\le
                   \sqrt{2d^x_{ij} K(i,j)}
$$
因为 $|z_x|^2\le1$ 在条件角图上是常数。故
$$
 \begin{aligned}
    \Sigma_l\mathbb E[M'_{ij}V(i,j)]
       &\lesssim \min\left\{ B_l,\quad
                      g_r^{-1}\sup_x\sqrt{B_l J_l(x)}\right\}\\
       &\lesssim L_t^C b_r^2 t^{3-2\rho}
                           \min\{1,\sqrt Y\, t^{\rho/2}\}.
 \end{aligned}                                                       \tag{6}
$$
第一行第二项只用 $\sum_x D_{xx}\le1/g_r$ 的确定性逐点上界 $D_{xx}\le F_x/\sqrt{g_r}$。在第二张角图用 $h_i h_j/(1+L)\le\sqrt{2d^W_{ij} V(i,j)}+2d^W_{ij}$，则由 $M'\lesssim K$ 逐项成立，
$$
 \begin{aligned}
    \Sigma_l\mathbb E\frac{M'_{ij} h_i h_j}{1+L}
       &\lesssim I_l+\sqrt{I_l\ \Sigma_l\mathbb E[M'_{ij}V(i,j)]}\\
       &\lesssim L_t^C b_r^2\left(
              v t^{3-\rho}
              +\sqrt v\, t^{3-3\rho/2}
                       \min\{1,Y^{1/4}t^{\rho/4}\}\right).
 \end{aligned}
$$
在 $t\le Y^{-1/\rho}$ 的部分，第二项的距离指数为 $3-5\rho/4>0$。在另一部分指数为 $3-3\rho/2\le0$，等于零时多付 $1+\log Y$。逐档合计，并在交接点代入 $Y^{-1/\rho}$，由 (3) 得
$$
                u\lesssim \sqrt v\,Y^{\delta/2}
                                      [1+\log(Y/v)]^C .
$$
若 $v\ge u^2Y^{-\delta}$ 已足够。否则置 $w=u^2Y^{-\delta}/v>1$，则
$w\lesssim[1+\log(Y/u)+\log w]^{2C}$，故 $w\lesssim[1+\log(Y/u)]^{2C}$，增大常数即得 (1)。
