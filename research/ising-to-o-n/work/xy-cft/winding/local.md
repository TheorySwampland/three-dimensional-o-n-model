# 在整个反向接合过程中保留局部四点余量

**研究推导，待复核。** 沿用[跨割桥删除](edge.md)及[末图单点余量](occupation.md)的有限零场 XY、$2B_{is}$、$q(t)$、$Q_y$。假设原图度数至多 $D_0$，原非零边强在 $[j_-,j_+]$，$j_->0$。以下常数只依赖这三个局部界。当前角律的真实二荷矩写作
$$
       U_{is}(y)=\sqrt{q_i q_s}\,q_y\,
          \left\langle e^{\mathrm i(\theta_i+\theta_s-2\theta_y)}
                                    \right\rangle_{q,t}.
$$

## 结论

设 $f(t)$ 是任意实随机表，在 $1/2\le t\le1$ 上有 $|f_y(t)|\ge a_y$，其中 $a_y$ 为确定非负表。不需要 $f$ 在其它位置或时刻有固定符号。则
$$
  \boxed{\quad
    2\int_{1/2}^1\mathbb E\sum_{is} B_{is}
                     L_{is}^{q(t)}(f(t))\,dt
                     \ \ge\ c\sum_y Q_y a_y^2 .
  \quad}                                                           \tag{1}
$$
因 $L$ 非负，左边也可在整个单位区间积分。这里没有用全过程上所有剩余半径的正下界。

## 只在本点的星形要求下界

固定 $0<\varepsilon<1$，$B_y$ 表 $y$ 和所有原有邻点。写 $I_y=\mathbf1_{\{\min_{z\in B_y} q_z\ge\varepsilon\}}$。对每个当前图及 $t\ge1/2$ 有
$$
       L_{is}^{q}(f)
          \ge c_\varepsilon\sum_y I_y U_{is}(y) f_y^2 .             \tag{2}
$$
这是[同一开迹上的星形投影 (1)](price.md)的局部版本。确实把当前 $p_x=\sqrt{q_x}$ 吸入每条边和每个外腿后，在该文中只给满足 $I_y=1$ 的点插入绕行。逐点投影范数及有源重数截断仅用度数和边强上界。原步列的权与插入后之比只须在新增的 $y,z,y$ 边段上使用下界，这里的每条有效边强至少 $\varepsilon j_-/2$。其余顶点的半径不进入该局部下界。最后把测试腿及 $i,s$ 的半径乘回即得 (2)。

## 对余量损失积分

对一次试删 $i\to s$ 桥有
$$
                        \int T_y\,d\Pi_{is}^{q}=\tfrac12 U_{is}(y).
$$
这是在 $y$ 的一次实际时间切开，把后一段倒读所得两条指定配对桥。故当前点 $y$ 的平方半径按反向时钟的下降速率为 $\sum B_{is}U_{is}(y)$。乘上跳前的 $I_y$ 后按补偿公式积分，得到只统计 $I_y=1$ 时各跳损失的期望。时间顺序按 $t$ 下降，写 $q$ 的跳前值并不改变 Lebesgue 积分。

由[整段衰减 (2)](occupation.md#所有普通桥的边计数)，从 $t=1$ 到 $1/2$ 时全部跳的该点损失均值至少为 $Q_y/2$。一条实现若有跳前 $I_y=0$，则某个 $z\in B_y$ 在末图也有 $q_z(0)<\varepsilon$。全程 $y$ 处损失至多一，故被丢掉的损失至多
$$
     \sum_{z\in B_y}\Pr(q_z(0)<\varepsilon)
                \ \le\ C\varepsilon \sum_{z\in B_y} Q_z
                \ \le\ C'\varepsilon Q_y
$$
由[小值概率及邻点比较 (4)–(5)](occupation.md#余量低于固定值)。固定充分小的 $\varepsilon$，至少保留 $Q_y/4$。代入 (2) 得 (1)。

## 两种预测

不令 $S$ 外的 $w$ 在过程中变化。用每次删桥后重新选择的全部线性预测时，[跳差公式 (1)](edge.md#从接合到断开)给
$$
   M_S(w,w)-\min_{h\text{ 支于 }S}G(w-h,w-h)
           \ge c\sum_{y\in D} Q_y w_y^2
                 -2\int_0^1\mathbb E\sum_{is} B_{is} J_{is}(q(t),t)\,dt .
$$
这对任意实窗成立。

若 $w\ge0$，记 $A$ 为 $D$ 的自由核，取 $p=B^{\mathsf T}A w$。改用[连续传递](transport.md)并取初始预测 $p$，则在 $S$ 上的表由该文 (2) 逐实现满足 $f_S(1-t)\le-t p$，此处括号内用反向时钟。于是
$$
   M_S(w,w)-G(w-p,w-p)
       \ge c'\left(\sum_{y\in D} Q_y w_y^2+\|p\|_2^2\right)
                      -\mathbb E\|Y(1)p-z(1)\|_{C_{\rm end}}^2 .
$$
确实 $p_s>0$ 时 $s$ 至少接一条割边。只走该边往返的普通根闭迹已给 $Q_s$ 一致正下界，三枚时间可限在 $(0,1/4)$ 内，真空比只在两个点改变半径，故有统一下界。两式都保留了预测代价，尚未由此证明强割的一般比较。
