# 两种相变方向在有限标签上的指数分离

研究推导，待复核。三维最近邻球面，固定 $N\ge3$。在正紧逆温区间内取 $\beta<\theta$，$\delta=\theta-\beta$。使用[半格标签](label.md#记录和结论)及该处的 $\eta,\sigma,c_1$，必要时减小 $\epsilon/\delta$ 的上界。取偶周期立方盒，体积 $V$，偶点为 $E$。在每个偶点多报一个比特 $D_i$，给定自旋后各自独立，取一的概率 $r_i^2$。每点的标签数仍为 $O(1/\delta)$，这里取 $\epsilon=c\delta$，$c>0$ 固定充分小。

在标签的比较中，奇点及不同半径格照[式 (1)](label.md#记录和结论)，同一半径格还要求 $D'_i=D_i$。若除去至多 $uV$ 个位置后逐处满足这些要求，写 $q\leadsto_u q'$。只在违反要求的位置付费，变好的标签可有任意多个。记 $\lambda_t$ 为零场周期图的标签律。对标签集 $B$ 置
$$
              B^{[u]}=\{q':\exists q\in B,\ q\leadsto_u q'\}.
$$
只需考虑有正概率的表。以下各处的 $p(t)$ 是零场每点体压强，$S(t)=\chi(t)/N$ 为单分量零场磁化率。

## 结论

以下两种情形都存在 $u,v,w>0$ 和每个充分大偶盒中的标签集 $B_V$，使
$$
        \boxed{\quad
             \lambda_\beta(B_V)\ge w,\qquad
             \lambda_\theta(B_V^{[u]})\le e^{-vV}.
               \quad}                                                \tag{1}
$$

* 若 $m_\beta=m_*(\beta)>0$ 且 $m_\theta<e^{c_1\delta/2}m_\beta$，则成立。特别覆盖假想的有限右端。
* 若 $m_\beta=0$ 且 $\beta\in\mathcal D_N$，而 $s=S(\theta)<\infty$，则可取 $\lambda_\beta(B_V)\to1$，并有
  $$
             u,v\ge c\,\left(\frac{\sqrt{\log(2+s)}}{1+s}\right)^3 . \tag{2}
  $$
  常数可只依赖分量数及正紧温区。第二种情形不需要 $\mathcal D_N$ 为区间。

后一情形给真实温度压强差的一个单侧限制。令 $\pi_\beta$ 为唯一平移不变零场态，$b_0=|\sum_{i\sim 0}s_i|$，
$$
    d(b)=\log\Phi_N(\theta b)-\log\Phi_N(\beta b)
                       -\delta b(\log\Phi_N)'(\beta b).
$$
则
$$
 \boxed{\quad
   p(\theta)-p(\beta)-\delta p'(\beta)
        \ \ge\ \tfrac12\pi_\beta d(b_0)
              +c\frac{\log^{3/2}(2+s)}{(1+s)^3},
          \qquad \pi_\beta d(b_0)\ge c'\delta^2 .
         \quad}                                                      \tag{3}
$$
例如在假设 $p(\beta+t)-p(\beta)-tp'(\beta)\le Kt^2$ 沿某列 $t\downarrow0$ 成立时，该列上
$S(\beta+t)\gtrsim_K t^{-2/3}\sqrt{\log(2/t)}$，包括值为无穷的情形。没有为所有候选端点假定或证明这一二阶上界。

## 允许任意坏位置

增加一个比特后，[分位比较 (5)](label.md#偶点格内的一致比较)仍成立。相应的 $f$ 改成 $r^2 f$ 或 $(1-r^2)f$，用同一证明即可。前者在 $r\ge1/2$ 时多出的因子在 $[1/4,1]$，后者只将 $k$ 加二。这比直接对含标记的密度套用振幅界更合适，因为标记权在端点会消失。

保持 $q\leadsto_u q'$，写 $B$ 为违反要求的位置。耦合两份记录下所有偶点的 $x_i$，在 $E\setminus B$ 做原分位构造，其余偶点任取条件分位。这样每个好偶点都有 $e^{\eta\delta} r'_i\ge r_i$。在这份偶点耦合下，仍令低逆温的一侧用原条件律。高逆温一侧作以下临时改动。

* 每个坏偶点在所有圆周边及所有圆周读数中用低侧的 $r_i$ 代替 $r'_i$。
* 在奇点基权内，每个坏奇点用 $a_j$ 代替 $a_j'$。好奇点仍用改动前的 $a_j'$。

即使这两类新数据不是同一张自旋表的几何读数，也能用[奇点基权和圆周配分](label.md#奇点的外部向量和)作为概率核。相应半径和角的联合律先给定两份偶点，再按该耦合平均，记高侧得到的律为 $\widehat\mu$。现在所有位置都满足比较所需的半径和外部和的条件，故 [式 (3)、(4)](label.md#记录和结论)的左侧都可用 $\widehat\mu$。特别若 $Z_E=|E|^{-1}\sum_{i\in E}z_i$，则
$$
             \widehat\mu |Z_E|^2\ge
               e^{c_1\delta}\mathbb E_\beta[|Z_E|^2\mid q]-C/V .     \tag{4}
$$
误差来自剔除偶点的对角项。

记 $P_t^E(h\mid q)=\log\mathbb E_t[e^{h\sum_{i\in E}X_i}\mid q]$，$X_i=\Re z_i$。在 $0\le h\le1$ 时，
$$
    \left|P_\theta^E(h\mid q')
              -\log\widehat\mu e^{h\sum_{i\in E}X_i}\right|
                       \le C |B| .                                  \tag{5}
$$
确实给定两边的偶点后，改动只涉及至多 $6|B|$ 条圆周边、$|B|$ 个奇点基权因子及 $|B|$ 个场因子。边与场作用有界，奇点处 $\Phi_k$ 的自变量也一致有界。未归一化积分及配分各付出 $e^{C|B|}$ 的比值代价，归一后再按原先的偶点耦合平均。这样不需要给任意拼接的标签表估计概率。由 (5) 及改动后的场比较，
$$
                P_\theta^E(h\mid q')
                   \ge P_\beta^E(e^{-\eta\delta}h\mid q)-CuV.       \tag{6}
$$

## 实际体极限

只将平移不变态分类用于周期极限和周期外场的方向导数。具体地，[Barez 定理 1–2](https://hexagonmath.org/pdf/2612.07648v1#page=1)适用于任意有限 $N\ge2$、正有限逆温度的各向同性最近邻单位球面，包含有限指数子格不变的零场 Gibbs 态。其磁化连续性不保证有序集连通。本文不对一般零场 Gibbs 态施加平移不变性。

记 $P_t^E(h)$ 为不加记录条件、只在偶点加场的每点体增压，则
$$
                      \partial_{h,+} P_t^E(0)=m_t/2 .               \tag{7}
$$
由[偶点场的变分论证](../../../ising-to-o-n/work/phase-diagram/record.md#施加偶点场)，只须取保持奇偶的子群不变的零场 Gibbs 态，它们均平移不变。对任意事件族 $F_V$，如果每个 $q'\in F_V$ 都满足 $V^{-1}P_\theta^E(h\mid q')\ge a$，则
$$
                   \lambda_\theta(F_V)\le
                       \exp\{V[P_\theta^E(h)-a+o(1)]\}.              \tag{8}
$$
这只须先对指数矩去条件。以下选定 $h$ 后送体积趋于无穷。

### 有序出发

沿用[整盒球面极限 (4)、(5)](../../../ising-to-o-n/work/phase-diagram/loop.md#局部与整盒的磁化方向)的 $e$ 和 $a=\nu_{e_1}(s_{0,1}^2-s_{0,2}^2)\ge m_\beta^4>0$。$U$ 是均匀方向 $e$ 在隐圆周平面上的投影长度平方。则在低侧，
$$
       \left(|Z_E|^2,\ |E|^{-1}\sum_{i\in E}D_i\right)
           \ \Longrightarrow\
        \left(m_\beta^2 U,\ 2(1-a)/N+aU\right).                     \tag{9}
$$
确实对两个奇偶子格分别取经验态，极限均满足零场 DLR 及有限指数子格平移不变性，故两者全平移不变。它们互为一步平移，因而相等，随后用整盒经验态的识别。给定自旋后标记的平均方差至多 $1/|E|$，故可换成 $r_i^2$，读单点二阶张量即得 (9)。

于是 $\mathbb E_\beta[|Z_E|^2\mid Q]$ 也趋于同一分布 $m_\beta^2 U$。事实上用 (9) 的第二项作相同仿射变换来预测第一项，均方误差趋零，条件期望的误差只能更小。取
$$
                m_\theta^2<z<z'<e^{c_1\delta}m_\beta^2 .
$$
以 $e^{c_1\delta}\mathbb E_\beta[|Z_E|^2\mid Q]\ge z'$ 为 $B_V$，则由 (9) 其概率有严格正下界。对 (1) 的每个见证，(4) 给 $\widehat\mu |Z_E|^2\ge (z+z')/2$（$V$ 充分大）。因 $|Z_E|\le1$，$\widehat\mu\{|Z_E|\ge\sqrt z\}$ 有统一正下界。共同圆周旋转不变，故任取 $m_\theta<y<\sqrt z$，$\widehat\mu\{\Re Z_E\ge y\}\ge c_y>0$。代入 (5) 有
$$
           V^{-1}P_\theta^E(h\mid q')\ge yh/2-Cu+V^{-1}\log c_y .
$$
由 (7) 先取足够小的固定 $h>0$ 再取 $u>0$，用 (8) 即证 (1)。

### 不可和且无磁化出发

取边长 $R$ 为偶数的格盒 $H_R$，$T_R=\sum_{i\in E\cap H_R}X_i$，$a_R=R^{-3}\pi_\beta(T_R^2)$。反射置换奇偶两半，再用平方三角不等式，$T_R$ 的方差至少为全盒纵和方差的四分之一。因此由[弱场带式 (2)](../disorder/gap.md#把转角全部放在弱场带内)及二点非负，
$$
                         a_R\ge c R\sqrt{\log R}.
$$
这里与下文的有限图四阶及指数矩上界用 [D’Ambrosio 推论 1.4(b)](https://hexagonmath.org/pdf/2612.05780v2#page=2)，各位置的读数系数均非负，零场有限图的结论可逐个固定盒取体极限。取 $h_0=(R^3 a_R)^{-1/2}$。由四阶矩至多三倍方差平方，
$$
                    \pi_\beta\log\cosh(h_0 T_R)\ge c_0>0.
$$

在大周期图上用 $H_R$ 的平移尽量平铺，忽略余条，$R$ 固定。设 $T_H$ 为每一小盒中偶点上的和。则
$$
           P_\beta^E(h_0\mid Q)\ge
                       \mathbb E_\beta\left[
                            \sum_H\log\cosh(h_0T_H)\mid Q\right].    \tag{10}
$$
给定全部 $X$ 轴以外的坐标，再给定标记的独立随机数，标签全部确定，$X$ 符号是零场铁磁 Ising。用 Griffiths 将各小盒指数矩之积作为下界，反号对称后可用双曲余弦。两次对数 Jensen 即证。右侧除以 $V$ 后在 $L^1$ 下趋于 $R^{-3}\pi_\beta\log\cosh(h_0 T_R)$。确实按平铺的有限指数子格取周期图经验态，极限满足 DLR 且平移不变，因 $m_\beta=0$ 必等于 $\pi_\beta$；有界局部读数的均值收敛再作条件期望仍然成立。

因此以 $V^{-1}P_\beta^E(h_0\mid Q)\ge c_0/(2 R^3)$ 为 $B_V$，其低侧概率趋一。高侧取 $h=e^{\eta\delta}h_0$。按零场指数矩界和[有限磁化率的周期收敛](../../../ising-to-o-n/work/continuity/cut.md)，有 $P_\theta^E(h)\le s h^2/2$。取 $R$ 为不小于 $C_1(1+s)/\sqrt{\log(2+s)}$ 的最小偶数，固定 $C_1$ 足够大，使 $h\le1$ 且 $s h^2/2\le c_0/(8 R^3)$。由 (6) 可取 $u=c_2/R^3$ 使高侧条件增压每点至少为 $c_0/(4R^3)$。代入 (8) 即得 (1)、(2)。

## 标签丢失的温度信息

由 (1)、(2) 及相对熵对二元划分的下界，
$$
          \liminf_V V^{-1}D(\lambda_\beta\|\lambda_\theta)\ge v .
$$
标签只由偶点及与温度无关的独立随机数产生，故相对熵至多是偶点边缘的相对熵。将两份全图相对熵按偶点分解，给定偶点后奇点是独立的单点球面，每点恰应扣去 $d(b_j)$，其中 $b_j=|\sum_{i\sim j}s_i|$。压强可微及周期局部极限于是给出 (3) 首式。最后 $(\log\Phi_N)''$ 在 $[0,6\sup J]$ 上为严格正的连续方差，且 $\pi_\beta b_0^2\ge6$，故 (3) 次式成立。沿有二阶上界的列先由 (3) 得 $1+s\gtrsim_K\delta^{-2/3}$，代回对数项即得所述加强。

(1) 量化了若有重入或磁化率从无穷回落，实际两份有限字母表必须相差多少。没有由此证明这两种变化不可能，也没有将单向标签差预设成实际跨温的随机序。
