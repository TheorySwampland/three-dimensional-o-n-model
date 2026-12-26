# 叠放平面磁窗控制整个低能带

三维最近邻 XY 在自由磁化率阈值 $\beta_\chi$，假设有非零全格距极限，采用[严格指数](../endpoint/strict.md) $1/2<\Delta<3/4$。只用轴向二点 $a_R^2=\langle s_0^1 s_{R e_1}^1\rangle$ 的正则变化和[平面窗增压与远腿折扣](../arm/power.md)。取该折扣中充分小的 $\omega>0$，记
$$
              \theta=\frac{1-\omega}{2-\omega}<1/2,\qquad
              p=1/\theta>2 .
$$

## 单侧投影和形式上界

取任意有限自由横截面 $B\subset\mathbb Z^2$，轴向无限柱。其[实际层转移](../../lee/spectrum.md#传递算子)除以首值后为 $P$，$H=-\log P$，$\Pi_E=\mathbf1_{[0,E]}(H)$。在单个时间层取边长 $R$ 的格点方窗 $C$，允许只与截面相交一部分，令
$$
      M_f=\sum_{x\in B\cap C} f_x e^{\mathrm i\theta_x},\qquad
                |f_x|\le C_0/R^2 .
$$
权可为复数。常数允许依赖 $C_0$，与横截面、窗及能量无关。对 $E\ge0$、整数 $k\ge1$，
$$
 \boxed{\begin{aligned}
      \| M_f^k \Pi_E\|&\le
          \left[C a_R(k+RE)^\theta\right]^k,\\
       |M_f/a_R|^p&\le C(1+R H)\quad\text{按二次型}.
 \end{aligned}}                                                       \tag{1}
$$
输出端没有能量限制。输入可为所有荷及能量不超过 $E$ 的任意叠加。对单位向量 $w$，特别有
$$
     \|M_f w\|\le C a_R(1+R\langle w,Hw\rangle)^\theta,\quad
     \|M_f P^{1/2}w\|\le
              C a_R(1+R\langle w,(I-P)w\rangle)^\theta .             \tag{2}
$$
这是[单侧磁算子问题](../../large-charge/commutator.md)在均匀上界权窗上的估计，未假定全空间齐次场的状态方程或热迹有界。

## 时间轴上的交叉项

在全格相隔 $2R$ 的 $n$ 张时间层上放同一方形窗，写 $f_j$ 为第 $j$ 窗的均匀概率，$u_j=(t/a_R) f_j$，$t\ge0$。对任意 $n$，
$$
   \log\mathbb E_0\exp\left(\sum_{j=1}^n u_j\cdot X\right)
                    \le C n \min(t^2,t^{2-\omega}),                 \tag{3}
$$
$X$ 为第一色。先设 $t\le R^2$。每次插入第 $j$ 张，在先前的场 $v=\sum_{l<j}u_l$ 上，相对两个单独增压之和的增量由[角配分不等式 (1)](../../lee/phase/angle.md#定理)至多
$$
 2\log(2)\,u_j^{\mathsf T}K_{u_j+v}v
   \le C t^2 (1+t)^{-\omega}
                 \sum_{l<j}G(f_j,f_l)/a_R^2
   \le C' t^2(1+t)^{-\omega} .
$$
第二步用[远腿折扣 (1)](../arm/power.md#结果)，最后一步用 $2\Delta>1$，具体可取 $1<b<2\Delta$，则各项至多 $C_b|j-l|^{-b}$。单窗用同页 (2)，相加得 (3)。$t>R^2$ 时用 $nt/a_R$，缩小 $\omega$ 使 $2(1-\omega)>\Delta$ 即可。

若在自由柱的平稳态中，每张窗换成任意实线性自旋读数，逐点实向量权模长至多 $C_0/R^2$，(3) 仍成立，常数可变。先取有限长的自由柱。实向量源看成真实角度，全部对齐只会使配分增加。再用 Ginibre 对正场增压的增边、增场单调性补到全格和完整均匀窗，最后送柱长趋于无穷。这里用有限自由横截面，未把周期缝直接放大为普通格边。

## 从平稳态到算子

写 $F=\operatorname{Re}M_f/a_R$，另一个实分量相同。$B_t=P^R e^{t F}P^R$ 自伴、半正定、紧且核严格正。平稳态单位基态 $\psi_0$ 与其正首向量的内积严格为正，于是
$$
 \|B_t\|=\lim_{n\to\infty}
           \langle\psi_0,B_t^n\psi_0\rangle^{1/n}
       \le\exp\!\left(C\min(|t|^2,|t|^{2-\omega})\right).
$$
这正是相邻时间层相隔 $2R$ 的 (3)。对 $s\ge1$，在 $P^R$ 的两侧夹入乘子不等式 $\mathbf1_{F>s}\le e^{t(F-s)}$，将 $t>0$ 优化。实虚两色、正负两向求和给出
$$
      \left\| P^R\mathbf1_{|M_f|>s a_R}P^R\right\|
                       \le C e^{-c s^p}.
$$
按 $s$ 积分，取充分小的 $c_1>0$，有
$$
              P^R\exp(c_1 |M_f/a_R|^p)P^R\ \le C I .                \tag{4}
$$
在 $\Pi_E$ 的值域上撤去两个 $P^R$ 至多损失 $e^{2RE}$。因此单位低能向量的层上密度给 $|M_f/a_R|>s$ 的概率至多 $\min(1,C e^{2RE-c_1 s^p})$。积分 $2k$ 次矩立即得到 (1) 首式。也可将门槛取在 $s_0^p=C_2(1+RE)$ 处分段，以上的尾至多 $e^{-c_1s^p/2}$。

由 (4) 在 $e^{R H}$ 的定义域上有
$$
            \exp(c_1|M_f/a_R|^p)\le C e^{2 R H}
$$
按二次型。对数为算子单调，给出 (1) 次式。对无界右端，先限制到 $\Pi_E$ 也可用逆算子的变分公式直接处理。即由 $A\le B$ 的正定形式不等式得每个 $t\ge0$ 有 $(A+t)^{-1}\ge(B+t)^{-1}$，用 $\log x=\int_0^\infty[(1+t)^{-1}-(x+t)^{-1}]\,dt$ 即得所需方向。最后从幂均值及 $x e^{-x}\le1-e^{-x}$ 得 (2)。

## 高荷与有限横截面强度

若 $T=\mathcal T_R$ 是无界纪录，同一自由柱中取[线性能量范围](../../lee/spectrum.md#结论) $R E_j\le C j$。式 (1) 在所有 $j\le q$ 的首态张成空间上同时给
$$
             \|M_f^k w\|\le [C a_R(k+q)^\theta]^k \|w\| ,
        \qquad q\le c T.
$$
这里 $j$ 取绝对值不超过 $q$ 的整数。固定 $q$ 荷的单个首态已有[零点交错的矩比较](../../large-charge/moment.md)，本页还允许这些荷扇区中的非首态。

在边长 $R$ 的自由方截面上，把齐次场加到全柱。若 $p_R(h)$ 为每点相对零场的对数增压，$t=h R^3 a_R$，则
$$
       R^3 p_R(h)\le C\min(t^2,t^{2-\omega}),\qquad
         p_R'(h)\le C a_R\min(t,t^{1-\omega})\quad(h\ge0).
$$
将足够长的有限时间段上的场按时间模 $2R$ 分组，用 Hölder 把每组场强度放大到 $2R h$，使用 (3) 再除以体积即可得首式。固定截面用平稳边缘或自由端的长段增压极限相同，由正转移的首特征值给出。第二式用凸性在 $2h$ 取割线。允许横截面继续增大而场仅加在这根方柱内时，除以受场点数也有同一上界。对于给整个无限空间加齐次场，此处的时间轴求和无法直接控制所有横向平移。
