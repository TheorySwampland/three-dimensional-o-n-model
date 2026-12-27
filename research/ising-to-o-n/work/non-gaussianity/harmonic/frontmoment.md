# 真首达以后磁行的三次矩与无穷远响应

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，任意固定整数 $N\ge3$，取偶周期磁化率端点的同温度周期热力学极限。写 $G(i,j)=\pi[z_i\bar z_j]$，$z=s^1+\mathrm i s^2$。先取 $3/2<\rho<3$ 的[宽二荷纪录](../twoplane/regular.md#结论) $R$，用 $g_R,b_R$ 的格点单位。记
$$
                 D_R=(R^2 b_R^2/g_R^2)^{1/3}.
$$
以下第一部分不用 W。主要改动是在[一条桥后的四阶矩](../continuation/response/all.md#一条桥以后的一根探针)里保留真实的三荷，再用同号次数的 Newton 不等式。

## 普通终窗

用非负体窗 $w,f$，支在固定倍数的 $R$ 盒内，逐点至多 $C R^{-3}/\sqrt{g_R}$。凡取桥概率时要求 $G(w,f)$ 有正下界。对第一坐标的格面高度 $b$，令 $y=y_b$ 为从 $w$ 首次到达 $x_1\ge b$ 的入点，$q=q_b$ 只扣此前时间，未扣到达点的本次停留。考察 $w$ 上方的整数高度区间 $J$，只要求每个 $b\in J$ 都高于起窗。在任一固定盒 $Q=Q_{CR}$，
$$
 \boxed{\quad
 \frac1R\sum_{b\in J}
   \mathbb E_{w,f}\!\left[
             \mathbf1_{\{y_b\in Q\}}
         \left(\frac{G_{q_b}(y_b,f)}{\sqrt{g_R}}\right)^3
                           \right]\lesssim D_R^3 .
       \quad}                                                       \tag{1}
$$
未成功时指示为零。除到达点外无需限制其余路径。也可用实高度和 $db$，只须每步高度增量有固定上界。一次真入步能被计入的高度长度即至多该上界。

先对每个 $y\in Q$ 写 $d\lambda_{w,y}$ 为普通桥裸前缀测度，只读到首次抵达 $y$ 的入步，首达格面以前的条件可放开。其余表有 $q_y=1$。则
$$
  \int G_q(y,f)^4 d\lambda_{w,y}
               \lesssim b_R^2/\sqrt{g_R}.                            \tag{2}
$$
确实由[条件圆周的双角式 (2)](../continuation/response/all.md#一条桥以后的一根探针)，
$$
      G_q(y,f)^4\le
             \langle z_y^2\bar z_f^2 |z_f|^2\rangle_q .
$$
把前缀补成一条在 $y$ 就地终止的普通桥，最后一次停留限于 $[1/4,1/2]$。其密度相对裸前缀有固定正底，因为只改一颗星。右边在补入停留后仍至少为原值的固定倍数。为见此，保留平衡荷表的非负配对展开，在 $y$ 的接合数取有界范围即可。等价地，给定平面外的分量及平面长度，角边的有向重数在固定荷表下有一致一阶矩，见[固定余荷的边占用矩](../../switch/visit/mark.md#余荷固定时的边占用矩)。显式外腿只含固定次幂，故所有涉及 $y$ 的角边同时下调至原来的至少 $1/\sqrt2$ 时，未归一分子仍有固定比例，平面外作用及总配分也只付定数。此比较可对 $f$ 的各点腿分别使用。

补好以后放开前缀限制，将 $w\to y$ 的末腿也给正号，余图的表接回初图，指定配对是非负部分。因此 (2) 左侧至多为
$$
      C\langle z_y^3 z_f\bar z_f^3\bar z_w\rangle
       \lesssim
          \langle z_y^3\bar z_f^2\bar z_w\rangle
            +\langle z_y^3\bar z_f^3\rangle .
$$
用[与真空抽对](../../large-charge/labelexchange.md#多标签交换)抽出唯一的 $z_f$，所付 $G(f,w)$、$G(f,f)$ 都有定数上界。取一枚覆盖上述窗及 $Q$ 的固定倍盒正窗 $F$，按同一单位，逐点支配 $w,f$。记 $C_j=\langle z_y^j \bar z_F^j\rangle$。由[普通增长](../twoplane/regular.md#结论)及[一访盒和 (2)](../twoplane/average.md#结论)，可使 $C_1\gtrsim\sqrt{g_R}$、$C_2\lesssim b_R$ 在 $y\in Q$ 上一致。于是上式由
$$
               C_3\lesssim C_2^2/C_1\lesssim b_R^2/\sqrt{g_R}
$$
控制，使用[同根次数的 Newton 界 (4)](../slow/quartic.md#在剩余背景上移动次数)，另一根允许非负窗，见[分离三荷的末项](../armmass/commonthird.md#二次项的计算)。这证明 (2)。对普通桥的真入步，前缀密度为 $G_q(y,f)d\lambda_{w,y}$，再乘三次方恰好成为 (2)。每个格点只能对应一个首达层，除以 $R\,g_R^{3/2}$ 并合计 $O(R^3)$ 个位置，得到 (1)。

## 无穷远换端的两个方向

现在假设 W。按[无穷远磁行](infinite.md#有限改动后的换端)记 $H_b=h_{y_b}(q_b)$，原始无改动的值为一。取非负光滑体概率密度 $u$，用 $u_R(i)=R^{-3}u(i/R)$ 作起点权，下文可除以总权。令 $w=u_R/\sqrt{g_R}$。设 $J$ 在固定倍数高度盒内，各高度高于起窗，窗 $f$ 的支撑严格在 $J$ 上方。无需无死亡条件，就有
$$
 \boxed{\begin{aligned}
   \frac1R\sum_{b\in J}\mathbb E_{w,f}
             [\mathbf1_{\{y_b\in Q\}} H_b^{3/4}]
                    &\lesssim D_R^{3/4},\\
   \frac1R\sum_{b\in J}\mathbb E_{u,\infty}
             [\mathbf1_{\{y_b\in Q\}} H_b^{-1}]
                    &\lesssim R^2g_R .
 \end{aligned}}                                                     \tag{3}
$$
确实逐份裸报告的两种未归一密度分别是
$$
                  B_b=G_q(y_b,f)/\sqrt{g_R},\qquad H_b
$$
乘起点 $u_R$。故按普通终窗的桥概率，$\mathbb E(H_b/B_b)\lesssim1$，即使只计成功部分亦然。由 $H_b^{3/4}=B_b^{3/4}(H_b/B_b)^{3/4}$ 和 (1) 用 Hölder 即得首行。次行直接消除 $H_b$，给每一裸前缀补一次零步终止，估计 $G(u_R,y)\lesssim g_R$，再对 $y\in Q$ 求和。这里使用实际正半径，有限步上 $H_b>0$。

## 在无限桥本身上

再取 $3/2<\rho<2$，沿[无死亡](outward.md#无死亡时从开侧远壳逼近常数一)的共同子列，即极限磁核的全空间积分无穷。对从零出发的唯一无限桥，任给 $0<c<C<\infty$，
$$
 \boxed{\qquad
   \lim_{M\to\infty}\limsup_R
       \frac1R\sum_{cR\le b\le CR}
        \Pr_{0,\infty}
           \left\{H_b>M D_R\
              \text{ 或 }\ H_b<(M R^2g_R)^{-1}\right\}=0 .
       \qquad}                                                      \tag{4}
$$
真实入面几乎处处成功，见[开锥访问](conevisit.md#条件行)。这里仅声称紧性，不把普通终窗的三次矩直接搬到无限桥上。

先在单张固定面 $x_1=\lfloor c_0R\rfloor$ 检验，取 $c_0=(c+C)/2$，起窗 $u$ 支在此面下方正距。式 (1)、(3) 在单面及固定 $Q$ 上同样成立，不再求和除 $R$。确实入点只有 $O(R^2)$ 枚，(2) 逐点一致。无限桥的报告测度与一列普通终窗 $k_m$ 的报告测度按[远壳换端 (3)](outward.md#结论)在先 $R$ 后 $m$ 的顺序下全变差趋近，可将固定面整体平移到零。每一固定 $m$ 足够大时终窗位于面上方。就此普通桥，只要先取 $Q$ 充分大，入点不在 $Q$ 的质量可任意小，由[六面触面界](../twoplane/cut.md#跨盒桥)及固定倍数比较得到。于是上尾用 (3) 首行逐个固定 $m,Q$ 先令 $M\to\infty$，下尾可在同一 $Q$ 上直接用次行。再放开 $Q$，最后让 $m\to\infty$。

取 $u$ 的第一坐标边缘在 $[c_0-C,c_0-c]$ 的邻域内有正下界，支撑仍严格低于 $c_0$。从 $a$ 出发的固定面观测，按平移正是零点出发的面高 $\lfloor c_0R\rfloor-a_1$ 的观测。每个所需整数高度的权至少是 $c'/R$，故得 (4)。

例如沿所选列写 $R^3b_R=R^{p_0+o(1)}$、$R^3g_R=R^{x_0+o(1)}$，则 (4) 在均匀高度下给
$$
      R^{1-x_0-\epsilon}\ \le\ H_b\
                      \le R^{2(1+p_0-x_0)/3+\epsilon}
$$
以趋一概率成立。上界还没有达到 $(2-x_0)/2$ 的指数。
