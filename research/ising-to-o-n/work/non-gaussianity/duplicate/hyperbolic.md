# 实角和纯虚角同时检验四次系数

**研究推导，待复核。** 三维最近邻单位球面，固定有限 $N\ge3$，在偶周期磁化率端点先取热力学极限，再用 W 和可积二荷纪录上[固定强场平面表](lock.md)的主窗子列。沿用[角流的四次正性](jump.md#跳跃项)的实 $q=P h$、$L=P^{-1}-I$、$R_g=L+M_g$、$C_g(q)$。结论是该页 (6) 中的量与 $g$ 无关，
$$
 \boxed{\qquad
        C_g(q)-3\int g q^4\,d\pi
                   = C_1(q)-3\int q^4\,d\pi
                      \qquad (g\in C(D),\ \inf g>0).
             \qquad}                                                \tag{1}
$$
这是任意联合极限中逐样本的结论，没有把 $C_1(q)$ 设为确定量。因而[跳跃项的双侧界 (7)](jump.md#改变纵窗)适用于所有严格正纵窗。

## 有限 XY 图上的相反比较

允许任意非负内边及任意个外端标签。外端角为 $\eta$，期望记作 $\langle\,\cdot\,\rangle_\eta$，纯虚标签角时用同一复积分及真实配分作分母。记内部角为 $\theta$。对任意整数荷 $p$，有
$$
 \begin{aligned}
 \langle\cos(p\cdot\theta-v)\rangle_\eta
 &\le\langle\cos(p\cdot\theta)\rangle_0
                                 &&(\eta,v\ \text{全实}),\\
 \langle\cos(p\cdot\theta-v)\rangle_\eta
 &\ge\langle\cos(p\cdot\theta)\rangle_0
                                 &&(\eta,v\ \text{全为纯虚}).
 \end{aligned}                                                       \tag{2}
$$
两式的期望都是实数，纯虚标签角时配分严格正，直接用各边的 Fourier 展开即可。比较取自[正边界极端性](../../continuity/order.md#正边界的极端性与四单位电荷)的同一份平方公式。确实，将零角份的内部自旋写作 $a-b$，偏角份写作 $a+b$。在两角中外标签都取 $\eta/2$，只有内部角按 Haar 积分。两个配分之积乘右边减左边的差，恰为
$$
 2\sum_{n\in\mathbb N^{E}}
       \prod_e\frac{(2J_e)^{n_e}}{n_e!}
        \left[\int \sin(p\cdot a-v/2)
                   \prod_e\cos(\nabla_e a)^{n_e}\,da\right]^2 .
$$
当全部偏角纯虚时，把内部角反号就看到括号和其复共轭互为相反数。平方是普通复平方，于是符号反转。固定图及有限参数上展开绝对收敛。

## 在横向线性响应的方向读磁化

写 $k=R_g q$，因而 $T_g k=q$。取连续 $w\ge0$。对实或纯虚的小 $u$，将纵横两源 $(g,u k)$ 写为正幅度 $\sqrt{g^2+u^2 k^2}$ 和端角 $\arctan(u k/g)$。读数方向取
$$
  (\sqrt{1-u^2 q^2},\,u q)
             =\big(\cos(\arcsin(u q)),\sin(\arcsin(u q))\big).
$$
所有分支均从零延拓。每点纵横磁源还乘着同一平面的实际半径和 $t_c$ 倍主窗，半径非负。将 (2) 应用于各点单荷，按 $w$ 乘主窗权相加再除以 $t_c$。在极限 $A_*$ 上得到
$$
  F(u)=D A_*(g,u k)
             \left[(w\sqrt{1-u^2q^2},u w q)\right]
     \begin{cases}
        \le\int w\,d\pi & u\ \text{实},\\
        \ge\int w\,d\pi & u\ \text{纯虚}.
     \end{cases}                                                     \tag{3}
$$
右端在取极限前为正幅度对齐后纵磁化的读数，用[纵向线性](profile.md#纵向线性和横向确定性)即得。所用解析窗可用逐阶多项式逼近，锥内一致上界及方向微分界见[条件压强正规性](profile.md#条件压强的正规性)。也可在固定小圆盘上先对两边各自抽出全纯极限，再用泰勒系数识别。

由横向反号，$F$ 是偶函数。二次系数为
$$
 -\tfrac12\int w q^2d\pi
          +\tfrac12\partial_w T_g(k,k)+T_g(k,wq)=0
$$
因为[精确预解式 (1)](lock.md#结论)给 $\partial_w T_g(k,k)=-\int w q^2d\pi$。四次系数为
$$
              [u^4]F=\tfrac18\int w q^4d\pi
                           -\tfrac1{24}\partial_w C_g(q).           \tag{4}
$$
此导数保持 $q$ 固定。具体地，常数项的纵向读数在四次给 $-\int wq^4d\pi/8$，二次响应与纵向读数的二次项给 $+\int wq^4d\pi/4$。余下在四次型中对 $g$ 求导的项，以及将四枚输入中任一枚 $k$ 换成 $wq$ 的项，恰合成 (4) 最后一个导数，因 $R_{g+s w}q=k+s wq$。

实轴和虚轴的四次幂同号，故 (3) 迫使 (4) 为零。对 $w$ 线性延拓，再沿严格正锥的线段积分得到 (1)。先对可数稠密测试使用，再以一致范数延拓，所用 $\|Ph\|_\infty\le\|h\|_\infty$ 及方向微分界保证同一全测事件可用。

取 $g=\lambda$ 为任意正常数，给场边角速度 $\phi=q+Lq/\lambda$。则[整数角流的四次式](jump.md#场边贡献)在扣去 $\lambda^{-3}\int (Lq)^4 d\pi$ 后也与 $\lambda$ 无关。这个恒等式没有单独保证这一差为零。比较实轴和纯虚轴的下一项为六次，符号已相反，不能将同一推理逐阶照搬。
