# 方环冻结接线的整圈微分检验

研究推导，待复核。接[冻结接线分位数](../centerstep/quantile.md)及[内孔增长](../boundarylift/hole.md)。三维最近邻 XY，$\beta=\beta_\chi$，$\pi$ 为全格自由参考态。记 $a_i=X_i^2$，$\bar a_i=1-a_i$。在 $Q_{4l}$ 内用 $K_{ij}=\beta\sqrt{a_i a_j}$ 作铁磁 Ising，$Q_l$ 和 $\partial Q_{4l}$ 分别接线。$j_l$ 为两根接线关联的反双曲正切。以 $\langle\cdot\rangle_+,\langle\cdot\rangle_-$ 表两根同取正、分别取正负的条件均值，第二个号是外沿。写
$$
  t_i=\frac\beta2\sqrt{\bar a_i}
          \sum_{k\sim i,\ k\in Q_{4l}}\sqrt{a_k}
          \big(\langle\sigma_i\sigma_k\rangle_+
                     -\langle\sigma_i\sigma_k\rangle_-\big).
$$
每项非负，因接好两根但不固定号时，两根乘积与边乘积有非负协方差。接线后两端已在同一根的普通边贡献为零。另记
$$
    C^X_{ij}=E_\pi[\operatorname{sgn}X_i\operatorname{sgn}X_j\mid a],
        \qquad C^Y_{ij}=E_\pi[\operatorname{sgn}Y_i\operatorname{sgn}Y_j\mid a].
$$
后两项按原图未接线的全格符号律计算。等价地可在大自由盒上先用两份未接线的条件 Ising 核，再取自由极限。

## 结论

令 $\psi$ 为从零开始、非降、趋于无穷的连续可微函数，置
$$
       \mathcal E_l(\psi)= E_\pi\!\left[
             \psi'(j_l)^2\sum_{i,j\in Q_{4l}} t_i t_j
                                         C^X_{ij} C^Y_{ij}\right].
$$
有
$$
      \boxed{\quad
           \operatorname{Var}_\pi\psi(j_l)
                      \le \frac{\pi^2}{8}\mathcal E_l(\psi).
                \quad}                                               \tag{1}
$$
右端常数中的 $\pi$ 是圆周率。因而若存在一份这样的 $\psi$ 使 $\sup_l\mathcal E_l(\psi)<\infty$，则任意临界 Gibbs 态唯一。例如 $\psi(u)=\log(1+u)$ 时只需在二次型中对每个 $t_i$ 除以 $1+j_l$。更定量地，若有非唯一性，则对每个这样的 $\psi$ 以及所有充分大的 $L$，
$$
       \boxed{\qquad
        \max_{1\le l\le L}\mathcal E_l(\psi)
             \ \ge\ c\,\psi\!\left(c_\eta(\log L)^{5/6}\right)^2 .
             \qquad}                                                 \tag{2}
$$
这里 $c>0$ 固定，起点可依赖 $\psi$。尚未得到所需的能量上界。

## 一次共同转动

振幅表正关联且交换两色保持分布。$j_l$ 逐点不减，故 $\psi(j_l(a))$ 与 $\psi(j_l(1-a))$ 的协方差非正。因此以 $F=\psi\circ j_l$ 记，有
$$
       2\operatorname{Var}_\pi F(a)
                    \le E_\pi|F(a)-F(1-a)|^2 .
$$
用 $X_i(\alpha)=X_i\cos\alpha+Y_i\sin\alpha$，$a_i(\alpha)=X_i(\alpha)^2$。沿实轴，$j_l$ 是有限多处 $|X_i(\alpha)|$ 的光滑函数，在绝对值的折点以外逐项微分。因
$$
            2j_l=\log Z_+(a)-\log Z_-(a),
$$
有
$$
           \frac d{d\alpha}F(a(\alpha))\Big|_{\alpha=0}
                    =\psi'(j_l)\sum_i t_i
                                     \operatorname{sgn}X_i\,\operatorname{sgn}Y_i .
$$
折点外的导数在每个固定盒有统一上界，$F(a(\alpha))$ 绝对连续。沿 $\alpha\in[0,\pi/2]$ 用 Cauchy 及旋转不变性，上述变差右端至多是 $\pi^2/4$ 乘零处导数平方的均值。给定所有振幅后，符号条件律为两份独立铁磁 Ising，故该均值就是 $\mathcal E_l$，得到 (1)。

可先在大自由盒上作以上全部计算，正关联来自两套符号的 Griffiths 比较。右端导数平方是固定窗内局部读数，坐标为零的集合概率为零，故有极限。它也确为全格条件核表达式。在 $\pi$ 典型振幅下，两色条件符号图各自唯一。具体地，任取一色，在大盒内把外邻该色符号接正。保持外邻振幅时的内振幅真边缘，被相同外邻条件下该色接正、另一色外接作用删去的图支配，按条件符号的自由图比较可先从更大自由盒出发。也可直接在全格 $\pi$ 中把大盒外邻该色一律加趋于无穷的正场。给定全部振幅时的改权因子随该色振幅递增，原振幅有格条件。极限将外邻该色取满并接正。给定振幅后的内盒正边界磁化乘本点振幅非负不减，在外邻取满的比较律下其平均就是实际圆周正边界磁化，随盒增长趋零。因此全格典型振幅下两份正边界符号磁化均为零，条件核唯一。两色的联合核也唯一，因给定边界后独立，有限窗上各自的上下界差趋零。

## 接线不可能整体移到无穷

存在统一 $c_0>0$ 使 $E_\pi e^{-2j_l}\ge c_0$。这是[接线退火](../../../ising-to-o-n/work/xy-cft/channel/sign.md#退火时可给定小带外振幅)和[全尺度曲率](../../../ising-to-o-n/work/xy-cft/operator/uniform.md)的一次应用。在大自由盒把两组端点都加趋于无穷的正 $X$ 场，会使 $a$ 增大。故 $E e^{-2j_l}$ 只减。极限中两组端点 $X=1$，给定振幅后从 $++$ 换成 $+-$ 的配分比为 $e^{-2j_l}$，外侧分支只接外沿一根，不受其反号影响。取平均后就是原圆周图两组端点反向与同向的配分比，有固定正底。于是对某固定 $b_0$ 有 $\pi(j_l\le b_0)\ge c_0/2$。这解释了 (1) 给的方差界为何足以推出紧性，再用[冻结接线分位数 (2)](../centerstep/quantile.md#单尺度结论)即可。

若有非参考态，可取一个非参考纯态 $\eta$。沿用[内孔增长的证明](../boundarylift/hole.md#单次预测)中的事件 $J_R$，即在 $\partial Q_R$ 判断某固定内窗读数的预测偏差。它在 $\eta$ 下概率趋一，在 $\pi$ 下概率至多 $C\exp[-c_\eta(\log R)^{5/2}]$，后者也可直接用[几何高阶预测](../centerstep/geometric.md#可增长的预测阶数)。二值数据处理给 $d(R)=D(\eta_{Q_R}\Vert\pi_{Q_R})\ge c_\eta(\log R)^{5/2}$。记 $b_L$ 为[分位数的定义](../centerstep/quantile.md#单尺度结论)中的记录值，$d(\lceil C b_L L\rceil)\le C' b_L^3$，故 $b_L\ge c_\eta(\log L)^{5/6}$。于是某个 $l\le L$ 满足 $\pi(j_l>b_L/2)\ge\delta_0$。与 $j_l\le b_0$ 的质量配对给方差下界，结合 (1) 得 (2)。
