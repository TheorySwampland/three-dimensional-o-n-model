# 周期过渡区的逐边正号越过线性边长

研究推导，待复核。[线性乘对数幂](linear.md)之后，用附加耦合下两张图之间的误差变化，得到边长为分量数的严格超一次幂时的结论。

## 结论

任给 $A\ge1$，$N$ 充分大，$L$ 为充分大偶数，沿用[同一磁化率和逐边导数](linear.md#结论)的记号。在三维最近邻零场单位球面模型中，
$$
 \boxed{\qquad
   L\le N^{1+10^{-6}},\qquad
   A^{-1}L^2\le\chi_L\le A L^2
      \quad\Longrightarrow\quad
       \partial_{ij}\chi_L\asymp_A (1+|i-j|_\infty)/N>0
                         \quad(i\ne j).
                \qquad}                                             \tag{1}
$$
特别，整个区间内每一个水平都只会被齐次曲线从下向上穿过一次。这里没有从其它尺寸外推，也没有假定在远离该区间处递增。还不能将 $N$ 固定后令 $L$ 无界。

更精确地，$b=\beta/N$，$n=L^3$，$W$ 为单位正格点 Laplace。用真实磁化率 $\chi=\chi_L$ 置
$$
     G=(bW+(1-1/N)\chi^{-1} I)^{-1},\qquad
          B(x)=(G*G)(x),\qquad \rho_*=\widehat G(0)^2/(nB(0)).
$$
则在 (1) 同样的范围，
$$
 \boxed{\qquad
     \frac N2\partial_{ij}\chi
        =\rho_*[B(0)-B(i-j)]\big(1+O_A(N^{-10^{-6}})\big)
                   \qquad(i\ne j).
         \qquad}                                                     \tag{2}
$$
$L<N^{99/100}$ 时直接用[原式 (2)](linear.md#结论)。下文取 $N^{99/100}\le L\le N^{1+\lambda}$，其中 $\lambda=10^{-6}$。仍允许 $\lesssim_*$ 乘对数幂。

## 附加探针与压回原点

用[附加常数模](torus.md)及[小窗口误差变化](slope.md)，$t=L^2 h\in[0,c_A]$。按[短区间控制](linear.md#附加参数下的光滑性)，全程 $\chi(h)\asymp_A L^2$，$t=0$ 的 $\chi(0)=\chi_L$。令
$$
 \begin{aligned}
  G_h&=(bW+q(h)I-hP_0)^{-1},\qquad q(h)=h+(1-1/N)/\chi(h),\\
  V_h(x)&=g_h(x)-G_h(x)+J(x)/(bN),\\
  E_h&=F-Y_h+a'_h g_h,\qquad
                    \theta=1/50000,\quad\theta_1=4\cdot10^{-6}.
 \end{aligned}
$$
其中 $J,F$ 是[两份全格核](shift.md#两个格点核)，$a'_h$ 是[校准后剩下的系数](slope.md)，不表示导数，$P_0$ 是常数投影。设 $\rho$ 是任意尺度 $d$ 的光滑窗。由[共同常数 (4)](compare.md#保留共同的常数)和[第一次较大半径的估计 (6)](wide.md#再用一次较大半径)，
$$
  |\operatorname{Av}_\rho Y_h|\lesssim_*
       \epsilon/d^2+L^{-3}
             +\begin{cases}
                  N^{-1+1/1000}/d,& d\le N^{2/5},\\
                  N^{-1-\theta}/d,& d>N^{2/5},
                \end{cases}                                          \tag{3}
$$
这里 $\epsilon\lesssim_*N^{-99/100}$，小尺度已付 $|z_*|\lesssim_*N^{1/1000}$。另有 $|a'_h|\lesssim_*N^{-1-\theta}$。由[压回二点的等式 (2)](slope.md)，$N(g_h-G_h)=G_h*E_h$。对 $G_h$ 按到峰的距离 $d$ 分层，每层代价 $O(d^2)$ 乘窗口均值。$G_h*F+J/b$ 的一致上界为 $O_*(1/L)$，与[全格卷积](calibrate.md#卷积以后)相同。所以
$$
     \boxed{\quad
       N\|V_h\|_\infty\lesssim_*
         L^{-1}+\epsilon+N^{-1+1/1000+2/5}+L N^{-1-\theta}
                                \lesssim_* N^{\lambda-\theta}.
             \quad}                                                  \tag{4}
$$

## 两个位置的响应

用 $\Delta$ 表示 $h$ 与 $0$ 之差。有
$$
 \boxed{\qquad
        N|\Delta(V_h(x)-V_h(0))|
                             \lesssim_* N^{-1-\theta_1}\langle x\rangle .
           \qquad}                                                   \tag{5}
$$
这里 $\Delta$ 只对附加参数取差，$x=0$ 指空间原点。分解
$$
        N\Delta V= G_h*(\Delta E)+(\Delta G)*E_{h=0}.
$$
第一项中，由[小窗口误差变化 (1)](slope.md)与 $|a'_h|$ 的界，
$$
               |\operatorname{Av}_\rho\Delta E|
                                \lesssim_* N^{-1-\theta_1}/d.
$$
对 $G_h$ 各层取位置 $x$ 与零点的差。因 $\Delta E$ 偶，$d>4\langle x\rangle$ 时可作对称差，故每层相对于 $d^2$ 的代价可再乘 $\min(1,C|x|^2/d^2)$。总计满足 (5)。

第二项需要 $\Delta G$ 的一阶差分。对任意固定阶数 $j\ge1$ 有
$$
       |\nabla^j\Delta G(y)|\lesssim_*
                                L^{-2}\langle y\rangle^{1-j}.          \tag{6}
$$
事实上常数模不贡献，余下是两份质量参数 $q(h),q(0)\asymp L^{-2}$ 的格林核之差。提取 $O(L^{-2})$ 的质量差以后，是两份格林乘子的乘积。弧度频率半径 $v\ge L^{-1}$ 上，乘 $j$ 次差分以后符号的第 $k$ 阶导数至多 $C_k v^{j-4-k}$。最低层球取 $v=L^{-1}$。按[格林核的分部与周期化](periodic.md#格林核的界)或在频率格上直接分部，给每层 $C_m v^{j-1}(1+v|y|)^{-m}$，取 $m>j$，相加即得 (6)。

由 (6)，对 $E_{h=0}$ 与 $\nabla\Delta G$ 的卷积，每层费用为 $O_*(d^3/L^2)$ 乘窗口均值。对 $F$ 用 $\sum|F|\lesssim_*1$；对 $Y$ 用 (3)，对 $a'_0g$ 用 $O_*(N^{-1-\theta}/d)$。得卷积一致上界
$$
       O_*\left( L^{-2}+\epsilon/L
            +N^{-1+1/1000+4/5}/L^2+N^{-1-\theta}\right)
                                      = O_*(N^{-1-\theta_1}).
$$
沿最短路累加即得 (5)。

## 微分

由[取回端点导数 (3)–(5)](linear.md#小误差只损失对数幂)，(4)、(5) 分别控制 $t=0$ 处的 $t$ 导数，额外损失仍为对数幂。这里 (5) 对同一量先减去其 $t=0$ 值即可，未作任何形式的误差微分。乘 $L^2$ 换成 $h$ 导数。于是
$$
 \begin{aligned}
     |q'(0)-\rho_*|
      &=|\partial_h V_h(0)|_{h=0}/B(0)
            \lesssim_* (L/N)N^{\lambda-\theta}\le N^{2\lambda-\theta}
                    \cdot O_*(1),\\
     \left|\partial_h(V_h(x)-V_h(0))\big|_{h=0}\right|
         &\lesssim_* L^2 N^{-2-\theta_1}\langle x\rangle
               \lesssim_* N^{2\lambda-\theta_1}\langle x\rangle .
 \end{aligned}
$$
这里 $B(0)\asymp L$。将两项放入[真实逐键导数 (5)](linear.md#真正的逐键导数)，用 $\rho_*\asymp1,\ B(0)-B(x)\asymp\langle x\rangle$ 对 $x\ne0$ 成立，且 $\theta_1-2\lambda=2\cdot10^{-6}$，足够吸收全部对数幂。这给出 (2) 和 (1)。
