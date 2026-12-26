# 热响应权与改弱损失权对局部权的随机支配

研究推导，待复核。沿用[磁化比恒等式](picone.md)的任意有限图、$N\ge2$ 和两轴正场。给定两轴外的全部分量，在剩余半径固定时按 $r_i=|X_i|$ 逐点比较，$v_i=|Y_i|$ 随之不增。以下各式可以先给定这些平面外的分量，也可直接平均。写 $D_i=\partial_{r_i}$，$F$ 可以依赖其余分量。随机序只比较 $r$，两份记录在平面外的边缘相同。无须假设全体振幅本身正关联。

## 一阶热响应

令 $a_{ij}=a_{ji},b_i\ge0$ 为确定表。用 $t_{ij}=J_{ij}e^{z a_{ij}}$、$g_i=h_i e^{z b_i}$，点表示对第二次符号试验在零处的导数。置
$$
 \begin{aligned}
    P&=\sum_{ij}a_{ij} W_i J_{ij}r_j(A_j-C_{ij}A_i)
                           +\sum_i b_i h_i W_i(1-A_i^2),\\
    Q&=\sum_{ij} W_i A_i J_{ij}r_j\dot C_{ij}
                           +\sum_i(h_i W_i A_i+k_i r_i)\dot A_i .
 \end{aligned}
$$
两者逐项非负。对任一有界光滑函数，导数有界时有
$$
 \boxed{\qquad
         \mathbb E[(Q-P)F]=
                    \mathbb E\sum_i W_i\dot A_i D_i F .
       \qquad}                                                      \tag{1}
$$
因此两种权总质量相同。关于 $r$ 逐点不减的有界 Borel 测试在 $Q$ 权下的平均不小于 $P$ 权下的平均。若仅一处 $a$ 或 $b$ 非零，则右侧的参考权 $P$ 只在该处测量邻点或单点的读数，$Q$ 却包含整图的热响应。

## 有限改弱

取 $0<t_{ij}\le J_{ij}$、$0<g_i\le h_i$，置
$$
   d_{ij}=\log(J_{ij}/t_{ij}),\qquad
       b_i=\log(h_i/g_i),\qquad H_i=\log(A_i/U_i).
$$
$H_i\ge0$。现在换成两张新权
$$
 \begin{aligned}
    P&=\sum_{ij}d_{ij} W_i J_{ij} r_j A_j+\sum_i b_i h_i W_i,\\
    Q&=\sum_{ij} W_i A_i r_j(J_{ij} C_{ij}-t_{ij} C'_{ij})
                 +\sum_i W_i A_i(h_i A_i-g_i U_i)\\
     &\quad+\sum_{ij} W_i J_{ij}r_j A_j\,\Phi(e^{H_i-H_j-d_{ij}})
           +\sum_i h_i W_i\Phi(e^{H_i-b_i})+\sum_i k_i r_i A_i H_i .
 \end{aligned}
$$
各项同样非负，有
$$
 \boxed{\qquad
         \mathbb E[(Q-P)F]=
                    \mathbb E\sum_i W_i A_i H_i D_i F .
       \qquad}                                                      \tag{2}
$$
故所有 $Q$ 项的和对局部权 $P$ 有同样的随机支配。

证明只须在[分部 (2)](picone.md#有限图等式)中，分别取 $f_i=F\dot A_i$ 和 $f_i=F A_i H_i$。第一式用 $\mathcal L\dot A_i=D_i\dot A_i+P_i\dot A_i-\sum_j J_{ij}r_j\dot A_j$，把两套参数下的单点微分式相减取导，得
$$
    (\mathcal L\dot A)_i
         =h_i b_i(1-A_i^2)+\sum_j J_{ij}r_j a_{ij}(A_j-C_{ij} A_i)
                          - A_i\left[h_i\dot A_i+\sum_j J_{ij}r_j\dot C_{ij}\right].
$$
第二式沿该页取对数比的计算，乘入 $F$ 时保留乘积导数。两次对 $D_i F$ 的系数都非负。在固定平面外分量后，$r$ 关于各自的区间有联合密度，可先作单调延拓再用正的光滑核卷积，取极限即得 Borel 测试的结论。$Q,P$ 两份有限测度先归一即可作保序耦合，且给定平面外分量后两权积分相同，所以可以在保留该记录的情形下使用。

## 两点式

以下底图连通，原场为零。给定记录，
$$
       K(u,v)=r_u r_v C_{uv},\qquad
       T(u,v)=v_u v_v\langle\operatorname{sgn}Y_u\operatorname{sgn}Y_v\rangle
$$
均用原参数 $J$。固定 $x,y$，只将条件 $X$ 符号改弱到 $t$，写 $H_i=\log(C_{ix}/C'_{ix})$，$H_x=0$。对任意关于 $r$ 不增的非负有界测试 $F$，
$$
 \boxed{\begin{aligned}
  &\mathbb E F\left[K(x,y)H_y+
       \sum_{ij} J_{ij}T(i,y)K(j,x)
                         \Phi(e^{H_i-H_j-d_{ij}})\right]\\
  &\quad+\mathbb E F\sum_{ij}
                T(i,y) K(i,x)\frac{r_j}{r_i}
                                    (J_{ij} C_{ij}-t_{ij} C'_{ij})\\
  &\hspace{22mm}\le
       \mathbb E F\sum_{ij} d_{ij} J_{ij} T(i,y)K(j,x).
 \end{aligned}}                                                     \tag{3}
$$
若 $F$ 光滑且导数有界，右减左恰为
$$
                \mathbb E\sum_i T(i,y) K(i,x)
                                      H_i\,(-D_i F)/r_i .            \tag{4}
$$
常数测试时取等。任意不增测试都可另依赖平面外记录。特别可以限制到任一关于 $Y$ 振幅递增的事件，或乘上另一批 $Y$ 符号的单项式期望。

为证，给 $x$ 一枚 $\epsilon X_x$ 场、$y$ 一枚 $\epsilon Y_y$ 场，保持 $g=h$。其余场先由正数逼近到零。单源图上
$$
   A_i=\tanh(\epsilon r_x) C_{ix},\qquad
      U_i=\tanh(\epsilon r_x) C'_{ix},\qquad
      W_i=\frac{\tanh(\epsilon v_y)}{v_y}T(i,y).
$$
号二点与零场完全相同。$H_i$ 在此与零场两点式相同，且 $0\le H_i\le\sum_{e} d_e$，右边按无向求和。确实沿单条边改变，抽掉该边后写 $w=\tanh(t_{uv} r_u r_v)$，二点为 $(a+b w)/(1+c w)$，其中 $a,b,c\ge0$，故二点对 $\log t_{uv}$ 的对数导数在 $[0,1]$ 中。

在 (2) 先把无场位置的正则化撤去时，固定有限图及固定 $\epsilon$，$H_i$ 一致有界也可从带鬼点的同一单边比较得到。场项中的 $\Phi$ 一致有界。振幅几乎处处为正，故可取极限。然后除以 $\epsilon^2$ 送零。$k_i r_i A_i H_i$ 给 (3) 第一项，$X$ 场位置上 $A_x=U_x$ 且 $H_x=0$，其余各项逐式取极限即得 (3)–(4)。

单边的一阶版本也可直接由 (3) 取极限。对固定无向边 $e=uv$，点表示在原耦合上以 $\log J_e$ 求条件 $X$ 符号导数。则
$$
 \begin{aligned}
     \mathbb E F\left[r_x r_y\dot C_{xy}
        +\sum_{ij} T(i,y)K(i,x)\frac{r_j}{r_i} J_{ij}\dot C_{ij}\right]
     \ \le\
       J_{uv}\mathbb E F\sum_{(i,j)=(u,v),(v,u)}
           T(i,y)\left[K(j,x)-\frac{r_j}{r_i}K(i,x)C_{ij}\right].
                                                                    \tag{5}
 \end{aligned}
$$
中括号非负。对光滑 $F$，右减左为 (4) 中 $H_i$ 换成 $\dot C_{ix}/C_{ix}$。各不等式均在**同一真实温度抽取的表**上比较，右边仍有改动位置与两端的联合读数。
