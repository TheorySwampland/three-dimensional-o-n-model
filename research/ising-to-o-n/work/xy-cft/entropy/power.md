# 任意阶整盒位移在所有严格次二阶空间中解析

三维临界自由 XY，假定标准柱曲率一致有界。$X$ 是一只直径至多 $C R$ 的真盒，$Y$ 是与它隔坐标空带 $cR$ 的另一端，可为整个半空间。只移动 $X$，按原位置编号，记两端真实边缘积为 $Q$，联合密度为 $K_j$，$j$ 为沿任一坐标轴的整步位移。对任意 $0<\eta<1$，整数 $m\ge1$，在 $|j|\le c_1 R$、$m\le c_1 R$ 时有
$$
        \boxed{\qquad
        \|R^m\Delta^m K_j\|_{L^{2-\eta}(Q)}
              \le \exp(C/\eta^2)\,(C m/\eta)^m .
               \qquad}                                               \tag{1}
$$
常数与 $m,\eta,R$ 无关。各自私有通道保持。该式特别给出[一步能量的原密度检验 (2)](../channel/step.md#不用曲率的一项充分条件)所需的有界性。下文证明在这些阶数上该项检验也是必要条件。

## 实格值与中心插值

将起点 $j$ 重设为零。对任意事件 $E$ 记 $u=Q(E)$，$F(i/R)=\int_E K_i\,dQ$。由[真层转移的整盒配对](location-entropy.md#一个联合事件的位置导数)，$F$ 在半径 $c_2$ 的复盘上有模至多 $C$ 的全纯插值。只用固定正比例几何，不必有两小端的额外幂。另一方面，由[真实密度的全部低于二阶矩](nearly.md)，这些实节点的值在较小固定区间上至多
$$
               B=\exp(C/\eta^2) u^\sigma,
                   \qquad \sigma=1-\frac1{2-\eta/2}.
$$

令 $N=\lceil C_3(m+\log(1/u))\rceil$，$u=0$ 可略。若 $N\ge c_4 R$，直接用 $\left|\int_E R^m\Delta^mK_0\,dQ\right|\le B(2R)^m$。若 $N<c_4R$，取 $2N+1$ 个节点
$$
       s_l=l h/R,\qquad |l|\le N,\qquad
            h=\lfloor c_5R/N\rfloor ,
$$
$c_5$ 足够小，$c_4<c_5/2$。作次数 $2N$ 的插值多项式 $P$。在 $|z|\le c_5$，以 $c_2/2$ 的复圆作 Cauchy 余项，得 $|F-P|\le C e^{-c_6 N}$。取 $C_3$ 充分大使该项至多 $B$。

再限制 $|z|\le c_7m/N$，取 $c_7$ 充分小。由于 $w=zR/h$ 满足 $|w|\le C c_7 m/c_5$，由[对称稀疏格点的中心估计 (2)](../../ward/flux/chart.md#中心复盘的格上范数控制)，
$$
                |P(z)|\le C B(1+N)^3 e^{C m}.
$$
亦可由中心节点基 $\prod_{l=1}^N(1-w^2/l^2)$ 去掉对应一次因子后直接估计。取 $c_4<c_7/4$，全部求差点 $0,\ldots,m/R$ 都在这个盘半径的四分之一内。用 $m$ 阶 Cauchy 界及格差的导数积分式，合并前一种情形，有
$$
          \left|\int_E R^m\Delta^m K_0\,dQ\right|
                              \le B C^m(1+N)^{m+3}.
$$
令 $\sigma_1=1-1/(2-3\eta/4)$。因为 $\sigma-\sigma_1\ge c_8\eta$，取 $\log(1/u)$ 的上确界后，得到
$$
       \left|\int_E R^m\Delta^m K_0\,dQ\right|
              \le \exp(C/\eta^2)(C m/\eta)^m u^{\sigma_1}.
$$
其中固定的三次多项式可用 $C^m e^{C/\eta^2}$ 吸收。在两种符号超限集上应用，得到弱 $L^{2-3\eta/4}$ 界，再积分到强 $L^{2-\eta}$ 即为 (1)。

若已有[共同记录的一阶强极限](../channel/score.md#同一对真实边缘)，按 (1) 对第 $m$ 阶差分选稍大的阶矩插值，得到各个 $L^p$ 中的强极限，$1\le p<2$。由 (1) 的阶数增长，极限密度关于位置在每个这样的空间均实解析。

## 单项次二次检验

再取[非零全格距磁极限](../normalization.md)，以及[镜像参考盒](../channel/one.md#一次格步)。让右盒向外移动一格，$D_R=R(K_1-K_0)$，$D$ 为极限两盒磁记录的位移密度的一阶导数，$\lambda$ 为相应独立磁边缘积。每个固定 $1<p<2$ 都有
$$
   \boxed{\quad
        ({\rm P})\quad\Longleftrightarrow\quad
         \limsup_R\int |D_R|^p\,dQ
                         \le \int |D|^p\,d\lambda<\infty .
         \quad}                                                      \tag{2}
$$
下极限的反向自动成立。事实上在任意共同子列上，$D_R$ 强收敛到完整记录的导数 $K'(0)$，其磁投影为 $D$。由严格凸性，(2) 右侧恰迫使完整导数已由磁记录读出。从导数到 (P) 及反向用[单位置的正谱论证](../channel/one.md#得分只读磁窗已经足够)。这里只补出相应原格矩和必要方向，未证明真实导数的压缩。
