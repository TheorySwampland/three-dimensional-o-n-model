# 任一磁聚点的质量预解向量与一项平方

**研究推导，待复核。** 取三维零场自由 XY 在 $\beta_\chi$ 的[任一磁聚点](cluster.md)，按盒和或固定分离二点归一。全篇在去掉两对 Weyl 变量的重数空间上写
$$
         H=\mathsf M^2/4,\qquad Q=R^2,\qquad R=\widehat R.
$$
完整空间上则有
$$
        P_u=(k^2/4+H)/p,\qquad P_{y^2}=p(Y^2+Q),\qquad
                p=P_v,\quad k=P_y,\quad Y=-i\partial_k .
$$
不要求 W 或同一磁场上的伸缩。以下给出沿单一磁场尺度变化的精确等式。[下页](scale.md)把它放回磁聚点族。

## 质量标签支在零半径

在 $p>0$ 上采用[两对 Weyl 变量](../action/radial.md#去掉横向坐标)，余因子为 $\mathcal K$。第一实磁分量的一次空间按[纯量的谱表示](../action/convex.md#一次实空间逐横坐标比较)嵌入，光向、横向因子为 $L^2(dp/p\,dk)$，余因子是 $L^2(d\nu(E))$，$E=m^2/4$ 是 $H$ 的谱变量。把固定正常数吸收进 $\nu$，磁点 $\phi(0)\Omega$ 在这份表示中为常数一。确实其真空平移谱测度为正，在 $p>0$ 上由推进和零向旋转不变，故在 $p,k$ 上分别给出 $dp/p,dk$，相同的 Weyl 作用使嵌入仅在余因子上非平凡。$p=0$ 上无一次向量，由空间旋转及零均值、真空唯一性。记 $\gamma$ 为余因子上的磁点标签，即先投影至上述磁一次重数再按 $d\nu$ 积分。

存在 $0<d_-<d_+<1/4$ 使
$$
             \nu([0,L])\lesssim
               \begin{cases}
                   L^{d_+},&L\ge1,\\
                   L^{d_-},&0<L\le1 .
               \end{cases}                                         \tag{1}
$$
事实上在正时间间距 $t$ 的二点谱中，取 $p\in[1/t,2/t]$、$|k|\le1/t$、$E\le t^{-2}$，即有 $C(t)\ge c t^{-1}\nu([0,t^{-2}])$。用[上下长区间指数](../comparison/fixed.md#盒和的上下长区间指数)的紧内界与归一换算得 (1)。具体地，大比值 $n/m$ 且 $m$ 足够大时，盒和比值夹于常数倍的 $(n/m)^{2-2d_+}$ 和 $(n/m)^{2-2d_-}$ 之间，若不然可令两个尺度指标及比值同时趋于无穷，违反该文 (2)。传到聚点后，二点在半径 $t$ 处由半径 $t$ 的球积分除以 $t^3$ 上盖，因其按半径非增。小比值用紧性即可。故 $\gamma$ 在 $\mathscr E=\operatorname{Dom}\sqrt H$ 上连续。并有
$$
           \gamma(w)=0\qquad(w\in\mathscr E,\,
                    \mathbf1_{\{R<r\}}w=0,\ \text{某个 }r>0).
                                                                    \tag{2}
$$
这里给出不使用一次 Hankel 对合的证明。在 $a>0,\ b<0$ 上取一份非零实光滑紧支概率密度 $f(a,b,c)$，按
$(a,b,c)\mapsto(\epsilon a,b,\sqrt\epsilon c)$ 推出后涂抹 $\phi$，所得真空向量为 $\xi_\epsilon$。支撑属于 $F_{C\epsilon}$，应用[楔内高矩](moment.md)及共同推进，有
$$
          \|\xi_\epsilon\|+\|K\xi_\epsilon\|
                       \lesssim\epsilon^{-(1/2+d_+)/2},\qquad
          \|P_{y^2}\xi_\epsilon\|
                       \lesssim\epsilon^{1-(1/2+d_+)/2}.
$$
具体在 $u,v$ 作相反的 $\epsilon^{-1/2},\epsilon^{1/2}$ 伸缩后，三个坐标窗宽都是 $\sqrt\epsilon$，用磁点上幂或直接按 (1) 的谱积分估计，推进微分仅换一份固定窗。

与 $p,k$ 上一份紧支光滑波包收缩，$p$ 远离零，得 $\mathcal K$ 上的向量 $v_\epsilon$。因 $pQ\le P_{y^2}$ 且强交换，$\|Q v_\epsilon\|\to0$。在一次表示中，磁窗的 Fourier 变换有界，逐个 $p,k,E$ 趋于 $f$ 在 $b$ 上读 $p$、另两方向取零的变换。可选波包使收缩后的极限常数为一。由 (1)，$v_\epsilon\to\gamma$ 在 $\mathscr E^*$ 中成立。与支在 $R\ge r$ 的测试配对，原范数误差由 $r^{-2}\|Qv_\epsilon\|$ 控制，得 (2)。

## 预解向量的能量恒等式

对 $s>0$ 定义 $G_s=(H+s)^{-1}$，
$$
        g_s=G_s\gamma,\qquad
        S_j=S_j(s)=\int (E+s)^{-j}\,d\nu(E)\quad(j\ge1).
$$
$g_s\in\mathscr E$。记 $(H+s)[w]=H[w]+s\|w\|^2$。对任一整数 $n\ge1$，
$$
 \boxed{\qquad
          (H+s)[R^n g_s]=\frac{n^2}{4}\|\mathbf1_{\{R>0\}}R^{n-1}g_s\|^2,
             \qquad  \gamma(R^n g_s)=0.
        \qquad}                                                     \tag{3}
$$
特别 $Qg_s\in\mathscr E$ 且 $(H+s)[Qg_s]=Q[g_s]$，这里 $Q[g_s]=\|Rg_s\|^2$。$s\mapsto Qg_s$ 在 $\mathscr E$ 上实解析。

确实对 $R>0$ 内部实光滑紧支乘子 $F(R)$，[相位的双交换](../modular/pencil.md#局部相位的精确系数)给出
$$
      (H+s)[Fg_s]
           =\Re (H+s)(g_s,F^2g_s)
                       +\tfrac14\|F'(R)g_s\|^2
           =\tfrac14\|F'(R)g_s\|^2 .
$$
这里 $F^2g_s$ 在 $\mathscr E$ 且 (2) 使首项为零。相位公式只用[质量的有限传播](../action/radial.md)与[抛物线精确二次项](../action/speed.md#抛物线)，不需算子笔的伸缩表示。取 $F(r)=r^n\chi(r/L)(1-\chi(r/\epsilon))$，$\chi$ 在零附近为一，支在固定有界段。远端和近端导数由 $C_n r^{n-1}$ 上盖，对截断差也用上式。若 $\ker R\ne0$，在零点这些测试的导数均为零，故 $n=1$ 时先得到
$$
             (H+s)[Rg_s]=\tfrac14\|\mathbf1_{\{R>0\}}g_s\|^2 .
$$
在 $n\ge2$ 时正半径限制自动。由归纳及闭性得到 $R^n g_s$ 的 $\mathscr E$ 收敛和第二式。

为说明微分，可先在复 $z$ 的 $\Re z>0$ 上用 $g_z=G_z\gamma$。上式在 $(H+\Re z)$ 下原样成立，因第一项的实部仍为零。故每个固定 $R^n g_z$ 在 $\mathscr E$ 局部一致有界，与 $R$ 支撑有界的 Hilbert 测试配对全纯。这些测试在 $\mathscr E^*$ 中稠密，给出图值全纯性。在 (3) 第二式也可微分。

## 两个无量纲数

置
$$
  \begin{gathered}
       q(s)=Q[g_s],\qquad
       d=3(1-s S_4/S_3),\qquad D=3q/S_3,\qquad e=d-D,\\
       d_2=2(1-s S_3/S_2),\qquad
       \Lambda=(d+2D)/3,\qquad \dot u=s\partial_s u .
  \end{gathered}
$$
$d$ 只用磁二点，$D$ 还用一份光面应力测量。此页的 $D$ 不表示[不动场选择](../selection/level.md)的维数读数。$d_2,d,D$ 非负，$d<3$，$D\le3$。最后一条由
$q=\langle g_s,Qg_s\rangle\le\sqrt{S_3}\sqrt{(H+s)[Qg_s]}=\sqrt{S_3 q}$ 得到。

令
$$
  \begin{split}
     \mathcal L(s)&=
         \min_{\alpha\in\mathbb R}\,
         (H+s)\big[Qg_s-\alpha G_sg_s-2sG_s^2g_s\big],\\
              \alpha_*&=(q-2sS_4)/S_3=d-2-e/3 .
  \end{split}
$$
则
$$
 \boxed{\begin{aligned}
   \dot\Lambda&=\frac{\mathcal L}{S_3}-\frac e3+\frac{e^2}{9},\\
   \frac{\mathcal L}{S_3}
       &\ge\frac{S_2^2}{S_1 S_3}
                    (d-d_2-e/3)^2 .
 \end{aligned}}                                                     \tag{4}
$$
首式是等式，右侧不是已证的非负量。若有 $e\le0$，则 $\Lambda$ 随 $s$ 不减，给出一个有界量。若 $e>0$，负项的量级可以是一阶，不能仅用平方项的非负性删除。

展开第一行的待极小表达式，因 $q'=-2\Re\langle G_sg_s,Qg_s\rangle$ 及 (3)，得到
$$
          (1-2\alpha)q+2s q'+\alpha^2 S_3
                                  +4\alpha s S_4+4s^2 S_5.
$$
最小点即 $\alpha_*$，值为 $q+2s q'+4s^2 S_5-(q-2s S_4)^2/S_3$。用 $S_j'=-jS_{j+1}$ 化简就得 (4) 第一式。把余向量与 $g_s$ 按 $H+s$ 配对，因 $\gamma(Qg_s)=0$，结果为 $-S_2(d-d_2-e/3)$。由 $(H+s)[g_s]=S_1$ 即得第二式。

## 线性项就是曲率差

令 $h_s=G_s^2\gamma$。按[反向曲率](trace.md)的次序在重数空间定义
$$
       \mathcal R(h_s)=Q[Hh_s]
               -\Re\langle H^2h_s,Qh_s\rangle_{\mathscr E^*,\mathscr E}.
$$
最后一项按对偶读数，因 $H^2h_s=\gamma-2s g_s+s^2 h_s$。由 (3) 的微分，$Qh_s\in\mathscr E,\ \gamma(Qh_s)=0$，故交叉项消去，得到
$$
           \mathcal R(h_s)=Q[g_s],\qquad
               \boxed{\quad e=3(H[h_s]-\mathcal R(h_s))/S_3 .\quad} \tag{5}
$$
这套代数只需真实标签、有限传播和抛物线二次项。没有以某份一般质量谱直接代入纯幂时的一次 Hankel 公式。
