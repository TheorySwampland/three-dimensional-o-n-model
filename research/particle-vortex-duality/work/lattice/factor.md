# 回路比较中的磁通和标量源

**研究推导，待复核。** 使用[直径 $R=o(g^{-1})$ 的短距中性荷簇](range.md#结论)。这里将两面比较传到联合指数矩，另给[完整扣除 Maxwell 的角场](vortex.md)与同一涡线概率空间中大尺度变量的独立性。原变量与 Poisson 变量在不同概率表示中，以下分别陈述。

## 原变量的带源式

令 $\mathbb E_q$ 表**依带荷配分归一**的期望，$X=*F/(2\pi)$，$u=-DGq$。用[真实热场](../gauge/thermal.md#结论)
$$
          T(f)=e\epsilon^2\sum_x f_x(r_x^2-m_{N,0}).
$$
$f$ 可为任意实有界表，范围在固定物理紧集内。$h$ 为实边表，$\sqrt c\|h\|$ 有界。先在每层有限环面取极限，再取 $N\to\infty$。下式在上述一致界下成立，
$$
    \boxed{\quad
       \mathbb E_q e^{T(f)+i\langle h,X-u\rangle}
                      =\mathbb E_0 e^{T(f)+i\langle h,X\rangle}+o(1).
       \quad}                                                       \tag{1}
$$
对固定数目这类表，任意复源紧集上的联合指数矩及全部固定阶导数也有同一结论。对 $h_b=\epsilon H_i(\epsilon x_b)$ 的光滑单位磁通测试，[求和分部](charged.md#与真实热场的联合读数)给 $|\langle h,u\rangle|\le C\epsilon R$，可在 (1) 直接用 $X$。用格点表取两次极限时，若某个测试列没有极限，结论指两边之差的逐次上极限为零。

## 插入一条圈时的额外实线性项

记 $E^f$ 为在[回路标记律](insertion.md#包含全部绕数的标记律)中把共同站点势改成 $V_x-e\epsilon^2 f_x r_x^2$ 之后的归一真空，$H_q^f$ 表相应的余因子。热场中心常数在改权比中抵消。新的物理质量表被两个固定齐次物理质量夹住，故
$$
          H_q^f=e^{-\mathcal D(q)}(1+o(1))
$$
由[逐点径向符号](pressure.md#两个物质参数的符号)及[两面式 (1)](range.md#结论)直接得出。若 $R\le C_0/g$，同一论证给两面常数倍。插圈的全套混合差分界在 $E^f$ 下不变。确实，[站点速率](insertion.md#混合差分)改成 $a_x=3+O(g^2)$，Gamma 卷积逐点进行，真实径向正偶矩按[真空质量序](upper.md#两种齐次质量下的模长)由低质量端一致控制，Poisson 高斯支配仍成立。

对有限环面用
$$
            V_h(k)=\exp(2\pi c\langle Pk,h\rangle)
$$
并暂允许 $h$ 为复表。由[插圈的高斯支配 (3)](insertion.md#包含全部绕数的标记律)，$E^f|V_h|^p$ 在 $\sqrt c\|h\|$ 有界时对每个固定 $p$ 一致有界。把[恢复相位式 (7)](insertion.md#从长圈到短圈恢复相位)的终端测试由一改成 $V_h$。混合差分的辅助高斯表达中，提取 $V_h$ 后将每个 $U_j$ 换作
$$
               U_j\exp(2\pi c\langle PT_{\gamma_j},h\rangle).
$$
新增指数的绝对值至多 $C g B_{\gamma_j}$；Hölder 仍给原差分界。沿用[小盒选圈](range.md#在小盒内恢复全部重要相位)，得
$$
      E^f\!\left[e^{-2\pi i\langle u,k\rangle} V_h(k)\right]
                    =e^{-D_*}\left(E^f[F_0V_h]+O(gL)\right).
                                                                    \tag{2}
$$
只要 $R+1\ll L\ll 1/g$，$D_*=\mathcal D(q)+o(1)$。取 $h=0$，左侧为 $H_q^f$，可见 $E^f|F_0-1|^2=o(1)$。因此在 (2) 的右侧可以把 $F_0$ 换成一。若只要求 $R\le C_0/g$，按[固定倍数的版本](range.md#直径为电荷倒数的固定倍数)选择圈，(2) 给左侧的绝对值至多 $C e^{-\mathcal D(q)}$。

## 两种读数的区别

[Poisson 公式 (4)](maxwell.md#定理二分出-coulomb-自能)给下式，复表时二次式按双线性延拓，
$$
   \mathbb E_q e^{T(f)+i\langle h,X-u\rangle}
    = (\mathbb E_0 e^{T(f)})\,e^{-c\langle Ph,Ph\rangle/2}\,
          \frac{E^f[e^{-2\pi i\langle u,k\rangle} V_h(k)]}{H_q}.
$$
因此 (2) 给 (1)；右侧 $H_q$ 是未改势的余因子。$\mathbb E_0 e^{T(f)}$ 由[热场压强界](../gauge/thermal.md#从压强到全部紧支窗)一致控制。对复热源可按绝对值用实部控制，磁源取相应的纯虚表。由实热源的收敛和有限维全纯紧性，得到所说的复源和导数结论。$R\le C_0/g$ 时，同样有所有这些归一指数矩的一致上界。

另一方面，在正的涡线律中保留径向变量，定义
$$
           U_x=e^{i\alpha+2\pi i(GD^*k)_x},\qquad
                      B(h)=2\pi c\langle Pk,h\rangle .
$$
$\alpha$ 为独立均匀角。则在 $R=o(g^{-1})$ 下，(2) 也给
$$
    E\!\left[\prod_j U_{x_j}^{d_j}\ e^{T(f)+B(h)}\right]
            =e^{-\mathcal D(q)}\big(E e^{T(f)+B(h)}+o(1)\big).
                                                                    \tag{3}
$$
$E$ 读 Poisson 真空。这里 $B(h)$ 的真实指数矩对应 $X$ 的特征函数乘显式高斯因子，没有将 $B$ 与 $X$ 当成同一随机变量。复热源的延拓可由前述原变量公式反解，并除以 $H_q$ 后使用一致界。

由[重合点支配 (3)](vortex.md#穿过重合点)，(3) 允许对任意固定个 $\Delta_d<3/2$ 的缩放角场求和。于是每个共同聚点中，短距角场独立于任意这些 $T(f),B(h)$ 的极限族。具体地先取单位荷实、虚部，(3) 给混合矩分解，单位荷线性组合和 $T,B$ 各有任意实幅度的指数矩，所以联合律为乘积。其余允许的荷由[单位荷群的平方可积极限](vortex.md#其余低荷是单位荷的极限)传递。这里的独立性指每个预先指定的移动测试列的联合极限；在同一个固定格距，角与 $Pk$ 都读自同一涡线表，不能据此作有限层独立分解。
