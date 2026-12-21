# 用磁反射零方向的误差换取荷二损失

**研究稿，待复核。** 三维最近邻临界自由 XY。取[分离单质量判据](separated.md)的记号，不要求 W。设 $R\to\infty$，$p_R=P(Re_1)$，对每个固定 $s>0$ 有
$$
  \frac{g_{\lfloor sR\rfloor}}{g_R}\longrightarrow \frac1s,\qquad
  p_{\lfloor sR\rfloor}\lesssim_s p_R .                               \tag{1}
$$
$\Delta_{\rm lat} f(u)=\sum_{|e|_1=1}(f(u+e)-f(u))$。若对任意 $0<c<C<\infty$，
$$
 \boxed{\quad
   \frac{b_{\lfloor cR\rfloor}}{p_R}
     \left(\frac{R^4}{g_R}
        \max_{cR\le |z|_\infty\le CR}
                       |\Delta_{\rm lat}^2 G_{\rm lat}(z)|\right)^{1/2}
                         \longrightarrow0 ,
 \quad}                                                              \tag{2}
$$
则沿再取列有某个 $0\le B\le1$，使任意固定倍率壳上一致成立
$$
                 t(u)/t_R=1+B(|u|_2/R-1)+o(1).                     \tag{3}
$$
每个子列均能如此再取。尤其 $\liminf t_{2R}/t_R\ge1$。这里 $b_{\lfloor cR\rfloor}/p_R$ 可以发散，误差只看磁二点分离位置的双 Laplace。未给出 $B=0$。

## 分离核的有界性与偏方程

由[分离核的转角](separated.md#一荷与一枚二荷的分离图)，(1) 的轴值收敛给出 $G_{\rm lat}(u)/g_R\to1/|x|_2$ 于 $u/R\to x\ne0$，在紧集上一致。令
$$
 J_R(u,v)=\frac{\langle z_0^2\bar z_u\bar z_v\rangle}{p_R g_R},
 \qquad
 h(u,v)=\frac{\langle z_0^2\bar z_u\bar z_v\rangle}
                  {G_{\rm lat}(u)G_{\rm lat}(v)} .
$$
由[单臂三角式 (3)](../../embedding/association/three-shell.md#不同根的一次损失)
$$
              0\le h(u,v)\le t(u)+t(v),\qquad t(u)=P(u)/G_{\rm lat}(u).
$$
(1) 与位置比较使 $J_R$ 在 $x=u/R,\ y=v/R$ 均不为零的紧集上一致有界，**包括** $x=y$。用小格常值延拓，抽取局部弱星极限 $J\in L^\infty_{\rm loc}$。此处没有按可能大得多的 $b_R$ 定标。

若有坐标面或面对角面严格分开 $x$ 与 $\{0,y\}$，则在该三点的一个邻域内
$$
                        \Delta_x J=0                               \tag{4}
$$
按分布成立。取平行的格点合法镜面 $\vartheta$，保证各点与镜面的距离及 $|v|_\infty$ 均大于某个 $c'R$。对 $R^2\Delta_{\rm lat}\bar z_u$ 和 $z_0^2\bar z_v$ 作反射 Cauchy。前一反射平方范数恰是 $R^4\Delta_{\rm lat}^2G_{\rm lat}(u-\vartheta u)$，因为格点 Laplace 在这些反射下不变。后一反射平方范数由[逐腿反射 (2)](../../large-charge/pointmirror.md)至多为 $C' b_{\lfloor cR\rfloor}^2 g_R$，可减小 $c$。于是 $R^2\Delta_{{\rm lat},u}J_R=o(1)$，作离散分部求和即得 (4)。交换 $x,y$ 同理。

## 用另一枚普通端延拓

因为仅有弱星收敛，不能预设三点图在全部互异位置解析。这里用两枚普通端各自的偏方程。

若 $0,x,y$ 互异，则至少有一个坐标面能严格分开 $x$ 或 $y$ 与另外两点。否则每个 $x_i$ 都在 $0,y_i$ 之间，同时每个 $y_i$ 都在 $0,x_i$ 之间，推出 $x=y$。只需考虑已有坐标面分开 $y$ 的位置，例如 $y_i>\max(0,x_i)$。取 $x$ 的充分小开球 $D$ 及半空间 $E=\{y_i>d\}$，使 $d>\sup_{w\in D}\max(0,w_i)$ 且 $y\in E$。

在 $D\times E$ 上已知 $\Delta_yJ=0$。故任给 $\varphi\in C_c^\infty(D)$，
$$
                y\longmapsto\int J(w,y)\Delta\varphi(w)\,dw
$$
是 $E$ 上调和分布。选 $j\ne i$ 和符号使 $n=e_i\pm e_j$ 满足 $n\cdot x\ne0$，这总能办到。缩小 $D$，使 $n\cdot w$ 同号且离零。令 $y_j$ 向适当一侧移动，可在 $E$ 内找到开球使 $n\cdot y$ 与 $n\cdot w$ 异号。此时一张面对角面把 $D$ 与零点及该球分开，故上式在这个开球上为零。由调和函数唯一延拓，它在 $E$ 上恒为零。于是 (4) 在 $D\times E$ 成立。同理对另一方向。

这样 $J$ 在互异位置联合调和，因而光滑。固定 $y\ne0$，在 $x=y$ 处局部有界，孤立奇性可去。对固定 $x$ 同理。特别两变量都可使用穿孔三维空间上非负调和函数的分类。

## 单臂比例的斜率

这类函数只有 $a/|x|_2+b$，其中 $a,b\ge0$。可直接看球面平均的径向方程，其它阶球谐系数由非负性受球面平均控制，在零和无穷两端即同时杀掉奇解与正则解。对 $J$ 的两个变量各作一次分类，由对称性得到
$$
                 J(x,y)=\frac A{|x|_2|y|_2}
                        +B\left(\frac1{|x|_2}+\frac1{|y|_2}\right)+D .
$$
例如先在两个不同半径上固定第一变量，即可恢复关于第二变量的两个系数。因 $P(u)\le p_R$ 于 $|u|_\infty\ge R$，三角式给 $J\le1/|x|_2+1/|y|_2$ 于两个最大范数均大于一处，故 $D=0$，$B\ge0$。

任取穿孔空间上光滑紧支撑概率密度，按小格积分得格点概率 $\mu,\nu$，记原连续窗的半径均值为 $r_\mu,r_\nu$。弱星收敛及磁二点的一致极限给
$$
     h(\mu,\nu)/t_R\to A+B(r_\mu+r_\nu),\quad
     -h(\nu-\mu,\nu-\mu)=o(t_R).
$$
在[同号背景的均值比较 (3)](flat.md#避开同点标签)先固定 $R$ 送标签 $Y$ 至无穷，得
$$
 |t(\nu)-t(\mu)-h(\mu,\nu-\mu)|
          \le\sqrt{2t(\mu)}\sqrt{-h(\nu-\mu,\nu-\mu)}=o(t_R),
$$
其中 $t(\mu)\lesssim_\mu t_R$ 由 (1) 及位置比较。故 $(t(\nu)-t(\mu))/t_R\to B(r_\nu-r_\mu)$。沿子列固定一个参考窗的均值极限，再用[单臂的逐点夹逼](flat.md#单臂的逐点极限)，在内外两锥各取一个光滑概率窗，令窗口缩至任意给定 $x\ne0$。这就将窗均值的仿射函数传回逐点。用 $e_1$ 锚定常数项，得 (3)。非负性给 $B\le1$。

## 只测光滑磁源的版本

(2) 中的磁因子也可换为以下更弱的测试。对每个固定合法方向的面及趋于该面的定标格点镜面 $\vartheta$，每个严格在一侧的实测试 $\varphi\in C_c^\infty$，要求对每个 $c>0$ 有
$$
 \frac{b_{\lfloor cR\rfloor}^2}{p_R^2}
 \frac1{R^6}\sum_{u,w}(\Delta\varphi)(u/R)(\Delta\varphi)(w/R)
                         \frac{G_{\rm lat}(u-\vartheta w)}{g_R}
                    \longrightarrow 0.                              \tag{5}
$$
只须每个固定面选一列合适的格点近似即可。同一反射 Cauchy 直接作用于 $R^{-3}\sum_u(\Delta\varphi)(u/R)\bar z_u$ 得 (4)，其余证明不变。

例如若定标磁二点在分离紧集上一致等于
$$
             \int_{[0,\epsilon_R]}
                     \frac{e^{-m|x|_2}}{|x|_2}\,d\sigma_R(m)
                       +O_{\rm comp}(E_R)
$$
于格点 $x=z/R$，其中 $\sigma_R$ 非负且总质量有界，$\epsilon_R,E_R\to0$，则 (5) 中双和连同 $R^{-6}$ 至多 $C_\varphi(\epsilon_R^4+E_R+R^{-1})$。对定标后的实际镜面作 Riemann 求积，误差一致为 $O_\varphi(R^{-1})$；连续积分分部两次，每个基本解付 $m^4$。所以此误差乘 $b_{\lfloor cR\rfloor}^2/p_R^2$ 仍趋零便足够。这里的定量要求不能仅从 (1) 的定性收敛读出。
