# 小占用正谱的增长率和分色

**研究推导，待复核。** 沿用[小圈方差检验](tiny.md)的假设与记号。这里只用牛顿核 $G(x)=|x|^{-1}$ 和 $\alpha>0$ 计算增长率，分色部分本身只需 $G^2$ 局部可积及该页 (1)。

## 参考谱与单圈量

令 $\lambda_j$ 为
$$
            A=\alpha \sqrt v\,G\,\sqrt v
$$
的非零特征值，按不增次序列出，重复按重数计。对任意 $s\ge0$，
$$
         \int \ell^2 e^{-s\ell}\,d\mathcal L_*
                     =\sum_j\frac{\lambda_j^2}{(1+s\lambda_j)^2}.
                                                                    \tag{1}
$$
这是[参考迹式 (3)](../saturation/loop/process.md#一个参考计算)，因为 $\sqrt v\,\alpha G_{sv}\sqrt v=A(I+s A)^{-1}$。因此把 $\ell^2\mathcal L_*$ 推到正半轴，正好得到
$$
                       \sum_j u e^{-u/\lambda_j}\,du .
$$
两边均为有限测度，按 Laplace 变换唯一性即可。特别[占用阈值 (4)](tiny.md#占用阈值)中可以取硬截断 $\rho=\mathbf1_{[0,1]}$，因为正阈值没有原子，按带 $\ell^2$ 权的指定圈弱收敛即可。有限图的零步圈在该式中仍要保留。

对固定的 $v\ge0$ 非零、光滑紧支，有 $\lambda_j\asymp_v j^{-2/3}$。给出只需两侧界的证明。$\lambda_j$ 是二次型 $4\pi\alpha\int v|u|^2$ 相对于 $\int|\nabla u|^2$ 的非零特征值。在整个 $\mathbb R^3$ 上用光滑紧支函数的齐次一阶能量完备化。确实算子 $u\mapsto\sqrt{4\pi\alpha v}\,u$ 乘其伴随恰为 $A$，由牛顿势的基本解公式可得。算子有界可用三维 Sobolev，紧性也可由 $A$ 的核平方可积直接得到。在一个 $v$ 有正下界的立方体中放入 $m^3$ 个内支撑互不交的同形小窗，各自缩放 $1/m$，整个子空间的商均至少 $c_v m^{-2}$。反向把覆盖支撑的大立方体等分为 $m^3$ 个小立方体，在每个小立方体规定 $u$ 均值为零。由小立方体上的 Poincaré，这个余维至多 $m^3$ 的子空间上商至多 $C_v m^{-2}$。按极小极大原理即得。

在 $s\ge1$ 时，(1) 右边与 $\sum_j\min(j^{-4/3},s^{-2})$ 同阶，即 $s^{-1/2}$。同理正阈值 $\delta\le1$ 以下的质量与 $\sum_j\min(j^{-4/3},\delta^2)$ 同阶，即 $\sqrt\delta$。因此
$$
 \boxed{\quad
    \lim_R I_c\asymp_v c^{-1/2}\ (c\ge1),\qquad
     \liminf_R\sup_{0<\varepsilon<\delta}
              \Lambda_R(\varepsilon,\delta)\gtrsim_v \delta^{-1/2}
                      \quad(\delta\text{ 充分小}).
           \quad}                                                   \tag{2}
$$
第二式直接用[正谱下界](tiny.md#有限图的正谱)的证明和小占用方差的正下界。这里 $R$ 始终先于 $c$ 或 $\delta$ 取极限。

## 任一固定分色都恢复同一标量

给定无色真空圈，把每枚独立按概率 $p$ 或 $1-p$ 分入两块。记第一块的逐点总时间为 $a$，另一块为 $\mathbf1-a$。先取固定 $0<p<1$。为避免混淆，用 $\mathbb E^\circ_{r,b}$ 表强度参数为 $r$ 的裸圈 Poisson 表在逐点总时间给定为 $b$ 后的期望。这里可用任意实 $r>0$，由[零步圈的 Gamma 补量](../insert/sample.md#真空圈的大小)直接定义。记
$$
       g_{r,c}(b)=\mathbb E^\circ_{r,b}\sum_\gamma
                                \ell_\gamma e^{-c\ell_\gamma}.
$$
仍在原来的真空样本上，用 $U_c^A,U_c^B$ 分别表示实际两组的同一读数。给定 $a$，两组独立，各自在给定总时间下取上述分色后的强度 $p\kappa,(1-p)\kappa$。这是把原 Poisson 表独立分色后再条件于总时间，也可将两组零步圈分别作 Gamma 补量核实。

有以下有限图恒等式，$\|\cdot\|_2$ 用联合律，
$$
 \begin{aligned}
   &\left\|\frac{g_{p\kappa,c}(a)}p
                 -\frac{g_{(1-p)\kappa,c}(\mathbf1-a)}{1-p}
                                                \right\|_2^2\\
   &\quad+
       \frac{\mathbb E\operatorname{Var}(U_c^A\mid a)}{p^2}
      +\frac{\mathbb E\operatorname{Var}(U_c^B\mid a)}{(1-p)^2}
                    =\frac{I_c}{p(1-p)} .                           \tag{3}
 \end{aligned}
$$
先给定无色真空表，$U_c^A/p-U_c^B/(1-p)$ 每一项给独立的中心读数，总二阶矩就是右边。再按给定 $a$ 的条件独立展开同一二阶矩，即得左边。特别
$$
      \left\|g_{p\kappa,c}(a)/p-U_c\right\|_2^2
                       \le 4(1-p) I_c/p .                          \tag{4}
$$
确实 $U_c^A/p$ 与 $U_c$ 的均方差是 $(1-p) I_c/p$，而 $g_{p\kappa,c}(a)-pU_c$ 的条件均值给出 $g_{p\kappa,c}(a)-p\mathbb E[U_c\mid a]$。也可直接由
$$
 \frac{g_{p\kappa,c}(a)}p-U_c
    =(1-p)\left(\frac{g_{p\kappa,c}(a)}p
                       -\frac{g_{(1-p)\kappa,c}(\mathbf1-a)}{1-p}\right)
                +\mathbb E[U_c\mid a]-U_c
$$
的两项正交及 (3) 得到同一界。

当 $p=d/N$、$1\le d<N$ 时，$a$ 就是该块真实平方振幅的边缘，见[分块卷积](../traceaxis/color.md#一份公共的底层测度)。于是 (2)–(4) 给出只读一块振幅的**同一标量**，其方差先送格距再送 $c\to\infty$ 后为 $V>0$。该标量却与每枚线性振幅读数正交到趋零误差。事实上给定无色表时 $a_i$ 的均值是 $p$，故 $U_c$ 与 $a_i$ 严格不相关；对一切方差至多一的线性读数，误差按 (4) 控制。这也同时给任何固定有限次分色的结论。若 $p=p(c)\downarrow0$ 且 $p\sqrt c\to\infty$，先固定 $c$ 后取格距极限仍有 (4) 的恢复。

## 有限图上的单色式

只涉及一块的真空总时间，并记相应径向配分为 $B_r$，包括 $r$ 非半整数时用总量密度定义的情况。对给定正表 $b$，
$$
 g_{r,c}(b)
       =r\int \ell(T)e^{-c\ell(T)}
                          \frac{B_r(b-T)}{B_r(b)}\,d\mathcal L(T).
$$
在 $2r$ 为整数的角图上，令 $M^c_{ii}(b)$ 为一条扣量后留真实零场余图的复腿单位普通根迹质量，根在 $i$，对它的全部实际停留乘 $e^{-c\ell}$。则
$$
               g_{r,c}(b)=r\sum_i v_i M^c_{ii}(b) .
$$
这是[裸圈开根](../driven/loop.md#指定圈)的一次读数，也可通过径向 Laplace 变换直接核实。$r=1/2$ 时普通实腿单位须乘二。这项加势只作用于指定的一条根迹；不能给其余所有圈也乘同一因子，因为在固定总表上后者会把**总**权化成常数。

因此若能对一份分色比例证明 $g_{p\kappa,c}(a)$ 的方差在上述顺序下趋零，即可排除 W 的牛顿分支。仅有普通根迹质量的零场单调性还不能直接用于这份有势读数。
