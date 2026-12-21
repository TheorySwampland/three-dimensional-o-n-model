# 在停止前缀的补集安放两个小偶极

**研究推导，待复核。** 在[任意停止后的一访](active.md)中有个困难。外加探针损失只控制异常点的体积，而未来时间选点可以依赖前缀。本页在没有纯接触子列的磁高斯反设下证明一个二访界。下一页将给[任意停时后的体积估计](volume.md)。

## 格点输入

取三维最近邻临界自由 XY，先在有限自由盒工作，再取自由穷竭。记全格
$$
       G(z)=\langle z_0\bar z_z\rangle,\quad
       g_r=G(r e_1),\quad b_r^2=\langle z_0^2\bar z_{r e_1}^2\rangle,
       \quad q_r=b_r/g_r,\qquad X_r=\sum_{Q_r}G .
$$
距离用最大范数。假定磁场满足 [W 且无纯接触子列](../spectrum/transfer.md#普通二点与荷二的区间比较)。以下只用三个推论，
$$
 \begin{gathered}
     g_r\asymp X_r/r^3,\qquad g_D\lesssim(r/D)g_r,\\
     b_r\lesssim(D/r)^\lambda b_D\quad\text{某个 }3/2<\lambda<3,\\
     q_D\lesssim q_r\lesssim_\epsilon(D/r)^\epsilon q_D
                         \quad(\epsilon>0,\ 1\le r\le D).
 \end{gathered}                                                       \tag{1}
$$
第二个普通二点比较用[滑动红外](../../infrared/scale.md)。特别是在每个固定倍率壳内，实际 $G$ 与相应轴值双向可比，$q$ 也有固定倍率比较。

在任意有限子图中各点可先有剩余半径 $0\le p_i\le1$。记
$$
       C(P)=\left(\prod_i p_i^{|P_i|}\right)
          \left\langle z^P\right\rangle_p,\quad
       F_{ij}=C(i-j),\quad U_x(i,j)=C(2x-i-j),
$$
期望按边强 $\beta_\chi p_i p_j$，点名代表一枚正荷。若有异号同点，按原来每根标签乘半径，仍保留两枚标签。一般全格原始读数加下标 $\infty$，可用 Ginibre 及非负性逐项控制 $C$。全格有
$$
            U_{x,\infty}(i,j)\lesssim b_r g_D,\qquad
            r=1\vee\min(|x-i|,|x-j|),\quad
            D=1\vee\max(|x-i|,|x-j|).                               \tag{2}
$$
这是[多标记近腿界 (1)](../../embedding/association/residence-power.md#结论)，其中平滑参数取 $\lambda-3/2$，由 (1) 其平滑量开根后的格点单位至多 $C b_r$。因而当两腿都至少长 $l$ 时，右边至多 $C q_s g_l^2$，只要 $1\le s\le l$。

## 两点各有一小段未削弱

令 $s,l$ 为正整数，$l\ge C_0s$，$C_0$ 充分大。取四个两两相距至少 $l$ 的点 $a,t,x,y$。$a$ 是原起点，暂不参与当前图的估计。$t$ 是终点，$u$ 是任意活动点。假定 $x,y$ 各自周围半径 $C_1s$ 的格盒仍全部在图内，且其中 $p=1$。$C_1$ 为固定的大常数，先于 $C_0$ 选取。置
$$
       v=x+s e_1,\qquad w=y+s e_1,\qquad
       M=g_s,\quad A=g_l,\quad Q=q_s .
$$
则
$$
 \boxed{\begin{aligned}
 C(2x-2y+t-u)
   &\lesssim Q^2 A^2(F_{ut}+F_{ux}+F_{uw})\\
   &\quad+\frac{Q A^2}{M}U_x(u,v)
                   +\frac{Q A^3}{M^2}U_x(u,y).
 \end{aligned}}                                                       \tag{3}
$$
不要求 $u$ 与任何点分开，也不要求 $F_{xy}$ 有下界。特别即使 $F_{ut}$ 很小，也不在右边除以它。前四项中至少一个标记位置及其局部辅助点消失，最后一项则保留两次短腿与长腿之比。

先有 $F_{xv},F_{wy}\gtrsim M$。只须保留未削弱小盒，由[未出界开链的披露](../../embedding/association/probe-mirror.md#披露后的精确读数)及[六面预测](../mirror/window.md#穿过窗口与绕开窗口)，相对全格二点分别至多损失 $C g_{\lfloor C_1s/2\rfloor}$，取大 $C_1$ 即可。此比较用于固定的小盒自由图，估计它时可另从全格作穷竭。令
$$
                 B=x-v+w-y .
$$
Ginibre 给 $C(B)+C(x-v-w+y)\ge 2 F_{xv}F_{wy}$，另一项由 Wick 至多 $F_{xv}F_{wy}+C A^2$。由 $A/M\lesssim s/l$，取大 $C_0$ 得
$$
                             C(B)\gtrsim M^2 .                        \tag{4}
$$
这一步借用[辅助偶极](../../large-charge/dipole.md)的方法。两个辅助点都选在未削弱处，偶极相互之间可以有任意削弱。

另有以下全格六点上界，
$$
                    C_\infty(2x-2y-v+w)\lesssim Q^2 A M^2 .         \tag{5}
$$
确实令 $D=|x-y|$，对全格用[荷二交换 (2)](../../large-charge/labelexchange.md#三角不等式)或[两表差向反转 (5)](../../embedding/association/harmonic-hidden.md#普通端移动与背景配对)。由普通四点配对，
$$
 \begin{aligned}
 G(x-y) C_\infty(2x-2y-v+w)
        &\lesssim b_D^2 M^2+U_{x,\infty}(v,y)\,U_{y,\infty}(w,x)\\
        &\lesssim Q^2 g_D^2 M^2 .
 \end{aligned}
$$
最后用 (1)、(2)；实际 $G(x-y)\gtrsim g_D$。这一分母仅在全格出现。除掉后得到 (5)。

## 从第一枚标记出发

把 $P=2x-2y+t-u$ 与 $B$ 置于两个副本。在差方向保留 $x-y+t-u+v-w$，从 $x$ 作[开迹反转 (3)](../../large-charge/dipole.md#输入和交换)，目的地有 $y,u,w$ 三种。若同点仍按外端标签区分，已约去的同点标签只在未削弱处。两表合计的半径因子始终相同。得到
$$
 \begin{aligned}
    C(P) C(B)
    \ \le{}& C(x-y+t-u) C(2x-2y-v+w)\\
       &+ C(x-2y+t) C(2x-v+w-y-u)\\
       &+ C(x-2y+t+w-u) C(2x-v-y).                                 \tag{6}
 \end{aligned}
$$
三行的估计如下。

* 第一行用 (5)。普通四点按两种配对之和至多 $C A(F_{ut}+F_{ux})$。
* 第二行第一因子至多 $C Q A^2$。在后一表中先把一枚普通正腿 $w$ 配掉，有
$$
 \begin{aligned}
 C(2x-v+w-y-u)
   &\le F_{wy}U_x(v,u)+F_{wu}U_x(v,y)+F_{wv}U_x(y,u)\\
   &\lesssim M U_x(u,v)+Q M A F_{wu}+A U_x(u,y).
 \end{aligned}
$$
* 第三行第二因子至多 $C Q M A$。第一因子按 $u$ 的搭档分类，
$$
 \begin{aligned}
  C(x-2y+t+w-u)
    &\le F_{xu} U_y(t,w)+ F_{tu}U_y(x,w)+F_{wu}U_y(x,t)\\
    &\lesssim Q M A (F_{xu}+F_{tu})+Q A^2 F_{wu}.
 \end{aligned}
$$

除以 (4)，用 $A\lesssim M$，即得 (3)。以上各步没有按当前图与原图的行和之比付费。

## 对同一停时的总量

固定从 $a$ 开始的普通桥，在到达步上按已读前缀停止，未读本次的时间和是否终止。允许外加随机性、筛选和未停；规则可以带任意固定位置参数。按[换终点 (2)](active.md#截止到任一前缀)用未代入后段终点的测度 $\nu_a$。记 $\mathcal P$ 为从起点至停处的全部步列位置。对任意固定 $i,j$，
$$
 \int F_{ui}\,d\nu_a\le G(a-i),\qquad
 \int U_j(u,i)\,d\nu_a\le U_{j,\infty}(a,i).                           \tag{7}
$$
第二个不等式只须在 $a\to i$ 的桥上保留停后在 $j$ 的实际时间，再放大到全程。它是完整的二荷三点尺度。对同一个已选规则，(7) 可以分别在不同的 $i$ 使用，包括规则中带有原拟终点 $t$ 作为确定参数的情形。

设 $\mathcal D$ 为停止时选的随机集合，距 $\mathcal P$ 至少 $2C_1s$，$|\mathcal D|\le n$。位于一个固定的 $N$ 点区域内，距有限图外部至少 $2C_1s$。令撇号表示只取 $a,t,x,y$ 两两相距至少 $l$ 的项。则
$$
 \boxed{\quad
    \int\sum_{x,y\in\mathcal D}' C(2x-2y+t-u)\,d\nu_a
       \lesssim Q^2 A^3 N^2\left(\frac nN+\frac{s^2}{l^2}\right).
 \quad}                                                             \tag{8}
$$
确实 (3) 中的三个 $F$ 和第一枚 $U$ 各自只依赖 $x,y$ 中至多一个，连同其辅助点。另一个坐标在积分前逐样本至多有 $n$ 种选择。去掉尚余的集合限制后，(7) 给每个 $F$ 的积分至多 $C A$，$U_x(u,v)$ 的积分至多 $C Q M A$。若两坐标都保留，则 $U_x(u,y)$ 的积分至多 $C Q A^2$，故这一项的代价多一个 $(A/M)^2\lesssim(s/l)^2$。这就是 (8) 中的两种小量。使用固定平移得到 $v,w$，未让这两个辅助点依赖停止前的随机性。
