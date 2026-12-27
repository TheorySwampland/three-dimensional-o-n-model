# 正交两端处只留一阶的检验

研究推导，待复核。任取 $N=3,4$ 的有限零场普通图，四个不同标记 $a,b,c,d$，$A=C_{ab},B=C_{cd}$。钉住 $s_a=e_X,\ s_c=t e_X+\sqrt{1-t^2}e_Y$，记剩余未归一积分为 $[\,\cdot\,]_t$，$K(t)=[1]_t$，$p_0=[X_b]_0/K(0)$。置
$$
 \begin{aligned}
   U(t)&=[(X_b-p_0)X_d]_t=\sum_{j\ge0}u_j t^j,\\
   V(t)&=[(X_b-p_0)Y_d]_t/\sqrt{1-t^2}=\sum_{j\ge0}v_j t^j,\\
   L(t)&=[X_b-p_0]_t=\sum_{j\ge0}l_j t^j.
 \end{aligned}
$$
这些函数都整延拓。按坐标实配对，终端自由方向仅经 $t$ 出现，有 $Y_d$ 的插入必须留一根 $Y$ 接到 $c$，消去显示因子。或者把保留的向量对 $t$ 作上述角参数化，在转角的复邻域逐项解析，再用关于 $\sqrt{1-t^2}$ 的奇偶性消去两处分支。有限图积分在各紧集上绝对收敛。

## 展开系数

有
$$
      u_0\ge0,\qquad l_0=0,\quad l_j\ge0,\quad
                \boxed{\qquad u_j\ge |v_{j-1}|\qquad(j\ge1).}        \tag{1}
$$
具体地，令 $\omega_N$ 为一根均匀方向的第一坐标律，$\mu_{2k}=\int t^{2k}d\omega_N$，$Z=\int K\,d\omega_N$。则
$$
 \begin{aligned}
 Z\operatorname{Cov}(A,B)
    &= \sum_{k\ge0}\mu_{2k+2}
          \left(u_{2k+1}+\frac{N-1}{2k+1}v_{2k}\right)
                    - Z(\langle A\rangle-p_0)\langle B\rangle,\\
 Z(\langle A\rangle-p_0)&=\sum_{k\ge1}\mu_{2k} l_{2k}.
 \end{aligned}                                                       \tag{2}
$$
因此第一行之和里，除 $k=0$ 以外**全部单项非负**。余下两个可能的不利量是正交两端处的 $v_0$，以及从 $p_0$ 回到真实均值的中心化费用。这里没有断言 (2) 合计有号。

## 取任意角荷

改为只固定 $s_a=e_X$ 以及 $r_c=X_c^2+Y_c^2=x$，$0<x<1$。活动圆周写作 $\theta$，$X_d+\mathrm iY_d=\sqrt{r_d}e^{\mathrm i\theta_d}$。在这个条件下，$X_b$ 与以下各项均非负相关，
$$
           \cos(j\theta_c),\qquad
           \sqrt{r_d}\cos(j\theta_c\pm\theta_d)
                                \qquad(j\ge0).
$$
事实上再给定全部半径，用钉在 $a$ 的圆周 Ginibre。两个条件均值在余下表上都不减，因可将 $a$ 看作根角来配平任意净荷。对剩余半径用[格条件](../../../ising-to-o-n/work/phase-diagram/tilt.md#二倾斜场轴)。

写 $p(x)=E[X_b\mid r_c=x]$。若 $s_c$ 的角为 $\theta$，则 $t=\sqrt x\cos\theta$，在此参数下关于 $e_X$ 的旋转对称性使 $Y_d$ 的未归一角均值取相应的 $\sqrt x\sin\theta$ 倍，即在 $V$ 的式中将 $Y$ 换为 $s_c$ 垂直 $X$ 的单位方向后再投回。$p(x)=p_0+O(x)$ 由角平均即得。记
$$
   U_x(t)=[(X_b-p(x))X_d]_t,\qquad
   V_x(t)=[(X_b-p(x))Y_d]_t/\sqrt{1-t^2}.
$$
上述第二个协方差乘上条件配分恰为
$$
     \int \left[\cos(j\theta)U_x(t)
                 \mp\sqrt{x}\sin(j\theta)\sin\theta\, V_x(t)\right]
                                             \frac{d\theta}{2\pi}.
$$
$j=0$ 时令 $x\downarrow0$ 得 $u_0\ge0$。$j\ge1$ 时，低于 $x^{j/2}$ 的项均由 Fourier 正交消失，两个首项的角积分常数相同，
$$
      \int\cos(j\theta)\cos^j\theta\,\frac{d\theta}{2\pi}
       =\int\sin(j\theta)\sin\theta\cos^{j-1}\theta
                                            \,\frac{d\theta}{2\pi}
       =2^{-j}.
$$
故除以 $(\sqrt x/2)^j$ 取极限得 $u_j\mp v_{j-1}\ge0$。对第一类角荷相同地得 $l_j\ge0$。最后 $[(X_b-p_0)C_{cd}]_t=t U(t)+(1-t^2)V(t)$，用
$(2k+1)(\mu_{2k}-\mu_{2k+2})=(N-1)\mu_{2k+2}$
即证 (2)。

在 $v_0$ 处，$a,c$ 分别钉在不同块的一根轴上，于是 $X_b,Y_d$ 的条件均值对表一升一降，给定表后独立。因此 $v_0\le0$。若希望 (2) 的第一项仅凭 (1) 便有足够余量，$u_1$ 的系数仍差至多 $(N-2)|v_0|$，且尚未支付第二项。
