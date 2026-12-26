# 有限环面零模的极限和等号判据

**研究推导，待复核。** 采用[单个周期代价](scale.md#结论)。写 $R=n\epsilon$、$V=R^3$、$Z=K/\sqrt R$。以下结论适用于任意趋于无穷的环面列，只要求每物理体积的真实恒源压强增量 $G_R$ 具有局部一致极限 $\mathcal G$，
$$
           \mathcal G(H)=\sigma |H|^2/2+o(|H|^2),\qquad
                              0\le\sigma\le c_e^2 .
$$
原 GG 固定一层送体积时 $\sigma=c_e^2 U_{N,t+}$，见[定层二次项](origin.md#结论)。先逐层送体积再去格距及相应对角逼近时 $\sigma=c_e^2 w_{t+}$，见[连续二次项](equality.md#结论)。不预设任意同步去格距与体积的压强收敛。

## 统一上界与反向判据

对 $M_R(v)=\log\mathbb E e^{v\cdot Z}$，任意 $v_R\ne0$，$|v_R|=o(R^{3/2})$，有
$$
         \boxed{\qquad
              \limsup_R\frac{2M_R(v_R)}{|v_R|^2}\le\sigma .
         \qquad}                                                     \tag{1}
$$
因为 $M_R(v)=V G_R(v/\sqrt V)$，用[整数增幅](moderate.md#整数增幅)把 $v_R/\sqrt V$ 放大到任意固定半径后再送半径至零即可。对每个有限环面另有 Maxwell 上界 $2M_R(v)\le c_e^2|v|^2$ 以及[实倾斜方差下界](../gauge/duplicate.md#扇区与源)
$$
        M_R(v)\ge v^{\mathsf T}\operatorname{Cov}(Z)v/2 .
$$
特别 $\sigma=0$ 时 $Z$ 在所有有限阶矩下趋零。在 $\sigma>0$ 时，下列条件等价。

* $\mathbb E Z_1^2\to\sigma$。
* $Z\Longrightarrow \mathcal N(0,\sigma I_3)$。
* 对所有 (1) 的序列，该式的商都收敛到 $\sigma$。

确实原正方环面对独立反号和置换不变。故第一项与两个上、下界给第三项，第三项在固定 $v$ 上给第二项，次高斯矩给反向。第二项的收敛自动包括全部矩及复源在紧集上的一致收敛。第三项还给任意 $s_R\to\infty$ 且 $s_R=o(R^{3/2})$ 时，$Z/s_R$ 以 $s_R^2$ 为速度、以 $|x|^2/(2\sigma)$ 为率函数的中偏差。可直接用实指数 Markov 与在给定斜率处倾斜后集中，对数矩极限处处可微且有限。

## 用单个绕数触发等号

设 $\sigma>0$。若有整数向量 $k_R$ 满足
$$
            0<|k_R|=o(\sqrt R),\qquad
         \frac{2R D_R(k_R)}{|k_R|^2}\longrightarrow \sigma^{-1},
                                                                    \tag{2}
$$
则上面的三个条件都成立。事实上取 $v=k_R/|k_R|$ 用[离散导数下界 (7)](scale.md#周期概率的离散导数)，
$$
             \mathbb E Z_1^2\ge \frac{|k_R|^2}{2R D_R(k_R)}
                                  -\frac{|k_R|^2}{4R} .
$$
式 (1) 和方差下界给另一侧。$k_R$ 可以改变方向。这里用到比[稀密度的最优代价](scale.md#结论)强的**尺寸**条件，那里的逼近周期可远大于 $\sqrt R$。

还可在临界尺寸 $|k_R|\asymp\sqrt R$ 使用下面的等号。给定 $x\ne0$，若
$$
          k_R/\sqrt R\to x,\qquad
                   D_R(k_R)\to |x|^2/(2\sigma),                    \tag{3}
$$
则对任一聚点分布 $p$ 有
$$
    \boxed{\qquad
       e^{x\cdot y/\sigma-|x|^2/(2\sigma)}p(dy)=p(dy-x).
      \qquad}                                                       \tag{4}
$$
这表示指数倾斜恰为平移，不要求 $p$ 先有密度。

证明中令 $v=x/\sigma$，$p_R(l)=\Pr(K=l)$，
$$
       q_R(l)=e^{v\cdot(l+k_R)/\sqrt R-M_R(v)}p_R(l+k_R).
$$
由[周期的和差式 (3)](scale.md#不付零周期归一代价)和反号对称，
$$
    0\le\operatorname{Ent}(p_R\mid q_R)
         \le M_R(v)-v\cdot k_R/\sqrt R +D_R(k_R).
$$
上界在 (1)、(3) 下趋零，还确定 $M_R(v)\to |x|^2/(2\sigma)$。由 Pinsker，两个概率在总变差下趋近，缩放后用次高斯界过极限即得 (4)。

若满足 (3) 的 $x$ 生成稠密加法子群，则三个等价条件仍全部成立。因为
$$
              e^{-\sigma |v|^2/2}\int e^{v\cdot y} p(dy)
$$
对每个这样的 $x$ 都有周期 $x/\sigma$，连续性迫使它恒为一。例如沿一根轴有两个不可公度的正长度取等即够，其它轴用置换对称。只有一套格周期的 (4) 不直接强制高斯性。

## 逆边长控制下的局部极限

另设 $R D_R(u)\le C$，$u$ 是一个坐标单位向量。例如原 GG 固定充分大的物理质量，[逆边长的上界](../diagonal/penetration.md#结论)在共同容许周期有这个性质，未给出它等于最优常数。则每条 $Z$ 弱收敛子列的极限有连续、严格正的密度 $p(y)$。在同一子列，
$$
    \sup_{k\in\mathbb Z^3}
         \left|R^{3/2}\Pr(K=k)-p(k/\sqrt R)\right|\longrightarrow0,
    \qquad
    e^{-C|y|^2}\le\frac{p(y)}{p(0)}
                              \le e^{-|y|^2/(2\sigma)} .           \tag{5}
$$
$\sigma>0$ 由 (1) 和离散导数下界得到。

确实 $0\le D_R(k)\le C|k|^2/R$。沿坐标的二阶差分至多为 $2C/R$。当 $|k|\le B\sqrt R$ 时，两侧各取 $m=\lceil\sqrt R\rceil$ 步，由
$$
  0\le D_R(k\pm m u)
       \le D_R(k)+m[D_R(k\pm u)-D_R(k)]+C m(m-1)/R
$$
得单步差下界 $-C_B/\sqrt R$，再用相邻起点的反向差给上界。在网格 $R^{-1/2}\mathbb Z^3$ 上对 $D_R$ 作逐轴线性插值，任一子列再取紧集一致极限 $D(y)$。由[谐和上界](../diagonal/winding.md#有限格结论)的高斯尾，归一化 Riemann 和给密度 $p=e^{-D}/\int e^{-D}$ 以及全空间的一致局部极限。给定极限分布已确定连续密度，故不用补抽。下界由 $D_R$ 的上界。上界用[单个周期 (4)](scale.md#不付零周期归一代价)，在 $k/\sqrt R\to y$ 时取 $a=y/(\sigma\sqrt R)$ 并用 (1) 即得。

特别在上述逆边长控制下，前三项等价条件还等价于每个固定 $x\ne0$ 和每个 $k_R/\sqrt R\to x$ 均满足 (3)。若 (2) 用单位 $u$ 成立，便有完整的高斯局部极限。相反，即使已有弱高斯极限，(5) 只把 $D_R(k)$ 控制到固定精度，不自动给单位周期所需的 $o(1/R)$ 误差。

## 只看零周期原子

不要求单位周期的逆边长控制，仍有
$$
  \boxed{\qquad
       \liminf_R R^{3/2}\Pr(K=0)\ \ge\ (2\pi\sigma)^{-3/2}.
  \qquad}                                                          \tag{6}
$$
右端可为无穷。$\sigma>0$ 时，零周期一项收敛到该下界，当且仅当整张周期表有 (5) 的高斯局部极限。此判据不假设概率质量函数已有一致连续性。

将 $z_R(k)$ 在格距 $1/\sqrt R$ 的小格上常数延拓为 $f_R(y)$，每小格取中心 $k/\sqrt R$。以 $A(y)=e^{-|y|^2/(2\sigma)}$ 表高斯上包络，$\sigma=0$ 时用 $\mathbf1_{\{0\}}$。由 (1) 和[单个周期不等式](scale.md#不付零周期归一代价)，对任意 $k_R/\sqrt R\to y$ 有 $\limsup_R z_R(k_R)\le A(y)$，只需对每个固定 $v$ 用 $a=v/\sqrt R$ 再优化。$f_R$ 由裸 Maxwell 界受共同可积高斯控制，积分恰是 (6) 左端取下极限前的倒数。于是得 (6)。若 $\sigma>0$ 且取等，支配收敛先用于 $(f_R-A)_+$，再用总积分，得 $\|f_R-A\|_1\to0$。

还有[谐和分解 (3)](../diagonal/winding.md#谐和部分与双副本)所给出的正定性。具体可取三个基向量的整数周期表及其实键势，按整数线性组合选全部 $s_k,v_k$。展开跳跃项并作恰当面 Gaussian 积分及平坦相位积分，每一存活项的系数非负，$k$ 只出现在平移给出的整数格字符中。除以零周期的和得到特征函数，再乘正定高斯因子，故 $z_R$ 在 $\mathbb Z^3$ 上正定且 $z_R(0)=1$。因此
$$
       d_R(j,k)=\sqrt{2(1-z_R(j-k))}
$$
是平移不变伪距离，且 $|z_R(j)-z_R(k)|\le d_R(j,k)$。这也可由字符在二阶空间中的距离直接得到。

给定 $\eta>0$，取小球使 $A\ge1-\eta$。上面的积分收敛保证在这球内，$z_R(k)<1-2\eta$ 的格点只有 $o(R^{3/2})$ 个。对半径一半以内的每枚格位移 $j/\sqrt R$，都可找到 $k/\sqrt R,(k+j)/\sqrt R$ 均在原球内且都未被剔除。故 $d_R(j,0)\le4\sqrt\eta$ 一致。由此得紧集上一致收敛，尾部用高斯包络，证得全部高斯局部极限。反向只需在 (5) 中取 $k=0$。在 $R D_R(u)\le C$ 时，(6) 收敛到下界也等价于本页开头的三个条件。
