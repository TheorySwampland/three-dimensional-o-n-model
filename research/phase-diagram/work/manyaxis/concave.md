# 正凹函数给出的投影方差和实坐标阈值

**研究推导，待复核。** 取[隐去平面时的交叉抵消](cancel.md)。$z_i$ 是全部 $N-2$ 根可见坐标，$r_i^2=1-|z_i|^2$，$K_{ij}$ 是隐平面的实二点。写
$$
        L_{ij}=2K_{ij}/r_j^2,\qquad
        G_{ij}=2K_{ij}/(r_i r_j).
$$
$L_{ii}=G_{ii}=1$。$L_{ij}$ 在闭球上连续有界。异点可直接用隐平面对点 $j$ 的[首步](reflect.md#首尾一步)，给 $L_{ij}\le C\sum_k J_{jk}$。以下正凹函数均为各点分别选定。

## 任意单点形状

任取闭单位球上光滑非负的 $b_i(z_i)$，$-\nabla^2 b_i$ 严格正定，则
$$
 \boxed{\qquad
    \operatorname{Var}F
       \le E\sum_{ij} L_{ij}\, b_j\,
                   (\nabla_i F)^{\mathsf T}
                         (-\nabla^2 b_i)^{-1}\nabla_i F.
        \qquad}                                                    \tag{1}
$$
在[单点权的矩阵](cancel.md#结论)中有恒等式
$$
                  A_i=-\tfrac12\nabla^2[(1-|z_i|^2)a_i].
$$
因此只需取 $a_i=b_i/r_i^2$，问题在 $b_i$ 未必在边界为零。

先给 $b_i$ 加正常数。用 $b_i$ 与 $m(1-|z_i|^2)$ 的光滑凹最小值代替，取 $m\to\infty$。具体在
$(s+t-|s-t|)/2$ 中，将绝对值换成用偶的光滑概率核卷积后的函数，核支撑在 $(-\epsilon,\epsilon)$，其中 $2\epsilon<\min b_i$。两个偏导均非负且和为一，二阶型非正，所以复合后负 Hessian 仍有一致正下界。两份相差至少 $\epsilon$ 时恰等于较小的一份，在光滑区函数值为正。在球边界附近恰为 $m(1-|z_i|^2)$，故对应的 $a_i$ 满足[抵消公式 (1)](cancel.md#结论)的光滑假设。在开球每处最终恰等于 $b_i$，又因 $L_{ij}$ 有界，支配收敛后再撤掉起初的常数，即得 (1)。

举例取 $b_i=c_i r_i$，先以 $c_i\sqrt{r_i^2+\epsilon}$ 逼近，得
$$
   \boxed{\qquad
      \operatorname{Var}F
       \le E\sum_{ij}(c_j/c_i)\, G_{ij}\,
                                   |\nabla_{s_i}F|^2 .
        \qquad}                                                     \tag{2}
$$
这里 $\nabla_{s_i}$ 是完整球面梯度。确实 $(-\nabla^2 r_i)^{-1}=r_i(I-z_i z_i^{\mathsf T})$，而 $F$ 只读可见投影。(2) 对分点取的任意 Lipschitz 读数也成立。$G$ 不带振幅。特别这个估计不要求 $F$ 单调，也不要求 $F$ 只读长度。

## 每处两值的轴投影

各点任取可见空间内的单位向量 $e_i$，$x_i=e_i\cdot z_i$。固定阈值 $-1<t_i<1$，令 $\sigma_i=\mathbf1_{\{x_i>t_i\}}$。在 $[-1,1]$ 上置
$$
  B_t(x)=\frac{(1+\min(x,t))(1-\max(x,t))}{2} .
$$
它非负，$-B_t''=\delta_t$。对任意 $F=f(\sigma)$，$\Delta_i f$ 表把第 $i$ 位单独置一和置零的差，$p_i$ 是 $x_i$ 的密度。任取 $c_i>0$，有
$$
 \boxed{\qquad
   \operatorname{Var} f(\sigma)\le
      \sum_{ij}\frac{c_j}{c_i}\,p_i(t_i)
       E\left[L_{ij} B_{t_j}(x_j)|\Delta_i f|^2
                                             \,\middle|\, x_i=t_i\right].
           \qquad}                                                 \tag{3}
$$
可在右端用 $B_{t_j}(x_j)\le(1-t_j^2)/2$。各 $x_i$ 的边缘就是球面单坐标，条件于内点取球面切片的连续版本。不同位置的可见方向不必相同。

证明取支撑在点 $t$ 的 $\epsilon$ 邻域内的光滑概率密度 $h_{t,\epsilon}$，$\epsilon$ 足够小。把 $B_t$ 换成 $\int B_u h_{t,\epsilon}(u)\,du$，取
$$
       b_i=c_i\int B_u(x_i)h_{t_i,\epsilon}(u)\,du
                                        +\epsilon(1-|z_i|^2) .
$$
将 $f$ 在各二值参数上多重仿射延拓，代入
$\sigma_i^\epsilon=\int_{-1}^{x_i} h_{t_i,\epsilon}(u)\,du$。在 (1) 中，第 $i$ 处梯度为
$e_i h_{t_i,\epsilon}(x_i)\Delta_i f(\sigma^\epsilon)$，而负 Hessian 在此方向的值是
$c_i h_{t_i,\epsilon}(x_i)+2\epsilon$。因而二次式至多为
$h_{t_i,\epsilon}(x_i)|\Delta_i f(\sigma^\epsilon)|^2/c_i$。按 $x_i$ 积分，再送 $\epsilon\downarrow0$，给 (3)。合法性可用有限图相对球面乘积的光滑有界密度，指定 $x_i$ 后其余点恰在各自阈值上的质量为零。

## 一根轴上的有界变差

同一办法允许 $F$ 在给定其余坐标后，沿 $x_i$ 由多个固定切点分段。以 $h_i\,dx_i$ 为所选的非负曲率，原式成为
$$
     \operatorname{Var} F
        \le E\sum_{ij} L_{ij}
         \left[\int_{-1}^1 B_t(x_j) h_j(t)\,dt\right]
                         \frac{|\partial_{x_i} F|^2}{h_i(x_i)} .
$$
这里 $F$ 只读每点一个实轴，先取正的连续 $h_i$ 和光滑 $F$。可在每个跃点给曲率放一个正原子，贡献如 (3)，分母为该原子的质量，$\Delta_i f$ 换为该点的跳量。具体对有限分段、各闭段上的函数光滑且有有限的单侧极限时，将每个跃点处以 (3) 的累积量插值两份光滑延拓即可。不同切点取不交小区间，连续部分在这些小区间上的费用趋零，交叉项用 Cauchy 消去。式中各切点与曲率仍需预先选定。
