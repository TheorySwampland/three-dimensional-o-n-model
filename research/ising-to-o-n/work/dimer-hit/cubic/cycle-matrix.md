# 单环增广矩阵的精确分解

## 端点修正

本页取 $N\ge3$，单位球面自旋的零场铁磁单环，每条边都严格为正。给定不同点 $p,q$，记两条弧为 $A,B$，均按 $p$ 到 $q$ 定向。$G=(g_{ij})$ 为点积二点矩阵，$g=g_{pq}$，$V$ 为任意实测试列，$S_V=\sum V_i s_i$。本页分解的二次型是
$$
 \mathcal Q(V)=g\langle|S_V|^2\rangle
      -\langle C_{pq}|S_V|^2\rangle
       +\sum_{s=\pm1}\frac{s-g}{N+sg}
            \left\langle S_V\cdot\frac{s_p+s s_q}{\sqrt2}\right\rangle^2 .
                                                                       \tag{1}
$$
$s$ 单独出现时为正负号。$\mathcal Q\succeq0$ 正是[串接比较 (1)](series.md#比较式)，等价于[增广 Gram 矩阵](../glue.md)半正定。在后一矩阵中，两个附加向量分别减去对应的端点向量，则与原顶点的内积变为 $-2g_{pi},-2g_{qi}$，自身的二阶块变为
$$
                \frac4{N+1}\begin{pmatrix} N&g\\g&N\end{pmatrix}.
$$
对这个块取 Schur 补，再乘 $g/N$ 就是 (1)。

以下证明 (1) 等于两个半正定矩阵的贡献，加上一个只涉及两端读数的显式式子。一般单环上还没有判定整个 (1) 的符号。$N=2$ 有[十二点反例](xy-cycle.md)，而本页证明的两个半正定比较在 $N=3$ 起成立。

## 各次球谐上的路径矩阵

沿用[单环的球谐记号](cycle.md#次数的分布)。在一条弧 $A$ 上，写
$$
    K_\ell^A(i,j)=u_\ell([i,j]_A),\qquad a_\ell=K_\ell^A(p,q),
       \qquad t_\ell=N-1+2\ell .
$$
即 $K_\ell^A(i,j)$ 是这段路径上各条边的相邻特征值比的乘积，$K_\ell^A(i,i)=1$。用 $E$ 表示两列端点坐标向量组成的矩阵。另记
$$
 K_\ell^{A,\circ}
      =K_\ell^A-K_\ell^A E(E^\mathsf T K_\ell^A E)^{-1}
                                     E^\mathsf T K_\ell^A .
$$
它在端点的行列为零，在内部是固定两端后的高斯条件协方差。$B$ 的相应量用 $b_\ell=u_\ell(B)$ 及上标 $B$。

**路径比较。** 对 $K_\ell=K_\ell^A$ 或 $K_\ell^{A,\circ}$，令
$$
               D_\ell=\gamma_\ell K_\ell-\mu_\ell K_{\ell-1}.
$$
在 $\ell=0$ 忽略第二项。则
$$
                     D_\ell\succeq D_{\ell+1}\succeq0 .              \tag{2}
$$
下面给出一个同时控制全部次数的实变量表示。

## 共用的预解式

暂省弧上标。$K_\ell/t_\ell$ 可以同时写成有限个半正定矩阵的正预解式和的极限，具体形式为
$$
                  \sum_\nu\frac{B_\nu}{t_\ell^2+\lambda_\nu},
                    \qquad B_\nu\succeq0,\quad \lambda_\nu\ge0,      \tag{3}
$$
其中每个近似的 $B_\nu,\lambda_\nu$ 不依赖 $\ell$。$K_\ell^\circ/t_\ell$ 也一样。

事实上，先固定 $\ell$，记 $t=t_\ell$。每条边 $i,j$ 的转移系数 $u=u_\ell(J)$ 在 $(0,1)$ 内。$K_\ell$ 是从方差一开始、每步把上个高斯值乘 $u$ 再加入独立方差 $1-u^2$ 的高斯增量所得协方差。因此
$t K_\ell^{-1}$ 的二次型在两端各有系数 $t/2$，另有下述边贡献。以
$z_\pm=(z_i\pm z_j)/\sqrt2$ 表示此边的和差坐标，边的二次型为
$$
                \frac t2\frac{1-u}{1+u}z_+^2
                   +\frac t2\frac{1+u}{1-u}z_-^2 .                  \tag{4}
$$
展开后与上述逐步增量的精度相同。

对这条边，置 $\nu=(t-1)/2$。由球谐分部积分，
$u=I_{\nu+1}(J)/I_\nu(J)$，其中 $I_\nu$ 是第一类修正 Bessel 函数。直接地，在[维数移动公式](../../longitudinal-zero/terminal.md#球谐的维数移动)对 $e^{J x}$ 取 $\ell$ 次导数，再把剩余指数按幂展开，得到单边第 $\ell$ 个未归一化特征值
$\Gamma(N/2)(2/J)^{N/2-1}I_\nu(J)$。

在半轴 $r\le0$ 上写 $w=J e^r$，令
$$
        f_\pm(r)=\sqrt w\, [ I_\nu(w)\pm I_{\nu+1}(w)].
$$
逐项微分级数得
$$
           f_\pm'\mp w f_\pm=(t/2)f_\mp .
$$
故 (4) 的两个平方项分别等于
$$
     \inf_{v(0)=z_\pm}
        \int_{-\infty}^0\left[
                   (v'\mp J e^r v)^2+\frac{t^2}4 v^2\right]\,dr .    \tag{5}
$$
确实最小值由 $v=z_\pm f_\pm/f_\pm(0)$ 给出。两个一阶式给相应的二阶 Euler 方程，分部积分只留下边界项 $v(0)(v'(0)\mp J v(0))$，即 (4)。与任意同端值的有限能量函数作差，剩下非负的同一二次能量。也可先对紧支撑、分段光滑的试验求下确界，$f_\pm$ 在负无穷按 $e^{tr/2}$ 衰减，故截断不改变下确界。端点额外的 $t z_i^2/2$ 也由 (5) 取 $J=0$ 得到。

将半轴截短到 $[-R,0]$，在左端置零，每条半轴只用相同的分段线性网格。把所有路径顶点值和辅助网格值作为变量，(5) 的总和有形式
$$
                       B+t^2 M,\qquad B\succeq0,\ M\succ0 .
$$
这里 $M$ 的正定性来自各半轴的平方积分以及 (4) 的端值约束。消去辅助网格点即为 Schur 补，其逆是全矩阵逆在路径点上的主子阵。对 $M^{-1/2}B M^{-1/2}$ 作谱分解，便得 (3)。

细化网格再取 $R\to\infty$，用截断的最小函数及其分段线性插值可见每项能量收敛，故逆阵也收敛。事先将 $p,q$ 两点值置零，就得到 $K_\ell^\circ/t$ 的同样表示，最后补回端点的全零行列。

在 (3) 的单个谱参数 $\lambda$ 上，$D_\ell$ 的标量因子为
$$
 \begin{aligned}
  d_\ell(\lambda)
      &=\gamma_\ell\frac{t}{t^2+\lambda}
           -\mu_\ell\frac{t-2}{(t-2)^2+\lambda}\\
      &=\frac{(N-1)\lambda+(N-3)t(t-2)}
                       {(t^2+\lambda)((t-2)^2+\lambda)}.
 \end{aligned}
$$
此处 $d_\ell(\lambda)$ 与球谐维数 $d_\ell$ 按有无自变量区分。进而
$$
 d_\ell(\lambda)-d_{\ell+1}(\lambda)
   =\frac{4t[(N+1)\lambda+(N-3)(t^2-4)]}
     {((t-2)^2+\lambda)(t^2+\lambda)((t+2)^2+\lambda)} .
$$
当 $N=3,\ell=0,\lambda=0$，两式都取可去极限。由 $t\ge2$ 得到 (2)。若从 $N=2$ 开始，同一标量因子的符号就不再恒定。

## 两个半正定项

继续用 $\pi_\ell,p_\ell,\gamma_\ell,\mu_\ell,b_\ell(B)$ 的[单环定义](cycle.md#次数的分布)，特别地
$$
    b_\ell(B)=\gamma_\ell b_\ell+\frac{\mu_\ell}{b_{\ell-1}},
      \qquad b_\ell=u_\ell(B),\qquad
                    g=\sum_\ell\pi_\ell b_\ell(B).
$$
记 $V=V_A+V_B$，各列只支在相应弧上，共用端点的系数可任意拆分。置
$$
 \begin{aligned}
      c_\ell^A&=\pi_\ell[g-b_\ell(B)],\\
      \mathcal E_A&=\sum_{\ell\ge0} c_\ell^A\,
         V_A^\mathsf T(\gamma_\ell K_\ell^{A,\circ}
                    -\mu_\ell K_{\ell-1}^{A,\circ})V_A .
 \end{aligned}                                                       \tag{6}
$$
$B$ 项交换两条弧定义。由[单调性](cycle.md#单调性)，$c_\ell^A$ 的总和为零，每个前缀和非负。结合 (2) 分部求和即得
$$
                       \mathcal E_A,\mathcal E_B\ge0 .               \tag{7}
$$
有限弧上 $K_\ell$ 各元素都不超过一，而 $K_\ell^\circ\preceq K_\ell$，故上述各级数绝对收敛。

## 余下的端点矩阵

对正负号 $s$ 定义 $e_s=(e_p+s e_q)/\sqrt2$，置
$$
     X_\ell=\frac{V_A^\mathsf T K_\ell^A e_s}{1+s a_\ell},
       \qquad
     Y_\ell=-\frac{V_B^\mathsf T K_\ell^B e_s}{1+s b_\ell}.
$$
第二个量加负号，以便两份端点系数重新分配时，所有 $X_\ell,Y_\ell$ 同加一个常数。下列权重也依赖 $s$，
$$
 \begin{aligned}
    w_\ell&=p_\ell(1+s a_\ell)(1+s b_\ell),\\
    r_\ell^A&=p_\ell\gamma_{\ell+1}a_\ell
                         (1+s a_{\ell+1})(1+s b_\ell),\\
    r_\ell^B&=p_\ell\gamma_{\ell+1}b_\ell
                         (1+s a_\ell)(1+s b_{\ell+1}),\\
    \Delta_\ell&=\mu_{\ell+1}-\mu_\ell .
 \end{aligned}
$$
有如下精确分解，
$$
 \boxed{\qquad \mathcal Q(V)=\mathcal E_A+\mathcal E_B+
                                    \mathcal R_++\mathcal R_- .\qquad} \tag{8}
$$
其中
$$
 \begin{aligned}
  \mathcal R_s
     &=\sum_{\ell\ge0}\big[
       w_\ell(g-s\Delta_\ell)(X_\ell-Y_\ell)^2
          -r_\ell^A(X_{\ell+1}-Y_\ell)^2
          -r_\ell^B(X_\ell-Y_{\ell+1})^2\big]\\
     &\quad+\frac{s-g}{N+sg}\left(\sum_\ell
                          w_\ell(X_\ell-Y_\ell)\right)^2 .
 \end{aligned}                                                        \tag{9}
$$
两个含相邻次数的平方前有负号。故不能只用 (7) 丢掉路径内部的代价。

为验证，先对 $i,j\in A$，写 $u_\ell=K_\ell^A e_p,\ v_\ell=K_\ell^A e_q$。逐段相乘得到
$$
     \frac1{u_\ell([i,j]_A)}
       =\frac{u_\ell(i)v_\ell(j)+v_\ell(i)u_\ell(j)}{a_\ell}
                               -K_\ell^A(i,j) .
$$
左侧的 $u_\ell([i,j]_A)$ 表示弧段的系数比。由[同侧两弧公式](cycle.md#次数的分布)，(1) 的前两项在 $A$ 上的矩阵为
$$
 \sum_{\ell\ge0} c_\ell^A
  \left[\gamma_\ell K_\ell^A-\mu_\ell K_{\ell-1}^A+
    \frac{\mu_\ell}{a_{\ell-1}}
       (u_{\ell-1}v_{\ell-1}^\mathsf T+v_{\ell-1}u_{\ell-1}^\mathsf T)\right].
$$
对每个 $K_\ell^A$ 分离 $K_\ell^{A,\circ}$ 与两端投影，后一部分的二次型为 $\sum_s(1+s a_\ell)X_\ell^2$。因此除 (6) 外，$X_\ell^2$ 的系数为
$$
    (1+s a_\ell)\left[\gamma_\ell c_\ell^A+
                            \frac{s\mu_{\ell+1}}{a_\ell} c_{\ell+1}^A\right].
$$
用 $\pi_{\ell+1}\mu_{\ell+1}=p_\ell a_\ell b_\ell$，此系数等于
$w_\ell(g-s\Delta_\ell)-r_\ell^B-r_{\ell-1}^A$，其中 $r_{-1}^A=0$。另一侧同样计算。

对 $i\in A,j\in B$，按[交错公式 (4)](cycle.md#四点交错时的精确公式)计算。四段弧的 $u_\ell$ 依次是 $u_\ell(i),v_\ell(i),v_\ell^B(j),u_\ell^B(j)$，其中后两个向量用弧 $B$ 定义。同端相乘的和转到 $e_\pm$ 坐标后，两项符号均正，异端相乘的和转入后带符号 $s$。代入并计入 $Y_\ell$ 的负号，跨侧总贡献恰为
$$
 2\sum_{\ell,s}\left[-w_\ell(g-s\Delta_\ell)X_\ell Y_\ell
          +r_\ell^A X_{\ell+1}Y_\ell+r_\ell^B X_\ell Y_{\ell+1}\right].
$$
最后由二点公式，
$V^\mathsf T G e_s=\sum_\ell w_\ell(X_\ell-Y_\ell)$。
这就验证了 (8)。
