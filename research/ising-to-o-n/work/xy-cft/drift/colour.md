# 两套重配的全部易轴与重叠增权

**有限图推导，待复核。** 取[易轴标记](crossed.md)的零场铁磁 XY，固定四枚带标签外端。以下同时处理同一物理自旋的易轴和独立副本的两张重叠。记独立两份为 $(X,Y)$ 和 $(X',Y')$，各取单位自旋。取角
$$
       \theta=\alpha+\beta,\qquad \theta'=\alpha-\beta
$$
模 $2\pi$，令
$$
 \begin{aligned}
   A&=\cos\alpha\cos\beta=(X+X')/2,&
   B&=\sin\alpha\sin\beta=(X'-X)/2,\\
   C&=\sin\alpha\cos\beta=(Y+Y')/2,&
   D&=\cos\alpha\sin\beta=(Y-Y')/2.
 \end{aligned}
$$
记 $O=A_a B_b C_c D_d$。给定非负有界 Borel 函数 $F$，取两张表 $U=\cos2\alpha,\ V=\cos2\beta$ 作其自变量。逐点有
$$
         XX'=(U+V)/2,\qquad YY'=(V-U)/2,\qquad
                \cos 2\theta+\cos 2\theta'=2UV .
$$
因此变形由原物理自旋决定。

## 共同重图的实色

仍用 $P=ab|cd,\ Q=ac|bd,\ R=ad|bc$。在 $[W_Q W_R]$ 里以 $Q$ 为 $\beta$ 配对，$R$ 为 $\alpha$ 配对。两套独立抽实际时间，给每个闭圈独立公平的正负号，开放迹的号则固定为
$$
           +ad,\ -bc\quad(\alpha),\qquad
           +ac,\ -bd\quad(\beta).
$$
每个顶点的未用时间另以 $\operatorname{Beta}(1/2,1/2)$ 独立拆成两份，分别取正负号。以 $L_i^\alpha,L_i^\beta$ 记各套带号时间之和。真空情形 $W_{\varnothing}=N_0$，两套没有开放迹，同样抽取闭圈符号与实际时间。则
$$
 \boxed{\begin{aligned}
      16\mathbb E[O F(U,V)]
         &=[W_Q W_R\, E_{Q,R} F(L^\alpha,L^\beta)],\\
        \mathbb E F(U,V)
         &=[N_0^2\,E_{\varnothing,\varnothing} F(L^\alpha,L^\beta)] .
 \end{aligned}}                                                     \tag{1}
$$
右侧的 $E$ 不仅取迹和时间，也对符号以及末份拆分取平均。

确实，取独立均匀的 $\alpha,\beta$ 作先验，$(\theta,\theta')$ 仍为独立均匀。原边作用变为 $2J_{ij}\cos(\alpha_i-\alpha_j)\cos(\beta_i-\beta_j)$。展开到公共边重数 $m$，在每套中把每条边按余弦分量或正弦分量着色。每处配对只连同色。若本地 $r$ 对中两色各有 $r_+,r_-$ 对，则一个给定配对的权为 $1/(2^r r!)$。这是均匀圆周矩的实色配对公式。更精确地，在本地插入 $U_i=2\cos^2\alpha_i-1$ 的函数时，可删去原奇次颜色项，因为它对插入函数仍为奇。偶次项按本地矩归一后
$$
       \cos^2\alpha_i\sim
                   \operatorname{Beta}(r_++1/2,r_-+1/2).
$$
用 $r$ 个参数为一的份额加两枚半份，即可按实色重现此律。$\beta$ 套同样。两套中的 $2^{-\sum_i r_i}$ 共给每边副本 $1/4$，与边的 $2J_{ij}$ 合并正是重数权中的 $J_{ij}/2$，四端时另外给 $1/16$。闭圈颜色有两种选择，开放迹的颜色由外端规定，故恰为 (1)。

## 易轴下的原亏损

设
$$
       F_h(U,V)=\exp\Big(2\sum_i h_i U_i V_i\Big)
$$
允许 $h$ 变号。于是对[真实易轴](axial.md#两个有限图公式)，
$$
 \boxed{\quad
       A_h(a,b;c,d)=
         \frac{[W_Q W_R\,E_{Q,R} F_h(L^\alpha,L^\beta)]}
              {2[N_0^2\,E_{\varnothing,\varnothing} F_h(L^\alpha,L^\beta)]}.
       \quad}                                                       \tag{2}
$$
事实上用 $F_h$ 归一改变概率后，两份仍独立且各自加 $h$ 的易轴。故
$$
   A_h(a,b;c,d)
       =-\tfrac12\mathbb E_h
        [(X_a X_b-X'_a X'_b)(Y_c Y_d-Y'_c Y'_d)]
       =8\mathbb E_h O .
$$
末项由两组中各自交换标签不改读数，因四个折叠量展开后每份 XY 的水平与竖直分量数都须各自为偶。也可交换 $\alpha,\beta$ 并同时交换两套实色。用 (1) 即得 (2)。零处一阶导再给[时间差乘积 (1)](crossed.md#一处插入)，因为闭圈与未用部分的带号时间条件均值都为零。

给定两套配对及各实际时间，先积分未用部分的拆分号以外的大小，即先给定两枚半份之差的绝对值，保留独立公平的符号。记 $L^\alpha=\sum_{\gamma}\sigma_\gamma l_\gamma$，其中开放迹和闭圈各有非负时间表 $l_\gamma$，各顶点另有一枚只在本地的非负表代表未用部分之差的绝对值。对 $L^\beta$ 同样分解，因而 (2) 中最后的符号求和就是两套迹之间的 Ising 配分，耦合为
$$
                  2\sum_i h_i l_\gamma(i) l_{\gamma'}(i),
                    \qquad\gamma\in\alpha,\quad\gamma'\in\beta.
$$
开放迹的号固定，其余按公平号平均。特别 $h\ge0$ 时这些耦合非负。此表达只用一张公共重图。带外端的闭圈律和真空律一般不同，不能从 (2) 直接约掉闭圈配分。

若只给两张重叠加实线性势，取
$$
            F(U,V)=\exp\Big(\tfrac12\sum_i
                          ((s_i-t_i)U_i+(s_i+t_i)V_i)\Big).
$$
此时 (1) 右侧的两套条件期望分开。以 $w$ 表其中一套的系数，给定配对与时间，该套的读数恰为
$$
             e^{\langle w,T^+-T^-\rangle}
             \prod_{\gamma\ \rm 闭圈}\cosh\langle w,l_\gamma\rangle
                  \prod_i I_0(w_i q_i).
$$
这里 $T^\pm$ 分别为两条开放迹的时间，真空时取零，$q_i$ 是未用份额，$I_0$ 为零阶修正贝塞尔函数。
