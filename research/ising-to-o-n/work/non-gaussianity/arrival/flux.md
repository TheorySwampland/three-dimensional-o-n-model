# 把真实整盒的预测传到任意远的同振幅牛顿尺度

**研究推导，待复核。** 三维最近邻零场球面图，固定有限 $N\ge2$，取[周期磁化率端点](../../continuity/endpoint.md#定理) $\beta_*$ 和相应的平移不变极限态，先取热力学极限。以下只需反射、混合性和两端的二点输入。记 $X_i=\sqrt2\,s_i^1$，
$$
      g_d=\langle X_0 X_{d e_1}\rangle,\qquad A_d=d\,g_d,\qquad
      X_d(f)=\frac1{d^3\sqrt{g_d}}\sum_i f(i/d)X_i .
$$
$X_d(f)$ 有窗参数，区别于格点变量 $X_i$。设 $r\to\infty$，$s/r\to\infty$，在 $r,s$ 两端都有[牛顿平台的二点输入](../steep/capacity.md)，$\langle X_0 X_x\rangle/g_d\to1/|x/d|_2$ 在分离紧区一致，并有指数小于三的向内上界。不对中间的尺度逐个作假设。

## 两个远端可分别取真实预测

令 $B$ 为有内部的闭直角盒，$P_r$ 是给定 $B_r=rB\cap\mathbb Z^3$ 上全部真实自旋的条件期望。能量空间 $\dot H^1$ 的内积为 $(4\pi)^{-1}\int\nabla u\cdot\nabla v$。$H_B$ 为在 $B^c$ 调和的子空间上的正交投影。取光滑紧支 $\chi$ 在盒邻域为一，写
$$
           e_B=H_B\chi,\qquad \operatorname{cap}(B)=\|e_B\|_\nabla^2 .
$$
$e_B$ 与 $\chi$ 的选择无关。记 $G(x)=1/|x|_2$。取 $w/s$ 在任一离开零点的固定紧区，写
$$
          W_w=\frac{\langle X_0 X_w\rangle}{\sqrt{g_r}}.
$$
若 $\liminf A_s/A_r>0$，则 $\|P_r X_w\|_2\lesssim W_w$。若进一步 $A_s/A_r\to1$，则
$$
   \boxed{\qquad
       \lim_{j\to\infty}\limsup_{r\to\infty}
            \left\|\frac{P_r X_w}{W_w}-X_r(k_j)\right\|_2=0,
       \quad k_j\in C_c^\infty(B^\circ),\qquad G*k_j\to e_B
                                                    \text{ 于 }\dot H^1 .
        \qquad}                                                     \tag{1}
$$
此处任一这样的逼近都可用，存在性见[盒内逼近](../steep/capacity.md#下界与上界相合)。因此在 $A_s/A_r\to1$ 时，两个远点 $w,w'$ 可任意选择，含重合，得到
$$
  \lim_r\frac{\langle (P_r X_w)(P_r X_{w'})\rangle}{W_w W_{w'}}
                =\operatorname{cap}(B),\qquad
  \limsup_r\frac{\mu_{ww'}\{\text{命中 }B_r\}}{W_w W_{w'}}
                \le\operatorname{cap}(B).                           \tag{2}
$$
第二项用[空轴预测](../../continuity/predict-ward.md#一任意共同的观测集)，$\mu$ 是[实际格步桥](../traceaxis/active.md#普通链的绝对时间)，质量为 $\langle X_w X_{w'}\rangle$。在有限偶周期图中 (2) 对左边取热力学上极限，同[有限观察集](../steep/capacity.md#下界与上界相合)。若用两个不同外尺度，每个尺度各自满足 (1) 的条件，同一结论成立。对任意非负混合按各自 $W$ 加权。

只用远反射的常数倍衰减即能得到第一段中的范数上界。不过要把 (2) 右边的常数取到一，不能直接把一个端点的普通预测近似乘上一个有界的未知预测。以下用法向差分的横向总和消去这个误差。

## 任意盒内读数的两个极限

取 $U=U_r$ 依赖 $B_r$ 上全部真实自旋，均值零，二阶范数至多一。用[穿过正间隙的预测 (1)](../../continuity/prediction.md#结论)分别在两端作反射 Cauchy。对 $d=|z|_\infty\ge C_B r$，有
$$
       |\langle U X_z\rangle|\le C_B\sqrt{r/d}\sqrt{g_d}.             \tag{3}
$$
整面反射的取整可使点一侧镜距至少 $d$，盒一侧仍有正比例间隙。这里 $U$ 的近反射范数至多一。取 $d\asymp s$ 即得所称 $\|P_r X_w\|_2$ 上界。对一般 $d$，若 $d\ge r$，还可用 $g_d\lesssim A_r/d$，见[逐点比较](../../continuity/prediction.md#逐点的尺度比较)。这些估计以平移混合、坐标和面对角反射正性为输入，适用性见[周期端点](../../continuity/endpoint.md#周期盒的穿越)。

沿进一步子列，可以同时取内极限及外极限
$$
 \begin{aligned}
      \langle U X_r(k)\rangle &\longrightarrow (u,G*k)_\nabla,
                      && u\in H_B\dot H^1,\quad \|u\|_\nabla\le1,\\
     \frac{\sqrt{g_r}}{g_s}\,\langle U X_{\lfloor sz\rfloor}\rangle
                    &\longrightarrow \frac{a}{|z|_2}
                      && (z\ne0).
 \end{aligned}                                                       \tag{4}
$$
第一式对任意光滑紧支实窗 $k$ 成立，且相应的点读数在盒外分离紧区一致，见[支撑与调和性](../steep/capacity.md#支撑与调和性)。第二式同样在分离紧区一致。具体地，在任一与原点有坐标分面间隙的小球上，以 $s$ 作尺度，在一侧的远反射范数为 $O(\sqrt{r/s})$。另一侧对 $X_s(\Delta\phi)$ 的反射范数为 $o(1)$，由牛顿调和性，$\phi$ 光滑紧支在这个球内。乘回 $\sqrt{g_r/g_s}$ 后仍为 $o(1)$，用到了 $\liminf A_s/A_r>0$。点磁场及其格步差在同一反射面上分别有 $O(\sqrt{g_s})$ 及 $O(\sqrt{g_s}/s)$ 范数，后者用[跨空带微分](../../continuity/prediction.md#跨空带的微分)在两端各作一次。因此外点极限存在于进一步子列且在穿孔全空间调和。由 (3) 和外尺度的点态牛顿核，模至多 $C/|z|_2$，唯一可能是第二式的单极项。

以下证明当 $A_s/A_r\to1$ 时，
$$
                             a=(u,e_B)_\nabla .                     \tag{5}
$$

## 横向零动量的差分

把 $U$ 换成 $U^+=(U+\vartheta U)/2$，$\vartheta$ 是关于过零点第一坐标面的反射。这不改变外极限，内极限换成 $u^+=(u+u\circ\vartheta)/2$。对 $P,Q$ 取 $U^+,X_0$，在正整数 $t\ge Kr$ 定义一个二阶实矩阵，$K$ 为固定充分大的整数，使两份盒都在半径 $Kr/8$ 以内。其元素为
$$
 \begin{aligned}
    C_{PQ}(l,y)&=\langle P\,\tau_{(l,y)} Q\rangle,\qquad y\in\mathbb Z^2,\\
    F_{PQ}(t)&=\frac1t\sum_y [C_{PQ}(t,y)-C_{PQ}(2t,y)] .
 \end{aligned}                                                       \tag{6}
$$
对 $|y|\ge 16t$，法向偶性使一阶项消失，按最大横距作转移，二阶差分对两端的反射范数积多付 $C/|y|^2$。对 $0\le l\le2t$ 在两端距离 $\asymp |y|$ 的镜面上，范数分别至多 $C_B \sqrt{r/|y|}$ 和 $C\sqrt{A_r/|y|}$，视 $P,Q$ 是哪种输入。故在 (6) 中，若 $R_U=\sqrt r,\ R_X=\sqrt{A_r}$，每个差的模至多
$$
               C_B R_P R_Q\, t^2 |y|^{-3}.
$$
这是[空带边缘的二次消去](../../continuity/prediction.md#空带边缘的一个正测度)的混合形式。横尾 $|y|\ge Mt$ 对 (6) 的贡献至多 $C_B R_P R_Q/M$。较近的单项用 $C_B R_P R_Q/t$ 上界。因此 $F_{UU}(Kr)\lesssim_B r$。

对于整数 $t'\ge t\ge Kr$，有
$$
                             0\preceq F(t')\preceq F(t).
$$
确实先把横向求和加上方形 Fejér 权 $\prod_{j=1}^2(1-|y_j|/L)_+$。这相当于在同一面转移空间中对两端都取方形平移之和再除以方形点数的平方根。法向两端都为反射偶，故是同一对向量的转移内积矩阵。两端向量各用固定深度 $l_0=\lfloor Kr/4\rfloor$，中间谱乘子为
$$
       \frac{e^{-(t-2l_0)E}-e^{-(2t-2l_0)E}}{t}
          =\int_1^2 E e^{-(ut-2l_0)E}\,du .
$$
此乘子非负且对 $t$ 单调不增。横尾绝对可和，故 $L\to\infty$ 后保序。

在 $t=Kr$ 及 $t=s$ 分别用两端的牛顿核和上述横尾，得
$$
       F_{XX}(Kr)/A_r\longrightarrow 2\pi,\qquad
       F_{XX}(s)/A_s\longrightarrow 2\pi .
$$
常数来自 $\int_{\mathbb R^2}(G(t,y)-G(2t,y))\,dy=2\pi t$。同理按 (4)，
$$
 \begin{aligned}
   \frac{F_{UX}(Kr)}{r\sqrt{g_r}}
       &\longrightarrow
            \frac1K\int_{\mathbb R^2}
                         [u^+(K,y)-u^+(2K,y)]\,dy
                   =2\pi (u,e_B)_\nabla,\\
   \frac{F_{UX}(s)}{s g_s/\sqrt{g_r}}&\longrightarrow 2\pi a .
 \end{aligned}
$$
为核对内式的最后一步，$u=G*\sigma$，$\sigma=-\Delta u/(4\pi)$ 为支在 $B$ 上的紧支分布。两张面都在支撑的同侧，平移点源的两项差对整个横面积分仍为 $2\pi K$。取截断半径趋于无穷，所积函数对源位置的任意固定阶导数都可在支撑邻域通过极限，因差消去了无穷远的首项。故对 $\sigma$ 成立，且 $\langle \sigma,\chi\rangle=(u,e_B)_\nabla$。反射后的总量相同。

两尺度振幅相同时 $F_{XX}(Kr)-F_{XX}(s)=o(A_r)$。对差矩阵使用 Cauchy，得
$$
               |F_{UX}(Kr)-F_{UX}(s)|=o(\sqrt{r A_r}).
$$
两个分母都渐近于 $\sqrt{r A_r}$，这就证明了 (5)。

## 恢复强预测

在 (4) 中用 $U=P_r X_w/\|P_r X_w\|_2$，分母非零时是合格的中心化读数。故由 (5)，
$$
           \limsup_r\|P_r X_w\|_2/W_w\le\|e_B\|_\nabla .
$$
而对任意 $k$ 紧支在 $B^\circ$ 内，预测与 $X_r(k)$ 的内积除以 $W_w$ 就趋于 $\int k=(e_B,G*k)_\nabla$，直接由外尺度的分离二点。展开差的范数平方即有 (1)。这一步在两端都是牛顿核但 $A_s/A_r$ 只有正常数下界时一般会留下 $F_{XX}$ 的差，本页没有在此情形断言 (1)。
