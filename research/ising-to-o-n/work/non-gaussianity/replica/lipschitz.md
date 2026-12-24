# 实场标记路控制任意 Lipschitz 测试

**研究推导，待复核。** 这是[实向量场 Wick 比较](../../continuity/real-wick.md)的推广。任意有限铁磁球面图，包括给定任意真边界和任意全轴高斯报告后的图。下文用单位自旋 $s_i$，作用写为
$$
      \sum_{i<j}s_i^{\mathsf T}L_{ij}s_j-
             \sum_i s_i^{\mathsf T}B_i s_i+\sum_i h_i^{\mathsf T}s_i,
        \qquad \|L_{ij}\|_{\rm op}\le J_{ij},\qquad B_i\succeq0 .
$$
取 $N\ge2$，$h_i$ 任意实向量。记 $K_{ij}^\circ$ 为上文的标记路质量，已除以原配分。对任意实函数 $\phi$，令 $d_j$ 是只改 $s_j$ 时关于弦长的 Lipschitz 常数。则
$$
       \boxed{\qquad
           \|\operatorname{Cov}(s_i,\phi)\|_2
                         \le \sum_j K^\circ_{ij} d_j .
            \qquad}                                                 \tag{1}
$$
例如单点线性测试恢复原有的协方差算子范数界。以下先用球外延拓，同时给出看导数二阶矩的版本。与[同向场的反射耦合](../../continuity/mirror.md)的几何不同，这里不要求场在一根轴上。

## 高斯槽

使用[向量值 Wick 泛函](../../dimer-hit/color-wick.md#每个潜在向量的不同方向)的记号。普通槽集为 $I$，另有一批坐标 $j\in D$ 只供 $\phi$ 读取。两张表都取
$$
      X_a=b_a+2^{-1/2}\sum_\ell H_{a\ell}g_\ell,\qquad
      g_\ell\ \text{独立标准实高斯},\qquad
      \|H_{a\ell}\|_{\rm op}\le A_{a\ell},\quad C=AA^{\mathsf T}.
$$
两表的变量可以相同，索引暂时分开。记
$$
     F_S(\psi)=\mathbb E\left[\psi(X_D)
                               \prod_{a\in I\setminus S}|X_a|^2\right],
       \qquad F=F_\varnothing(1)>0,\qquad F_S=F_S(1).
$$
对实多项式 $\phi$，取确定方向 $u$ 同时平移 $b$ 两张表。以 $V(\gamma)$ 表普通槽间无重复点路径的顶点集，$C_\gamma$ 表其边权乘积，含长度零的路径。下证
$$
 \begin{aligned}
  F\left|\partial_u\frac{F_\varnothing(\phi)}F\right|
  \ \le\ &
     \sum_{j\in D}|u_j|
                  \sqrt{F F_\varnothing(|\nabla_j\phi|^2)}\\
   &+\sum_{\substack{a,b\in I,\ j\in D\\\gamma:a\to b}}
      |u_a| C_\gamma C_{bj}
              \sqrt{F_{V(\gamma)} F_{V(\gamma)}(|\nabla_j\phi|^2)} .
 \end{aligned}                                                      \tag{2}
$$
这里 $\nabla_j$ 对测试本身取第 $j$ 个向量变量的实梯度，$|\nabla_j\phi|^2$ 是对应实多项式。

将 $g$ 暂换为复变量 $\zeta$，$p$ 为普通槽向量的张量积，$p_S$ 略掉 $S$，写 $\phi p$ 表 $\phi(X_D)p$。使用同页 $D_0=I/\sqrt2,\ C_0=I$ 的热算子 $\mathcal W$，$D_0$ 在这里是该页矩阵参数。对任意两份实系数多项式，实高斯下的内积等于先各自作 $\mathcal W$ 再取标准圆复高斯内积。这是实高斯的 Wick 收缩，允许任意次数。选
$$
     \alpha=\frac{\partial_u F}{2F},
     \qquad f=\mathcal Wp,\qquad
     g=\mathcal W(\partial_u p-\alpha p).
$$
用[保持实内积的随机泛函 (4)](../../dimer-hit/color-wick.md#保持实内积的随机泛函)得到 $\lambda$，写 $\Lambda=\lambda\mathcal W$。算法产生的 $\Lambda$ 一经选定就固定。置
$$
       P=\Lambda p,\quad U=\Lambda(\partial_u p),\quad
       V=\Lambda(\phi p),\quad W=\Lambda(\partial_u(\phi p)).
$$
因为 $\operatorname{Re}\langle P,U-\alpha P\rangle=0$ 逐样本成立，在[逐槽交换的双线性型 (7)](../../dimer-hit/color-wick.md#逐槽交换不变的双线性型)中对这一对选 $B$，有
$$
   \langle U,V\rangle+\langle P,W\rangle-2\alpha\langle P,V\rangle
                                  = B(P,W)-B(U,V).
                                                                    \tag{3}
$$
左端取实部再对 $\lambda$ 平均，正好是 (2) 左端取绝对值以前的量。

## 在测试处停下

固定 $\Lambda$ 的一次实现。普通槽间的匹配仍按[两份张量匹配 (9)](../../dimer-hit/color-wick.md#两份张量匹配)，每条边 $ab$ 给一个张量 $Q_{ab}$，满足 $\|Q_{ab}\|_{\rm HS}\le C_{ab}$。第二份含 $\phi$ 的张量另有一个特殊顶点，可以接任意多条边，也允许内部收缩。在普通槽 $b$ 接到 $\phi$ 的变量 $j$ 时，取同一公式的 $Q_{bj}$ 及 $\phi$ 的一次 $\nabla_j$。这直接由对二阶常系数微分指数展开得到。每个普通槽至多接一条边，故在指定一批到 $\phi$ 的普通槽后没有附加阶乘。具体可先拆下所有普通槽与 $\phi$ 之间的混合微分，展开它们的乘积，再把只作用在 $\phi$ 内的热算子留在原处。

在 $W$ 中若 $u$ 直接作用于 $\phi$，用 $B$ 的范数界得到
$$
          \sum_j |u_j|\,\|P\|\,
                       \|\Lambda((\nabla_j\phi)p)\| .
$$
其余情况下 $u$ 在普通槽 $a$。在 (3) 右端，两份普通匹配叠加。若 $a$ 不连到特殊顶点，整个含 $a$ 的分量交换两份匹配及其 $u$ 标记，两项相消。若连到特殊顶点，从 $a$ 出发有唯一一条路，直到首次到达特殊顶点。此前普通槽各至多二度，$a$ 只有一条可用边，故普通部分 $\gamma:a\to b$ 没有重复点。末边一定在第二份，故路径的奇偶性也决定了来自 (3) 的哪一项。这里不需要 $\phi$ 只有一条入边。

固定这条路及末边所用的变量 $j$，把其余匹配先全部求和。普通路径上每个槽的两个位置都已占用。其余张量在第一份正是 $\Lambda p_{V(\gamma)}$，在第二份是
$$
              \Lambda\big((\nabla_j\phi)p_{V(\gamma)}\big),
$$
后一份还要把梯度向量指标与 $Q_{bj}$ 收缩。确实把选定的末边拆下以后，其余普通槽仍可任意接向 $\phi$，所有这些边和内部收缩都还在 $\Lambda$ 中。$B$ 的范数界及末边的 Hilbert–Schmidt 界给出这一路的绝对值上界
$$
        |u_a| C_\gamma C_{bj}
              \|\Lambda p_{V(\gamma)}\|\,
                 \|\Lambda((\nabla_j\phi)p_{V(\gamma)})\|.
$$
对上述两种情形都先用 Cauchy 再用随机泛函的等距，即得 (2)。需要的等距只涉及有限多个有限次多项式。

## 回到球面

采用[实高斯到球面的证明](../../continuity/real-wick.md#由实高斯回到球面)。令
$$
 M=\operatorname{diag}(mI+B_i),\quad
 G=(M-L/2)^{-1}=HH^{\mathsf T},\quad
 C=(mI-J/2)^{-1}=AA^{\mathsf T}.
$$
仍用该处逐块受 $A$ 控制的 $H$。每点取 $m$ 份普通槽，测试坐标表则每点只取一份，都用相同的块行，均值为 $Gh/2$。此时 $X$ 经普通槽乘积偏置后就是原作用将自旋换成 $x_i=R_i s_i$ 的模型，各 $R_i^2$ 的参考分布为独立 Gamma，形状 $m+N/2$，率 $m$。

对 $h_i$ 的单位方向求导，在 (2) 中每点 $k$ 的位移范数至多为 $C_{ki}/2$。把同一末点 $j$ 的全部路径及首行直接项作一次 Cauchy，得到
$$
       \|\operatorname{Cov}_m(x_i,\phi(x))\|_2
                \le\sum_j\sqrt{K^m_{ij}(1)\,
                                K^m_{ij}(|\nabla_j\phi|^2)} .
                                                                    \tag{4}
$$
具体令 $\pi(a)$ 表普通槽的位置，
$$
     K^m_{ij}(\psi)=
       \frac{C_{ij}}2\,\frac{F_\varnothing(\psi)}F+
       \frac1{2F}\sum_{a,b}\sum_{\gamma:a\to b}
        C_{i,\pi(a)} C_\gamma C_{\pi(b),j} F_{V(\gamma)}(\psi).
$$
这正是原标记路识别式中，将余下物理图再插入 $\psi(x)$。一个核实方法是给原半径模型的配分 $Z_m$ 乘回去，对 $Z_m K^m_{ij}(1)$ 作常系数微分 $\psi(\partial_h)$。系数 $C$ 和所有标记路边都不依赖于 $h$，而每个 $Z_m F_S/F$ 是删去一批普通槽后的实积分，故微分给出 $Z_m K^m_{ij}(\psi)$。在[标记路的生成式](../../continuity/real-wick.md#由实高斯回到球面)中同样只在未标记部分插入 $\psi(x)$。固定多项式在半径极限可由相同的二次指数支配，故有极限 $K_{ij}(\psi)$。

更明确地，写 $d\omega_{ij}(\gamma)$ 为[带削弱参数的标记路](../../continuity/noisy-path.md#一条带削弱参数的路)的正步权，标记路用 $J$，各点剩余半径为 $p(\gamma)$。把原作用记为 $\mathcal H$，则
$$
 K_{ij}(\psi)=\int d\omega_{ij}(\gamma)\
      \frac{\displaystyle\int\psi(p s)e^{\mathcal H(p s)}\,ds}
           {\displaystyle\int e^{\mathcal H(s)}\,ds},
         \qquad K_{ij}(1)=K^\circ_{ij}.                              \tag{5}
$$
确实沿标记路每抽掉一对，把所有余下的腿各乘当前削弱参数，包括场腿、二次项和 $\psi$ 的全部腿。对单项式也可直接沿用上一段的场微分。有限图上路径展开绝对收敛，可在各点把未标记多项式和作用的系数取绝对值后作球面积分。故 (4) 在单位球面也成立，右边换成 $K_{ij}$。特别地，只要 $\nabla_j\phi$ 在各点闭单位球的乘积上有上界 $d_j$，即得 (1)。

最后，给定只在各点球面上的测试，用距离 $\sum_j d_j|x_j-y_j|$ 作保常数的下确界延拓，再以光滑核卷积。各点梯度界保留。将光滑函数在包含闭球乘积的立方体上用多项式连同一次导数一致逼近，例如用张量 Bernstein 多项式，导数是相应一阶差商的 Bernstein 平均。依次送逼近误差与卷积半径到零即证 (1)。同一论证给光滑测试的 (4)–(5)，保留其在削弱半径处的实际梯度。
