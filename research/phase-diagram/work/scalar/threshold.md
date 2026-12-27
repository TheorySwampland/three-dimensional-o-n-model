# 三维最近邻 XY 的磁化率起点与自发磁化起点

**研究稿，待独立复核。** 在[入口](../../ENTRY.md)的真实温度、周期磁化率和体磁化定义下，取 $N=2$。按下列研究推导链，有
$$
        \boxed{\quad
                 \beta_*=\beta_\chi=\beta_c,\qquad
                   m_*(\beta)>0\ \Longleftrightarrow\ \beta>\beta_* .
         \quad}
$$
这里 $\beta_\chi$ 是自由无限图磁化率起点。用[原有阈值比较和 XY 无重入](../../input/README.md)，只须排除 $\beta_\chi<\beta_c$。不要求先在全体格距证明磁场极限唯一，也没有把平移不变态唯一当作任意边界唯一。

## 假设有开温带

取该带内满足[几乎处处预测上界](almost.md)的一个温度。每个固定的中性余弦表向远处的预测均快于任意给定的严格低于三次的幂。另一方面，每个[共形不动聚点](../thresholdshell/inherit.md)的首内部单态能量均比三小一个共同正数。把最早的一对平滑磁窗放在趋于不动场的一列格长，随后让观测半径任意增大，得到[峰值插入](peak.md)。这只用过一次邻温积分，以后在同一温度工作。

取[整条极限轨道](orbit.md)和[远端作用](remote.md)。峰值读数 $X_i$ 在外端的归一响应趋零，外端参考窗 $U_i$ 的归一响应恒为一。由[消去主方向](line.md)得到的有限矩界使[同步正核的行列式](determinant.md)适用。沿共同子列，记号完整写作
$$
 \begin{array}{ll}
    m(x,z)=\lim E W_i(x,z), & l(x,z)=\lim\ell_i(W_i(x,z)),\\
    f(y;x,z)=\lim E[X_i(y)W_i(x,z)],&
    h(y;x,z)=\lim \ell_i(X_i(y)W_i(x,z)),
 \end{array}
 \qquad W_i(x,z)=\Re[Z_i(x)\overline{Z_i(z)}].
$$
则 $m>0$，并且对每个互离三点有
$$
                     m(x,z)h(y;x,z)=l(x,z)f(y;x,z).                 \tag{1}
$$

## 沿第一枚磁腿取方向差

固定 $x\ne z$、坐标单位向量 $e$，以及[内端向量传递](vector.md)的 $r=r_j\downarrow0$。先在该文 (1) 的格点读数 $B_{i,j}$ 上平移到 $[N_i x]$，乘以 $\overline{Z_i(z)}$ 并取实部。选 $c>0$ 足够小，使半径 $cN_i$ 的两座方盒留有正比例间隙。当 $j$ 充分大时，两个因子可分别用其方壁预测替换，无论对普通期望还是对 $\ell_i$ 都如此。磁腿预测有一致的各固定阶矩。对 $\ell_i$ 用[当地有限矩界 (1)](remote.md)和 Hölder，局部预测从各自的四倍自由盒转到足够大的共同自由参考只需单向删边。故两种配对同时为 $o(r a_{N_i}/a_s)$，这里 $s=[rN_i]$，小量指先 $i$ 后 $j$。

按 $B_{i,j}$ 定义乘回 $a_s/(r a_{N_i})$。对固定 $j$ 送 $i\to\infty$ 时，$A_i(r)\to A(r)>0$。取整误差在这个次序下消失，因使用的每张表在固定 $j$ 下均互离。故
$$
 \begin{aligned}
  \lim_{j\to\infty}
     \frac{f(x+r_j e;x,z)-f(x-r_j e;x,z)}{2r_j A(r_j)}
                                 &=\lambda\,\partial_{x,e}m(x,z),\\
  \lim_{j\to\infty}
     \frac{h(x+r_j e;x,z)-h(x-r_j e;x,z)}{2r_j A(r_j)}
                                 &=\lambda\,\partial_{x,e}l(x,z),
 \end{aligned}                                                       \tag{2}
$$
其中同一严格正数 $\lambda$ 来自内端共形场的三点式。无需假定当前非固定场有共形三点函数。只用 $m,l$ 在互离处的 $C^1$ 性。

对 (1) 在这两个 $y$ 位置作差，除以 $2r_j A(r_j)$，由 (2) 得
$$
                         \partial_{x,e}(l/m)=0 .
$$
固定 $z$ 时 $\mathbb R^3\setminus\{z\}$ 连通，[小磁对零极限](determinant.md#小磁对的作用)使常数为零。因此 $l(x,z)$ 在所有互离处为零。

## 与外端定标矛盾

$U_i$ 由固定倍率 $L$ 上两枚光滑正窗的实点积中心化得到。其支撑互离，系数换到 $N_i$ 磁单位只需一个有正有限极限的比例。由于 $\ell_i$ 杀常数，互离核的一致收敛给出
$$
                     1=\ell_i(U_i)\longrightarrow0 .
$$
矛盾。故所假设的开温带不存在。证明仅覆盖 XY；高分量仍缺对应的中性正性、同温度磁谱与外端稳定估计。
