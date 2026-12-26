# 从平面起步的真实横向路在本平面上的占据下尾

**研究推导，待复核。** 三维自由 $\beta_\chi$ XY，假设[非零全格距极限](../normalization.md)。采用[体窗下尾](lower.md)的 $a_s,b_s$、平方振幅和绝对时间。令 $P$ 为一张坐标平面内的边长 $s$ 格点方块，$f_P$ 为均匀概率，$Q$ 为边长 $s$、以 $P$ 作底面的立方格块。取
$$
    \gamma_s=s^2 b_s,\qquad D_P=\sum_{i\in P}T_i .
$$
有限图在 $LQ$ 内完整，外面允许削弱。非负纵场 $h$ 只需满足 $m_i\le\epsilon a_s$ 于 $Q$，$m_P=K(f_P,h)>0$。$L$ 充分大、$\epsilon$ 充分小。则有统一的 $c,C>0$ 使
$$
 \boxed{\qquad
    \mu_{f_P,h}\{D_P\le z\gamma_s\}
                      \le C z^c m_P\qquad(\gamma_s^{-1}\le z\le1).
 \qquad}                                                            \tag{1}
$$
被计的各次停留须恰在起步的这张平面上。改计在 $P$ 内的不同访问点数后可取任意 $0<z\le1$。起点的实际分布按 $f_P(i)m_i$ 加权。无纵场时以 $h=t y$ 并令 $t\downarrow0$，得到同一平面起步到任意非负端权 $y$ 的归一结论。

## 保留好点的面窗与体窗

先给一个在任意振幅削弱 $q$ 后使用的比较。取边长 $r$ 的方块 $A\subset P$ 及其上方边长 $r$ 的立方体 $B\subset Q$。写 $f=f_A$、$g=f_B$，均为概率。记
$$
   d_i(q)=(G_\infty-K^q)(i,g)/a_r^2,\qquad
   B'=\{i\in B:d_i(q)\le \delta\}.
$$
$G_\infty$ 是全格零场单分量核，$K^q$ 是当前图带场横向核。可固定充分小的 $\delta>0$。若 $g(B'),f(B')\ge1-\delta$，则对任意 $i\in B'$ 和任意非负权 $y$，
$$
             K^q(i,y)\ge c K^q(f\mathbf1_{B'},y).                  \tag{2}
$$
特别地，右端可用本平面上留下的场响应。这里并不要求 $G_\infty^2$ 在平面上有宏观单位的一致行和。

事实上，先由[体窗单点比较 (2)](../amplitude/point.md#三维窗)对 $B$ 得 $K^q(i,y)\ge c K^q(F,y)$，$F$ 是 $g$ 在 $B'$ 上的归一化。用该文时可先以 $B$ 上的总损失 $C\delta$ 取好点集，包含这里的 $B'$，舍去多余好点只损固定倍数。令 $E$ 为 $f$ 在 $B'$ 上的归一化。对充分小的固定 $\eta>0$ 用混合窗
$$
               u=(1-\eta)F+\eta E.
$$
由 $2\Delta<2$，$G_\infty(i,f)+G_\infty(i,g)\lesssim a_r^2$ 对 $i\in B$ 一致成立。因而在 $B'$ 上有
$$
          (G_\infty-G^q)(i,u)\le C(\delta+\eta)a_r^2,
$$
其中 $G^q$ 是当前图撤场后的核。按 $c_0/a_r$ 缩小自旋单位使行和至多一。全格零场在整个 $B$ 上有二点下界，且 $-\kappa_4(X_u)$ 有正常数下界，因只取四枚体窗端的非负贡献已足够，见[体窗亏损](power.md#每个小窗上的输入)。于是[削弱图的好行论证](../channel/harnack.md#有削弱时留下好点)给
$$
       \int (G^q-G^{q-T})(u,u)\,d\mu^q_{u y,h}\ge d K^q(u,y)
$$
于上述单位，$d>0$ 可在 $\delta,\eta,\epsilon$ 一致足够小时共同选定。该论证先把全格四阶亏损逐行传到 $B'$ 上，再用[双层折叠](fold.md#折叠不等式)。层间配分损失可直接用[导数比较 (5)](../coboundary/differential.md#两条路径的损失相加)，故只用行和。取 $\eta\le d/4$，和[体窗换位 (4)](../channel/harnack.md#体窗的换位)相同，得 $K^q(F,y)\ge c K^q(E,y)$。这证明 (2)。

## 面上时间的上界和尺度分离

对任意点端 $x,y$ 和固定整数 $k\ge1$ 有
$$
           \int D_A^k\,d\mu^q_{xy,h}
                         \le C_k G_\infty(x,y)\gamma_r^k .          \tag{3}
$$
只须在[实际步数的上占据 (1)](../amplitude/occupation.md#普通桥的二荷尺度与上占据)中将待标记的步起点限制在 $A$。分离的 $k$ 枚标记仍用该文 (2)，起点选择数变成 $r^{2k}$。取 $D_2<\rho<2$，已知 $D_2\le3/2$。分格时只留 $N^2$ 个边长 $r/N$ 的子方块，取充分大固定 $k$ 使 $k(2-\rho)>2$，则归纳系数至多为 $C_k C_\rho^k N^{2-k(2-\rho)}$，可取小于一半。低阶用 Hölder，末端的一次停留由 $\inf\gamma_r>0$ 吸收。

对同平面上的祖先方块 $A_0\supset A$，边长 $R\ge r$，还有
$$
 \int D_{A_0}\,d\mu^q_{i e,h}
          \le C a_r^2\gamma_R(r/R)^\nu
      \qquad(i\in B,\ e=f\ \text{或}\ g)                           \tag{4}
$$
其中 $\nu>0$。在距 $A$ 为 $O(r)$ 的部分用 (3) 及行和上界。对距 $A$ 为 $l\gg r$ 的二进档，如[跨尺度误差 (3)](damping.md#两个尺度)，由[远二荷与两枚近腿](../pole/exponent.md#两端的逐点上界)每点付 $C b_l^2 a_r^2/b_r$，合计至多 $C a_r^2\gamma_l b_l/b_r$。$\gamma_l/\gamma_R$ 和 $b_l/b_r$ 分别有 $(l/R)$ 和 $(r/l)$ 的正幂上界，故可求和。

记 $L_A(q)=\int D_A\,d\mu^q_{ff,h}$，$\infty$ 表全格零场。由[两点切口](pairing.md#一枚访问点)、[分离的三点下界](../../embedding/association/harmonic-bridge.md#结论)及 (3)，有
$$
 \begin{split}
       L_A(\infty)&\ge c a_r^2\gamma_r ,\\
     0\le B_i^q(f,f)&\le B_i^\infty(f,f)\le C a_r^2 b_r\qquad(i\in A),
                       \qquad B_i^q(f,f)=\tfrac12\int T_i\,d\mu^q_{ff,h}.
 \end{split}                                                        \tag{5}
$$
第一行取三个分离的固定比例子方块。第二行先撤场增边，点上界把 $i$ 平移到 $A$ 各点，同时把平移后的端权以 $3A$ 上的均匀权乘固定常数控制，再用 (3) 对所有这些位置求和。

## 随平面起点的衰减

写 $m_A^q=K^q(f,h)$，定义
$$
   d_*(q)=\frac{L_A(\infty)-L_A(q)}{a_r^2\gamma_r},\qquad
   E_A(q)=m_A^q\left[d_*(q)+\sum_{i\in B}(g_i+f_i)d_i(q)\right]
                 +\sum_{i\in A} f_i m_i^q d_i(q).
$$
所有加项非负。由 (2)、(5) 及[换腿 (1)](transfer.md#有限图的换腿)得
$$
          \int D_A\,d\mu^q_{f h,h}
                   \ge \gamma_r[c_1m_A^q-C_1 E_A(q)].              \tag{6}
$$
事实上当 $E_A(q)/m_A^q$ 充分小时，$B'$ 占据 $g,f$ 的绝大部分，也承载至少一半 $m_A^q$。因此在 $A\cap B'$ 上有 $m_i^q\ge c m_A^q$，$K^q(i,f)\le C a_r^2$，且这些点的 $B_i^q(f,f)$ 之和至少为 $c a_r^2\gamma_r$。逐点用 $\int T_i\,d\mu^q_{f h,h}\ge m_i^q B_i^q(f,f)/K^q(i,f)$ 即得。误差比例不小时放大 $C_1$ 即可。

按[带场时间衰减](damping.md#有场的随机削弱)在 $A_0$ 上用速率表 $\mathbf1_{A_0}/\gamma_R$ 运行时间 $t\le1$。由 (3)、(4)、Cauchy 和 $m_i^q$ 沿每份记录只减，
$$
    \mathbb E_q E_A(q(t))\le E_A(q)+C\sqrt t\,(r/R)^{\nu/2}m_A^q .
$$
初始时还可令 $E_A(\mathbf1)\le\delta_0 (r/s)^{\Delta/2}m_A$，其中 $\delta_0>0$ 可任取。确实两枚端点都在 $B$ 的零场全格路，离开 $LQ$ 的质量至多为 $C a_{\lfloor cLs\rfloor}^2$。加场丢失至多 $\epsilon^2 a_s^2/2$，这控制 $d_i$，再用 (3) 二阶控制 $d_*$，见[体窗初始误差 (4)](lower.md#一个体窗的误差量)。

现在每级把方块分成四块，每一条祖先链用同一固定小时间 $\lambda$。在[随起点的细分](lower.md#随起点的细分)中将体积权重全部换成面积权重，$m_A^q$ 对子方块按面积平均仍精确恢复父方块的值。式 (6) 和上面的误差递推给第 $j$ 级平均质量至多 $(1-c_2\lambda)^j m_P$。沿每条路，前 $j$ 级付出的剂量至多 $C\lambda D_P/\gamma_{2^{1-j}s}$，而 $\gamma_s/\gamma_{2^{1-j}s}\le C2^{2j}$。照[体窗下尾的末步](lower.md#回到真实路径)取 $j$ 为 $\log(1/z)$ 的充分小固定倍数并处理非二进方块，得到 (1)。
