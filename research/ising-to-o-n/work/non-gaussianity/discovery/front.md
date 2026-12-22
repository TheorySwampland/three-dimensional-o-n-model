# 二荷纪录上磁四阶亏损的下界

**研究推导，待复核。** 取[周期磁化率端点](../../continuity/endpoint.md)的全格态，$N=3,4$。另可取自由临界 XY。用不带 $\sqrt2$ 的物理坐标 $X,Y$，$z=X+\mathrm iY$，
$$
   G(x)=\langle z_x\bar z_0\rangle,\qquad g_R=G(Re_1),\qquad
    b_R=\sqrt{\langle z_{Re_1}^2\bar z_0^2\rangle},
       \qquad m_R=R^3 b_R .
$$
$R$ 为二进半径。假设对固定 $1<\rho<3$ 及 $C_0<\infty$，有
$$
              b_l\le C_0 (R/l)^\rho b_R\quad(1\le l\le R).
$$
只在当前半径作此假设。任取固定非零非负光滑紧支实窗 $\varphi$，$f$ 为 $\varphi(i/R)$ 除以单实色标准差。则
$$
   \boxed{\qquad
      1-\frac{\mathbb E X_f^4}{3}
         \ \gtrsim_\varphi\
        \frac{(R b_R)^3}{\log^{11/2}(2R)}
         =\frac{(m_R/R^2)^3}{\log^{11/2}(2R)} .
         \qquad}                                                    \tag{1}
$$
常数还依赖 $N,\rho,C_0$。无需先假设磁四点 Wick 或任何高斯极限。$\varphi$ 也可取有内点的固定盒指标。

特别地，若 $\limsup \log m_R/\log R=2$，则有无穷多半径满足纪录且 $m_R=R^{2+o(1)}$。在这些半径上，磁四阶亏损不可能按任何固定正幂趋零。取任意给定 $\rho>1$ 足够接近一，沿达到上指数的半径回找 $R^{\rho-3}m_R$ 的前缀最大值即可。所选半径的对数与原来的对数之比趋一，用到了 $m_R\lesssim R^2$。这强于[无序对平方检验](square.md)在该情形的 $R^{-1/2+o(1)}$。上式仍允许亏损慢慢趋零。

## 把两枚磁端留在同一侧

先取 $\rho>3/2$，原指数若更小便增大到 $(3/2,3)$ 内。将[二荷纪录的三点壳平均 (2)](../twoplane/regular.md#结论)稍加限制。存在固定 $0<c<C$，对
$$
               S=\{u:cR\le u_1\le C R,\ |u|\le C R\}
$$
有
$$
          \sum_{u,v\in S} H_{uv}(0)\gtrsim R^6 g_R b_R,\qquad
              H_{uv}(x)=\mathbb E[z_x^2\bar z_u\bar z_v].           \tag{2}
$$
下文写 $|\cdot|$ 为最大范数。说明为何能去掉另一侧。沿用[四盒差](../twoplane/regular.md#只用带标签交换取得四盒差)的 $x,u,y,v$ 四盒，第一坐标中心依次为 $0,\alpha R,R,(1+\alpha)R$，盒半径 $\delta R$，$\delta\ll\alpha\ll1$。令 $B$ 为 (2) 左端除以 $R^6 g_R b_R$。放宽 $c,C$ 使得每种选三盒的方法中，若双荷端在最左或最右，三点平均至多为 $C' B g_R b_R$。这只需平移、反射及每对位移至多 $O(R^3)$ 个原像。任意三盒的逐点上界仍为 $O(g_R b_R)$。

该文的带背景六点式用到
$$
      \sqrt{H_{yv}(x) H_{xu}(y)},\qquad
      \sqrt{H_{yu}(x) H_{xv}(y)} .
$$
两式中都至少有一项的双荷在最左。故平均均至多 $C\sqrt B\,g_R b_R$。由该文 (4) 的推导仍有
$$
           \overline{J_{vu}-J_{uv}}\ge
                         g_R b_R^2(c_1-C_1\sqrt B) .                \tag{3}
$$
这里 $J_{uv}=\langle z_x^2\bar z_y^2 z_u\bar z_v\rangle$。

在该文的 $d\nu=g_R^{-1}\overline{d\mu_{uv}}$ 上，写 $T_x,T_y$ 为分别在 $x,y$ 两盒内的接合权总和。则
$$
      \limsup_{\rm vol}\int T_x\,d\nu\lesssim B m_R,\qquad
      \limsup_{\rm vol}\int (T_x+T_y)^k d\nu\lesssim_k m_R^k ,
$$
$k>2$ 取固定充分大的奇数。前式只用 $H_{uv}(x)$，其双荷在最左。后式为[同一普通桥的高次估计](../twoplane/regular.md#在同一条普通桥上读两处)，不依赖三点下界。因[有序差 (3)](../../large-charge/orderhit.md#单链的次序恒等式)中两盒各有一个切口，故
$$
   \big|\overline{J_{vu}-J_{uv}}\big|
       \lesssim g_R R^{-6}\limsup_{\rm vol}\int T_x T_y\,d\nu
          \lesssim_k g_R b_R^2 B^{(k-2)/(k-1)} .
$$
只对 $T_x$ 作一次与高次的插值，另对 $T_y$ 用 $k$ 阶 Hölder。和 (3) 合用得 (2)。

## 逐面测量

取一直径为小固定倍数 $R$ 的格盒 $I$，再取第一坐标严格大于 $I$ 的一只固定倍率盒 $D$，包含所有 $i+S$，$i\in I$。用 $D$ 的指标作磁窗 $h$，归一到实色方差一。按[普通盒和 (1)](../twoplane/regular.md#结论)及[固定倍率比较 (6)](../twoplane/envelope.md#二荷纪录处的普通轴值)，归一化前方差 $\asymp R^6 g_R$。三点非负，故由 (2) 对每个 $i\in I$，
$$
       \tfrac{de}{4N}\langle z_i^2\bar z_h^2\rangle\gtrsim b_R .
$$
左端即[逐面报告 (1)](plane.md#一侧的下界)的共同协方差，$d+e=N$，两块各至多二维。平移并反射第一轴，使磁窗在过去且 $I$ 在未来。取该文的半径为 $R$ 的固定倍数，$a=c_2 b_R$，由 $c R^{-\rho}\lesssim b_R\lesssim 1/R$，可取充分小固定 $c_2$。式 (1) 对这只盒的磁窗成立。

最后将前面的构造先在某个小固定二进倍数 $R'=2^{-j}R$ 上使用，使 $D$ 平移后落在 $\varphi$ 有正下界的一个小盒内。$R'$ 仍满足纪录，常数可增大到 $2^{j\rho} C_0$。这里须保证构造的盒倍数不随改变后的纪录常数膨胀。四盒总长始终小于 $2R'$，在 (2) 可固定 $C=3$，只需使 $c$ 和 $I$ 的边长比例足够小。故可先选 $j$，再选择 $\alpha,\delta,c$。$b_{R'}\ge b_R$ 且 $g_{R'}\asymp g_R$。按原尺度的普通盒和上界，有固定 $c_3>0$ 使归一后的 $f\ge c_3 h$。由[受控子窗](../spur/mixed.md#受控子窗)，$f$ 的亏损至少为 $h$ 的亏损乘 $c_3^4$。得到 (1)。
