# 角流的四次正性控制协方差涨落中的余项

**研究推导，待复核。** 三维最近邻单位球面，固定有限 $N\ge3$，按[旋转选平面](lock.md)在偶周期磁化率端点先取热力学极限，再取 W 和可积二荷纪录下的主窗子列。固定 $0<c\le1$，按物理 $tX_1$ 场取平面表，所取平面中的实际纵场强度为 $t_c=\sqrt c\,t$。本页只在这种表上的铁磁 XY 图使用[整数电流的四阶正性](../../continuity/cumulant.md#四阶张量)。

## 跳跃项

在 $L^2(\pi)$ 用[磁转移算子](profile.md#归一和结论) $P$，写
$$
 L=P^{-1}-I,\qquad R_g=L+M_g,\qquad T_g=R_g^{-1},
       \qquad g\in C(D),\quad \inf g>0 .
$$
$P$ 单射，因正 Yukawa 混合的 Fourier 核在原点外严格正，取 $Fh$ 作磁测试，且主窗 $F$ 在闭盒有正底。由[精确预解式 (1)](lock.md#结论)，$T_g$ 就是改变纵窗后的横向协方差极限。取实 $h\in C(D)$ 和
$$
          q=P h,\qquad R_g q=h+(g-1)q .
$$
$q$ 连续，因为核在紧区平方可积。对任一[条件压强](profile.md)极限 $A_*$，记
$$
 \begin{gathered}
 C_g(q)=-\left.\frac{d^4}{du^4}\right|_{u=0} A_*(g,u R_g q),\\
 \mathcal E(v)=\|L^{1/2}v\|_2^2,\qquad
 J(q)=4\langle q^3,Lq\rangle_\pi-3\mathcal E(q^2).
 \end{gathered}
$$
$C_1(q)$ 即[涨落等式 (1)](response.md#两个读数)中测试 $h$ 的 $C(h)$。$q^2$ 有有限能量，且几乎必然
$$
 \boxed{\qquad
       0\le C_1(q)-3\|P^{-1/2}q^2\|_2^2\le J(q).
        \qquad}                                                      \tag{1}
$$
右边有纯二点表示。令 $P_\lambda=\lambda T_\lambda$，其中纵窗为常数 $\lambda>0$，它是非负的自伴 Markov 核，因为 $T_\lambda$ 保正且 $\lambda T_\lambda 1=1$。则
$$
 J(q)=\lim_{\lambda\to\infty}\frac{\lambda}2
           \iint (q(x)-q(y))^4\,\pi(dx)P_\lambda(x,dy).              \tag{2}
$$
事实上 $L_\lambda=\lambda(I-P_\lambda)$ 在谱变量 $l$ 上等于 $\lambda l/(\lambda+l)$。将右边四次幂展开得 $4\langle q^3,L_\lambda q\rangle_\pi-3\langle q^2,L_\lambda q^2\rangle_\pi$。首项有极限，由非负性和谱单调收敛即得 $q^2$ 有限能量及 (2)。

在[联合涨落](response.md#逐表的四次下界)的极限上，$\mathcal H$ 表全部纵向磁读数 $H(\xi)$ 的闭线性张成。则
$$
 \boxed{\qquad
  0\le\mathbb E\left|U(h,h)-\operatorname{proj}_{\mathcal H}U(h,h)\right|^2
             \le J(q)/3 .
       \qquad}                                                       \tag{3}
$$
这里 $U$ 已按该平面实际的 $t_c$ 定标。对 $\xi\in C(D)$，由[负导数取等 (7)](lock.md#从负导数取等到全部预解式)，投影与 $H(\xi)$ 的内积为 $\int \xi q^2\,d\pi$，故投影的平方范数为 $\|P^{-1/2}q^2\|_2^2$。这给 (1) 首个不等式，因为[逐表下界 (4)](response.md#逐表的四次下界)也可对全部 $\xi$ 取上确界。另一方面 $\mathbb E U(h,h)^2=\mathbb E C_1(q)/3$，得到 (1) 后半就得到 (3)。

## 场边贡献

下面证明对任意 $g>0$，
$$
            C_g(q)\le 3\int g q^4\,d\pi+4\langle q^3,Lq\rangle_\pi .
                                                                      \tag{4}
$$
先固定表，按条件图实纵场 $t_c g$ 倍主窗，用每个格点到固定零角标签的一条场边实现。令 $I_\phi$ 为场边整数电流按实窗 $\phi$ 的和，$N_b$ 为边 $b$ 的总重数。所有矩都在固定表的条件流上算。配分比按场边角 $u\phi$ 的对数除以 $t_c^2$ 为
$$
    A(g\cos(u\phi),g\sin(u\phi))-A(g,0).
$$
此处 $A$ 指该平面的条件压强。它在 $u$ 的零点附近解析。取极限时可以实现条件压强及所用导数的共同收敛，以下结论沿任一这样的极限成立。用 $q=T_g(g\phi)$，即取 $\phi=R_g q/g$。有
$$
   t_c^{-2}\operatorname{Var} I_\phi\ \longrightarrow\
            V_g(\phi)=\int g\phi^2d\pi-\langle g\phi,T_g(g\phi)\rangle_\pi .
$$
沿任意连续实窗 $w$，将每条场边的强度乘 $e^{s w}$，以点表示在 $s=0$ 求导。保持 $\phi$ 不动，用 $\dot T_g=-T_g M_{gw}T_g$ 即得
$$
      t_c^{-2}(\operatorname{Var} I_\phi)^{\displaystyle\cdot}
                                 \longrightarrow\int g w(\phi-q)^2d\pi .
$$
同样微分场边对数强度两次，使用 $A_*(g,0)=\int g\,d\pi$ 给
$$
       t_c^{-2}\operatorname{Var}\left(\sum_{b\ {\rm 场边}}w_b N_b\right)
                                         \longrightarrow\int g w^2\,d\pi .
$$
这里 $w_b$ 取物理端的窗值。由[整数电流的增边微分 (6)](../../continuity/cumulant.md#增边导数)，对任意 $w$ 有
$$
      ((\operatorname{Var} I_\phi)^{\displaystyle\cdot})^2
        \le \kappa_4(I_\phi)
                       \operatorname{Var}\left(\sum_{b\ {\rm 场边}}w_bN_b\right).
$$
取 $w=(\phi-q)^2$，得到
$$
          \lim_R t_c^{-2}\kappa_4(I_\phi)
                       \ge\int g(\phi-q)^4\,d\pi .                  \tag{5}
$$
若右边为零，直接用四阶正性。所用极限都只需在固定 $g,\phi,w$ 上取导数。举例说，指数和三角函数组成的窗族可先在零点截至所需次数，再用有限个方向的导数收敛。

另一方面，对角配分比在零点求四次导数。由纵向线性、横向反号、$T_g$ 的微分和 $C_g(q)$ 的定义，得
$$
 \begin{aligned}
   \lim_R t_c^{-2}\kappa_4(I_\phi)
      &=\int g(\phi^4-4\phi^3 q+6\phi^2 q^2)d\pi-C_g(q)\\
      &=\int g(\phi-q)^4d\pi +3\int gq^4d\pi
                          +4\langle q^3,Lq\rangle_\pi-C_g(q).
 \end{aligned}
$$
第二行用 $g(\phi-q)=Lq$。与 (5) 比较即 (4)。取 $g=1$ 证明了 (1)。

## 改变纵窗

还可以保持同一 $q$，在更大纵场上同时使用两个方向的不等式。几乎处处，函数
$$
               g\ \longmapsto\ C_g(q)-3\int gq^4d\pi                \tag{6}
$$
在严格正锥上凹且逐坐标不减。于是对 $g\ge1$，
$$
       0\le C_g(q)-3\left(\mathcal E(q^2)+\int g q^4d\pi\right)
                                                     \le J(q).       \tag{7}
$$
为证凹性，固定任意实 $w$，对小的实 $s,u$ 考虑实部比较
$$
 \Re A_*\big(g+\mathrm i s w,u(R_g q+\mathrm i s w q)\big)
                                      \le A_*(g,u R_g q).
$$
常数项取等。由[精确预解式](lock.md#结论)的解析延拓，二次项也取等，因 $T_{g+\mathrm i s w}(R_g q+\mathrm i s w q)=q$，这里用复双线性配对。奇次全零，故 $\Re C_{g+\mathrm i s w}(q)\ge C_g(q)$。在 $s=0$ 看二次项即得凹性。

取 $w\ge0$。由逐点外场对齐，对于 $\lambda>0$，实轴有
$$
 \lambda^{-1} A_*(g+\lambda w,u R_{g+\lambda w} q)
       \le \lambda^{-1}\int
              \sqrt{(g+\lambda w)^2+u^2(R_{g+\lambda w}q)^2}\ d\pi .
$$
当 $\lambda\to\infty$，右端趋于 $\int w\sqrt{1+u^2 q^2}\,d\pi$。左端在与大 $\lambda$ 无关的零点邻域是正规族。事实上 $|R_{g+\lambda w}q|/(g+\lambda w)$ 一致有界，先用锥给共同圆盘，再对实部按实源对齐，得上界及零点处的一致界。任一极限的常数项和二次项恰与右端相等，二次项用 $\lambda^{-1}\langle R_{g+\lambda w}q,q\rangle_\pi/2\to\int wq^2d\pi/2$。四次项比较给
$$
             \liminf_{\lambda\to\infty}\lambda^{-1} C_{g+\lambda w}(q)
                                           \ge 3\int w q^4\,d\pi .
$$
故 (6) 沿 $w$ 方向的凹函数不能下降。这也说明 (4) 的上界只留下一个不随纵窗增长的常数差。

## 牛顿核内支的取等

例如 $G(x)=1/|x|$ 时，取任意实 $q\in C_c^\infty(D^\circ)$。可以取
$$
         h=-\frac{\Delta(p q)}{4\pi F},\qquad
         h_2=-\frac{\Delta(p q^2)}{4\pi F}.
$$
主窗在盒内满足 $p=\mathrm{const}\cdot F$ 和 $-\Delta p=4\pi F$，故内区光滑，上述两窗连续。牛顿势给 $P h=q,\ P h_2=q^2$。对这样的 $q$，
$$
      \langle q^3,Lq\rangle_\pi
                  =\frac1{4\pi}\int p^2\nabla(q^3)\cdot\nabla q,\qquad
      \mathcal E(q^2)=\frac1{4\pi}\int p^2 |\nabla(q^2)|^2 .
$$
这是代入 $Lq=h-q$ 并分部积分，$-\Delta p$ 的项恰好抵消 $-q$。故 $J(q)=0$，且 (7) 两端取等。沿实图序列有
$$
       t_c\big(T^{(c)}_{R,1}(h,h)-K_R(h,h)\big)
                    -\big(X^e_{h_2}-t_c K_R(1,h_2)\big)
                                       \longrightarrow0
                          \qquad\text{于每个固定有限阶平均范数}.
$$
由 (3) 先得联合极限取等，再由[涨落的指数矩](response.md#两个读数)及[纵向预测](lock.md#平面中仍有足够大的场)即可换回有限图。不要求用条件协方差的误差估计去除以一个未知的收敛速度。这个例子只在牛顿核下用内支 $q$，没有把任意核的 $J(q)$ 设成零。
