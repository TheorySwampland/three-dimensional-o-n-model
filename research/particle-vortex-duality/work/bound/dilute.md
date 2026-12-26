# 恒磁源平台的三向读法与点荷稀释

**研究推导，待复核。** 用[大点荷自由能 (1)](macroscopic.md#结论)的定层 GG 极限。$f=\sum_i d_i\delta_{y_i}$ 为实中性点表，每次先合并同位置系数；$I,p,R,c,g_f,\mathscr A$ 沿用该页约定。以
$$
    K=\{h\in\mathbb R^3:p(h)=0\},\qquad
                 \sigma(w)=\max_{h\in K} h\cdot w
$$
表示恒磁源零压强集及其支撑函数。由[恒源对偶](../diagonal/magnet.md#结论)，$K=\partial I(0)$ 是紧凸集，因为 $p(h)\ge c|h|^2/2-\|R\|_\infty$。立方反号、置换对称给出两种可能，$K=\{0\}$ 或者 $K$ 含原点的一个开邻域。后一情形 $\sigma$ 是范数。

## 结论

设 $\mathcal C_K(f)$ 为在正、负点之间按单位代价 $\sigma(y_i-y_j)$ 运送全部质量的最小总费用。若 $K=\{0\}$，它恒为零。则
$$
   \boxed{\qquad
           \lim_{\alpha\downarrow0}
                 \frac{\mathscr A(\alpha f)}{\alpha}
                       =\mathcal C_K(f) .
          \qquad}                                                  \tag{1}
$$
所以只取任意一对点，令 $w\ne0$，$x_L/L\to w$，$b_L=\lfloor\alpha L^2\rfloor$，就有
$$
 \boxed{\quad
     \lim_{\alpha\downarrow0}\lim_{L\to\infty}
       \frac{-\log H_{b_L(\delta_0-\delta_{x_L})}}{b_L L}
                                       =\sigma(w).
       \quad}                                                      \tag{2}
$$
式 (2) 也可只扣点自能，因为内极限的交叉项为 $O_w(\alpha)$。故全体方向的这份点对函数决定整个 $K$。该结论不要求关于 $w$ 有反射正性，远距离和荷数按指定次序取极限。轴向有更强的[联合极限](#轴向距离远大于荷量的平方根)。

## 稀释上界

有
$$
           \lim_{\alpha\downarrow0}\alpha^{-1}R(\alpha v)=\sigma(v)
$$
由凸函数在原点的方向导数即得。取紧支可积向量场 $u$，使 $\operatorname{div}u=f$ 且 $u-g_f\in L^2$。在[变分式](macroscopic.md#结论)中用 $v=\alpha(u-g_f)$，由 $R$ 的 Lipschitz 性和 $R(0)=0$ 得
$$
        \limsup_{\alpha\downarrow0}\mathscr A(\alpha f)/\alpha
                                               \le\int \sigma(u).
$$
构造接近最优值的 $u$。沿每条最优运输线段从正点指向负点，以对应流量作权，得到有限向量测度 $T$，散度为 $f$，按 $\sigma$ 计的变差至多为 $\mathcal C_K(f)$。取半径 $\epsilon$ 内的非负径向光滑概率核 $\xi_\epsilon$。置
$$
                    u=T*\xi_\epsilon+g_f-g_f*\xi_\epsilon .
$$
散度仍为 $f$。每一份点 Coulomb 场在距点大于 $\epsilon$ 处按调和均值精确复原，所以末两项之差紧支，$L^1$ 范数至多 $C_f\epsilon$，直接积分 $|x|^{-2}$ 即可。$u-g_f$ 在 $L^2$，因为卷积后的 Coulomb 场无局部奇性且在远处为 $O(|x|^{-2})$。由三角不等式和 Fubini，$\int \sigma(u)\le\mathcal C_K(f)+C_f'\epsilon$，送 $\epsilon\downarrow0$ 即得。

## 稀释下界

若 $K=\{0\}$ 用非负性即可。否则取 $0<\delta<1$ 和实紧支光滑函数 $\phi$，$\nabla\phi\in(1-\delta)K$。用[移去奇性后的梯度对偶式 (3)–(5)](macroscopic.md#变分式与光滑逼近)，其中 $U,f_*$ 按 $f$ 作一次，改为 $\alpha f$ 时均乘 $\alpha$。得
$$
 \begin{aligned}
   \mathscr A(\alpha f)\ \ge\
        -\alpha\langle f_*,\phi\rangle
       -\int\left[p(\nabla\phi+\alpha U/c)
          -\alpha\nabla\phi\cdot U-\alpha^2|U|^2/(2c)\right]
       -\frac{\alpha^2}{2c}\|g_f-U\|_2^2 .
 \end{aligned}
$$
中括号保持整项积分。令 $E_\alpha$ 为各点半径 $C_\delta\sqrt\alpha$ 的球的并，$C_\delta$ 充分大。其外 $|\alpha U|\le c\delta\,\operatorname{inrad}_0 K$，故 $p=0$。其内整个括号绝对值有定界，因为 $c|a|^2/2-\|R\|_\infty\le p(a)\le c|a|^2/2$，展开后奇异项抵消。$|E_\alpha|=O_\delta(\alpha^{3/2})$，$\alpha\int_{E_\alpha}|U|=O_\delta(\alpha^{3/2})$。丢弃外区非负的平方收益并用 $\operatorname{div}U=f-f_*$，得
$$
       \mathscr A(\alpha f)
                \ge -\alpha\langle f,\phi\rangle
                       -C_{\delta,f}\alpha^{3/2}.
$$

有限运输的线性规划对偶给出最优势 $\phi_i$，$|\phi_i-\phi_j|\le\sigma(y_i-y_j)$，$-\sum_i d_i\phi_i=\mathcal C_K(f)$。具体也可在所有有向点对上开非负流变量，指定净流出 $d_i$，对偶恰为上述两向差界。把每条路径改为直达、删掉环流，三角不等式保证与原运输同值。给点值乘 $1-\delta$，在充分大的球外再指定零值，仍满足 $(1-\delta)\sigma$ 的 Lipschitz 界。以所有指定值加相应距离的下确界作全空间延拓，再用非负光滑紧支近似单位卷积。光滑后保留同一差界，故梯度在 $(1-\delta)K$，且函数紧支。令 $\alpha\downarrow0$ 后去卷积，最后 $\delta\downarrow0$，得 (1)。

## 轴向距离远大于荷量的平方根

令 $u$ 为任一坐标单位向量，$h_*=\sigma(u)$。此值恰为轴向零压强区间的右端点，因 $K$ 可分别反号，平均消去另两分量。对正整数 $b,n$，令
$$
     F_b(n)=-\log z\big(b(\delta_0-\delta_{n u})\big)
                              -b^2G_{\rm lat}(0)/c .
$$
有如下不再先固定比值的版本，
$$
  \boxed{\qquad
     b\to\infty,\quad n/\sqrt b\to\infty
          \quad\Longrightarrow\quad
             \frac{F_b(n)}{bn},\quad
             \frac{-\log H_{b(\delta_0-\delta_{nu})}}{bn},
             \quad\frac{F_b(n+1)-F_b(n)}b
                   \ \longrightarrow\ h_* .
        \qquad}                                                    \tag{3}
$$
无须 $n/b$ 有正下界。同一层的偶周期热力学聚点允许随 $b,n$ 变化，差分中两个值须用同一聚点。

事实上，对固定 $t>0$，按[大点荷的逐点常数](macroscopic.md#两个直接结论)取 $L=\sqrt b$，得到
$$
       b^{-3/2}F_b(\lfloor t\sqrt b\rfloor)
             \longrightarrow V(t)=
            \mathscr A(\delta_0-\delta_{tu})-\frac1{4\pi c t}.
$$
由[缩放](macroscopic.md#两个直接结论)和 (1)，$V(t)/t\to h_*$ 于 $t\to\infty$。每个 $F_b$ 按[定层谱表示](../lattice/spectrum.md#点源看见整扇区的底)单调凹。每个前差分至少为[恒源平台所给的下界](../current/chemical.md#两个热端点和全部中间态) $b h_*$。对 $n>\lfloor t\sqrt b\rfloor$，前差分也至多为 $\lfloor t\sqrt b/2\rfloor$ 至 $\lfloor t\sqrt b\rfloor$ 的弦斜率。除以 $b$，上极限至多 $2(V(t)-V(t/2))/t$，送 $t\to\infty$ 即得差分结论。自 $\lfloor t\sqrt b\rfloor$ 积加同一组上下界，起始值除 $bn$ 消失，得第一项。第二项只相差 $bG_{\rm lat}(nu)/(cn)=O(b/n^2)$，故也成立。

这里用的 $h_*$ 只在固定层取值。由 (3) 不能将 $b\to\infty$ 与 $N\to\infty$ 对调，也不能从所有大荷的公共斜率推出一单位磁荷的谱底等于该斜率。
