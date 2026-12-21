# 对任一指定终点的弱报告密度

**研究稿，待复核。** 三维零场临界 XY 自由态。取 $N_R=R^3,\ a_R=X_R/N_R$，假定
$$
                  X_r/X_R\le C_0(r/R)^{3/2}\qquad(1\le r\le R).
$$
$D\subset Q_{KR}$，$K$ 固定。取[正测度分部积分](identity.md)的 $U,f,g_j$，其中 $0\le f\le C/(N_R\sqrt{a_R})$，支撑于同一盒。对 $j\in D$ 要求 $g_j\ge c\sqrt{a_R}$，例如 $f$ 是固定非负非零光滑磁窗。后一例的下界由[纪录处的轴差分](../../large-charge/conedrop.md#纪录处的轴差分)和固定倍率比较得到。

若归一磁场各子列极限均高斯，则对任一固定 $1\le q<\infty$，有 $\epsilon_q>0$ 使
$$
 \boxed{\qquad
    \sup_{j,\ 0\le b X_R\le\epsilon_q}
          \big\|dQ_{j,b}/dP_b-1\big\|_{L^q(P_b)}
                     \longrightarrow0 .
 \qquad}                                                            \tag{1}
$$
这里是对**真报告律**的相对密度。$P_b,Q_{j,b}$ 都取双分量高斯报告。对任意部分报告，条件期望收缩保留 (1)。结论也适用于只比较报告的同一随机化后处理。不要求磁泡图与 $X_R^2/N_R$ 可比。

## 接到固定终点的替换边

记 $M_j(A,B)$ 为取 $Q_{j,b}$ 时加噪之前的余图信号矩，$A,B$ 各有 $n$ 个带标签点，分别插入复坐标 $p\sigma$ 与其共轭。重复点也允许。$W(A,B)=\sum_\pi G_\pi$ 表示原图完整匹配和。对余图的每次实现，Ginibre 单调性及复 Wick 界给出 $0\le M_j\le W$，这里及下文在平均余图后记 $M_j$。记 $H_j$ 为按**原图** $G$ 作内部 Wick 排序后的矩，如[最近配对](../mirror/pair.md)。则
$$
 \sum_{A,B\in D^n}|H_j(A,B)|^2
       \le C_1^n(n!)^2 X_R^{2n}\qquad(n\ge1).                        \tag{2}
$$
每个固定次数 $n$ 在高斯假设下，右端还可乘 $o(1)$，一致于所给 $j,f$。

先定一条内部边 $e=(a,d)$。把第一端磁腿 $f$ 取正荷、指定终点 $j$ 取负荷。[单腿抽取](../../large-charge/fieldpair.md#实场下的单腿抽取)给出
$$
 \langle z_f z_a\bar z_j\bar z_d\rangle
   =\int d\mu_{fj}(\gamma)\,G_{ad}^p
      +\int d\mu_{fd}(\gamma)\,G_{aj}^p ,
 \qquad G_{uv}^p=p_u p_v\langle\sigma_u\bar\sigma_v\rangle_p .
$$
由[指定边 (3)](../mirror/pair.md#任意指定一条边)及 $G^p\le G$，
$$
    0\le G_{ad}-M_j(a,d)
      \le 2G_{fd}G_{aj}/G_{fj}\le C G_{aj}.                          \tag{3}
$$
在余图上应用同一指定边估计时，所有内部边核用 $G^p$，同一个矩两边额外的 $p$ 因子已算入各条边。换回原图 $G_e$ 的损失不超过 (3) 乘剩余匹配和。因此按[最近配对 (4)](../mirror/pair.md#任意指定一条边)合并有无 $e$ 的两项，有
$$
 |H_j|\le C_2^n
      \left(\sum_{\rho:\ e\notin\rho}G_\rho+
                     G_{aj}\sum_{\rho:\ e\in\rho}G_{\rho\setminus e}\right).
                                                                    \tag{4}
$$
第二项来自余图与原图的协方差差。这里不以 $\sup_x G_{xj}$ 代替 $G_{aj}$。

平方的第一份先用 $|H_j|\le2^n\sum_\pi G_\pi$。对每个 $\pi$ 取其最短边 $e$，第二份用 (4)。第一项完全照[非重边求和 (6)–(7)](../mirror/pair.md#一条非重边支付全部对数)。第二项中 $\pi,\rho$ 原本共用 $e$，替换一份后此组件变为 $j,a,d$ 的路径，$j$ 是固定的根，$a,d$ 都要积分。用 $R^{-3}$ 计数及 $G/a_R$ 作核，$e$ 在长度档 $2^{-m}$ 时，先积 $d$ 付 $C2^{-3m/2}$，再积 $a$ 付 $C$。其余组件仍为偶圈。若另有 $l$ 个重边，则它们每条付 $C(m+1)$，长圈用四条 $L^{4/3}$ 与其余 $L^1$ 界。按 $m$ 求和至多付 $C^n l!$，而给定 $\pi$ 和 $e$ 的 $\rho$ 至多 $(n-1)!/l!$ 个。恢复归一即得 (2)。这个估计包括 $n=1$。

固定 $n$，同一档数尾一致可和，有限档的重边有界，其余核改成 $1+\xi$ 次幂，$0<\xi<1/2$，仍有上述所需的 $L^1,L^{4/3}$ 界。这给出 $|H_j/a_R^n|^2$ 对位置的一致可积性。为得一次范数小量，注意
$$
 0\le G_{fj}(W(A,B)-M_j(A,B))
   \le W((f,A),(j,B))-
          \left\langle z_f\bar z_j
                \prod_{a\in A}z_a\prod_{d\in B}\bar z_d\right\rangle.
$$
事实上按 $f$ 首先连到哪一枚标签展开，左右之差是其余选择的非负亏损。用同一盒上方差一的正等权磁窗 $M$，权重为 $\asymp(N_R\sqrt{a_R})^{-1}$，四阶亏损 $d_R=1-\langle|M|^4\rangle/2\to0$，可用大光滑磁窗及亏损正性得到。把右侧除了 $j$ 以外的所有标签按该窗求和，$f$ 的权可逐点放大到它的常数倍。由[固定同号荷 (1)](../../large-charge/uniformtilt.md)，所得至多
$C_n\sqrt{d_R}\langle M\bar z_j\rangle\le C'_n\sqrt{d_R a_R}$。
除以 $G_{fj}$ 即得 $(W-M_j)/a_R^n$ 在 $R^{-3}$ 格点积分下一次范数趋零。Wick 排序中把尚未配掉的矩换成 $W$ 后完全相消，预配对各付常数，因此 $H_j/a_R^n$ 也有此小量。这证明 (2) 的加强。

## 把分母从匹配高斯换成真报告

记 $\Gamma_b$ 为匹配 $P_b$ 协方差的中心高斯律，$u_b=dP_b/d\Gamma_b,\ v_b=dQ_{j,b}/d\Gamma_b$。按[报告的 Hermite 展开 (4)](../mirror/noise.md#正交展开)，用 $H_j$ 替换原图的排序矩即可，因为白化及二次扣项都使用原图协方差。故 (2) 及原图同一估计给出
$$
             \|u_{b_0}-1\|_2+\|v_{b_0}-1\|_2=o(1),
               \qquad b_0=\epsilon/X_R
$$
于充分小的固定 $\epsilon>0$。

降精度 $b\le b_0$ 是将原报告乘 $\sqrt{b/b_0}$ 再补独立噪声。把两端的 $\Gamma$ 都白化，密度变换是标准高斯的条件期望，两端相关矩阵的算子范数至多 $C\sqrt{b/b_0}$，由 $\|G_D\|_{\rm op}\lesssim X_R$ 即得。若此范数不超过 $\rho$，则可先作相关系数 $\rho$ 的标量 Ornstein–Uhlenbeck 平均，再接一次保标准高斯的线性噪声核，由相关矩阵分解除以 $\rho$ 得到。

取 $q>1$。$\rho$ 充分小仅依赖 $q$ 时，正向超收缩从 $2$ 到 $2q$，反向超收缩从 $1/2$ 到 $-2(q-1)$，所以
$$
 \|v_b-u_b\|_{2q}=o(1),\qquad
    \int u_b^{-2(q-1)}\,d\Gamma_b
        \le \left(\int u_{b_0}^{1/2}\,d\Gamma_{b_0}\right)^{-4(q-1)}
        =1+o(1).
$$
再接的噪声核只需 Jensen。对 $|v_b-u_b|^q u_b^{1-q}$ 积分用 Cauchy–Schwarz 即得 (1)。$q=1$ 由收缩直接得到。

这里补出两种超收缩的共同计算。记 $P_t$ 为标准高斯下相关系数 $e^{-t}$ 的平均。对正函数 $h$，由分部积分
$$
 \operatorname{Ent}(h)=
       \int_0^\infty\int\frac{|\nabla P_t h|^2}{P_t h}\,dt
       \le\tfrac12\int |\nabla h|^2/h .
$$
内层空间积分均用标准高斯，界用 $\nabla P_t h=e^{-t}P_t\nabla h$ 和 Cauchy–Schwarz。取 $w=P_t h$、$p=1+(p_0-1)e^{2t}$，对 $\log\|w\|_p$ 求导乘 $\int w^p$ 得
$$
         (p'/p^2)\operatorname{Ent}(w^p)
                    -(p-1)\int w^{p-2}|\nabla w|^2 .
$$
$p_0>1$ 时非正，$p_0<1$ 时非负，过零按几何平均连续延伸。可先对有正下界且有界的光滑函数计算，再截断逼近，负次矩上界用 Fatou，有符号正向估计用绝对值。这给出上面用到的维数无关版本。
