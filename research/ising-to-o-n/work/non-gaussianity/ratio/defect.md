# 在纯接触列上必须能测到的磁二点差分

**研究稿，待复核。** 三维最近邻临界自由 XY。写 $p_R=P(Re_1)$，$t_R=p_R/g_R$，其余记号见[单臂与纪录](README.md)。对任意固定 $1/2<\nu<2$ 设
$$
       A_R^{(\nu)}=\max_{r\le R}(r/R)^\nu a_r,\qquad a_r=X_r/r^3,
       \qquad L_k(R)=(\Delta_{\rm lat}^{2k}G_{\rm lat})(Re_1).
$$
最大值取二进，小数半径向下取整。$R$ 也取二进。

## 纯磁必要条件

假设磁场全部标度子列满足四点 Wick 条件 W 且 $p_+>3/2$。则存在同一列 $R\to\infty$，有某个 $c>0$ 使
$$
   R^{3/2}g_R\ge R^c,\quad
   \frac{g_{\lfloor vR\rfloor}}{a_{\lfloor vR\rfloor}}\to0,\quad
   \frac{X_{\lfloor vR\rfloor}}{X_R}\to1\qquad(0<v<\infty).           \tag{1}
$$
该列还可要求固定向内倍率的轴值比有某一有限幂上界。在这列上对 $k=1,2$ 同时有
$$
  \boxed{\qquad
        \frac{R^{4k} L_k(R)}{g_R}
           \gtrsim_\nu\left(\frac{g_R}{A_R^{(\nu)}}\right)^2 .
  \qquad}                                                           \tag{2}
$$
这里先固定 $\nu$ 后选列。右侧只用普通二点的历史，不含任何单臂或荷二项。$k=1$ 需轴点附近两步，$k=2$ 需四步。

例如取 $\nu=7/4$。对任意固定 $3/2\le\gamma<p_+$，令 $D=D_\gamma(R)$ 是 $R$ 之后首个 $X_s/s^\gamma$ 的二进历史上纪录。则 $D/R\to\infty$，同一列有
$$
             \boxed{\qquad
               \frac{R^{4k}L_k(R)}{g_R}\gtrsim_\gamma
                                    (R/D)^{4-2\gamma} .
             \qquad}                                                \tag{3}
$$
尤其 $\gamma=3/2$ 时右侧是 $R/D$ 的常数倍。若只在 $D$ 或更远出现正质量，而早先质量对 $R$ 附近已可忽略到此精度，那么格点基本解给出的 $(R/D)^{4k}$ 不够。这里 $D$ 是首次恢复纪录的半径，没有假设它等于下一质量长度。

## 从普通二点控制荷二和单臂之比

不假设 W，对每个固定 $v>0$ 有
$$
        \boxed{\qquad \frac{b_{\lfloor vR\rfloor}}{p_R}
                         \lesssim_{\nu,v} A_R^{(\nu)}/g_R .\qquad} \tag{4}
$$
只须 $v\le1$。在 $u\le\lfloor vR\rfloor$ 二进中最大化 $u^{1+\nu}b_u$。由[合格壳 (3)](../../embedding/association/residence-power.md#结论)，$b_u\lesssim_\nu p_u$。由[行列式比较 (5)](step.md#位置选择)的证明，对于任意二进 $u\le R$ 有
$$
                       t_R\gtrsim (u/R)p_u/a_u.
$$
该比较的内壳列和用 $X_u$，末端实际差分用 $g_R$，无需任一端点为纪录。因此
$$
          b_{\lfloor vR\rfloor}
             \lesssim_{\nu,v}(u/R)^{1+\nu}p_u
             \lesssim_{\nu,v}(u/R)^\nu a_u\,t_R
$$
即证 (4)。上限 $\nu<2$ 来自合格壳的平滑指数严格小于三。

## 轴上的反射范数

$k=1,2$ 时，$L_k(n)$ 在 $n>2k$ 非负且递减，并有
$$
 \begin{aligned}
  |\Delta_{\rm lat}^{2k}G_{\rm lat}(x)|&\le L_k(n),\\
  |\Delta_{\rm lat}^{k}G_{\rm lat}(x)|^2&\le g_n L_k(n)
                         \qquad(n=|x|_\infty>2k).                 \tag{5}
 \end{aligned}
$$
沿最大坐标在两端中间作反射，标签分别用 $\Delta_{\rm lat}^k z$ 两次，或一枚此标签与一枚 $z$。前者自反射平方范数恰为 $L_k(n)$。靠近端点平移一步并作同一 Cauchy 给 $L_k(n)^2\le L_k(n-1)L_k(n+1)$，大于 $2k$ 处成立。非负有界性给递减。这里也可对[反射面移动的证明](../../large-charge/pointmirror.md#两个方向的六点交换)直接取有限支撑差分标签。

设一列 $R$ 在每个固定倍率 $v>0$ 有 $g_{\lfloor vR\rfloor}\asymp_v g_R$。若对于某一 $k=1,2$ 和所有这样的 $v$，
$$
        \left(\frac{A_R^{(\nu)}}{g_R}\right)^2
           \frac{R^{4k}L_k(\lfloor vR\rfloor)}{g_R}
                                \longrightarrow0 ,                 \tag{6}
$$
则 $g_{\lfloor vR\rfloor}/g_R\to1/v$。确实 $A_R^{(\nu)}\gtrsim g_R$，(5) 第二式使定标后的 $R^{2k}\Delta_{\rm lat}^kG_{\rm lat}/g_R$ 在分离紧集上一致趋零。按小格延拓抽局部弱星极限 $G$，得 $\Delta^kG=0$ 于穿孔三维空间。$G$ 非负，立方对称，由[逐点尺度比较 (6)](../../continuity/prediction.md#逐点的尺度比较)在无穷远为 $O(1/|x|)$。调和时为 $C/|x|_2$；双调和时由[球谐分解](biharmonic.md#在一条腿上独立取立方平均)也只有此项，因为一次与二次球谐没有立方不变量。格点位置比较和[两锥夹逼](flat.md#单臂的逐点极限)将窗极限转为分离点逐点极限。用 $Re_1$ 锚定 $C=1$。

若另有 $p_{\lfloor vR\rfloor}\lesssim_v p_R$，则 (4)–(6) 触发[调和](null.md)或[双调和](biharmonic.md)判据，给 $\liminf t_{2R}/t_R\ge1$。这一步使用三点与无穷端的同号背景矩阵，不能从一个高斯协方差本身得到。

## 选一个可检验的轴点

采用[纯接触后段 (1)](cliff.md#结论)的区间、$r_i=2^i$ 和常数 $\eta>0$。写
$$
            U_i=\log_2(g_{r_i}/g_{r_{i+1}}),\qquad
            B_i=\log_2(p_{r_i}/p_{r_{i+1}}).
$$
由[同文 (7)](cliff.md#用一个二进比检测另一种异常)，在 $s+3\eta d/4\le l\le s+\lceil\eta d\rceil$ 可选 $l$ 使所有 $1\le h\le l-s$ 有
$$
                         \sum_{i=l-h}^{l-1}(U_i+B_i)\lesssim_\eta h .
$$
取从 $l$ 开始首个 $j<t$ 满足下列之一，
$$
                    U_j\ge2,\qquad
                      t_{r_{j+1}}/t_{r_j}\le2^{-\eta} .             \tag{7}
$$
后段的正对数和保证存在。此前从 $l$ 起每一步 $U_i<2,\ B_i\le2+\eta$。故在 $R=r_j$，任意固定倍率上 $p_{\lfloor vR\rfloor}\lesssim_v p_R$ 且 $g_{\lfloor vR\rfloor}\asymp_v g_R$，向内常数有有限幂控制。向外用轴向对数凸性。上述文献的 (2) 及其证明给 (1)。

对每个 $k$，(6) 在这列的任一子列都不能成立，否则得到 $U_j\to1$ 和 $\liminf t_{2R}/t_R\ge1$，与 (7) 矛盾。因此存在固定二进倍率 $0<v_k\le1$，使 (6) 左边的下极限严格为正。确实若每个 $v_k=2^{-m}$ 的下极限均为零，沿 $m\to\infty$ 对角选择，由 $L_k$ 递减就能做到全部固定 $v$ 的 (6)。

取两者较小的倍率 $v$，改用 $vR$ 为最终半径。$g_{vR}\asymp_v g_R$，$A_{vR}^{(\nu)}\asymp_v A_R^{(\nu)}$，后一式只用固定倍率的 $X$ 比较。因此在同一列得到 (1) 和两个 (2)。最后，$D$ 的定义给 $X_r\le X_D(r/D)^\gamma$ 对 $r\le D$，且 $g_D\asymp a_D$。故
$$
        A_R^{(7/4)}\le a_D(D/R)^{3-\gamma},
                  \qquad g_R\gtrsim (D/R)g_D .
$$
由 (1) 有 $D/R\to\infty$，于是 (2) 蕴含 (3)。

## 不用 W 的单列合格性

(4) 的证明还给[普通纪录自动合格](record.md)的一个无 W 版本。只要求在选定的 $R$ 上
$$
               X_s/X_R\lesssim (s/R)^\delta\quad(s\le R),
                  \qquad 1<\delta\le2 .
$$
则 $g_R\asymp a_R$，且
$$
           \boxed{\quad t_R\asymp b_R/g_R,\qquad
                   b_s/b_R\lesssim (R/s)^{4-\delta}\quad(s\le R).\quad}
$$
确实对每个二进 $s\le R$，按 (4) 用一次行列式得
$$
                p_s\lesssim(R/s)a_s t_R
                                \lesssim (R/s)^{4-\delta}p_R.
$$
取 $4-\delta<\rho<3$，在 $u\le s$ 最大化 $u^\rho b_u$。如前 $b_u\lesssim p_u$，故 $b_s\lesssim(R/s)^{4-\delta}p_R$。由[一访上界 (1)](../../embedding/association/residence-power.md#结论)，$p_R\lesssim\max_{s\le R}(s/R)^\rho b_s$。因 $\rho>4-\delta$，实际最大点至少为 $cR$，由荷二对数凸性得 $b_R\gtrsim p_R$，同[普通纪录的末步](record.md#再恢复大端的二荷)。轴值单调补入全部整数。

特别地，$X_R/R^{3/2}$ 的历史上纪录在没有任何高斯假定时就有二荷指数 $5/2$ 的向内控制。由普通向内界，分离磁核满足 $G(t)\lesssim t^{-3/2}$ 于 $0<t\le1$。因此若只在这一列有磁高斯极限，取共同分离子列后仍可用[宽磁链](../branch/range.md)。更好的 $7/4$ 附近的指数则用到了全列 W 的短步比较。
