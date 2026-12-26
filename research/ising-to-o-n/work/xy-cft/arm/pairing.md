# 横场二次变分与指定两条腿的矩阵上界

**研究推导，待复核。** 有限铁磁 XY 图，任意非负纵场。下面保留两枚指定端点之间的真实横向核，直接得到[横向四点的修正估计 (4)](../../large-charge/defect.md#修正估计会怎样改变临界幂)，不需要其中的额外误差。关键是变分时把任意有号场放在空轴上，同时展开协方差及只准两条指定腿互配的比较量。两边的直配项逐项消去。

## 一次有号的横场检验

令 $s_i=(X_i,Y_i)=(\cos\theta_i,\sin\theta_i)$，纵场 $h\ge0$，$K(a,b)=\langle Y_aY_b\rangle_h$。给四枚标腿 $a,b,c,d$，以
$$
 W(ab\mid cd)=\int K_{p,h}(c,d)\,d\mu_{ab,h}(p)
$$
记 $a,b$ 互配且 $c,d$ 互配的真实横向四点贡献。这里按[实色抽路](vacuum.md#记号与抽路)先抽一条 $a,b$ 间的横向路，$p$ 是余振幅，余图读数、边和场均含振幅。允许任意标签重合。对非负权有正测度，对实权一律多重线性延拓。$W(ab\mid cd)=W(cd\mid ab)$，因为实际配偶的限制相同。

对任何固定的非负 $a,b$ 及任意**有号**实权 $f$，
$$
 \boxed{\qquad W(af\mid bf)\le K(a,f)K(b,f).\qquad}                \tag{1}
$$
事实上，在原图加 $tY_f$。以 $K^\circ(t;a,b)$ 表示该场下两条指定外腿直接连通的归一权，取单分量单位。由[任意实场的协方差比较 (1)](../../continuity/real-wick.md#被标记的一条路)，
$$
        \operatorname{Cov}_{hX+tY_f}(Y_a,Y_b)
                      \le K^\circ(t;a,b).
$$
此处只对 $a,b$ 的非负权求和，没有对 $f$ 取绝对值。记 $D=\langle e^{tY_f}\rangle_h$。乘 $D$ 后左侧为
$$
 \langle Y_aY_b e^{tY_f}\rangle_h
  -D^{-1}\langle Y_a e^{tY_f}\rangle_h
              \langle Y_b e^{tY_f}\rangle_h .
$$
右侧则为
$$
             \int\langle e^{tY_f}\rangle_{p,h}\,d\mu_{ab,h}(p).
$$
这是因为被指定的相连路不能占用新增场腿，所有新增场腿都在余图上求和，见[共同场投影](project.md#平方密度下的路)。两侧在零点同为 $K(a,b)$，一次项均为零。比较二次项得到
$$
      \langle Y_aY_bY_f^2\rangle_h-2K(a,f)K(b,f)
                                \le W(ab\mid ff).
$$
左侧的四点恰为 $W(ab\mid ff)+2W(af\mid bf)$，所以有 (1)。同一论证允许非负逐点振幅，先将其吸入各边和端权即可。

换言之，对每个 $a,b\ge0$，下式是正半定矩阵，
$$
  \left[
    K(a,i)K(b,j)+K(a,j)K(b,i)
          -W(ai\mid bj)-W(aj\mid bi)
  \right]_{ij}\succeq0 .                                            \tag{2}
$$
这个形式只使用比较量在二次处的系数，不需要带场横向四阶累积量有固定符号。

## 一枚访问点

对单位圆图固定一点 $z$，定义对称双线性型
$$
         B_z(f,g)=W(fz\mid gz).
$$
由[两枚同点外腿的切口恒等式](../../large-charge/defect.md#三个精确读数)，
$$
       2B_z(f,g)=\int(1-p_z^2)\,d\mu_{fg,h}(p).                     \tag{3}
$$
具体地，贯穿在 $z$ 占 $l$ 对、整表在 $z$ 有 $n$ 对，选一对切开并把新腿各接一侧。两种次序各乘 $1/[2(n+1)]$，合计即 $l/(n+1)$，亦即抽路标记 $1-p_z^2$ 的条件均值。此处两个指定的正场端若按 $f,g\le h$ 读取，$B_z$ 正是[两条指定场腿的权](../../large-charge/defect.md#两个指定配对终点)。

令 $D_z(f,g)=K(z,f)K(z,g)-B_z(f,g)$。有
$$
 \boxed{\qquad
       D_z\succeq0,\qquad D_z(i,j)\ge0\quad\text{逐点}.
       \qquad}                                                      \tag{4}
$$
对 (1) 取 $a=b=z$，$f$ 保留任意符号，即得前者。再取 $a=i,b=j,f=\delta_z$ 得后者。因此特别有
$$
       \int(1-p_z^2)\,d\mu_{uv,h}\le 2K(z,u)K(z,v)
                         \qquad (u,v\ge0).                           \tag{5}
$$
若原图每点的总邻强及纵场一致有界，左边与路径至少触及 $z$ 的质量相差至多固定倍数，见[实际命中 (2)](../../large-charge/defect.md#三个精确读数)。这给带场的一访乘积上界，且两条腿均保留原场。

## 两端分配

$B_z$ 逐项非负而且至多有一个正特征值，因为它等于一个秩一非负矩阵减去正半定矩阵。故对 $u,v\ge0$，
$$
              B_z(u,v)^2\ge B_z(u,u)B_z(v,v).
$$
确实限制到两向量的张成空间，若右侧非零且行列式严格正，就会有两个正方向。当 $h=u+v$，置 $U=K(z,u),V=K(z,v)$，$M=\langle\cos(2\theta_z)\rangle_h=B_z(h,h)$。若 $M>0$，由上式和 (4)，
$$
 \boxed{\begin{aligned}
    \frac{B_z(u,h)B_z(v,h)}{M}
       &\le B_z(u,v)\le \min\{UV,M/2\},\\
    4 B_z(u,v)&\ge M-(U-V)^2 .
 \end{aligned}}                                                     \tag{6}
$$
末式对 $u-v$ 应用 $D_z\succeq0$ 得到。特别在保持 $z$ 并交换两组标签的反射下，$U=V$，故 $M/4\le B_z(u,v)\le M/2$。此时所有经过该点的开路标记至少有一半落在真正的两端贯穿上。

## 在柱曲率估计中的后果

采用[修正估计 (4)](../../large-charge/defect.md#修正估计会怎样改变临界幂)的 $h=u+v+w$ 及 $L_z$。由该文 (3a) 及 (5)，逐点有
$$
                L_z\le 2B_z(u,v)\le 2 U_z V_z .
$$
因此该文 (4) 不再需要作为附加条件。保留该文其余前提，特别是齐次正场下的二阶矩体积 $Q$ 有界、全格 $G(x)\le C|x|^{\alpha-2}$ 且 $1/2<\alpha<1$ 时，其 (5) 给标准柱曲率的纪录 $T$ 满足
$$
       T^{3+\alpha+1/\vartheta}
          \le C(\log(2R))^{C_\alpha}R^\alpha,\qquad
                         \vartheta=2-1/\alpha .
$$
这里未证明 $Q$ 有界。式 (1) 至 (6) 是有限图结论，不依赖该磁化或指数前提。
