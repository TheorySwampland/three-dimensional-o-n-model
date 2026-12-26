# 有号源的最佳分区上界

**有限图定理，研究推导待复核。** 任取有限无自环图，单位圆独立均匀先验，非负耦合 $J^0_{ij}$，自由边界，零外场。图上任意实表 $f$ 拆成正负部 $f=f_+-f_-$。用 $G^D$ 表示诱导子图 $D$ 上的自由复二点，在图外延零。对 $0\le q_i\le1,\ 0\le J_{ij}\le J^0_{ij}$，令
$$
      z_i=\sqrt{q_i}\,e^{\mathrm i\theta_i},\qquad
      Z_f=\sum_i f_i z_i,\qquad
      F^{q,J}(f,g)=\langle Z_f\bar Z_g\rangle_{q,J},
$$
作用为 $\sum_{i<j}J_{ij}\operatorname{Re}(z_i\bar z_j)$。则
$$
 \boxed{\quad
 \max_{q,J,\,0\le r\le1} F^{q,J}(r f,r f)=
 \max_{D\subseteq V}
       \left[G^D(f_+,f_+)+G^{V\setminus D}(f_-,f_-)\right].
 \quad}                                                            \tag{1}
$$
特别地，原图上任意非负 $g,h$ 均有
$$
 \boxed{\quad G(g-h,g-h)
       \le\max_D [G^D(g,g)+G^{V\setminus D}(h,h)] .\quad}           \tag{2}
$$
这里 $rf$ 表示逐点相乘，$r$ 只改外腿。$g,h$ 可重叠。右边允许全部分区，无须指定分界形状。本页先证明左边不超过右边，再辨认反向的精确表述。

## 跨一条边的去协方差公式

暂在当前 $q,J$ 上省略上标。点名也表示该处的单位表。记 $\Pi_{xy}$ 为[实际时间普通桥](../../non-gaussianity/interior/damping.md)的未归一测度，包含起终点的两枚半径。其总质量为 $F(x,y)$，允许 $x=y$，此时包括零步桥。取非负实表 $\psi$，支撑为一个点或一条正边的两端。写
$$
 d\Pi_{\psi\psi}=\sum_{x,y}\psi_x\psi_y\,d\Pi_{xy},\qquad
 H_\psi(f,f)=\langle Z_\psi^2 \bar Z_f^2\rangle .
$$
桥的逐点时间表为 $T$。有
$$
 \boxed{\begin{aligned}
    &\int [F^{q-T,J}(f,f)-F(f,f)]\,d\Pi_{\psi\psi}
            -2\sum_{i<j}\psi_i\psi_j\partial_{J_{ij}}F(f,f)\\
    &\hspace{42mm}=-\tfrac12 H_\psi(f,f)
                           \ \ge\ - F(\psi,f)^2.
 \end{aligned}}                                                    \tag{3}
$$
同一公式也适用于任意非负方向，但随后取极值只需一条边。在起终点不同的项中，桥本身保留原来的全部边。

**证明。** 将 $q-T$ 上的 $F(f,f)$ 写成第二条普通桥。两条桥在每点共用同一张时间表，余图配分的中间因子相消。按[两链的指定配对](../../large-charge/rejoining.md#只披露首链)，在 $\langle|Z_\psi|^2|Z_f|^2\rangle$ 的两种配对中，这正是 $\psi\to\psi,\ f\to f$。另一种是 $\psi\to f,\ f\to\psi$，反向第二条桥不改变实际时间、边权或余图配分，故为 $H_\psi(f,f)/2$。腿处在同一顶点时仍按各自的标签配对。逐坐标计算再求和允许 $f$ 有符号。因此
$$
 \int [F^{q-T,J}(f,f)-F(f,f)]\,d\Pi_{\psi\psi}
      =\operatorname{Cov}(|Z_\psi|^2,|Z_f|^2)-\tfrac12 H_\psi(f,f).
$$
又 $|Z_\psi|^2=\sum_i q_i\psi_i^2+2\sum_{i<j}\psi_i\psi_j\operatorname{Re}(z_i\bar z_j)$，故微分项恰消去协方差。最后用[同号四点 Gram 型](../../embedding/gram.md#一条跨色开迹给出的-gram-表示)，把 $\sqrt{q_i}$ 吸入外腿及边强，得 (3)。

## 紧集上的两个极值

先固定一般实表 $f$，在全部允许的 $(q,J)$ 中先取 $F(f,f)$ 最大，再在最大点中使 $\sum_i q_i$ 最小。有限图的角积分连续，故两次极值均取得。只看 $q_i>0$ 的点和其间 $J_{ij}>0$ 的边，称为有效图。断言在每个有效连通分量上
$$
                        i\longmapsto F(i,f)
$$
要么处处严格正，要么处处严格负。

若有某点为零，取 $\psi$ 为该点。若有某条有效边两端异号，取其两端的正凸组合 $\psi$ 使 $F(\psi,f)=0$。两种情形均有 $F(\psi,\psi)>0$，由对角项 $q_i$ 及二点非负性可见。桥几乎处处在至少一个点消耗严格正的时间，零步桥也如此。删桥后仍在允许集合中，且 $\sum q_i$ 严格变小，故 (3) 的积分项严格负。若支撑含两个点，降低该边强是可行方向，在最大点有 $- \partial_{J_{ij}} F(f,f)\le0$。于是 (3) 左侧严格负，右侧非负，矛盾。

## 从有效图回到诱导子图

在正号分量 $C$，
$$
 \sum_{i\in C} f_i F(i,f)
       \le \sum_{i\in C}(f_+)_i F(i,f_+)
       \le G^C(f_+,f_+).
$$
第一步用分量上的正号及二点逐项非负，第二步用 Ginibre 恢复全部点半径及内部边强。负号分量对 $-f$ 同理。把所有正号分量合成 $D$，其余点归入补集，再恢复同侧缺边，得到 $\max_{q,J}F^{q,J}(f,f)$ 的上界。由 $f_+\le g,\ f_-\le h$ 得 (2)。

再把 $f$ 换成 $rf$，由 $(rf)_\pm\le f_\pm$ 得 (1) 的上界。反过来，给定 $D$，保持全部半径为一，删去两侧之间的边，只在 $D$ 内保留正腿、在补集中保留负腿，恰给右边的相应数值。故 (1) 成立。这个取等表述用到了可单独关闭外腿，并没有在介导其它磁腿之间的关联时同时删去该点。
