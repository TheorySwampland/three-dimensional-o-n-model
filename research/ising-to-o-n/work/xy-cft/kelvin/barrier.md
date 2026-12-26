# 小振幅尺度上连续许多张薄板都能只留稀疏点而保住远窗二点

**研究推导，待复核。** 三维最近邻自由 XY，零场，温度取 $\beta_\chi$。令
$$
        G(x)=\langle z_0\bar z_x\rangle,\quad g(j)=G(j e_1),
       \quad X_R=\sum_{Q_R}G,\quad a_R=X_R/R^3,\quad D_R=a_R X_R.
$$
以下把[有号分区](bond.md)和[浅层权的严格幂降](../drift/shallow.md)合用。结论是必须存在的自由子图，允许有接触项，不预设全列收敛或指数。

## 定量分区

有常数 $\eta>0,\ \gamma>1/2$ 使下述结论成立。取充分大的 $R$ 满足 $D_R\le R^\eta$，有限支撑 $w\ge0$ 在 $Q_{LR}$ 内逐点至多 $R^{-3}$，$L\ge4$ 固定。给定 $1\le m\le R^\eta$ 张格点薄板 $S_j$，每张板为一座与坐标轴平行的长方体，长宽在 $[R,LR]$ 内，厚度 $r_j$ 在 $[1,R^\gamma]$ 内。板与板允许交叠。则有**同一个有限点集** $D$，使
$$
 \boxed{\qquad
       0\le G(w,w)-G^D(w,w)\lesssim_L R^{-\eta} a_R,\qquad
       \max_{j\le m}\frac{|D\cap S_j|}{|S_j|}
                                     \lesssim_L R^{-\eta}.
 \qquad}                                                          \tag{1}
$$
$G^D$ 取诱导子图的自由二点，延零到外部。若 $w$ 是大窗的常数密度，还可在同一估计中保留每一对由 $w$ 控制的非负子窗，因为被减的二点逐项不大于 $G$。

**薄板本身的质量。** 由[浅层下界 (1)](../drift/shallow.md#经平滑荷比的另一推导)，有固定 $0<\kappa<1/4$ 使
$$
        1+\sum_{j\le n}j^{1-\kappa}g(j)
                       \gtrsim \frac1{n g(n)}
                       \gtrsim R^2/X_R
                             \qquad (n=\lfloor R/32\rfloor).
$$
最后一步只用了轴向单调性的盒上界与 $X_n\le X_R$。取 $\gamma=1/2+\kappa/8$，$\eta=\kappa/100$。由 $g(j)\lesssim (1+j)^{-1}$，
$$
    1+\sum_{j\le 4R^\gamma} j^{1-\kappa} g(j)
                    \lesssim R^{\gamma(1-\kappa)}
                       =o(R^{1/2-\eta/2})=o(R^2/X_R).
$$
于是
$$
         \sum_{4R^\gamma<j\le n} j g(j)
                            \gtrsim R^{\gamma\kappa} R^2/X_R .
                                                                    \tag{2}
$$
将每张薄板的均匀概率记为 $p_j$。对任意 $x\in S_j$，
$$
    G(x,p_j)\gtrsim_L R^{-2}
                      \sum_{4R^\gamma<l\le n} l g(l)
        \gtrsim_L R^{\gamma\kappa}/X_R
        \ge R^{40\eta}a_R                                           \tag{3}
$$
于充分大的 $R$。事实上从 $x$ 在两个长方向各选一条至少有 $R/3$ 余地的正或负方向，短方向用全部 $r_j$ 层。每层对曼哈顿距离恰为 $l$ 的位置仍有 $\gtrsim l$ 种选择，且这些位置的二点由[位置比较](../../infrared/scale.md)至少为 $g(l)$。最后一步用了 $D_R\le R^\eta$。

**负窗。** 令 $h=R^{-\eta}m^{-1}\sum_jp_j$。有 $G(w,h)\lesssim_L R^{-\eta} a_R$，只需对 $w$ 作一次行和。有限盒中使用[分区不等式 (2)](bond.md)，记取到最大值的一组分区为 $D,E$。给定 $R$ 允许把初盒取得充分大，使全格 $G(w-h,w-h)$ 与初盒读数相差至多 $R^{-\eta}a_R$。于是
$$
   [G(w,w)-G^D(w,w)]+[G(h,h)-G^E(h,h)]
                 \le 2G(w,h)+R^{-\eta}a_R .                        \tag{4}
$$
两项均非负。第二项至少为
$$
 \sum_{x\in D} h_x G(x,h)
      \ge \frac{R^{-2\eta}}{m^2}
                 \sum_{x\in D\cap S_j}p_j(x)G(x,p_j)
      \ge R^{36\eta}a_R\,\frac{|D\cap S_j|}{|S_j|}.
$$
这比 (1) 所需的还强。估计不要求正负窗支撑分离，也不需要取极限的最优分区存在。

## 一个整面上的真实桥

以下另设此列有 $g(R)\ge c_0 a_R$。取一个固定大 $L$，$w=R^{-3}\mathbf1_{Q_{LR}}$，仅用一张板
$$
                     S=\{0\}\times[-LR,LR]^2 .
$$
长宽常数允许把上文 $L$ 放大。令 $w_+,w_-$ 为 $w$ 限制在中心 $\pm 2R e_1$、半径 $R/4$ 的两个小盒上。按轴向对数凸性及位置比较，
$$
        G(w_+,w_-)\gtrsim_{c_0}a_R,\qquad
        G^D(w_+,w_-)\ge G(w_+,w_-)-C_L R^{-\eta}a_R.                \tag{5}
$$
在原图的全格普通桥 $\mu_{w_+,w_-}$ 中，能留在 $D$ 内的质量却至多为
$$
                     C a_R/L + C_L R^{-\eta}a_R .                  \tag{6}
$$
确实，从正侧向负侧走到第一坐标为零的首次到达点。固定两端差以后，同时平移两端的切向坐标，首次到达的位置同样平移。故此点落在 $D\cap S$ 的路径积分至多为
$$
           R^{-6}\,O(R)\sum_{|b|\le 6R}|D\cap S|G(b)
                       \lesssim a_R |D\cap S|/R^2 .
$$
$O(R)$ 是第一端的法距选择数。若到达点在 $S$ 外，必曾触及某张切向远面，由[单面触及 (2)](../drift/image.md#不损失的方向)及滑动红外，费用至多 $C a_R/L$。全格桥的存在及平移性也由所引文的紧性得到。

因此在 $D_R$ 很小而有分离核的尺度上，一致逼近所有任意形状诱导图的自由二点与全格留域桥会导致矛盾。先取 $L$ 大即可比较 (5)、(6)。这给出了所需控制的一种具体情形。已有[任意形状的留域估计](../drift/domain.md)要先扩张区域，薄板上留下的稀疏点可能在扩张后填满整板，尚未排除 (5)。
