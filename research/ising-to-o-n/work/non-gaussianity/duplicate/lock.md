# 旋转选择平面后，改变纵窗的预解式精确取等

**研究推导，待复核。** 三维最近邻单位球面，固定有限 $N\ge3$。[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的偶周期热力学极限，假设 W 和可积二荷纪录。在[条件压强](profile.md#归一和结论)的记号中取立方体 $D$ 的主磁窗，$t d^{1/4}$ 留在正紧区间内。第一色给 $tX_1$ 场，第二色仍记 $Y$。下标 $1$ 在 $X_1$ 中代表常数窗。这里沿主窗取任意相应的充分大有限偶周期逼近。

## 结论

令 $0<c\le1$ 固定，在第一、第三轴张成的平面里写
$$
 e=\sqrt c\, e_1+\sqrt{1-c}\, e_3,\qquad
 e'=\sqrt{1-c}\,e_1-\sqrt c\,e_3,\qquad r=1-2/N .
$$
取 $e,e_2$ 平面的整张平方振幅表。抽表时物理场仍沿 $e_1$。给定表后，平面图的纵向为 $e$，场强 $t_c=\sqrt c\,t$。把这张表固定，平面图里改加 $t_c g$ 倍主窗的纵场。对 $D$ 上任何固定实连续 $g$，$\inf g>0$，记横向协方差为 $T^{(c)}_{R,g}$。则在任意固定连续横窗对上，依表概率有
$$
 \boxed{\qquad
 T^{(c)}_{R,g}\ \longrightarrow\
        P^{1/2}\big(I+P^{1/2}M_{g-1}P^{1/2}\big)^{-1}P^{1/2}.
       \qquad}                                                       \tag{1}
$$
$P$ 是 $L^2(\pi)$ 的磁转移算子，$\pi(dx)=F(x)p(x)\,dx$，$p=GF$，$P h=G(hF)/p$。右边的逆存在，括号内算子至少为 $\min(1,\inf g)I$。允许有号横窗。此式也确定了任意固定阶纵窗微分的极限。

另对 $w\in C_c^\infty(D^\circ)$，记
$$
   D_{jk}(w)=\frac1{R^3b_R}\sum_i w(i/R)
                             \big((s_i^j)^2-(s_i^k)^2\big).
$$
有一个未按 $t$ 缩小的混合响应极限，$\operatorname{Cov}_t$ 表原图沿第一色加场后的协方差，
$$
 \boxed{\qquad
 \operatorname{Cov}_t\big(Y_h^2,D_{13}(w)\big)\longrightarrow0,\qquad
 \operatorname{Cov}_t\big(Y_h^2,D_{23}(w)\big)
           \longrightarrow\alpha\int w\,\big(G(hF)\big)^2 .
      \qquad}                                                        \tag{2}
$$
第一项中的 $D_{13}$ 保留场轴，不能只由全横向的一访直接读出。

## 平面中仍有足够大的场

记 $X_\xi^e$ 为把 $X_\xi$ 的自旋方向换成 $e$，用 $A_R^{(c)}(g,h)$ 表[条件压强](profile.md)以 $X^e,Y,t_c$ 定义的函数。读表后 $X^e,Y$ 所在的平面和余下块条件独立，余下块按 $t\sqrt{1-c}\,X^{e'}_1$ 倾斜。$c=1$ 时这个倾斜为零。要求严格正的只是 $c$。

[条件压强 (1)–(3)](profile.md#归一和结论)及[首阶涨落 (1)](response.md#两个读数)都仍然成立。以下核实用到抽表律的三处。

* 物理场的累积量估计从第一色出发，读 $X_\xi^e,Y_h$ 仍由[有号大场 (1)](../continuation/response/ising.md#单层与实场)上控。以 $t_c K_R(1,\xi)$ 作 $X_\xi^e$ 的中心。场轴投影正好是 $\sqrt c$，即真实线性预报。特别条件压强正规性的随机界仍有任意固定指数矩，且[联合压强计算 (2)](response.md#物理压强和逐表压强)同样成立。
* 令 $T$ 为 $e,e_2$ 平面投影减去 $2I/N$。由[极点预测 (8)](../blocktilt/pole.md#临界应用)，平面表可读的中心化张量除以 $t$，在二次均值下预测 $r\sqrt c\,(X_1^e)^\circ-(2/N)\sqrt{1-c}\,(X_1^{e'})^\circ$。圈号表示在物理场下减均值。因两项在给定表后独立，平面项的条件方差在均值趋零。固定 $c>0$ 即够。再同样使用平面 Ginibre 得到所有受主窗支配的纵窗。
* $Y_h$ 的条件均值为零，二、四阶矩仍按同一个物理律平均。由此 $T^{(c)}_{R,1}\to P$，且
  $$
       U_R^{(c)}(h,h)=t_c\big(T^{(c)}_{R,1}(h,h)-K_R(h,h)\big)
  $$
  有所有固定强度的指数矩一致有界。

因此在任一条件压强与涨落的共同极限中，写 $B^{(c)}_1(\xi;h,h)$ 为其横向协方差在纵窗 $1$ 处沿 $\xi$ 的负导数。由[涨落与纵向读数的协方差](response.md#逐表的四次下界)及[导数下界](profile.md#纵窗的正导数)，对 $\xi\ge0$，
$$
 \begin{aligned}
 \lim_R\mathbb E_t[U_R^{(c)}(h,h)(X_\xi^e)^\circ]
        &=\mathbb E B^{(c)}_1(\xi;h,h)
                \ \ge\ \int\xi(P h)^2\,d\pi .                       \tag{3}
 \end{aligned}
$$
左边可先把纵向读数换成条件均值。实际中心与线性预报相差 $O(t^3d)=o(1)$。

## 两种角度夹住未定的响应

先取 $w\ge0$，置
$$
 \xi=\alpha w p/F,\qquad
 D_T(w)=\frac1{R^3 b_R}\sum_i w(i/R)s_i^{\mathsf T}T s_i,\qquad
 L=\int \xi(P h)^2\,d\pi=\alpha\int w\,G(hF)^2 .
$$
主特征窗在闭盒上有正下界，且 $p/F$ 为正常数。用[变窗预测 (2)](../blocktilt/shift.md#有限图上的命题)，中心化后有
$$
   \frac{D_T(w)^\circ}t
       =r\sqrt c\,(X_\xi^e)^\circ
          -\frac2N\sqrt{1-c}\,(X_\xi^{e'})^\circ+o_{L^2}(1).         \tag{4}
$$
具体地，对含场方向和任一垂直方向的平方差、交乘用该文的实虚部。对垂直子空间的无迹实对称型，用两个平方差相减以及转轴。目标磁窗的连续密度为 $\alpha w p$，格点采用 $\xi f$。它受主窗支配，且在磁窗单位的二次范数收敛到目标密度，故该文所需零场混合矩仍成立。又由[两对正性 (1)](../summable/average.md#两对变量的正性)得两份四阶亏损及混合量都为 $O(d)$，故满足小量要求。这里无须支撑外的额外取列。

因为 $D_T(w)$ 只读表，
$$
    \operatorname{Cov}_t(Y_h^2,D_T(w))
            =\mathbb E_t\left[U_R^{(c)}(h,h)
                                       \frac{D_T(w)^\circ}{t_c}\right] .
$$
给定表后两块独立，所以
$$
   \mathbb E_t[U_R^{(c)}(h,h)(X_\xi^{e'})^\circ]
      = t_c\operatorname{Cov}_t(Y_h^2,X_\xi^{e'})
      = O(t^2 d)=o(1).
$$
末式用横向反号及物理三阶累积量界。由 (3)、(4) 和涨落的一致二次矩，得到
$$
      \lim_R\operatorname{Cov}_t(Y_h^2,D_T(w))
                       = r\,\mathbb E B^{(c)}_1(\xi;h,h)\ge r L       \tag{5}
$$
沿所取共同极限成立。

另一方面，记 $a_R=\operatorname{Cov}_t(Y_h^2,D_{13}(w))$，$b'_R=\operatorname{Cov}_t(Y_h^2,D_{23}(w))$。沿第三轴反号去掉 $T$ 的交叉项，第三轴以后的颜色对称且 $\operatorname{tr}T=0$，故有限图上恰有
$$
       \operatorname{Cov}_t(Y_h^2,D_T(w))
                       =(c-2/N)a_R+r b'_R .                         \tag{6}
$$
此处 $b'_R\to L$。取 $z_i=s_i^2+\mathrm i s_i^3$，
$Q=\sum_i w(i/R) z_i^2/(R^3b_R)$，则 $b'_R=\mathbb E_t[Q\bar z_{fh}^2]/2$，其中 $z_{fh}=\sum_i f_i h(i/R)z_i$。这是带场一访。由[主窗的一访换序 (2)](../largefield/row.md#在主窗上先读一条新桥)及其[三、四分量版本](../continuation/link/response.md#读一条新桥的平均值)，它与零场一访差 $o(1)$。确实两端绝对值都受主窗支配，因而主窗上用 $1+S^2$ 加权的总变差比较也控制本项，$S$ 是按 $w$ 加权的实际时间。零场极限即 $L$。

在 (5)、(6) 中分别取 $c=1$ 和 $c=1/N$，可沿任一子列同时再取极限。两次系数 $c-2/N$ 异号，故 $a_R\to0$。由线性扩至实 $w$，证明 (2)。

## 从负导数取等到全部预解式

现在回到任意固定 $c>0$。由 (5)、(6) 已有 $\mathbb E B^{(c)}_1(\xi;h,h)=L$。而[导数下界 (2)](profile.md#纵窗的正导数)逐表成立，故
$$
          B^{(c)}_1(\xi;h,h)=\langle h,P M_\xi P h\rangle_\pi
                    \quad\text{几乎处处}.                          \tag{7}
$$
先对可数稠密测试同时使用。对一般非负连续 $\xi$，用一列内支非负窗逼近它在开盒的值并保持一致有界。$B^{(c)}_1$ 由[三个位置的正测度](profile.md#三个位置的正测度)表示，第一边缘为 $\pi$，边界没有质量。因此 (7) 也对这些 $\xi$ 成立，再以线性和一致范数连续性延拓。

省略上标 $c$。极限中 $(g,h)\mapsto T_g(h,h)$ 在实域联合凸，因为它是
$$
         2u^{-2}\left(A_*(g,u h)-\int g\,d\pi\right)
$$
在 $u\to0$ 的极限。用它在 $(1,k)$ 的切平面，任取实窗 $k$，
$$
        T_g(h,h)\ \ge\
            2\langle h,P k\rangle_\pi
                 -\langle k,P k\rangle_\pi
                 -\langle P k,M_{g-1}P k\rangle_\pi .
$$
对 $P^{1/2}k$ 取上确界配方，给 (1) 右边作下界。若 $g\ge1$，[预解式比较 (3)](profile.md#归一和结论)恰好给反向。对任意严格正的 $g$，沿 $g+s$ 的实参数作解析延拓，从充分大的 $s$ 回到零。故极限唯一，原列依概率收敛。相同的全纯紧性和唯一性给任意固定有限组方向的导数收敛。这就证明 (1)。

例如给定第一位置的三点正测度在 (7) 中取等以后，其余两位置按 $P$ 条件独立。以上结论还没有说明用新纵场把格点割集全部钉住时的极限。先取格距极限再让某区域的 $g$ 趋于无穷，只能直接使用连续核的预解式。
