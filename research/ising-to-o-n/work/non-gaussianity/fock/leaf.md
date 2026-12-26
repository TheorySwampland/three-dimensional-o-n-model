# 用叶点实现时间衰减与逐点 Schur 比较的障碍

**研究推导，待复核。** 取有限零场铁磁单位球面图，整数 $N\ge2$，$z=s^1+\mathrm i s^2$，$\alpha=N/2$。采用[普通桥的绝对时间](../traceaxis/active.md#普通链的绝对时间)，写
$$
    V_{ij}=\langle z_i\bar z_j\rangle,\qquad
    V_t(i,j)=\int e^{-t\cdot T}\,d\mu_{ij},\qquad
    V^S(i,j)=\int\mathbf1_{\{\gamma\cap S=\varnothing\}}\,d\mu_{ij}.
$$
$T$ 包括每次停留，$\gamma$ 含两端。$V^S$ 等于[两点稿](../continuation/ising/pair.md#结论)点积单位的 $K^S/\alpha$，保留原图的真空。以下矩阵序均对任意实列。

## 两种全图命题等价

固定 $N$，下列两行作为**对一切有限图**的命题等价。
$$
 \boxed{\begin{aligned}
    &V^S\succeq V-V_{\cdot S}V_{SS}^{-1} V_{S\cdot}
                  &&\text{对所有点集 }S ,\\
    &V_t\succeq (V^{-1}+\operatorname{diag}t)^{-1}
                  &&\text{对所有 }t\ge0 .
 \end{aligned}}                                                     \tag{1}
$$
若有第二行，令 $t=\lambda\mathbf1_S$，送 $\lambda\to\infty$ 即得第一行。左边用支配收敛及每次停留严格为正，右边按 Schur 补。$V$ 的正定性来自满支撑。

反向在底图 $D$ 的每个点 $i$ 各添 $m$ 枚不同的叶，耦合 $b_i=\sqrt{2Nt_i/m}$。把这些叶列作 $A$。记
$$
 L(b)=\int_{S^{N-1}}e^{b s^1}\,d\sigma(s),\qquad
 r_i=L'(b_i)/L(b_i),\qquad
 H(q)=Z_N(q)\prod_{i\in D}q_i^{\alpha-1}.
$$
这里 $d\sigma$ 为均匀概率，$q$ 为平方半径，$Z_N$ 为底图方向配分。逐叶积分给与底图自旋无关的乘子，底图边缘完全不变。给定底图，自旋 $z_\ell$ 在 $i$ 的每个叶 $\ell$ 上有均值 $r_i z_i$，不同叶条件独立。故线性残差 $z_\ell-r_i z_i$ 与所有底图自旋正交，各叶的残差也两两正交，残差方差为 $(1-r_i^2)/\alpha$。

于是扩图按 $A$ 作 Schur 补后，底图块是
$$
 \left(V^{-1}+\operatorname{diag}
                 \left(\frac{m\alpha r_i^2}{1-r_i^2}\right)\right)^{-1}.
$$
确实观测矩阵每个叶对应一行 $r_i e_i^\top$，残差矩阵为上述对角，取逆矩阵引理即可。由 $\log L(b)=b^2/(2N)+O(b^4)$ 及 $r_i=b_i/N+O(b_i^3)$，这趋于 (1) 第二行右边。

对避免 $A$ 的步列，底图步权及时间微元不变，只需在[绝对时间密度 (4)](../traceaxis/active.md#普通链的绝对时间)中更换配分比。在 $T<\mathbf1$ 上新比值为
$$
 \boxed{\quad
  w_{m,t}(T)=\frac{H(\mathbf1-T)}{H(\mathbf1)}
       \prod_{i\in D}\left[\frac{L(b_i\sqrt{1-T_i})}{L(b_i)}\right]^m
    \ \longrightarrow\
  w_t(T)=\frac{H(\mathbf1-T)}{H(\mathbf1)}\,e^{-t\cdot T}.
       \quad}                                                       \tag{2}
$$
域外置零。乘积因子至多一，且收敛一致于时间总表。故扩图的硬避开质量在底图块上趋于 $V_t$。这就给出 (1) 的反向。多条指定配对的桥共用一份时间总表时，(2) 也只使用这份总表。

## 逐点迭代不能推广

对每个上述 $N$，存在一张有限图、一批叶 $A$、额外一点 $y$ 和支在其余点的非负窗 $f$，使
$$
 \boxed{\qquad
     V^A(f,y)^2
       < V^A(y,y)\,(V^A-V^{A\cup\{y\}})(f,f) .
       \qquad}                                                       \tag{3}
$$
甚至可以令 $f$ 在其支撑上恒为一，$y$ 向该支撑的各条边也具有相同的任意充分小正耦合。故[第三点以后的旧图方差](../continuation/ising/pair.md#第三点以后需付的方差)确实可能超过单点余量。这不涉及两点稿中 $|A|\le1$ 的定理，也没有反驳 (1) 中的任一行。这里的图没有三维等耦合最近邻的限制。

### 测量两条桥

仍从底图 $D$ 和 (2) 的叶出发，各 $t_i=t>0$。再加一点 $y$，只接到底图，耦合 $2\epsilon h_i$，$h_i\ge0$。记 $d\lambda$ 为底图步列的步权 $\prod_{\rm step}J_{ij}/2$（每步各除一次二）乘各次停留的 Lebesgue 微元，已经对任意两端 $i,j$ 求和，含零步步列及其一次停留。写 $d\lambda_{fh}=f_i h_j\,d\lambda$，先允许任意实窗 $f$。置
$$
 \begin{aligned}
     B_m &=\int w_{m,t}(T)\,d\lambda_{fh},\\
     C_m &=\iint w_{m,t}(T+T')\,d\lambda_{fh}\,d\lambda_{fh}' .
 \end{aligned}
$$
在扩图上有
$$
 \begin{aligned}
    V^A(f,y)&=\epsilon B_m/\alpha+O(\epsilon^3),&
    V^A(y,y)&=1/\alpha+O(\epsilon^2),\\
    (V^A-V^{A\cup\{y\}})(f,f)&=\epsilon^2 C_m/\alpha+O(\epsilon^4).
 \end{aligned}                                                       \tag{4}
$$
确实首式的最低阶步列只走一次新增边，在 $y$ 的端点停留给出 $\int_0^1(1-u)^{\alpha-1}du=1/\alpha$。末式的最低阶步列到 $y$ 后又走出，$y$ 上仅一次内部停留，也是 $1/\alpha$。从 $y$ 向外的余段倒读，留下两条指定步列，含两段相遇或两次使用同一条边。因沿步列有确定次序，无需对调两段再计重数。剩余配分中所有 $y$ 边的修正为 $O(\epsilon^2)$，由 $s_y$ 反号及底图固定可知，且一致于各点余量。步列的绝对积分在一个固定小邻域有界，因为有 $l$ 次停留时可用总时长至多点数的单纯形体积 $|D\cup\{y\}|^l/l!$ 控制，步权与步列数至多按指数增长。

### 强衰减读出径向曲率

用 $w_t$ 代替 $w_{m,t}$ 得 $B(t),C(t)$。由 (2)，固定 $t$ 先令 $m\to\infty$ 即得这两个极限。置 $a_i=f_i h_i$。则
$$
  \boxed{\quad
       \lim_{t\to\infty}t^4\big(B(t)^2-C(t)\big)
         =-a^\top (\nabla^2\log H)(\mathbf1)\,a .
       \quad}                                                       \tag{5}
$$
在差中写 $p(T)=H(\mathbf1-T)/H(\mathbf1)$，仍按域外为零延拓。若 $|T|_1+|T'|_1\le1/2$，
$$
   p(T)p(T')-p(T+T')
       =-T^\top(\nabla^2\log H)(\mathbf1)\,T'
         +O\big(|T|_1|T'|_1(|T|_1+|T'|_1)\big).
$$
这是在两个坐标面上均消失的光滑函数的展开。其余区域的积分用 (4) 同一绝对收敛估计，乘积项和同表项都至多 $O(e^{-t/2})$。在近区，一对步列合计 $l\ge2$ 次停留，每次停留 $u$ 带 $e^{-tu}du$。将各时间积分放到全正半轴，以上首项绝对上界的积分至多 $C l^2 t^{-l-2}$，余项至多 $C l^3 t^{-l-3}$。求和后只剩 $l=2$ 的首项，这时两条步列都是零步，分别带 $f_i h_i,f_j h_j$，各自的 $\int_0^\infty u e^{-tu}du=t^{-2}$。这证明 (5)。

### 一条固定长度的链已经足够

底图取 $n>N-1$ 个点的一条链，边强均为 $J$。取 $f=h=\mathbf1_D$，则 $a=\mathbf1_D$。由逐端积分，
$$
     H(s\mathbf1)=s^{n(\alpha-1)} L(Js)^{n-1},\qquad
     a^\top(\nabla^2\log H)(\mathbf1)a
       =-n(\alpha-1)+(n-1)J^2(\log L)''(J).
$$
末项中的 $J^2(\log L)''(J)$ 是球面按 $e^{J s^1}$ 倾斜后 $v=J(1-s^1)$ 的方差。其密度正比于
$$
       e^{-v}v^{(N-3)/2}(2-v/J)^{(N-3)/2}\mathbf1_{\{0<v<2J\}} .
$$
在 $v<J$ 用可积函数控制至二阶的矩，在 $J\le v<2J$ 以 $e^{-J}$ 乘一个固定多项式上控积分，$N=2$ 时端点的负半次幂也可积。故方差趋于 Gamma 形状 $(N-1)/2$，径向曲率趋于 $(n-N+1)/2>0$。

依次选 $J,t,m$ 充分大，使曲率为正、$B(t)^2<C(t)$、$B_m^2<C_m$。最后取 $\epsilon>0$ 充分小，由 (4) 得 (3)。所有参数都能取有限值。

这里的增量是已经避开 $A$ 以后再避开 $y$ 的成本。若尝试用单窗四阶矩压住两条余图桥的平均，需要控制给定旧图后的响应方差。[D’Ambrosio 推论 1.4(b)](https://hexagonmath.org/pdf/2612.05780v1#page=2)对每一份固定余图的非负窗给出四阶上界，也可用于 [Qiu 注 7.3](https://arxiv.org/pdf/2612.26587v1#page=31) 中的非负块权二次倾斜，因为新增边非负。这里 (3) 说明即使每份余图都具有这些矩界，仍不能把各份的单点预测上界再换成平均核的单点预测。
