# 共同标签的行列式给任意同号团定量首项

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，取[非零全格距磁极限](../normalization.md)及[整格中间正场检验](../wall.md)。采用[同号两团的记号](multiply.md)。固定 $k\ge1$，令
$$
      U=z_0^k,\qquad
      u_k(n)=\sqrt{E[z_0^k\bar z_{n e_1}^k]},\quad u_0(n)=1,\qquad
      \rho_k(n)=\frac{u_{k-1}(n)u_{k+1}(n)}{u_k(n)^2}.
$$
若分离磁核共形，$L_j$ 表磁径向能量的荷 $j$ 谱底，另设在**本荷**有严格二阶差
$$
                     \delta_k=L_{k-1}+L_{k+1}-2L_k>0 .
$$
此条件由[磁应力非零](single.md)对全部荷给出。只关心一荷、二荷时，在上述磁场和正场条件下已由[三荷严格隙](../endpoint/gap.md)成立，不另需应力。

给 $k$ 枚正标签 $P$ 落在 $Q_{s/4}$，$s\ge1$，各腿可重合。记 $m_P(s)=C_{\partial Q_s}(P)$，另以
$$
        M_n(X)=E^{\rm free}_{Q_{4n}}|E[X\mid\partial Q_n]|
$$
表示对一般读数取内核预测后的自由盒一阶范数。则存在与 $s$ 无关的唯一 $\lambda(P)>0$，对一切 $n\ge s$ 及 $0<\eta<\delta_k$ 有
$$
 \boxed{\begin{aligned}
    \lambda(P)&\asymp m_P(s)/u_k(s),\\
    M_n(z^P-\lambda(P)U)&\le C\,\lambda(P) u_k(n)
                               \frac{\rho_k(n)}{\rho_k(s)} ,\\
    \frac{\rho_k(n)}{\rho_k(s)}&\le C_\eta(s/n)^\eta .
 \end{aligned}}                                                      \tag{1}
$$
特别不要求单盒磁恢复。与[任意有界带荷读数](../fused.md)比较，这里限同号，但给出的余项只读取真二点的比值。

对任何全在 $Q_{Hn}$ 外的 $k$ 枚正标签 $B$，有同一个系数的相对比较，
$$
    \boxed{\qquad
     \left|\frac{C(P-B)}{\lambda(P)\, C(k\cdot0-B)}-1\right|
                       \le C \frac{\rho_k(n)}{\rho_k(s)} .
                     \qquad}                                       \tag{2}
$$
这里 $H$ 是只依赖 $k$ 和模型界的足够大常数，远端可包围近团，也允许任意伸长。因此 $\lambda(P)$ 还是把任意反号对手送至无穷远时的同一正比值。

## 逐个更换正标签

先不需共形或严格性。关于第一坐标 $2n$ 的格面取反射内积及范数，写 $b_n(P)=\|z^P\|_n$，$b_n(k\cdot0)=u_k(4n)$。由[任意同号内团 (2)](../winding/group.md#任意固定分离模板)和[穿过中间盒 (2)](multiply.md#对所有内端使用同一个倍率)，
$$
              b_n(P)\asymp m_P(n)
                      \asymp m_P(s)\frac{u_k(n)}{u_k(s)} .          \tag{3}
$$
首先比较 $P=Y+x$ 与 $P'=Y+y$，两者只差一枚正腿。用[差荷行列式 (2)](determinant.md#同侧磁词的面积平方)，在共同标签都消去后得到
$$
        b_n(P)^2 b_n(P')^2-|(z^P,z^{P'})_n|^2
                           \le b_n(Y)^2 b_n(Y+x+y)^2 .             \tag{4}
$$
$k=1$ 时空表的范数为一。将右侧除以左边的范数积后，对四个团都用 (3)。在较小尺度 $s$，[反射偶极子的同号比较 (2)](../../embedding/association/harmonic-fold.md#结论)给
$$
              b_s(Y)b_s(Y+x+y)\le\sqrt2\, b_s(P)b_s(P') .
$$

因此两单位向量夹角的正弦至多是 $C\rho_k(n)/\rho_k(s)$。内积非负，单位向量距离至多为该正弦的 $\sqrt2$ 倍。把每枚标签依次换到零点，得到
$$
 \boxed{\qquad
      \left\|\frac{z^P}{b_n(P)}
                    -\frac U{u_k(4n)}\right\|_n
                              \le C\frac{\rho_k(n)}{\rho_k(s)} .
                \qquad}                                            \tag{5}
$$
这一步只用最近邻零场原格与所述磁场收敛、正场检验。常数与近团内部所有距离无关。

## 单一系数和自由盒

现在加共形及 $\delta_k>0$。由[真荷指数 (3)](multiply.md#所有真实荷的幂次不要求应力)在 $k-1,k,k+1$ 各取足够小的指数损失，即得 (1) 末行。置
$$
          \lambda_n(P)=b_n(P)/u_k(4n),\qquad
                          D_P=m_P(s)/u_k(s).
$$
由 (3) 有 $\lambda_n(P)\asymp D_P$。对 $n\le l\le2n$，由平面正转移的收缩性和 (5)，
$$
 \begin{aligned}
   |\lambda_l(P)-\lambda_n(P)|\,u_k(4l)
       &\le \|z^P-\lambda_n(P)U\|_l\\
       &\le \|z^P-\lambda_n(P)U\|_n
         \le C D_P\,u_k(n)\frac{\rho_k(n)}{\rho_k(s)} .
 \end{aligned}
$$
真实荷二点在固定倍率可比，故逐二进相加得到极限 $\lambda(P)$，且
$$
            |\lambda(P)-\lambda_n(P)|
                    \le C D_P \rho_k(n)/\rho_k(s).
$$
求和时保留首个比值，只用 (1) 末行控制 $\rho_k(2^jn)/\rho_k(n)$。这也证明 (5) 对应的非归一化估计可将 $\lambda_n(P)$ 换成 $\lambda(P)$。

对 $X=z^P-\lambda(P)U$，在初始半径 $s$ 用[全正角上界](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)得 $M_s(X)\lesssim D_P u_k(s)$。对距 $h\ge2s$ 的反射面，取 $l=\lfloor h/2\rfloor$，镜距至多 $h$，由上一段得到反射范数上界
$$
                      C D_P u_k(h)\rho_k(h)/\rho_k(s).
$$
用[六条短臂 (11)](../screen/crossbox.md#任意幂的传递)，传递的幂次取大于 $L_k+\delta_k+1$。确实对 $s\le h\le n$，
$$
     \frac{u_k(h)\rho_k(h)}{u_k(n)\rho_k(n)}
                     \le C(n/h)^{L_k+\delta_k+1}
$$
由各次幂界可知。故得到 (1) 第二行，$s\le n\le 2s$ 时用全正上界即可。此处柱曲率由[正场撤去](warm.md)给出。

最后，在 $\partial Q_n$ 条件化，全格的 $E|E[X\mid\partial Q_n]|$ 至多 $C M_n(X)$，用[固定余量删边](../stress/volume.md#一张切口的代价)。于是
$$
           |C(P-B)-\lambda(P)C(k\cdot0-B)|
                                 \le C h_B(n) M_n(X).
$$
而分母 $C(k\cdot0-B)\gtrsim u_k(n) h_B(n)$，由[中间壳下界 (1)](multiply.md#一张中间壳)。得 (2)，也给出唯一性。
