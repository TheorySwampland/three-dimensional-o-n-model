# 把单侧曲率转成每个质量频率的幂界

**条件定理，研究推导待复核。** 三维零场自由 XY 的 $\beta_\chi$ 取 [W](../normalization.md)，假定[单侧曲率的严格正下界](velocity.md) $h>0$。仅需[一片开形状上的单侧界](return.md)，不设另一侧的有限界。记
$$
        d=\Delta-\tfrac12,\qquad \nu=1-d,\qquad
         b_o(t)=1-\|u(t+i)\|^2,\qquad D(t)=(t^2+\nu^2)b_o(t),
$$
其中 $u$ 为外楔交半径的一次解析嵌入。$b_o$ 是实解析偶函数，$0\le b_o\le1$。

## 结论

在 $0<h<1/4$ 时有
$$
 \boxed{\qquad
        D''(t)\le 2(1-h),\qquad
        \lim_{|t|\to\infty}|t|^{2h}b_o(t)=\ell_h\in[0,\infty)
           .
       \qquad}                                                       \tag{1}
$$
第一式对 $0<h\le1$ 及每个实 $t$ 成立。第二式特别给出 $b_o(t)\le C_h(1+|t|)^{-2h}$。$h\ge1/4$ 已经由[磁维数阈值](../copy/curvature.md#结论)给出共形，关注的是 $0<h<d<1/4$。在这段，(1) 仍允许非共形时[真实截锥的逐频下界](../atlas/lower.md#结论) $c/(1+|t|)$，没有由此消去整锥的模偏移。

## 一次质量上的四个读数

仍记 $H=\mathsf M^2/4,\ Q=R^2,\ L=i[Q,H]$，$\mathcal R(v)=\Im L(Hv,v)$。在一次质量表示把 $m$ 换成 $x=\log m$，函数 $f(m)$ 换成 $v(x)=e^{dx}f(e^x)$。下文把 $v$ 与它的一次嵌入向量同记。用[质量乘子 (2)](radial.md#质量变量的两个乘子)的计算，
$$
          Q[v]=\int M(s)\big|\widehat{e^{-x}v}(s)\big|^2ds,
                   \qquad M(s)=s^2+\nu^2-D(s)\ge0 .
                                                                    \tag{2}
$$
此式只用[半径的谱序和质量差](../atlas/causal.md#质量差与零半径)，不需要该页后文的双侧界。以下输入为高斯乘指数，均在 $H$ 的所有幂域，各幂仍在 $\operatorname{Dom}Q$，由一次微分式、四次矩的谱序及紧质量支撑逼近即可。

给定 $r>0$，以 $P_r(y)=(4\pi r)^{-1/2}e^{-y^2/(4r)}$ 作卷积核。对实函数 $M$ 令 $M_r=P_r*M$，其整延拓也记作 $M_r$，$D_r$ 同样。取 $v=e^{-x}g$，其中 $g$ 是归一的 Gauss 波包，
$$
                 \widehat g(s)=P_r(s-t)^{1/2}.
$$
有精确恒等式
$$
 \begin{aligned}
        H[v]&=1/4,\qquad Q[v]=e^{1/r}M_r(t),\\
          L[v]&=\tfrac12 e^{1/(4r)}\Im M_r(t+i),\\
         16\mathcal R(v)&=M_r(t)-\Re M_r(t+2i).
 \end{aligned}                                                       \tag{3}
$$
事实上 $\widehat{e^{a x}g}(s)=e^{a^2/(8r)}e^{-ia(s-t)/(4r)}\widehat g(s)$。$L[v]=2\Im Q(Hv,v)$ 用 $e^{-x}Hv=g/4$ 与 $e^{-x}v=e^{-2x}g$ 作 (2) 的两槽。$\mathcal R(v)=Q[Hv]-\Re Q(H^2v,v)$ 的第二项改用 $e^{2x}g/16$ 和 $e^{-2x}g$。配方就得到 (3)。

## 两次正卷积消去虚移

取偶概率密度 $k_1(x)=\frac{\pi}4\operatorname{sech}^2(\pi x/2)$，$k_2=k_1*k_1$。按不带归一系数的特征函数，
$$
            \int e^{iyx} k_1(x)dx=\frac{y}{\sinh y}.
$$
用 $u=e^{\pi x}$ 换元成为 $\int_0^\infty u^{iy/\pi}(1+u)^{-2}du$，beta 积分及反射公式即得。由傅里叶乘子，
$$
 \begin{aligned}
       k_2*(M_r-\Re M_r(\cdot+2i))&=2M_r'',\\
       k_2*\Im M_r(\cdot+i)&=(k_1*M_r)' .
 \end{aligned}                                                       \tag{4}
$$
因为两份乘子分别为 $(1-\cosh 2y)y^2/\sinh^2 y=-2y^2$ 和 $i\sinh(y)y^2/\sinh^2 y=iy\cdot y/\sinh y$。全部运算只用温和分布，虚移有 $e^{-r y^2}$ 因子，未把未平滑的两单位虚移认成普通函数。

将 $\mathcal R(v)\ge h/4$ 对中心 $t$ 用 $k_2$ 平均，(3)–(4) 给 $M_r''\ge2h$。令 $r\downarrow0$ 即为 (1) 第一式。因 $D\ge0$，用全轴成立的
$$
           D(t+s)\le D(t)+sD'(t)+(1-h)s^2
$$
优化 $s$，得 $|D'(t)|\le2\sqrt{(1-h)D(t)}\le C(1+|t|)$，$h=1$ 直接给常数。

## 随中心变化的宽度

在[带相位的单侧不等式 (5)](velocity.md#先用等距性再对能量取一侧导数)中取参数 $a=-1/(2t)$，$t\ge2$。先固定此参数，将所有中心 $s$ 的不等式在 $s$ 上按 $k_2(t-s)$ 积分。即在平均前使用
$$
            H[v]-\mathcal R(v)
                 \le(1-h)\big(H[v]+aL[v]+a^2 Q[v]\big).
$$
由 (3)–(4)，
$$
       D_r''(t)\le2(1-h)\left(
           1-e^{1/(4r)}\frac{(k_1*M_r)'(t)}t
                   +e^{1/r}\frac{(k_2*M_r)(t)}{t^2}\right).          \tag{5}
$$
下面只在 $r=t$ 读取，各撇号仍指先固定 $r$ 的导数。

由 $|D'|\le C(1+|t|)$，将其余导数移到高斯核上，有
$$
     |D_t^{(j)}(t+x)|\le C_j(t+|x|)t^{-(j-1)/2}\qquad(j\ge1).
                                                                    \tag{6}
$$
因而 $(k_2*D_t)(t)=D_t(t)+O(t)$，用 $k_1$ 的偶性和第三阶导数界另得 $(k_1*D_t)'(t)=D_t'(t)+O(1)$。在 (5) 代入 $M_r(s)=s^2+\nu^2+2r-D_r(s)$，常数主项 $1-2+1$ 消去。写 $c_0=2(1-h)$，得到
$$
       D_t''(t)\le c_0\left(\frac{D_t'(t)}t-\frac{D_t(t)}{t^2}\right)
                                             +O(1/t).               \tag{7}
$$

为了让宽度随 $t$ 一起变，设
$$
       Y_j(t)=D_t^{(j)}(t),\qquad W(t)=tY_1(t)-Y_0(t)-tY_2(t).
$$
由热方程 $Y_j'=Y_{j+1}+Y_{j+2}$，所以
$$
     W'=tY_2-2Y_2-tY_4
          \ \le\ \frac{c_0}t W+(c_0-2)Y_2-tY_4+O(1)
          \ \le\ \frac{c_0}t W+O(\sqrt t)
$$
用了 (7)、(6)。$c_0>3/2$，故 $(t^{-c_0}W)'$ 的正部可积，$t^{-c_0}W$ 有极限 $l$，暂允许 $-\infty$。又
$$
       (Y_0/t)'=W/t^2+2Y_2/t,\qquad
                    |Y_2/t|\le C t^{-1/2}=o(t^{c_0-2}).
$$
若 $l<0$，积分将使 $Y_0$ 最终为负，故 $l$ 有限非负。再积分即有 $Y_0(t)/t^{c_0}\to l/(c_0-1)$。最后 $|D_t(t)-D(t)|\le C t^{3/2}$，由一阶界与高斯一、二阶绝对矩得到。于是 $D(t)/t^{2-2h}\to\ell_h=l/(c_0-1)$，偶性给另一端，证 (1)。
