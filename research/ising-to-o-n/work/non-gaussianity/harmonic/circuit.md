# 任意权层环的有号空间收缩

**研究推导，待复核。** 取[单层算子](orbit.md)的三维最近邻单位球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W 和可积二荷纪录。固定 $m\ge3$ 层，主、余模分别写作 $M=(M_i)_i,\ X=(X_i)_i$。同[有号收缩](fock.md)，余模阵 $S$ 可在空间和颜色之间任意混合，$S_{ii}=0,\ S_{ji}=S_{ij}^{\mathsf T}$，取子列使夹心阵在二范数下趋于 $T$。本页特别处理多个层共用一根临界主方向的旋转，包含[仅有一维不动空间](turn.md#旋转和压强)且所有层边都是正交旋转的情形。

## 结论

取固定主模实对称阵 $C\preceq I$，$V=\ker(I-C),\ d=\dim V$。假设每个坐标投影
$$
                    \pi_i:V\longrightarrow\mathbb R^N
                            \quad\text{均为单射}.
$$
设有一个固定的非负对称层阵 $A$，支撑为通过全部顶点的一个环，$\|A\|_{\rm op}=1$，且
$$
                       \|S_{ij}\|_{\rm op}\le A_{ij}.
$$
那么
$$
  \boxed{\quad
       \lim_R\eta^d\mathbb E e^{(M^{\mathsf T} C M+X^{\mathsf T}S X)/2}
         =\frac{\det{}_{V^\perp}(I-C)^{-1/2}\det{}_2(I-T)^{-1/2}}
                       {(2\pi)^{d/2}}
                         \int_V\prod_i\mathcal L(\pi_i u)\,du .
     \quad}                                                        \tag{1}
$$
还可令 $S$ 为有限个这样的余模阵的凸组合，允许各自的环、层权及空间算子互不相同。特别当 $A_{ij}=1/(m-1)$ 对 $i\ne j$ 时，全部满足 $\|S_{ij}\|\le A_{ij}$ 的阵都可用 (1)。确实在完整顶点集的所有无向 Hamilton 环中均匀选一个，将环上的算子取为 $(m-1)S_{ij}/2$，其余为零，平均就得到 $S$。

对真实层图，若层权就是所述环，主模上取 $C_{ij}=A_{ij}O_{ij}$，$O_{ij}$ 为正交变换，余模每边可取 $A_{ij}$ 乘任意空间收缩再作同样旋转。由[逐边平方差](fock.md#旋转的错位)，$d$ 即绕行一周的旋转积的不动空间维数。任一层的主方向唯一确定其余各层，故满足单射条件。完整等权层图有同一结论，用从根层出发的全部闭路的共同不动空间。没有要求 $d>1$。

## 主模积分

$d=0$ 由[严格次临界主模](fock.md#主模以外的任意收缩)已知。以下 $d\ge1$。固定 $\beta>1$ 使 $C+\beta I\succ0$。令 $n=mN$，
$$
      \Lambda=(1+\beta)^2(C+\beta I)^{-1}-(1+\beta)I,\qquad
      c_\beta=(1+\beta)^n (2\pi)^{-n/2}\det(C+\beta I)^{-1/2}.
$$
$\Lambda$ 半正定，零空间为 $V$。定义
$$
    F_{S,R}(h)=\mathbb E
       \left[e^{X^{\mathsf T}S X/2}\prod_i d_{h_i}(M_i)\right]
$$
其中 $d_h$ 为[带负平方项的单层权](orbit.md#一个径向函数)。高斯积分给
$$
 \begin{aligned}
     &\eta^d\mathbb E e^{(M^{\mathsf T} C M+X^{\mathsf T}S X)/2}\\
     &\qquad =c_\beta\int_{V\times V^\perp}
                e^{-w^{\mathsf T}\Lambda w/2}\,
                     F_{S,R}(u/\eta+w)\,du\,dw .
 \end{aligned}                                                     \tag{2}
$$
事实上 $\prod d_{h_i}$ 的线性项为 $(1+\beta) h\cdot M$，以 $h=u/\eta+w$ 换元后恰好积分出 $(C+\beta I)$ 的主二次项，并消去原先的负平方项。

下文用测度 $d\mu=du\, e^{-w^{\mathsf T}\Lambda w/2}dw$。每一层的 $(u_i,w_i)$ 边缘是 $E_i=\pi_i V$ 上的 Lebesgue 测度与非退化高斯测度之积的常数倍。第一点由单射。后一项若退化，则有一根仅支在第 $i$ 层的非零向量在 $V$ 内，与其它层的单射矛盾。该高斯测度又由常数倍某个各向同性高斯上控，所以[单层算子的强极限 (8)](orbit.md#两端权不相等)可以在每层用 $L^m(d\mu;S_m)$。

## 沿环的 Schatten 收缩

先设只有一个环，顺序取 $1,\ldots,m$，层号按模 $m$ 计。设 $a$ 是 $A$ 的正主列，置
$$
      r_i=A_{i,i-1}a_{i-1}/a_i,\qquad
             1-r_i=A_{i,i+1}a_{i+1}/a_i,\qquad
      L_i=S_{i,i+1}/A_{i,i+1}.
$$
令 $\Gamma(L_i)$ 在 Fock 空间各次上为 $L_i^{\otimes k}$ 的对称限制，第零次用恒等。这是收缩，满足 $\Gamma(L_i)e_x=e_{L_i x}$。因此
$$
     F_{S,R}(h)=\operatorname{tr}
          \left[\prod_{i=1}^m P_R^{r_i}(h_i)\Gamma(L_i)\right].
                                                                    \tag{3}
$$
确实两层相邻的指数向量内积是
$\exp(\sqrt{(1-r_i)r_{i+1}}\,X_i^{\mathsf T}L_i X_{i+1})$，根号恰为 $A_{i,i+1}$。在有限图可先逐个读自旋再作秩一算子的迹，Fock 向量范数对当前图有界。

由 Schatten Hölder，(3) 的模至多为 $\prod_i\|P_R^{r_i}(h_i)\|_{S_m}$。再对 $\mu$ 用 Hölder 及[式 (8)](orbit.md#两端权不相等)，所有层可在一次均值中换成
$(1+\beta)^{-N/2}\mathcal L(u_i)P_{\rm G}^{r_i}$。换后再用有限模式逼近，有限个正极限特征值的高斯截断上由相同的 (3) 直接计算。按[余模夹心截断](fock.md#同时收缩和求导)，得到
$$
         F_{S,R}(u/\eta+w)\longrightarrow
            (1+\beta)^{-n/2}\prod_i\mathcal L(u_i)\,
                              \det{}_2(I-T)^{-1/2}
                                 \qquad\text{于 }L^1(d\mu).
                                                                    \tag{4}
$$
空间矩阵元如有必要可再取子列，每条边只在正极限特征值的有限组上用其极限。答案只依赖原来的 $T$。

## 有限凸组合

设 $S=\sum_\ell b_\ell S^{(\ell)}$，$b_\ell\ge0,\ \sum b_\ell=1$，对各项可先取共同子列使各自有限个矩阵元都有极限。本文的组合数与相应的环和层权固定。用以下与 $S$ 无关的有限测度
$$
                  d\nu_R=d\mu\prod_i
                    d_{h_i}(M_i)\,d\mathbb P_i ,
                       \qquad h=u/\eta+w.
$$
其中 $\mathbb P_i$ 为第 $i$ 层原律。此测度的 $u,w$ 边缘被
$C e^{-c|u|^2}\,d\mu$ 控制，因为 $d_{h_i}$ 的单层积分至多为 $l_R(h_i)$，$\sum_i|\eta h_i|^2=|u|^2+\tau|w|^2$。在此测度下，全部
$$
           B_\ell=X^{\mathsf T} S^{(\ell)}X/2
$$
都有联合分布极限，是对应各余模夹心阵的高斯正规序二次型。具体地，固定 $(u,w)$，用各层独立实场 $h_i$，保留 $e^{-\beta|M_i-h_i|^2/2}$。由[实场下的均值和协方差平方尾](../largefield/pressure.md#初始强场的重叠)，任意层对间的收缩可在二次均值中先去掉高于固定前缀的模式，正如[跨层的空间边](layer.md#只给主模耦合)。极限中的主模中心变量独立，负平方权的高斯积分为 $(1+\beta)^{-n/2}$。

每个 $\exp B_\ell$ 都在 $\nu_R$ 下一致可积，因为 (4) 给其积分趋于对应的高斯积分。故 $\exp(\sum b_\ell B_\ell)\le\sum b_\ell e^{B_\ell}$ 也一致可积。由联合极限，(2) 中的积分仍可用 (4) 的右端计算。最后
$$
  c_\beta(1+\beta)^{-n/2}
      \int_{V^\perp}e^{-w^{\mathsf T}\Lambda w/2}dw
         =(2\pi)^{-d/2}\det{}_{V^\perp}(I-C)^{-1/2},
$$
即得 (1)。

若将任意层阵只分成若干个不连通的环并对各环独立使用 (3)，每个环都要在共同实参数上付一次完整的 Hölder 指数。目前的有限凸组合要求每个环经过所有层，不能用不相交的多个小环直接替代。
