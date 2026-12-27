# 任意弱同号表在报告后的最高项

**研究推导，待复核。** 按[弱二荷报告](../blocktilt/survival.md#结论)取三维最近邻零场球面，整数 $3\le N<\infty$，偶周期磁化率端点原温度周期热力学极限 $\pi$，W，$3/2<\rho<2$ 的宽二荷纪录 $r$。把两根弱腿换成任意固定 $p$ 根，允许各个子表完全不同量级。以下还允许外表的单位只控制最高次的方向值。

## 结论

写 $S_i=z_i/\sqrt{g_r}$，$K_{ij}=\pi[S_i\bar S_j]$，$n=r^3$。窗作直接格点和。固定有界内区 $I$，维数按格点计。令
$$
       V_l=S(W_l),\quad W_l\ge0,\quad W_l\ne0\quad(1\le l\le p),
       \qquad
       D(u)=\frac{\pi[\prod_l V_l\ \bar S(u)^p]}{p!\lambda},
$$
其中 $W_l$ 可在任意有限集上，$\lambda>0$ 可变。若
$$
                   \sup_{u\ge0,\ n\|u\|_2^2\le1} D(u)\lesssim1       \tag{1}
$$
（$u$ 支于 $I$），则对任意支于 $I$ 的 $f,h\ge0$，$n(\|f\|_2^2+\|h\|_2^2)\lesssim1$，有
$$
   \boxed{\qquad
      \liminf [x^j y^{p-j}]D(x T f+y T h)\ge0
                  \qquad(0\le j\le p).
      \qquad}                                                       \tag{2}
$$
这里
$$
      \Gamma=I_{\rm mat}+\frac{c^+Kc^-+c^-Kc^+}{2n}
               \succeq c I_{\rm mat},\qquad
      T=I_{\rm mat}-\frac{c^+\Gamma^{-1}c^- K}{2n},
$$
$c^\pm$ 为非负一致有界的对角权，$c>0$ 一致。尤其若 $D$ 的极化核逐点有界，(1) 成立。没有给低阶子表选择共同的 $\lambda$。

## 统一步长

用[两轴报告](../blocktilt/unbalanced.md#允许两根轴的复报告)的信号
$\mathrm i(c_i^+\bar S_i-c_i^- S_i)/\sqrt{2n}= (BU)_i$，取 $U$ 的稳定坐标为 $(-\mathrm i S_i,-\mathrm i\bar S_i)/\sqrt n$，记 $A=\pi[UU^\top]$。令
$$
        F=(-\mathrm i)^p\prod_l V_l/\lambda .
$$
沿总剂量 $t\in[0,1]$ 用[参考数据和逐步记录](../blocktilt/survival.md#保留一份负的均值)的 $m_t,C_t,H_t$ 及归一泛函 $\nu_t$，记
$$
     J_{L,b}(t)=\nu_t[L\,{:}(U-m_t)^{\otimes b}{:}_{C_t}],
                      \qquad L=1,F .
$$
$C_t-A$ 在 Hilbert–Schmidt 范数一致有界。假设在一步开始时 $J_{1,b}(t)\to0$（逐个固定 $b\ge1$，同一范数），并且带 $F$ 的前 $p$ 阶含常数项在非负单位方向上的同向缩并有界。由[共同实位移 (1)](translate.md#结论)，
$$
       \|J_{L,b}(t)\|_{\rm HS}^2
                         \le M_t b! C_*^{b}
                     \qquad(b\ge0,\ L=1,F).                         \tag{3}
$$
这里 $C_*$ 只依赖固定的 $p$、参考二点条件及坐标，$M_t$ 可依赖所选历史的前 $p$ 阶界。$\lambda$ 可放进最后一根标签。[逐点闭锥](../blocktilt/boost.md#实锥)保证各步的实稳定性。各前段插入非恒零只需在满测集要求，见下节。

开始时无插入的假设由[固定阶 Wick 界](../fock/cumulant.md#结论)给出。带 $F$ 的 $b<p$ 阶皆零，第 $p$ 阶只读 $-\mathrm i\bar S$ 的分量，故 (1) 给出所需的方向界。于是可以预定有限个短步，令[一步恒等式](../forecast/signal.md#恒等式)中的新参考协方差 $\Gamma_{\rm step}\succeq(3/4)I_{\rm mat}$，且回归矩阵 $D_{\rm step}$ 满足 $C_*\|D_{\rm step}\|_{\rm op}^2\le1/2$。不需把 $F$ 加到常数上作实稳定插入。

## 选择记录

以 $w_f^\top U=\mathrm i\bar S(f)$，$w_h^\top U=\mathrm i\bar S(h)$ 定义两根末端列。每步以该步 $H_{\rm step}^\top$ 向前拉回，依次得到 $u_t,v_t$，初端为 $H_1^\top w_f,H_1^\top w_h$。读
$$
      Y_t=\big\langle J_{F,p}(t),u_t^{\otimes j}
                                   \otimes v_t^{\otimes(p-j)}\big\rangle .
$$
$Y_0$ 正好是 (2) 所测系数乘 $j!(p-j)!$。这是因为拉回后只有反号分量能接入 $p$ 枚同号腿，每一窗恰由 $T$ 给出。

若沿子列 $Y_0$ 有严格负的上界，就在每步保持这样的上界。具体地，以新参考标准噪声取期望，$\Lambda$ 为这步的有号配分除以匹配参考密度。一步恒等式的零次给出
$$
                         E[\Lambda Y_{t+s}]=Y_t .
$$
由 (3) 的几何尾，$\Lambda J_{L,b}(t+s)$ 对每个固定 $b$ 在二阶有界，特别 $\Lambda Y_{t+s}$ 有二阶界。且 $\Lambda\to1$、$\Lambda J_{1,b}(t+s)\to0$（$b\ge1$）均在二阶成立。于是可在正底概率的记录中保留负上界，要求 $\Lambda\in[1/2,2]$，按次数截断带 $F$ 的全部固定阶范数，使总失败概率小于正底的一半，并同时使无插入误差按对角趋零。还可截断 $w_f^\top m_{t+s},w_h^\top m_{t+s}$，因为新添的高斯增量方差有界。下一步的 (3) 即可重用。

至少一份末端窗非零。对每个前段 $\prod_{l\le a}(-\mathrm i V_l)$，其未归一积分在该末端窗的 $a$ 次系数关于截至当前的所有记录实解析。按各步原标准噪声积分后是严格正的中性矩除以 $a!$，故其零集为零测集。这同时保证位移引理所需的非恒零和末端两变量式的非恒零。可先按 Fubini 排除使以后坏集有正测度的历史；新参考噪声有正定协方差。

末步取 $w=x w_f+y w_h$，乘回消去 $w^\top m_1+w^\top C_1w/2$ 的指数。全部固定阶系数紧，抽出共同极限。由[条件最高系数 (1)](../blocktilt/leading.md#结论)得到其 $x^j y^{p-j}$ 系数非负，与 $Y_1$ 矛盾。对不同标签按各自变量依次求相邻商，每一商仍是相应实稳定变量的对数导数，见[不同标签版](../blocktilt/crown.md#报告后的点标签)。这完成 (2)。
