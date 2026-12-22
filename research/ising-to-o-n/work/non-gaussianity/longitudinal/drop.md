# 同一条桥在两块各自造成的磁化下降

**研究推导，待复核。** 固定 $N\ge3$、W 和可积纪录，采用[保留振幅的抽样](sample.md)的子列、场和时间单位。两块 $A,B$ 维数为 $d,N-d$，允许任一块只有一维。写
$$
     \lambda=d/N,\quad t_A=t c_A,\quad t_B=t c_B,\quad
                     c_A^2+c_B^2=1,\quad c_A,c_B>0 .
$$
两块纵向坐标记为 $X,Z$，已含 $\sqrt2$，真实场为 $t_A X_f+t_B Z_f$，$f$ 光滑紧支非负、$G(f,f)=1$。写 $p=G*f$。先热力学、格距，再送 $t\to\infty$。以下结论允许 $c_A,c_B$ 随 $t$ 改变，只需 $t_A,t_B$ **都**趋于无穷。

## 两份振幅

在整图按真实场的正测度 $\mu^t_{ff}$ 读一条不接场腿的普通桥，$T$ 是它的各点绝对时间。随后在 $q=1-T$ 的图中带原场取物理自旋，记两块平方振幅为 $a,b$，故 $a+b=1-T$。用 $\mathbb M$ 表这份未归一积分，质量趋于一。给定非负光滑紧支窗 $g$，$v=g/p$，记
$$
  L(v)=m_R^{-1}\sum_i v(i/R) T_i,\qquad
  m_A(g;r)=\langle X_g\rangle_{A,r,t_A f},\quad
  m_B(g;r)=\langle Z_g\rangle_{B,r,t_B f}.
$$
均值只在该块上给定平方半径 $r$ 以后计算。定义
$$
       D_A(g)=t_A[m_A(g;a+T)-m_A(g;a)],\quad
       D_B(g)=t_B[m_B(g;b+T)-m_B(g;b)].
$$
则
$$
   \boxed{\quad
       \int\big((D_A(g)-L(v)/\alpha)^2+
                     (D_B(g)-L(v)/\alpha)^2\big)d\mathbb M\to0 .
      \quad}                                                        \tag{1}
$$
两项都指同一份路径及同一份余图抽样。不要求 $g$ 支在 $f>0$ 内，也不先假设 $D_A,D_B$ 逐图非负。实窗由线性可用。

证明利用两次配分微分得到各自准确的二阶矩，而由无迹平方读数只恢复两项的一个凸组合。两侧恰在同一个二阶矩上取等。只在一块加大场则没有这一论证。

## 原图的有界误差

在未抽桥的原始有场律下，记 $r$ 为 $A$ 的振幅，帽为给定 $r$ 的条件期望，$\circ$ 表减去有场均值。置
$$
 \begin{aligned}
    J&=\alpha^{-1}D_{P_A-\lambda I}^{\circ}(v)
             -(1-\lambda)t_A X_g^\circ+\lambda t_B Z_g^\circ,
                   \qquad H(r)=\widehat J ,\\
    S_A(g)&=t_A(X_g-\widehat X_g),\quad
    S_B(g)=t_B(Z_g-\widehat Z_g),\qquad
    V_A(g;r)=\widehat{S_A(g)^2}.
 \end{aligned}
$$
$J$ 的全部固定阶矩有一致上界，由[条件误差的平移公式](conditional.md#条件累积量的次数限制)同样在 $n=c_A e_A+c_B e_B$ 方向计算。具体地磁链将零场张量的磁平方部分沿 $n$ 平移 $tp$，常数被中心化消去，一次项恰是这里减掉的两项之和。故 $H$ 同样有界。又
$$
              J-\widehat J=-(1-\lambda)S_A(g)+\lambda S_B(g).
$$
给定 $r$ 两块角变量独立且这两项各自中心化。分别再给定一整块角变量，条件 Jensen 给出 $S_A,S_B$ 的所有固定阶范数界。于是 $V_A$ 和交换两块的 $V_B$ 也是如此。以下有界均指格距上极限后对 $t$ 一致。

在 $\mathbb M$ 上令 $r^+=a+T,\ r^-=a$。按[两块卷积](sample.md#不读振幅时恢复整图)，$r^+$ 和 $r^-$ 的边缘相对原图 $r$ 律分别有密度
$$
            C_A(r)=m_A(f;r)/t_A,\qquad
            C_B(1-r)=m_B(f;1-r)/t_B.
$$
具体地，把读过的桥分给 $A$ 就得到 $r^+$，分给 $B$ 就得到 $r^-$。两密度由原图磁高斯和 Jensen 在每个固定阶范数都趋于一。因此对 $H,V_A,V_B$ 及其固定次幂，这两种边缘期望与原均值都相差 $o(1)$。

## 磁化变化的二阶矩

先只在一张确定的 $A$ 图计算，其平方半径为 $r$，场为 $t_A X_f$。该图的普通桥用 $\nu_{hk}$ 表示，给定 $T$ 后写
$$
                 D=t_A[m_A(g;r)-m_A(g;r-T)] .
$$
令 $S=t_A(X_g-m_A(g;r))$，在删后图取期望时仍减去**删前**的数。对任意端窗 $h$ 以及实数 $u$，
$$
       \int \langle e^{u S}\rangle_{r-T}\,d\nu_{h,f+u g}
                     =t_A^{-1}\langle X_h e^{u S}\rangle_r .        \tag{2}
$$
两处期望保留 $t_A X_f$。确实原场与指数中的纵源相加，指定 $X_h$ 必配到其中一枚，把那条实际路提出。余下的源按指数求和，换回原场桥的配分比即得 (2)。此式在一维块也成立。

取一次导数，再取 $h=f$ 的二次导数，得
$$
 \begin{aligned}
      \int D\,d\nu_{hf}
          &=\|\nu_{hg}\|-\operatorname{Cov}_r(X_h,X_g),\\
      \int\left[D^2+V_A(g;r-T)\right]d\nu_{ff}
          &=2\int D\,d\nu_{fg}
            + C_A(r)V_A(g;r)
            +t_A^{-1}\operatorname{Cov}_r(X_f,S^2).
 \end{aligned}                                                       \tag{3}
$$
第一行的 $h=g$ 和桥的反读给第二行首项。对原图 $r$ 取平均。$\|\nu_{gg}\|$ 的平均是整图 $\mu^t_{gg}$ 的总质量，由一根未用色和 W 趋于 $G(g,g)$。两条件协方差的平均绝对值为 $O(t_A^{-2})$ 和 $O(t_A^{-1})$，分别用 $S_A(g)$ 的二阶界和 $S_A(f),S_A(g)$ 的三阶界。第二行左边的 $V_A(g;r-T)$ 用 $r^-$ 边缘，右边的 $C_A V_A$ 用 $r^+$ 边缘，差趋零。因此
$$
          \int D_A(g)^2d\mathbb M\to 2 G(g,g),\qquad
          \int D_B(g)^2d\mathbb M\to 2 G(g,g).                     \tag{4}
$$
后一式交换两块。由[实际时间二阶](positive.md#结论)，同样有
$$
        \int (L(v)/\alpha)^2 d\mathbb M
                   \longrightarrow 2\langle f,GvGvGf\rangle
                               = 2G(g,g).                            \tag{5}
$$

## 在同一份实走时间上取等

按定义逐份相减，
$$
       H(r^+)-H(r^-)=L(v)/\alpha-(1-\lambda)D_A(g)-\lambda D_B(g).
                                                                    \tag{6}
$$
这里 $D_{P_A-\lambda I}$ 的变化是 $L(v)$，因为两份**起始**振幅中整图总半径相同。按[给定振幅的时间](sample.md#抽取指定桥)，$L(v)$ 在保留 $r^+$ 后的未归一条件一阶读数趋于确定值 $\alpha\int v p^2$，保留 $r^-$ 亦然。故
$$
            \int L(v)\,[H(r^+)-H(r^-)]d\mathbb M\to0 .
$$
确实先将 $H$ 截断，使用同一参考值和原振幅均值，再以两边缘的高矩及 (5) 放开截断。将 (6) 乘 $L(v)/\alpha$ 用此式，配合 (4)、(5) 展开两份平方，得
$$
  \int\left[(1-\lambda)(D_A-L(v)/\alpha)^2+
                       \lambda(D_B-L(v)/\alpha)^2\right]d\mathbb M\to0 .
$$
因两系数均严格正，即得 (1)。特别 (6) 左边自身也在二阶范数趋零。
