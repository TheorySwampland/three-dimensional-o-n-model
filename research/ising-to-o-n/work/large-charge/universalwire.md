# 任意分量的单链访问、三色六点与独立相遇

取任意有限图上的零场铁磁 $O(N)$ 模型，单位球面先验，边强非负，$N\ge3$。从配对图的一条真实开放链出发。本页证明一访恒等式、二访的双向六点比较，以及两条独立单链相遇次数的二阶矩上界。这里的二次场为无迹对称张量的非对角分量，即选定平面中荷二的实分量之一。与 [XY 普通开迹](../switch/visit/ordinary.md)相比，二访比较两端只差常数，且删除了与两个端点完全不接触的贡献。

## 记号与结论

用上标作坐标，写
$$
 G_{ab}=\langle s_a^1s_b^1\rangle,\qquad
 q_x^{ij}=s_x^i s_x^j\quad(i\ne j),\qquad
 K_{xy}=\langle q_x^{12}q_y^{12}\rangle,\qquad
 H_{ab}(x)=\langle s_a^1s_b^2 q_x^{12}\rangle .
$$
因此 $G_{aa}=1/N$，$K_{xx}=1/[N(N+2)]$，使用的荷二读数也可按内部旋转写成
$$
 K_{xy}=\frac{\langle (s_x\cdot s_y)^2\rangle-1/N}{(N-1)(N+2)}.
$$
取[球面正配对](../os/vector/cluster.md)中两条外腿 $a,b$ 的图，按零场配分归一，记作质量 $G_{ab}$ 的测度 $\mu_{ab}$。它有一条开放链 $\gamma$，允许重访，端点也计入。设 $V_{ab}(x,y)=\mu_{ab}(x,y\in\gamma)$。有
$$
 \boxed{\qquad V_{ab}(x,x)=(N+2) H_{ab}(x) .\qquad}                 \tag{1}
$$
此式也对 $N=2$ 成立。定义
$$
 C_{ab}(x,y)=\langle s_a^1s_b^2 q_x^{13}q_y^{23}\rangle,\qquad
 A_{ab}(x,y)=C_{ab}(x,y)+C_{ab}(y,x).
$$
则
$$
 \boxed{\quad \frac{(N+2)(N+4)}2 A_{ab}(x,y)
        \ \le\ V_{ab}(x,y)\ \le\ (N+2)^2 A_{ab}(x,y).\quad}          \tag{2}
$$
$C_{ab}$ 的某项非零时，颜色一的开链必须从 $a$ 走到 $x$，颜色三的开链从 $x$ 走到 $y$，颜色二的开链从 $y$ 走到 $b$。因此 (2) 不含 $a$ 直连 $b$ 再乘荷二传播的项。标签位置完全允许重合。

取 $f,g,h\ge0$，写 $M_f^i=\sum_a f_a s_a^i,\ S_f=\langle(M_f^1)^2\rangle>0$，$S_g>0$ 同理。下标 $ff$ 表示对两端按 $f_a f_b$ 求和。独立按 $\mu_{ff}/S_f,\mu_{gg}/S_g$ 抽两条普通开放链 $\gamma,\eta$，设
$$
 I_h=\sum_x h_x 1_{\{x\in\gamma\cap\eta\}},\qquad
 L_{xy}=\begin{cases}
  1,&N=3,4,\\
  1+\log(1/K_{xy}),&N\ge5 .
 \end{cases}
$$
$K_{xy}=0$ 时约定 $K_{xy} L_{xy}=0$。则
$$
 \boxed{\begin{aligned}
 \mathbb E I_h&=\frac{(N+2)^2}{S_f S_g}\sum_x h_x H_{ff}(x) H_{gg}(x),\\
 \mathbb E I_h^2&\le C_N\min\bigg\{\sum_{x,y}h_xh_y K_{xy}^{\,2} L_{xy}^{\,2},\ 
 \sum_{x,y}h_xh_y K_{xy} L_{xy}\sqrt{p_xp_y}\bigg\},\\
 p_x&=\frac{(N+2)H_{ff}(x)}{S_f}.
 \end{aligned}}                                                       \tag{3}
$$
$C_N$ 与图、边强、各权及位置无关。$p_x$ 是第一条链的访问概率，亦可换成第二条链的访问概率。三维临界模型可用红外衰减把第二行右端一致地控制在 $C'_N\sum h_x^2$。这控制的是两个独立球面配对图中普通开放链共同访问的不同点数。尚未把该事件的概率转成磁场的四阶亏损。

## 拆点的积分规则

将每边指数按幂展开，给边副本编号，分母保留重数阶乘。每条边副本带一个自由颜色，两端相同。在每个未拆的点用球面矩公式，$2r$ 条端头的每种配对贡献
$$
 c_N(r)=\frac1{N(N+2)\cdots(N+2r-2)}
$$
乘每对颜色相等的指示。端头包含外腿，$c_N(0)=1$。颜色求和后每个闭圈给 $N$，开放链要求两个外端颜色相同。只有两个外腿且均取一时，所得正测度除以原配分即 $\mu_{ab}$。连在同一格点的两枚外腿仍有标签，直接配对得到的零长开放链计入该点。

先只在 $x$ 不配对。若两个外端直接相连，链不访问 $x$，而外端异色的 $H$ 项为零。否则两端都接到 $x$，其他线除闭圈外都是从 $x$ 回 $x$ 的线。每一回线在球面变量 $e=s_x$ 上给 $\sum_i e_i^2=1$。原链必访问 $x$，其余积分为 $\int e_1^2=1/N$，$H$ 的积分为 $\int e_1^2e_2^2=1/[N(N+2)]$。这是 (1)。另由球面六矩，$A_{ab}(x,x)=2H_{ab}(x)/(N+4)$，故 (2) 包含 $x=y$。

## 同时拆两点

设 $x\ne y$。在两点以外配好全部端头，闭圈和回到同一标记的线仍可先去除。求二访时，删去同点回线的正当性如下。固定一条这样的回线，若它的两个端头互配便给闭圈权 $N$。否则把两个端头接到余下配对中的一对上，有两种接法，均不改变剩余连通关系，且不引入另一标记。余下 $2r$ 个端头时，总倍率 $N+2r$ 恰为 $c_N(r)/c_N(r+1)$。在有外端接到标记的情形，这些插入不改变开放链是否经过两个标记。外端在拆点外直接相连时，二访和异色六点贡献全为零。

留下两端各自到达的标记及 $m$ 条跨标记线。以 $e=s_x,\ v=s_y$ 记两个独立均匀方向，$t=e\cdot v$，令 $p_j=\int t^j\,de\,dv$。奇次矩为零，$p_{2k+2}/p_{2k}=(2k+1)/(N+2k)$。各计算省略相同的外部权。

**两个外端分别止于不同标记。** 取 $a$ 到 $x$、$b$ 到 $y$，反过来时两六点互换。$m$ 必为奇数。原图必二访，质量
$$
 V=\int e_1 v_1 t^m\,de\,dv=p_{m+1}/N .
$$
两项六点积分分别是
$$
 \int e_1^2e_3 v_2^2v_3 t^m\,de\,dv,\qquad
 \int e_1e_2e_3 v_1v_2v_3 t^m\,de\,dv .
$$
由球面配对，
$$
 \int v_i v_j v_k t^m\,dv
 =\frac{p_{m+1}}{N+m+1}
 \big(\delta_{ij}e_k+\delta_{ik}e_j+\delta_{jk}e_i+
                (m-1)e_i e_j e_k\big).
$$
确实，三个显式标签要么一对相连，要么各连至不同的 $t$ 腿。代回再用球面四矩和六矩，两项除以 $V$ 分别为
$$
 \frac{N+m+3}{(N+2)(N+4)(N+m+1)},\qquad
 \frac{m-1}{(N+2)(N+4)(N+m+1)} .
$$
因此两项之和与 $V$ 之比在 $[(N+2)^{-2},\,2/((N+2)(N+4))]$ 内。

**两个外端均止于同一标记。** 取该点为 $x$，$m$ 为偶数。原总质量为 $p_m/N$。未访问 $y$ 当且仅当去除同点回线后两个外端在 $x$ 直接互配，其质量为 $p_m/(N+m)$。这是因为原先只有 $m$ 条线的真空积分为 $p_m$，在 $x$ 添一对规定互配的外腿，球面矩分母多出 $N+m$。故
$$
 V=\frac{p_m}N\frac{m}{N+m}.
$$
两项六点均是 $\int e_1^2 e_2 e_3 v_2 v_3 t^m\,de\,dv$（或交换颜色一、二）。由
$$
 \int v_2v_3 t^m\,dv=\frac{m p_m}{N+m}e_2e_3
$$
得每项等于 $V/((N+2)(N+4))$，包括 $m=0$。逐项求和证明 (2)。所有展开都可用外端同色时的非负有限总和支配。

## 独立相遇的二阶矩

令
$$
 B_f(x,y)=\langle (M_f^1)^2 q_x^{23}q_y^{23}\rangle,\qquad
 D_f(x,y)=\langle M_f^1 M_f^2 q_x^{13} q_y^{23}\rangle .
$$
两者逐项非负，由颜色一、二交换，$D_f$ 对称且 $A_{ff}=2D_f$。对任意 $h\ge0$，
$$
 \sum_{x,y} h_xh_y D_f(x,y)^2\le \sum_{x,y}h_xh_y B_f(x,y)^2 .       \tag{4}
$$
具体地，取独立的自旋副本，撇号表示副本读数。左侧是
$$
 \left\langle
 \left(M_f^2 {M_f^2}' \sum_x h_x q_x^{13}{q_x^{13}}'\right)
 \left(M_f^1 {M_f^1}' \sum_y h_y q_y^{23}{q_y^{23}}'\right)
 \right\rangle .
$$
两个括号的二阶矩都等于右侧，Cauchy–Schwarz 即得。这个比较是求和后的平方比较，不能直接解释成逐点 $D_f\le B_f$。

对三、四分量，把坐标二、三作为第一块，其余坐标为第二块，第一块长度平方为 $r_i$。由[两块振幅分解](../os/vector/cluster.md)，给定 $r$ 后两块独立，振幅律满足 FKG。第二块的 $(M_f^1)^2$ 条件均值随 $r$ 递减，因为 $f\ge0$ 且条件模型是 Ising 或 XY。另一方面
$$
 \langle q_x^{23}q_y^{23}\mid r\rangle
 =\frac{r_x r_y}8\langle\cos(2\theta_x-2\theta_y)\mid r\rangle
$$
随 $r$ 递增，这里用 XY 的 Ginibre 不等式及整体旋转。因此
$$
 B_f(x,y)\le S_f K_{xy}\qquad(N=3,4).                                \tag{5}
$$

对 $N\ge5$，固定全部坐标的绝对值和除二、三外其余坐标的符号。给定后，二、三两套符号是相互独立的零场铁磁 Ising。令 $U$ 是 $q_x^{23}q_y^{23}$ 的条件均值，则 $0\le U\le1$，$\mathbb E U=K_{xy}$，且 $B_f(x,y)=\mathbb E[(M_f^1)^2U]$。由[半圆插值 (1)](../ising-ii/semicircle.md)，$\mathbb E\exp(t M_f^1)\le e^{t^2 S_f/2}$。从而
$$
 B_f(x,y)\le\int_0^\infty\min(K_{xy},2e^{-u/(2S_f)})\,du
 =2 S_f K_{xy}\big(1+\log(2/K_{xy})\big)                              \tag{6}
$$
（$K_{xy}=0$ 取零）。这里完全不需要 $N-2$ 分量方向配分的对数超模性。

由独立性，$\mathbb E I_h^2=\sum_{x,y}h_x h_y V_{ff}(x,y)V_{gg}(x,y)/(S_f S_g)$。用 Cauchy–Schwarz 分开两条链，再用 (2)、(4) 及 (5) 或 (6) 即得 (3) 的第一种二阶矩上界。第一行由 (1) 直接得到。

第二种上界保留一份真实访问。关键在于 $B_g-D_g$ 为半正定矩阵，它是
$$
 M_g^1 q_x^{23}-M_g^2 q_x^{13}
$$
在不同 $x$ 间的二阶矩矩阵的一半。另一个矩阵 $h_xh_y V_{ff}(x,y)$ 也半正定，因为它是加权访问指示的二阶矩。于是从 (2) 只替换第二条链，得到
$$
 \mathbb E I_h^2
 \le \frac{2(N+2)^2}{S_f S_g}\sum_{x,y}h_xh_y V_{ff}(x,y)D_g(x,y)
 \le \frac{2(N+2)^2}{S_f S_g}\sum_{x,y}h_xh_y V_{ff}(x,y)B_g(x,y).
$$
第一步是逐项非负比较，第二步用两个半正定矩阵的乘积迹非负。最后利用 $V_{ff}(x,y)/S_f\le\min(p_x,p_y)\le\sqrt{p_x p_y}$ 和 (5)、(6) 即得。特别地，在两窗相同且 $h$ 为集合 $D$ 的指示时，
$$
 \mathbb E I_h^2\le C_N
 \left(\max_{x\in D}\sum_{y\in D}K_{xy}L_{xy}\right)
 \sum_{x\in D}p_x .
$$
这里最后一项是单链访问数的期望。同一推导少用一个副本也得
$$
 \mathbb E_{\mu_{ff}/S_f}\left(\sum_{x\in\gamma} h_x\right)^2
 \le C_N\sum_{x,y}h_xh_y K_{xy} L_{xy} ,                              \tag{7}
$$
左侧按访问过的不同点计。此时只需对 $M_f^2\sum h_xq_x^{13}$ 和 $M_f^1\sum h_yq_y^{23}$ 作一次 Cauchy–Schwarz。

## 临界态与限制

在三维最近邻格上取[任意有限分量的临界构造](../continuity/endpoint.md)所给 $\beta_*$ 处的偶周期极限。固定 $f,g,h$ 的有限支撑，先在偶周期盒使用各不等式，再取热力学极限。无须假设普通链作为有序路径有极限，只要对访问指示的有限维分布取共同子列即可，(3) 也可直接对盒取上极限。由[四腿矩阵 (1)](../continuity/cut.md)取相同的两个首标签与相同的两个末标签，得 $K_{xy}\le G_{xy}^2$。临界红外界给 $G_{xy}\le C_N/(1+|x-y|)$。故
$$
 \sup_x\sum_y K_{xy}^2 L_{xy}^2
 \le C_N'\sum_{n\ge0}(1+n)^{-2}\log^2(2+n)<\infty .
$$
此处使用了 $u(1+\log(1/u))$ 在 $[0,1]$ 上递增。代入 (3) 并用 $2h_xh_y\le h_x^2+h_y^2$ 即得
$$
 \limsup\mathbb E I_h^2\le C_N''\sum_x h_x^2 .
$$
只有这一步使用了临界性，所有有限图比较允许任意温度。这个结果与[差方向的相遇矩](countbound.md)涉及不同的路径律，尚无理由把两份独立普通链的相遇概率直接下移到四阶亏损。即便只问相遇，上界中的短距离贡献也可能远大于一阶矩的平方，还需更强的条件估计。

