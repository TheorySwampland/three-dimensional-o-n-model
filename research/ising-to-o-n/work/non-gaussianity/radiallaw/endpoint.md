# 只保留内侧一枚真点的比较

**研究推导，待复核。** 取[访问次数和条件矩](affinity.md)里的 $G,H,\widehat G,\widehat H$，根为 $o$。保留坐标数为该文允许的 $m$，也可给定前两轴以外的一切真实坐标。给定非负外窗 $w$，记
$$
       B_{ij}=\langle z_o^2\bar z_i\bar z_j |z_w|^2\rangle,\qquad
       g_i=\widehat G_{iw},\quad h_i(o)=\widehat H_{iw}.
$$
$\widehat B_{ij}$ 是相同的条件矩。下文外部期望仍用未插入任何标签的概率。先在有限连通图使用。

## 一端移位

有矩阵比较
$$
      \boxed{\quad
       \big(g_i h_i(o)\,g_j h_j(o)\big)_{ij}
                 \preceq\widehat H_{ww}
                               (\widehat G\circ\widehat B).
             \quad}                                                  \tag{1}
$$
而且对任意给定条件资料后才选定的非负权 $v$，有
$$
      \boxed{\quad
         \left(\sum_i v_i\sqrt{g_i h_i(o)}\right)^4
                      \le 2\widehat H_{ww}\,\widehat G_{vv}\,
                                          \widehat B_{vv}.
             \quad}                                                  \tag{2}
$$

先给出 (1) 的双角证明。用[逐项积](../reconnect/product.md#有限图上的结论)里的两份自旋、平面长度 $r_i,q_i$ 和两角 $\phi_i-\psi_i,\phi_i+\psi_i$。先把 $w$ 的两枚标签位置固定为 $a,b$。在 $\phi$ 侧取一列角函数，分别是
$$
       F=e^{\mathrm i(2\phi_o-\phi_a-\phi_b)},\qquad
       L_i=r_i q_i\ e^{\mathrm i(2\phi_o-2\phi_i-\phi_a+\phi_b)} .
$$
在 $\psi$ 侧取同列共轭。两侧相乘后，全部项乘 $r_o^2 r_a$，再按 $F,F$ 和 $L_i,L_j$ 乘 $r_b$，按 $F,L_j$ 和 $L_i,F$ 乘 $q_b$。还原两份自旋的平面角，所得边权积分为以下对称矩阵
$$
     \begin{pmatrix}
        \widehat H_{ab} &
           (\widehat H_{ia}\widehat G_{ib})_i^{\mathsf T}\\
        (\widehat H_{ia}\widehat G_{ib})_i&
         \big(\widehat G_{ij}
               \widehat{\langle z_o^2\bar z_i\bar z_j\bar z_a z_b\rangle}
                        \big)_{ij}
     \end{pmatrix}.
$$
各枚标签均保留自己的长度，允许位置重合。按大小分配的符号 $\epsilon_b$ 写 $r_b=u_b+\epsilon_b v_b,\ q_b=u_b-\epsilon_b v_b$，$u_b\ge v_b\ge0$。矩阵的最后一份长度乘子为
$$
     u_b \mathbf1\mathbf1^{\mathsf T}
                 +\epsilon_b v_b d d^{\mathsf T},
          \qquad d=(1,-1,\ldots,-1).
$$
因此展开每个角因子再积分后，矩阵按所有分配符号展开的每个系数都是半正定矩阵，两部分分别是原列角积分的张量平方及改号后的张量平方。$r_i q_i$ 与分配无关。$r_o^2 r_a$ 的系数非负，余下至多两根实轴与单点权用[条件图的同一排序](affinity.md#条件矩阵)即可。平均符号保留半正定性。按 $w_a w_b$ 求和，再对左上角用 Schur 补即得 (1)。

$\widehat B$ 仍只有一个正方向，因为这次多了 $z_w,\bar z_w$ 两枚固定背景。在[球面实稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)中先对正腿 $o,o,w$ 和负腿 $w$ 微分，再将正源置零。由总荷平衡，余下负源的多项式齐次二次，给出的正是 $\widehat B$ 的二次型乘常数。用 (1) 在 $v_i/\widehat B_{iv}$ 方向测试，右边的逐项积按 $\widehat B_{ij}\le 2\widehat B_{iv}\widehat B_{jv}/\widehat B_{vv}$ 上控。左边再用 $\sum_i v_i\widehat B_{iv}=\widehat B_{vv}$ 作 Cauchy，就有 (2)。

## 可在倾斜后比较一枚端点

给非负权 $p$，置
$$
     A(k)=
        \sum_i p_i\sqrt{\frac{g_i h_i(o)}
                       {\widehat G_{pw}\widehat H_{pw}}}.
$$
这只是同一份条件资料下，两种内端点分布的亲和度，外窗已经求和。现在可在 (2) 将 $v=p$，再在四次根式两边各乘 $\sqrt{\widehat H_{pw}}$。由 Hölder，
$$
 \left(\mathbb E
      \widehat H_{pw}\sqrt{\widehat G_{pw}}\, A(k)\right)^4
 \le 2 H_{ww} B_{pp}\,
        \mathbb E(\widehat H_{pw}\widehat G_{pp})\,
        \mathbb E\widehat H_{pw} .
                                                                    \tag{3}
$$
此处只有一个 $\sqrt{\widehat H_{pw}}$ 的额外因子，将它分给最后两份。用给定平面外全部真实坐标的版本时，
$$
        \mathbb E(\widehat H_{pw}\widehat G_{pp})
          \le \langle z_o^2\bar z_p\bar z_w |z_p|^2\rangle
          \lesssim H_{pw}G_{pp}+H_{pp}G_{pw} .
$$
首步在固定半径的圆周图中应用同向余弦的 Ginibre，$\bar z_p z_p$ 的两种取向按 $p$ 平均后相同。第二步用[成组交换 (1)](../summable/group.md#两个正号组)。同一成组交换给 $B_{pp}\lesssim H_{pp}G_{ww}+H_{pw}G_{pw}$。

## 按根平均和一个余项

现在取三维最近邻端点，$r,s$ 和 $w$ 如[两尺度比较](../reconnect/product.md#任意两尺度的二荷下界)，$s/r$ 充分大，$p$ 为内端厚壳的均匀概率。根 $o$ 可取半径 $\delta r$ 的小盒 $D$ 内任一点，$\delta>0$ 足够小，使该壳包含以 $o$ 为心的原来厚壳，且自身仍与 $D$ 留有正比 $r$ 的间隙。写 $N_D=|D|\asymp r^3$，$\mathcal E$ 表对给定资料及独立均匀根同时平均。以下各式先固定半径，在充分大的偶周期上使用。热力学极限的唯一输入是所引各页的原图估计。

令
$$
  l_i=\sum_{o\in D} h_i(o)/g_i,\qquad
      I=\{i:l_i\le C_0 N_D b_r\},\qquad
  v_i(o)=p_i\mathbf1_I(i)\sqrt{h_i(o)/g_i}.
$$
$C_0$ 充分大固定。则
$$
         \mathcal E\sum_i v_i\sqrt{g_i h_i(o)}
                  \gtrsim b_r g_s,\qquad
         \mathcal E\,\widehat G_{vv}\ \lesssim\ b_r g_r .
                                                                    \tag{4}
$$
确实，[原图三点比较](../reconnect/product.md#任意两尺度的二荷下界)给 $\mathcal E\widehat H_{pw}\gtrsim b_r g_s$。只用给定全部平面外真实坐标的情形即可。给定此表的圆周图上，$l_i$ 正是 $i\to w$ 的桥在 $D$ 内总实际时间的条件均值乘二。把真实开链按给定资料的未归一质量还原，得到原图的开链。具体地，一条路取走各点实际时间 $T_x$ 后，平面内剩余半径平方为 $1-|Y_x|^2-T_x$，其中 $Y$ 表平面外坐标。按原先验积分 $Y_x$ 相当于在半径 $\sqrt{1-T_x}$ 的球体上积分，产生 $(1-T_x)^{(N-2)/2}$ 和原图余下方向配分，正好是[真实路径密度 (4)](../traceaxis/active.md#普通链的绝对时间)。于是 Jensen 及[一弱端的二次时间 (1)](../twoplane/weak.md#任意有限分量原图上一根弱腿的时间矩)给
$$
        \mathbb E\sum_i p_i g_i l_i^2\lesssim
                             g_s(N_D b_r)^2 .
$$
应用时把壳和 $D$ 都包在一座固定倍数的 $r$ 盒，$w$ 到该盒各点的响应都与 $g_s$ 可比。故删去 $I^c$ 只损失 $O(b_r g_s/C_0)$。另一方面，$\widehat G$ 逐项非负，用两倍乘积不超过平方和，
$$
      \mathcal E\,\widehat G_{vv}
          \le \mathbb E\sum_{i\in I}p_i\widehat G_{ip}\, l_i/N_D
                       \lesssim b_r G_{pp}\lesssim b_r g_r.
$$
这就证明 (4)。

由 (2) 及 Hölder，下面这一项若有固定上界，就给出与三、四分量相同的两尺度比较，
$$
       \boxed{\qquad
       \frac{\mathcal E\,\widehat B_{vv}}{b_r^2 g_r g_s}
                                           \ \lesssim\ 1 .
                       \qquad}                                      \tag{5}
$$
因为 $H_{ww}\lesssim b_s g_s$，代入 (2) 得 $b_r^4 g_s^4\lesssim (b_s g_s)(b_r g_r)(b_r^2g_r g_s)$。本页未证明 (5)。若把 $\widehat B_{vv}$ 展开，$o$ 同时出现在权 $v_i(o)$ 和二荷插入中，故不能用独立根的平均替代。
