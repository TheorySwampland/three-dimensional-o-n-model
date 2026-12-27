# 一处磁三次秩至多一且无非磁三次正底即唯一

**研究推导，待复核。** 三维最近邻零场临界自由 XY。[标准磁方差单位](../normalization.md)下的磁聚点集记为 $K$，$W$ 为它是单点。$r_P$ 取内部与立方不变的磁三次实重数，$d_\chi$ 是非磁物理荷 $\chi$ 在 $P$ 处的径向底能。则
$$
   \boxed{\qquad
       \exists P\in K:\quad r_P\le 1,\qquad
          d_\chi\ne 3\quad\text{对每一 }\chi\ne1
                     \quad\Longrightarrow\quad W .
     \qquad}                                                         \tag{1}
$$
不对更低底能上的三次激发作限制。三以上的非磁底能只需使用[完整物理谱的局部有限性](../pairball/radial.md)，不要求任何给定大小的谱隙。也不要求磁三次线的自三点或四点有限部分非零。

## 固定参照与测试

反设不唯一。[全轴不动](../equator/global.md)和[低底消去](height.md#每个峰使用的高度)已排除 $r_P=0$。$r_P=1$ 时由局部有限性可取
$$
                      3<\alpha<D(P)
$$
其中 $D(P)$ 如[两端传递](../trial/rate.md)。在该引文给出的基点邻域内用[秩一穿越的前半段](../trial/rank.md#从基点到内部固定参照)，将那里选取 $\alpha$ 的下限改为三。取[实际非退化弧](../analytic/selection.md)上一份固定内部参照 $q$。这一步只须基点没有非磁三次正底。用同一参照、同一实际访问的对数长度及同样的速度估计选 $d\to0$，$\mathscr L=\log(e/d)$，并记 $p_j$ 为实际各层字母律。有任意预定的 $C\mathscr L$ 步可用于[加权比较](../trial/weight.md)，到右端的余量除以 $\mathscr L$ 趋于无穷。

固定 $a\ge4$、$1<\rho<2$ 充分靠近一。对于任意预定的充分小 $\theta>0$，有第零层半宽 $C\mathscr L$ 盒中的事件 $\Gamma$，
$$
          \pi=\tfrac12(p_0+q)(\Gamma)\ge d^{\rho+o(1)},\qquad
           |E_\mu[g_\Lambda\mathbf1_\Gamma]|\ge d^\theta\pi .       \tag{2}
$$
第二式在能用共同通道生成 $\Gamma$ 的任一细盒 $\Lambda$ 上读。$\mu$ 是两份细律等权混合后再接上通道。

## 用近一次费用完成最后一次比较

取 $0<\varepsilon<1/(1000(1+a))$，
$$
      H=b^k\asymp d^{-\varepsilon},\qquad
      p=p_{-k},\qquad R=\lfloor d^{-\rho/5}\rfloor,\qquad
      \Lambda=B_{8R}.
$$
这里的 $k$ 与[镜像的归纳](reflection.md)中的步数分别选。取 $\eta,z>0$ 充分小使
$$
                 \eta+\alpha z<(\alpha-3)\varepsilon/2 .
$$
此后预选 $\kappa>0$ 满足[镜像界 (1)](reflection.md#结论)的要求，并使 $\kappa<\varepsilon/4$。所需 $\theta$ 由最后各项的严格余量确定。所有靠近 $\rho$ 的速度及势的指数和所需的固定矩均可随后一次预选。

按[加权比较 (1)](../trial/weight.md)取 $V_i,O,N$，其中 $p(V_i),q(V_i)\le d^{\rho-\kappa}$，$\mu(O)\le C d^{2\rho/5-3\kappa}$，$\mu(N)\le d^M$。由[远外圈 (1) 和固定侧 (4)](exterior.md)，某个 $c_0>0$ 满足
$$
             \mu(\Gamma\cap O)+\sum_i q(V_i\mathbf1_\Gamma)
                                 \le C\pi d^{c_0}.                 \tag{3}
$$
只剩实际侧的读数。由[两处镜像给一端壁界](reflection.md)，有 $m_{d^{-z}}(V_i)\le C d^{\rho-\eta}$，每个 $i$ 用同一份提前留出的细层段。

$\Gamma$ 的祖先在 $B_m$，$m=C H\mathscr L$。若 $|i|_\infty\le2m$，按[末层投影](../rarity/guard.md#两种可丢弃的坏事件)删去距 $i$ 不足 $2H$ 的末层格胞。剩下事件包含 $\Gamma$，概率至多 $C\pi$，与 $V_i$ 的私有数互离且支撑相距至少 $cH$。其余位置直接用 $\Gamma$。以 $V_i$ 为内端，[已有起步界的第二式](reflection.md#已有起步界的向外传递)逐项给
$$
        p(V_i\mathbf1_\Gamma)
          \le C\{\pi d^{\rho-\kappa}
                        +d^{\rho-\eta-\alpha z}u_i^{-\alpha}\}+d^M,
      \qquad
       u_i=\begin{cases}H,& |i|_\infty\le 2m,\\
                         |i|_\infty,& |i|_\infty>2m .
             \end{cases}
$$
$\alpha>3$ 时 $\sum_i u_i^{-\alpha}\le C\mathscr L^3 H^{3-\alpha}$。故
$$
       \pi^{-1}\sum_i p(V_i\mathbf1_\Gamma)
            \le C d^{2\rho/5-\kappa}
                     +d^{(\alpha-3)\varepsilon-\eta-\alpha z-o(1)}
                     +d^{M-8\rho/5-o(1)} .                          \tag{4}
$$
取大 $M$，令 $\theta$ 小于 (3)–(4) 的各余量和 $\kappa$，同时满足[远外圈](exterior.md)的取值要求。[加权比较](../trial/weight.md)便给 $E_\mu[|g_\Lambda|\mathbf1_\Gamma]=o(d^\theta\pi)$，与 (2) 矛盾。

这里严格大于三的幂用于镜像归纳的每一轮和末次空间求和。若恰有非磁三次正底，[两端估计](../trial/rate.md)所给的幂只能取到三以下，本文未处理该情形。若 $r_P>1$，也还需构造带有所用速度与小势上盖的固定参照。
