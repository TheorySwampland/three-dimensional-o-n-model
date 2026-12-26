# 从体窗到正场的真实开路在二荷尺度有幂次下尾

**研究推导，待复核。** 取三维 $\beta_\chi$ 全格自由 XY，假设[非零全格距极限](../normalization.md)。沿用[一枚弱窗的平均占据](transfer.md#三维的结论)的有限图与
$$
            a_s^2=G_\infty(0,se_1),\qquad
            b_s=\sqrt{\langle z_0^2\bar z_{se_1}^2\rangle_\infty},
            \qquad \Gamma_s=s^3 b_s .
$$
取边长 $s$ 的格点体窗 $Q$，均匀概率 $f_Q$。有限自由子图在 $LQ$ 内完整，外面可削弱。任意非负纵场 $h$ 满足 $m_i\le\epsilon a_s$ 于 $Q$，$m_Q=\sum_i f_Q(i)m_i>0$。$L$ 充分大、$\epsilon$ 充分小。按未归一测度 $\mu_{f_Q,h}$ 取单份 XY 的**实色横向路**，这里第二端是纵场的全体标签，质量恰是 $m_Q$。$p$ 是余振幅，$D_Q=\sum_{i\in Q}(1-p_i^2)$。则存在 $c,C>0$ 使充分大的 $s$ 上
$$
   \boxed{\qquad
         \frac{\mu_{f_Q,h}\{D_Q\le z\Gamma_s\}}{m_Q}
                                \le C z^c
                   \qquad (1/\Gamma_s\le z\le1).
   \qquad}                                                         \tag{1}
$$
不同访问点数至少是 $D_Q$，且总有起点，故将左边改为不同访问点数以后可取所有 $0<z\le1$。第二端若只取 $0\le y\le h$，只需在归一后再乘 $m_Q/K_h(f_Q,y)$。与[双流根迹](../amplitude/shell.md)相比，这里只用一份物理表，单位是二荷的 $\Gamma_s$。

## 一个体窗的误差量

采用[带场时间衰减](damping.md)的平方振幅 $q$ 及核 $K^q$，令 $m^q=K^q h$。对任一边长 $r$ 的子立方体 $C\subset Q$，缩写 $f=f_C$，$m_C^q=f\cdot m^q$。取
$$
 \begin{aligned}
    d_i(q)&=\frac{G_\infty(i,f)-K^q(i,f)}{a_r^2},\\
    B_i^q&=\tfrac12\int T_i(\gamma)\,d\mu^q_{ff},
          \qquad L_C(q)=2\sum_{i\in C} B_i^q,\\
    d_*(q)&=\frac{L_C(\infty)-L_C(q)}{a_r^2\Gamma_r}.
 \end{aligned}
$$
$T_i(\gamma)$ 是实际消耗的平方振幅，$\infty$ 表全格零场未削弱的值。$d_i,d_*$ 还依赖 $C$。由撤去纵场、再按零场二荷三点增边，
$$
       0\le B_i^q\le B_i^\infty\le C_1 a_r^2 b_r,\qquad
                   L_C(\infty)\ge c_1 a_r^2\Gamma_r.                \tag{2}
$$
后一下界见[软端占据 (4)](transfer.md#保留软端占据)。单点上界可把 $i$ 平移至 $j\in C$，同时平移两端概率，再放大到 $3C$ 上均匀概率的常数倍。按 $j$ 平均，用[上占据 (1)](../amplitude/occupation.md#普通桥的二荷尺度与上占据)即得。以下只取 $r\ge r_0$，$r_0$ 固定充分大。

定义非负误差
$$
      E_C(q)=m_C^q\left[d_*(q)+\sum_i f_i d_i(q)\right]
                         +\sum_i f_i m_i^q d_i(q).
$$
断言在每份 $q$ 上有
$$
             \int D_C\,d\mu^q_{f,h}
             \ \ge\ \Gamma_r[c_2 m_C^q-C_2 E_C(q)] .                \tag{3}
$$
取固定充分小的 $\delta>0$。若 $E_C(q)>\delta m_C^q$，增大 $C_2$ 即足够。否则可设 $m_C^q>0$。$d_i(q)\le\sqrt\delta$ 的好点集 $C'$ 占比至少 $1-\sqrt\delta$，并承载至少 $1-\sqrt\delta$ 比例的 $f_i m_i^q$。又由 (2)，$\sum_{i\in C'} B_i^q\ge c_3 a_r^2\Gamma_r$。由于 $m_i^q\le m_i\le C\epsilon a_r$，$K^q$ 不超过当前图零场核，好点满足[弱窗单点下界](../amplitude/point.md#三维窗)的条件。该文的零场好点集可取阈值 $\sqrt\delta$，包含 $C'$，故 $m_i^q\ge c_4 m_C^q$ 对 $i\in C'$ 成立。另一方面 $K^q(i,f)\le C a_r^2$。现在使用[指定腿换位 (1)](transfer.md#有限图的换腿)，即
$$
       \int T_i\,d\mu^q_{f,h}
                         \ge\frac{m_i^q}{K^q(i,f)} B_i^q .
$$
该式在削弱图上仍成立，因为 $B_i^q$ 用的是绝对时间，正好包含两枚切口振幅。对好点求和得 (3)。

初始 $q=\mathbf1$ 时，可使对所有这些 $C$ 有
$$
                       E_C(\mathbf1)\le\delta_0 (r/s)^{\Delta/2}m_C^{\mathbf1}        \tag{4}
$$
其中 $\delta_0>0$ 可预先任取。用[保留软端占据](transfer.md#保留软端占据)的证明，让截断在整个 $LQ$ 的外界进行。从 $C$ 出发的任一点到此外界距离至少 $cLs$，故对任意两枚 $C$ 中的点，丢掉的质量至多为 $C_5 a_{\lfloor cLs\rfloor}^2+\epsilon^2 a_s^2/2$。这直接控制各行损失，乘 $D_C$ 后用二阶矩和 Cauchy 控制软端占据损失。因此
$$
              \max_{i\in C} d_i(\mathbf1)+d_*(\mathbf1)
       \le C_6\frac{a_{\lfloor cLs\rfloor}+\epsilon a_s}{a_r}
       \le C_7(L^{-\Delta/2}+\epsilon)(r/s)^{\Delta/2}.
$$
取 $L$ 足够大、$\epsilon$ 足够小即得 (4)。

## 在大窗运行一步

若 $C\subset B\subset Q$，$B$ 边长 $R$，在任意 $q$ 上用 $v=\mathbf1_B/\Gamma_R$ 的[削弱过程](damping.md#有场的随机削弱)运行时间 $0\le t\le1$。则有固定 $\nu>0$，
$$
     \mathbb E_q E_C(q(t))
           \le E_C(q)+C_3\sqrt t\,(r/R)^\nu m_C^q .                 \tag{5}
$$
确实每个 $d_i,d_*$ 都非负，乘在它前面的 $m_i^{q(t)}$ 或 $m_C^{q(t)}$ 可逐份放大至步前值。然后用[跨尺度条件误差 (2)](damping.md#两个尺度)直接估计每个 $d$ 的期望增量，得到 (5)。这里不需要 $K^q$ 沿真实路径单调，也不把它与磁化的乘积拆成独立平均。

## 随起点的细分

先设 $s$ 为二的幂。将 $Q$ 逐级八等分，第 $j$ 级边长 $r_j=2^{-j}s$。每个窗 $B$ 上有一张进入该窗的振幅表 $q_B$。起始为 $\mathbf1$。在该窗运行上一节的一步，时间取同一常数 $0<\lambda\le1$，所得表交给各子窗。只须沿每条祖先链有规定的条件律。置
$$
      S_j=\sum_{B:\,{\rm 第}\ j\ {\rm 级}}
                       \frac{|B|}{|Q|}\,\mathbb E m_B^{q_B}.
$$
$S_0=m_Q$。各条祖先链的更新只减小磁化。对任何 $C$ 在第 $j$ 级，沿祖先依次应用 (5)，并在 $C$ 自己的当前步骤内再运行时间 $t\le\lambda$。权重 $|C|/|Q|$ 乘回后对 $C$ 求和，得到
$$
 \sum_C\frac{|C|}{|Q|}\mathbb E E_C(q_C(t))
      \le\delta_0 2^{-j\Delta/2}S_0+
              C_3\sqrt\lambda\sum_{i=0}^j 2^{-\nu(j-i)} S_i .
                                                                    \tag{6}
$$
在每个祖先处，对其全部后代按体积平均 $m_C^{q_B}$ 正好是 $m_B^{q_B}$，所以这里没有子窗数的损失。

由[时间衰减 (1)](damping.md#有场的随机削弱)，步骤中磁化的负导数是 $\Gamma_{r_j}^{-1}\int D_C\,d\mu^{q_C(t)}_{f_C,h}$ 的平均。把 (3) 从零积分到 $\lambda$，用磁化单调及 (6)，得到
$$
  (1+c_2\lambda)S_{j+1}
      \le S_j+
          C_5\lambda\delta_0\,2^{-j\Delta/2}S_0
          +C_5\lambda^{3/2}\sum_{i=0}^j2^{-\nu(j-i)}S_i .
$$
先选足够小的 $\delta_0,\epsilon$，再选固定充分小的 $\lambda$，即可归纳得 $S_j\le(1-c_5\lambda)^j S_0$。确实代入此上界，几何和与 $2^{-j\Delta/2}$ 都被 $C(1-c_5\lambda)^j$ 控制，取 $c_5$ 小于 $c_2/4$ 并留余量即足够。

## 回到真实路径

按起点 $x$ 记其第 $i$ 级祖先 $B_i(x)$。再用时间衰减得到
$$
       S_j=\sum_x f_Q(x)
          \int \exp\!\left[-\lambda
              \sum_{i<j}D_{B_i(x)}/\Gamma_{r_i}\right]
                                      d\mu_{x,h}.
$$
由二荷尺度的幂次比较，$\sum_{i<j}\Gamma_{r_i}^{-1}\le C/\Gamma_{r_{j-1}}$。当 $D_Q\le z\Gamma_s$ 时，前 $j$ 项总费用不超过 $C\lambda z\,2^{3j}$，因为 $\Gamma_s/\Gamma_{r_j}\le C 2^{3j}$。取 $j$ 为 $\log_2(1/z)$ 的一个充分小的固定倍数，下取整。由于 $z\Gamma_s\ge1$ 且 $\Gamma_s\le s^3$，可保证所有使用的子窗边长至少 $r_0$。于是该事件对 $S_j$ 的贡献保留固定比例。指数收缩即给 (1)。一般边长 $s$ 时，用至多八枚包含在 $Q$ 内、边长为 $[s/2,s]$ 内同一二进整数的子窗覆盖。对每窗分别用 (1)，再按体积分配。覆盖重数有界且 $\Gamma$ 在固定倍率可比，故仍为原估计。常数倍放大后的 $z\Gamma_s$ 若低于某个固定数，先把阈值提至该固定数即可。
