# 保留两枚完整方格和四重旋转的负配对

**有限图推导，待复核。** [双镜反例](obstruction.md)一端使用中心自旋。这里给出两端均为单独面元的版本，还可令图具有交换两张镜的自同构和四重旋转。可保留两枚面元各自的四条边及任意预定的有限铁磁强度，特别可取 $\beta_\chi$。

图是抽象的有限铁磁 XY 图，零场、外端自由。对两个给定四点轨道 $o=x_*,y_*$，用[四个字符](star.md)记
$$
   Y_o=A_o\cdot D_o=-B_o\cdot C_o
      =\tfrac18(s_{o,++}\cdot s_{o,--}-s_{o,+-}\cdot s_{o,-+}).
$$
存在这样的图使
$$
                       E[Y_{x_*}Y_{y_*}]<0 .                       \tag{1}
$$
每个轨道均可取为四点，故两镜都可无不动点。同一张镜两侧仅有镜像点之间的正耦合。除这两张镜外，交换两镜的自同构只用作对称，未要求其反射正性。尤其不把图当作均匀立方全格。

## 不含中心标记的细项

先取[路径表](obstruction.md#图)的图 $\Gamma$，沿用 $d,t$。中心为 $h$。除已得的负首项外，还需要
$$
 \begin{aligned}
   E_\Gamma[(s_h\cdot D_x)Y_y]
       &=-2^{-43}d^9 t^6(1+o(1)),\qquad d=t^7,\ t\downarrow0,\\
   |E_\Gamma[D_x^i D_y^j\mid s_h]|&\le C d^{10}.
 \end{aligned}                                                     \tag{2}
$$
第一行已按趋于一的配分除过。第二行对充分小的 $d,t$ 一致，对每个 $s_h$ 成立。事实上固定 $s_h$ 不改两张镜的奇偶性。与第一行一样，$d^9$ 以前全零，正好九次时强制两条字符路径各用一次。它们在 $y$ 各有一次，连同 $D_y^j$ 恰有三次。$t$ 的边不接触 $y$，在轨道 $y$ 的全反号下奇，故积分为零。有限图 Taylor 尾一致，证得第二行。

## 交换两镜

另取 $\Gamma'$，对每个轨道交换 $\sigma,\tau$ 的角色。将两图的中心 $h$ 认作同一点，其余顶点不交。固定 $s_h$ 后两图独立，各自双镜对称。用撇号区分第二图，$A',B',C',D'$ 始终按两图公共的 $\sigma,\tau$ 顺序读。令
$$
   X_{\sigma\tau}=s_{x,\sigma\tau}+s_{x',\sigma\tau},\qquad
   W_{\sigma\tau}=s_{y,\sigma\tau}+s_{y',\sigma\tau},
$$
其字符仍用下标 $X,W$。有
$$
 \begin{aligned}
      E[(s_h\cdot D_X) A_W\cdot D_W]
             &=2E_\Gamma[(s_h\cdot D_x)Y_y]+O(d^{10}),\\
      E[(s_h\cdot D_X) B_W\cdot C_W]
             &=-2E_\Gamma[(s_h\cdot D_x)Y_y].
 \end{aligned}                                                     \tag{3}
$$
第一式中两个 $D$ 必须来自同图，另图给 $A$ 的项由 (2) 控制。第二式中 $D,B,C$ 必须同图，否则有一图留下非平凡字符。用 $A\cdot D=-B\cdot C$ 即得第二式。故取 $d=t^7$ 且 $t$ 充分小时，第一式减第二式严格为负。

## 两枚方格

另加两枚方格 $x_*,y_*$，每格内只沿 $\sigma$ 或 $\tau$ 变一号的四条边加相同强度，两个方格的强度可不同。孤立一格的律记 $\mu$，$Y=A\cdot D$，$v_\mu=E_\mu Y^2>0$，由满支撑即得。对任意给定四向量 $U_{\sigma\tau}$，用指数
$$
     \epsilon K_U=\tfrac\epsilon4\sum_{\sigma,\tau}
                               s_{\sigma\tau}\cdot U_{\sigma\tau}
$$
与格相连。则
$$
     E_\mu[Y e^{\epsilon K_U}]
       =\tfrac{\epsilon^2 v_\mu}2
              (A_U\cdot D_U-B_U\cdot C_U)+O(\epsilon^3).            \tag{4}
$$
这是未除配分的积分。零次和一次由对称性消失，二次只余两组字符乘积。内部正交不变性给
$E_\mu[Y A_iD_j]=v_\mu\delta_{ij}/2$ 以及
$E_\mu[Y B_iC_j]=-v_\mu\delta_{ij}/2$，故有 (4)。

在 $x_*$ 上先用 $\lambda A\cdot s_h$ 与 $h$ 相连，再用 $\epsilon K_X$，$\lambda>0$ 取小而固定。在第一个耦合下 $E_\mu[Y e^{\lambda A\cdot s_h}]=0$，由双镜性。对第二个耦合作一次展开，
$$
 E_\mu[Y e^{\lambda A\cdot s_h+\epsilon K_X}]
       =\epsilon\,c_\lambda\,s_h\cdot D_X+O(\epsilon^2),
 \qquad c_\lambda=\lambda v_\mu/2+O(\lambda^2)>0 .
$$
因为只有 $D$ 字符可用，且固定单位 $s_h$ 后的系数向量平行于 $s_h$。在 $y_*$ 只用 $\epsilon K_W$，由 (4) 给二次项。因此未归一分子除以接入方格以前的各配分后，$\epsilon^3$ 的系数是 (3) 两式之差乘以 $c_\lambda v_{\mu_{y_*}}/2$，严格为负。小的正 $\epsilon$ 给 (1)。

交换两图并把所有 $\sigma,\tau$ 互换，保持全部耦合。这一自同构与任一坐标反号复合就在两枚方格上作四分之一周旋转。最后把所有非四点轨道各自补成四点。每个原表边仍按四个标号平均，原先重合的顶点在每个冗余符号方向用同一大铁磁强度 $M$ 连接。$M\to\infty$ 时单个轨道内相应自旋集中于相等，每组共同角均匀。将这些连接单独归一后，剩余权有界连续，故回到原图的测量。有限大 $M$ 已保留 (1) 的严格符号。两枚测试方格上的边权全程不变。

这个构造使两枚对角差均为 $8Y$，也就是[同尺度检验](wall.md#共线的两枚流)中的单个 $F$ 型 $X_*$。两张无不动点镜和交换它们的图对称仍不足以为这种混合配对定号。全格中的平移、其它镜的反射正性与多尺度约束尚可使用。
