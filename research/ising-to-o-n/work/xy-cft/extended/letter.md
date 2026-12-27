# 任意物理荷下固定字母的一步变分

**研究推导，待复核。** 用[局部图更新](label.md)、[真实读数 (1)](report.md#结论)及[原表的速度](flow.md#结论)。三维临界自由 XY，不限制任何物理荷。写 $Z=Z_t^0$，$\mathbf Z=\mathbf Z_t$，$B_3=\mathfrak B_3(Z)$，$v=v(t)$。仍以 $b$ 表字母倍率，$\ell=\log b$。横向量
$$
               \Delta(t)=\|(1-\Pi)\mathbf Z_t\|_{\eta_a}
$$
可取任一预留的充分强的正参数。以下各处全纯定义只用相邻表空间的固定严格间距，允许先预留有限多档。

## 冻结公式

对任意固定柱 $f$，令
$$
      \mathfrak P_f(\mathbf Z)=
                    \mathfrak Q_f(\mathbf Z,U_*(\mathbf Z)).
$$
有共同域全纯行 $\mathfrak L_f,\mathfrak A_f$，使在足够晚的深处整数步有
$$
 \boxed{\begin{aligned}
       p_t f &=\mathfrak P_f(\mathbf Z)
                     +\mathfrak L_f(\mathbf Z)v+O_f(a(t)^2),\\
       (p_{t+\ell}-p_t)f &=\mathfrak A_f(\mathbf Z)v+O_f(a(t)^2),\\
       \mathfrak A_f(\mathbf Z_P)u
                       &=\ell D_{P_{\rm m}u} f,\qquad u\in S,\\
       \mathfrak A_f(\Pi\mathbf Z)P_{\rm x}
                    &=\mathfrak L_f(\Pi\mathbf Z)P_{\rm x}=0 .
 \end{aligned}}                                                       \tag{1}
$$
$D$ 是[磁三次字母响应](../equator/reverse.md#结论)，$\mathfrak P_f(\mathbf Z_P)=q_P f$。首两行和全纯上盖均可对 $f$ 付 $e^{C(1+L)^3}\|f\|_\infty$，$L$ 为支撑半宽，按[终端整盒](report.md#终端整盒)使用。这里 $P_{\rm x}$ 包括非磁三次激发。

对任意 $r_P$ 枚预选的满秩柱 $f_i$，缩小邻域后即有
$$
 \boxed{\quad
       |P_{\rm m}v|
       \le C\left(\max_i|(p_{t+\ell}-p_t)f_i|
                                      +\Delta(t)a(t)+a(t)^2\right).
       \quad}                                                       \tag{2}
$$
没有假设实际 $v$ 为磁方向。测量的是**同一条**真实报告链，各步保持同一概率通道。

## 变动输入的收缩迭代

令 $\mathbf V(Z)$ 是[全偏移式 (2)](offset.md#偏移后的全纯映射)，并记
$$
         J_u(B_3)=\int_0^u e^{-sB_3}\,ds .
$$
对于任意小的固定 $\zeta>0$，可先把 $\|B_3\|,\nu$ 的上界取得足够小，在 $|u|\le c_0 M\ell+2\ell$ 有
$$
 \begin{aligned}
       v(t+u)&=e^{-uB_3}v+O(e^{\zeta|u|}a(t)^2),\\
       \mathbf Z_{t+u}&=\mathbf Z+
                       \mathbf V(Z)J_u(B_3)v
                               +O(e^{\zeta|u|}a(t)^2).
 \end{aligned}                                                       \tag{3}
$$
确实按[原表冻结的估计](flow.md#不改原表的另一种时间读法)及全偏移式，在任意所需的固定弱参数中有 $\|\mathbf Z_{t+u}-\mathbf Z\|\le C(1+|u|)e^{\nu|u|}a(t)$。$B_3$ 的改动及 $\mathbf V$ 的改动用全纯有界导数，分别在速度及表积分中只多付这一项乘速度。用初值矩阵的指数作变参数积分，减小各个小量以吸收 $|u|$ 的幂即得。这里估计的上界可以大于一，使用 Taylor 余项时只须两端表都在同一凸球内。

令
$$
            A=D_U\mathfrak G(\mathbf Z,U_*(\mathbf Z)),\qquad
            C=D_{\mathbf Z}\mathfrak G(\mathbf Z,U_*(\mathbf Z)).
$$
用 (1) 上游的[任意初值](report.md#结论)把有限迭代的初值换成 $U_*(\mathbf Z)$。各输入时刻为 $t-n\ell$，$0\le n<j$，都在收缩域内。用 (3) 和收缩，抵达 $t-n\ell$ 时迭代值与冻结固定点之差至多 $C' e^{\zeta n\ell}a(t)$，只需先用小一档的 $\zeta$，再令 $\theta e^{2\zeta\ell}<1$。逐步 Taylor 的平方余项及 (3) 的二次误差向终端求和，得
$$
      U_t^{[j]}= U_*(\mathbf Z)+L(\mathbf Z)v+O(a(t)^2),\qquad
       L(\mathbf Z)=
         \sum_{n\ge0}A^n C\,\mathbf V(Z)J_{-n\ell}(B_3).           \tag{4}
$$
初值更换及无穷和截断都付 $O(e^{-c M})$，因 $j=\lfloor c_0 M\rfloor$ 且 $\|B_3\|$ 充分小。该误差由最终所选 $\nu$ 使之小于 $a^2$。同样的几何余量给算子范数全纯。末端对 $\mathfrak Q_f$ 再作一次 Taylor，得 (1) 首行，其中 $\mathfrak L_f=D_U\mathfrak Q_f\, L$。在 $t+\ell$ 同样用之，(3) 给
$$
       \mathfrak A_f(\mathbf Z)=
           D\mathfrak P_f(\mathbf Z)\,\mathbf V(Z)J_\ell(B_3)
                        +\mathfrak L_f(\mathbf Z)(e^{-\ell B_3}-1).
                                                                    \tag{5}
$$
在中性输入，$B_3$ 保各荷，$\mathbf V$ 把非磁方向送到非中性表。$\mathfrak G,\mathfrak Q_f$ 本身只读首层的中性图，由此有 (1) 末行。

## 磁方向的识别

在 $\mathbf Z_P$ 有 $B_3=0$，$\mathbf V(Z_P)u$ 的每份偏移都等于 $\mathcal U(Z_P)u$。只须认定 $\mathfrak P_f$ 的磁导数。零阶时[整格局部图的等式](label.md#一枚有限链)在 $P$ 成立，实际定点的识别也可由 (1) 第一行沿一列真格时间趋于 $P$ 得到。下文只在一份磁方向上作一阶形式代入。

给定 $u\in S_{\rm mag}$，用参数 $\epsilon^2=0$。在 $\mathbf Z_P+\epsilon\mathbf V(Z_P)u$ 的每个纯首层图上，[基点式 (1)](base.md#公式)正是[形式磁点表的一次式 (4)](../leaf/formal.md#单位距消去局部常数并升一阶)，但首层单位换为[平滑二点定标](moving.md#两端为任意能量的有限组磁检验)。确实 $K_h(u)$ 是实标量，用该定标的微分唯一确定；单位距定标只改两色共用的一个因子。$-4\pi C_h(u)$ 也是标量，正是磁维数的一次变化，乘 $\log r_i$ 得每个半径单位的微分。所有切口项在两边都按同一有限代数式微分。因此[首层扣除 (2)](label.md#一枚有限链)所用的首层换半径及最外切口论证在这一份代数上准确成立，内外可一起缩放。

取[磁窗的三角核](../leaf/slot.md#最近距离的全阶和)为初值，补单位时先撤去上述平滑定标的标量及每腿半径的真实幂，使初值直接在原先单位距点核上读。它在复邻域中的图范数有共同界；只在起始点附近使用。迭代固定次数时，按同一图等式，可从最外层依次撤去每个消元并回到细格的三角窗实验。与[全纯字母的一次辨认 (8)](../leaf/report.md#一次系数和原驻定字母律相同)里的同一固定次数读数相同。该证明把普通点式交换入磁窗的估计只用真实一阶球孔上盖及最近距离求和，故仍适用。然后让迭代次数趋于无穷。两种图算法在自己的复邻域均收敛到相应的局部核，初值导数的影响也趋零。所引一次辨认给 $\mathfrak D_u\mathfrak P_f=D_u f$。这就由 (5) 得到 (1) 第三行。任取满秩组，连续性给其磁块的共同左逆上盖，由末行及全纯性，非磁块至多 $C\Delta(t)$，证明 (2)。
