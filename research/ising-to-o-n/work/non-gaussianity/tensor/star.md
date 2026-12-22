# 一枚正二荷的源比给出的三访上界

**研究稿，待复核。** 采用[三色读数 (1)–(5)](color.md)，保留其中 $J,C,B,K,p$ 及真实时间 $M_1,M_2,M_3$。先固定互异二荷位置 $x,y_1,\ldots,y_n$，正二荷只放在 $x$。取非负非零实光滑磁窗 $h,k$，与所有二荷位置之间有共同分面，分别给 $Z,\bar Z$。记
$$
   t_{xy}(h)=J_y(\delta_x,h),\qquad
   T_x(w;h)=\int t_{xy}(h)w(y)\,dy,\qquad
   V_x(w;k,h)=\int C_{xy}(k,h)w(y)\,dy.
$$
$w$ 为二荷位置的空间权。以下只用非负实权，允许不同的 $h,k$。假设 $J_y(h)>0,\ p_x(k)>0$。

## 连续不等式

在分面一侧取连续紧支非负 $w$，先避开 $x$。则
$$
 \boxed{\displaystyle
 \iint B_x(y,z;h) w(y)w(z)\,dy\,dz
       \le 2\,\frac{T_x(w;h)}{p_x(k)}V_x(w;k,h)
                        -J_x(k)\frac{T_x(w;h)^2}{p_x(k)^2}.}         \tag{1}
$$
$y=z$ 只按零测集处理。权可含 $x$，条件是在右边线性积分有限且
$$
    \iint\min\{K_{xy},K_{xz},K_{yz}\}w(y)w(z)\,dy\,dz<\infty .
$$
注意 $t_{xy}$ 在 $y$ 放张量，$C_{xy}(k,h)$ 在 $x$ 侧用测试 $k$。上界对 $k$ 的自由度是后面消去额外磁方向的关键。

## 不需要高次时钟公式

令 $a,b$ 是右半平面标量，$F=a Z(h)+b\bar Z(k)$，取
$$
 P=\left\langle U(x)\prod_i\bar U(y_i):e^F:\right\rangle,\qquad
 Q=\left\langle Z(x)\prod_i\bar U(y_i):e^F:\right\rangle .
$$
二式同除 $\prod_i a^2 J_{y_i}(h)$，所得 $\tilde P,\tilde Q$ 为
$$
 \begin{aligned}
       \tilde Q
         &= b p_x(k)+\frac2a\sum_i t_i/J_i,\\
       \tilde P
         &= b^2 J_x(k)
            +\frac{4b}a\sum_i C_i/J_i
            +\frac1{a^2}\sum_i K_i/J_i
            +\frac8{a^2}\sum_{i<j}B_{ij}/(J_i J_j).
 \end{aligned}                                                       \tag{2}
$$
这里 $t_i=t_{xy_i}(h), J_i=J_{y_i}(h), C_i=C_{xy_i}(k,h),K_i=K_{xy_i}$，$B_{ij}=B_x(y_i,y_j;h)$。

确实，按[同号对易及两次交换](color.md#交换子只读矩阵作用后的向量)，一根源磁腿只能打到相反电荷的固定槽上，磁源内部的配对已被 Wick 排序去掉。每个二荷接到两根时是中心三点，给对应的单点二次式。固定 $U(x)$ 最多接两根负源腿，因此按总荷平衡，$n$ 个负二荷合计至多缺两根正源腿。缺一根时只留一个正负二荷的二磁腿累积量。缺两根时，同一处缺两根给 $K_i$，两处各缺一根给三枚二荷的二磁腿连通项 $8B_{ij}$。这里纯二荷配对乘单点三点已计入 $K_i$ 项。换 $Z(x)$ 时，除与负源直接配对外，只能与某个正源腿一起打到缺一的负二荷，给 $2t_i$。这一计数也可先在实时间纯产生频率下做，各打满的三点提到外面，再按[颜色公式的频率恢复](color.md#前三阶的颜色形状)复原。无需预设四枚及更多二荷的连通词只有两根磁腿。

普通源比的极限满足 $\Re(\tilde P/\tilde Q)\ge0$，因为[逐腿稳定性](flag.md#按固定标签逐次加一条腿)允许固定 $Z(x)$ 和其它二荷后再加一枚同向腿。分离普通源的指数极限见[输入](orthogonal.md#输入与结论)。也可先用仅正实部的 $a,b$，再把 $a$ 送到 $\mathrm i$，$b$ 取
$$
       b=\epsilon+\mathrm i\theta,\qquad
           \theta=\frac2{p_x(k)}\sum_i\frac{t_i}{J_i},\qquad
           \epsilon>0 .
$$
此时 $\tilde Q=\epsilon p_x(k)$，故再令 $\epsilon\downarrow0$ 有
$$
   8\sum_{i<j}\frac{B_{ij}}{J_iJ_j}+\sum_i\frac{K_i}{J_i}
          \le 4\theta\sum_i\frac{C_i}{J_i}-\theta^2 J_x(k).          \tag{3}
$$

取 $y_i$ 独立同分布，密度正比于 $w(y)J_y(h)$。先在避开 $x$ 的紧集上，$J_y(h)$ 有正下界。由[三色单边误差 (5)](color.md#保留访问次序)，$B_{ij}$ 有一致下界，因最小可选 $K_{xy_i}$。式 (3) 取 $n=2$ 也给该区域的一致上界。因而可对 (3) 取期望，除以 $4n(n-1)$，令 $n\to\infty$，归一化后正是 (1)。当 $w$ 不避开 $x$，先加截断再用所列可积下界和 Fatou。这个论证没有用相邻二荷碰撞处的真空二点有限。

## 小球上的界

以下给一个可直接检验的假设，使 (1) 也能处理碰到中心的空间窗。设磁窗支撑远离某个球区，$A$ 是该球区内半径 $d$ 的小球，球的归一 Lebesgue 测度记 $w_A$。$p_x(h),J_x(h)$ 在该球区有正下界和有限上界，固定磁窗还可向外作小平移。假设对共同磁窗的总时间前三个矩可按分离核积分，没有碰撞项。此项可由[分格条件](window.md#格点的去对角)保证。设一致有
$$
 \begin{aligned}
     \sup_{x\in A}T_x(w_A;h)&\le L,\\
     \iiint\min\{K_{xy},K_{xz},K_{yz}\}
                    \,dw_A(x)\,dw_A(y)\,dw_A(z)&\le L^2 .
 \end{aligned}
$$
则
$$
 \boxed{\displaystyle
    \iint C_{xy}(h,h)\,dw_A(x)dw_A(y)\lesssim L,\qquad
    \iiint M_3(x,y,z;h)\,dw_A(x)dw_A(y)dw_A(z)\lesssim L^2.}        \tag{4}
$$
所有常数只随固定磁窗和球区变化。事实上首个积分记作 $v$。由 (3) 型实际顺序公式，即[实际两访 (3)](color.md#保留访问次序)，总二次时间矩为 $2v$。对 (1) 取 $k=h$，用 (5) 型单边误差并按三个中心求和，得到总三次时间矩至多 $C(Lv+L^2)$。由实际非负时间的一、三次矩 Cauchy 不等式，$4v^2\le C'(Lv+L^2)$，得证。只用已有去对角给出的可积性，不需预先给定随小球半径的三次矩上界。
