# 添加端场对虚角扭矩和逐荷比值的影响

在有限铁磁 XY 图上放三组非负场 $u,w,v$，允许支撑重合。记 $Z(u,b;z)$ 为场项取 $\sum_i u_i\cos(\theta_i-\mathrm i z)+\sum_i b_i\cos\theta_i$ 时的配分函数。令
$$
 F_b(z)=\log\frac{Z(u,b;z)}{Z(u,b;0)},\quad T_b=u^\mathsf T K_{u+b} b,\quad
 B=u^\mathsf T K_{u+w+v}v,\quad K_h(i,j)=\langle\sin\theta_i\sin\theta_j\rangle_h .
$$
核只在同向实场计算。下标 $+,-$ 分别表示 $b=w+v,w$。写 $Z(u,b;z)=\sum_j a_j e^{jz}$，$J_b(q)=\log(a_0/a_q)$。

**定理。** 对所有 $z\ge0$，
$$
 \boxed{\quad 0\le F_+'(z)-F_-'(z)\le B\sinh z,\qquad
          0\le F_+(z)-F_-(z)\le B(\cosh z-1).\quad}                    \tag{1}
$$
尤其 $0\le T_+-T_-\le B$。只用**加场之后**两指定组之间的直接响应，就能控制撤去整组场所损失的虚角增压。相比[带背景的混合压强](../ising-ii/weak.md)式 (14)，这里同时控制虚角和它的一阶导数。

任取固定 $A>0$。若 $T=T_-$ 充分大，$B\le T$，则所有 $|q|\le AT$ 同时满足
$$
 \boxed{\qquad 0\le J_-(q)-J_+(q)\le C_A(B+1)\frac{q^2}{T^2}.\qquad} \tag{2}
$$
若 $B=o(T)$，直到固定荷，代价误差都是 $o(q^2/T)$。场强与体积均不进入常数。

## 两份展开

允许各场腿 $\alpha$ 的角为 $\mathrm i a_\alpha$，$a_\alpha\in\mathbb R$。角括号按此复权归一化，分母由 Fourier 展开严格为正。记
$$
 R_i(c)=\left\langle\frac{\sin(\theta_i-\mathrm i c)}{\mathrm i}\right\rangle,\qquad
 \mathcal A=\{c\}\cup\{a_\alpha\}_\alpha .
$$
在第 $j$ 点增加强度 $s$、角为 $\mathrm i b$ 的场时有
$$
 \partial_s R_i(c)\le0\quad (b\le\min\mathcal A),\qquad
 \partial_s R_i(c)\ge0\quad (b\ge\max\mathcal A) .                     \tag{3}
$$
写两份独立角为 $x+y,x-y$，以乘积概率 Haar 积分。协方差是两份差乘积期望的一半，故
$$
 \partial_s R_i(c)
 =-2\left\langle
 \cos(x_i-\mathrm i c)\frac{\sin(x_j-\mathrm i b)}{\mathrm i}
                      \sin y_i\sin y_j\right\rangle_{\rm double}.
$$
双份指数为普通边 $2J_{kl}\cos(x_k-x_l)\cos(y_k-y_l)$
与场腿 $2h_\alpha\cos(x_{i(\alpha)}-\mathrm i a_\alpha)\cos y_{i(\alpha)}$ 之和，这里 $i(\alpha),h_\alpha$ 表示内端、强度。按次数展开，系数非负，$x,y$ 积分分离，有限图上展开绝对收敛。

先把标记腿都当成余弦腿。每个余弦按两个方向分开，普通边给一正一负半边，外腿在内端只有一个符号 $\sigma=\pm1$。积分要求每个内点的符号平衡。给定平衡定向，在内点均匀配对正负半边。每点配对数只依赖次数。给定无向配对，圈及开迹的走向可独立选择，开迹的两个端点符号相反。没有可行定向时，改正弦后仍为零。

在 $y$ 积分里没有偏移，两条标记正弦腿给因子 $-\sigma_i\sigma_j$，方向平均就是两腿互配的指示函数。在 $x$ 积分里，外腿的权另乘 $e^{a\sigma}$，标记腿取参数 $c,b$。把 $j$ 腿的余弦换成正弦除以 $\mathrm i$ 给因子 $-\sigma_j$。若配对终点参数为 $a$，则两走向的加权平均给 $\tanh(a-b)$。这里 $a\in\mathcal A\cup\{b\}$，包括配到 $i$ 腿的情形。连同前面的负号就得到 (3)。两标记腿的内端重合时仍按不同外腿计算。

令 $b_s=w+s v$，$0\le s\le1$，读数 $R_i$ 在 $(u,b_s)$ 中取。整体平移给
$$
 F_{b_s}'(z)=-\sum_i u_i R_i(z)=\sum_i (b_s)_i R_i(0).
$$
取新增场的参数为零，在 (3) 中分别用 $c=z,0$。第一个表达式随 $s$ 不减，第二个表达式中 $w$ 部分随 $s$ 不增。故
$$
 0\le F_+'(z)-F_-'(z)\le\sum_i v_i R_i(0)\big|_{s=1}.
$$
右端在 $v$ 组角上作一次标记。由[带标记的角因子](../walsh/finite/release.md)式 (4)，其有限逼近为
$$
 \sinh z\sum_\ell\frac{b_\ell}{1+p_\ell(\cosh z-1)},\qquad
 b_\ell\ge0,\quad 0\le p_\ell\le\tfrac12,\quad \sum_\ell b_\ell\longrightarrow B.
$$
该式是三个标签在有限 Laurent 多项式中的恒等式，代入纯虚角并在固定 $z$ 去逼近合法，分母为正。也可在[开路公式](../lee/screen.md)式 (2) 只标记 $u,v$ 之间的路，余图配分比由纯虚偏移单调性控制。由此得 (1)，令 $z\downarrow0$ 后得曲率界。

## 鞍点余项在原点的二阶消失

对任一对端场写 $S=T_b$，$F=F_b$，$P_j=a_j/Z(u,b;0)$。对实数 $|z|\le K$ 定义
$$
 H(z)=\frac{\sqrt S}{2\pi}\int_{-\pi}^{\pi}
          \left(\sum_j P_j e^{j(z+\mathrm i y)-F(z)}\right)
                      e^{-\mathrm i y F'(z)}\,dy .
$$
$H$ 实且偶。对充分大的 $S$，一致有
$$
 c_K\le H(z)\le C_K,\qquad |H''(z)|\le C_K.                             \tag{4}
$$
由[两标签角分解](../lee/phase/angle.md)，可对有限个独立 Bernoulli 差的和证明，再取紧集极限。每对差取同一成功率 $a$，角因子参数为 $2a(1-a)$，总和为 $S$。倾斜后两颗 Bernoulli 的赔率各乘 $e^{\pm z}$，总方差 $F''(z)\asymp_K S$。把每颗的符号和中心化并入特征函数 $\phi_j$，其方差记 $v_j$。有
$$
 |\phi_j|\le e^{-2v_j\sin^2(y/2)},\qquad
 |\partial_z^r\phi_j|\le C v_j y^2\quad(r=1,2,\ |y|\le\pi).
$$
后式由 $\phi_j=(1-p+p e^{\pm\mathrm i y})e^{\mp\mathrm i p y}$ 微分，$p'=\pm p(1-p)$，$|p''|\le p(1-p)$，常数项和线性项消去。乘积中去掉任意两颗至多损失 $1/2$ 的总方差。因此二次导数的积分被
$C_K\sqrt S\int(S y^2+S^2 y^4)e^{-c_K S y^2}\,dy$ 控制。对原乘积，固定 $a=y\sqrt S$ 时每颗的中心对数展开给总和
$$
 -F''(z)a^2/(2S)+O_K(|a|^3/\sqrt S).
$$
这是因为绝对三阶中心矩不超过方差。以 $e^{-c_K a^2}$ 控制尾部，得到
$H(z)=\sqrt{S/(2\pi F''(z))}+o_K(1)$，证明 (4)。逼近至极限时 $F$ 在实紧区间的导数及积分核的所需导数均收敛。

给定 $0\le q\le AS$，由[整数流二倍估计](../continuity/cumulant.md)有 $F(z)\ge Sz^2/2$，故凸性给 $F'(z)\ge Sz/2$ 对 $z>0$ 成立。取唯一的 $z_q\in[0,2q/S]$ 使 $F'(z_q)=q$。在此点用 Fourier 反演及 (4) 的偶性，得到
$$
 J_b(q)=I_b(q)+O_A(q^2/S^2),\qquad
 I_b(q)=\sup_{z\in\mathbb R}(qz-F_b(z)).                               \tag{5}
$$
具体余项为 $\log H(0)-\log H(z_q)$。这也给 $I_b(q)\asymp_A q^2/S$，用 $F''\asymp_A S$ 即可。

现在 $T\le T_+\le2T$。在负号系统的鞍点用 (1)，
$$
 0\le I_-(q)-I_+(q)\le B(\cosh z_{q,-}-1)\le C_A B q^2/T^2 .
$$
逐荷代价本身的单调性来自 Ginibre 不等式，将两组端场接到两个可积分的角，$a_q/a_0$ 恰为这两个角的 $q$ 次谐波相关。于是 (5) 给 (2)。负荷由反射得到。有限个场趋于无穷而实现固定角时，先用有限场结论再取极限，所用参数只涉及两组之间的有限曲率和直接响应。
