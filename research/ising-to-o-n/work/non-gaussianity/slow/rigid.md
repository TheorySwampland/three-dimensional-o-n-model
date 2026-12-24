# 近乎定长的磁窗与一访的非线性本征值

**有限图推导，待复核。** 取任意有限零场铁磁球面图列，固定整数 $N\ge2$，各点实际平方半径可不等。平面标签 $z_i=X_i+\mathrm iY_i$ 包含实际半径，两实色均不乘 $\sqrt2$。给定两个非负窗 $F,v$，允许随图而变。记
$$
 \begin{aligned}
         &W=z_F,\qquad Q=\sum_i v_i z_i^2,\qquad
                 V(f,h)=\langle z_f\bar z_h\rangle,\qquad
                    \|f\|_V=\sqrt{V(f,f)},\\
         &B_i(f,h)=\tfrac12\langle z_i^2\bar z_f\bar z_h\rangle,\qquad
              B_v(f,h)=\sum_i v_i B_i(f,h),\qquad
              (T_v f)_i=\frac{v_i B_i(f,f)}{V(i,f)} .
 \end{aligned}
$$
零分母处置零。$B_v(f,h)=\int v T^\gamma\,d\mu_{f,h}$ 是[真实时间的一访](../traceaxis/active.md#普通链的绝对时间)。$T^\gamma$ 是桥的实际时间表，$T_v$ 是窗上的[非线性映射](circuit.md#非线性映射)，其中加入了逐点速率 $v_i$。

## 结论

仅假设零场的四个数满足
$$
          \boxed{\qquad
             \langle |W|^2\rangle,\quad
             \langle |W|^4\rangle,\quad
             \langle Q\bar W^2\rangle,\quad
             \langle |Q|^2\rangle
                        \ \longrightarrow\ 1 .
          \qquad}                                                       \tag{1}
$$
令 $g=T_v F$，$u=2g$。则
$$
 \begin{aligned}
         &\|u-F\|_V\longrightarrow0,\qquad
         \sup_{0\le h\le C u}\|h-V(h,F) F\|_V\longrightarrow0
                              \quad(C<\infty\text{ 固定}),              \tag{2}\\
         &\exists\ 0\le f\le u,\qquad \|f-F\|_V\longrightarrow0,
                   \qquad T_v f\ge(\tfrac12-o(1)) f .                  \tag{3}
 \end{aligned}
$$
因此连通正半径图上，限制到 $v>0$ 的一访映射的正本征值至少为 $1/2-o(1)$。同时，对所有非负弱端 $w$，
$$
         \boxed{\qquad
                B_v(w,f)\ge(\tfrac14-o(1))V(w,f).
               \qquad}                                                 \tag{4}
$$
$f$ 可在选择 $w$ 之前确定。各处误差只需随 (1) 中最大的误差趋零。故对任意给定的小常数精度，都有一份只用 (1) 的充分条件。没有要求磁窗在本图上接近高斯。

## 在实场下比较两种横向读数

对 $s>0$，以 $\langle\cdot\rangle_s$ 表权为 $e^{s X_F}$ 后的归一期望。设
$$
            m_i=\langle z_i\rangle_s,\qquad q_i=\langle z_i^2\rangle_s.
$$
二者均实且非负。设 $m_i>0$，则对任意 $h\ge0$，
$$
        \boxed{\quad
            \langle (\Im z_i^2)Y_h\rangle_s
                   \ge\frac{q_i}{m_i}\langle Y_iY_h\rangle_s,
                \qquad
            \operatorname{Var}_s X_h\le\langle Y_h^2\rangle_s .
          \quad}                                                       \tag{5}
$$
后一个不等式不需要选 $i$。$\langle Y_i Y_j\rangle_s\ge0$，可由实色正展开或给定绝对值后的符号关联得到。

写 $Z(p,r)$ 为源 $p z+r\bar z$ 下的配分。由[两个独立荷源的稳定性](../../continuity/cone-source.md#两个独立荷源及定向作用)，$Z(p,-r)$ 有实稳定多项式逼近。具体地，将该页 $Z(-\mathrm i x,-\mathrm i y)$ 的逼近中 $x,y$ 直接写成 $p,r$，利用两类次数相等即可。对实稳定多项式及其任一偏导数 $P$，在非零的实点有
$\partial_a\partial_b\log |P|\le0$，$a,b$ 为非负方向。这是 Rayleigh 不等式，可极化为多仿式后按坐标求和，对角项用一元实根。取回 $r$ 的负号后，异号源间的混合导数改为非负。紧收敛保留所用导数。

在 $p=r=s F/2$ 处用 $\partial_{p_i} Z$ 作背景。分别沿 $r$ 和 $p$ 的 $h$ 方向再对 $\partial_{p_i}\log(\partial_{p_i}Z)$ 微分，得
$$
 \begin{aligned}
          m_i\langle z_i^2\bar z_h\rangle_s
                          &\ge q_i\langle z_i\bar z_h\rangle_s,\\
          m_i\langle z_i^2 z_h\rangle_s
                          &\le q_i\langle z_i z_h\rangle_s .
 \end{aligned}
$$
两式相减得 (5) 首式。对 $Z$ 本身沿 $p$ 的 $h$ 方向两次微分，对数导数给
$\langle z_h^2\rangle_s\le\langle z_h\rangle_s^2$，即另一式。若 $m_i=0$，则 $i$ 对 $F$ 的响应为零，且 $\langle(\Im z_i^2)Y_h\rangle_s=0$。确实零半径点可删，其余只有不见 $F$ 的连通分量会出现这种情形，在那部分用独立的旋转即可。

## 固定实场时的两个加权近似

记 $p_i^0=V(i,F),\ q_i^0=2 B_i(F,F)$。于是 $2g_i p_i^0=v_i q_i^0$。由[磁范数估计 (3)](circuit.md#非线性映射)及 (1)，
$$
          \|g\|_V\le C,\qquad V(g,F)=B_v(F,F)\to\tfrac12 .
$$
其中 $p_i^0=0$ 时 $q_i^0=0$，例如用[核上符号](../traceaxis/active.md#一访的矩阵)。对 $s>0$ 写
$$
         c_k(s)=\frac{\int_0^{2\pi}\cos(k t)e^{s\cos t}\,dt}
                         {\int_0^{2\pi}e^{s\cos t}\,dt}.
$$
$k=1,2$ 时均严格正，由指数展开即可。对每个固定的 $s>0$，有
$$
        \sum_i g_i|m_i-c_1(s)p_i^0|\longrightarrow0,\qquad
        \sum_i v_i|q_i-c_2(s)q_i^0|\longrightarrow0 .               \tag{6}
$$
确实，$|W|\to1$ 依概率成立。任取一列带荷 $k$ 的读数 $A$，即整体转动角度 $\theta$ 后乘 $e^{\mathrm i k\theta}$，且 $\langle|A|^2\rangle\le C$。将 $e^{sX_F}$ 作角平均，得到
$$
                 \langle A\rangle_s
                       =c_k(s)\langle A\bar W^k\rangle+o_s(1).
                                                                    \tag{7}
$$
在 $|W|=1$ 时这是准确的角积分。一般地，角平均后的乘子与 $c_k(s)\bar W^k$ 之差在 $L^2$ 中趋零，因为[磁窗高斯矩界](../amplitude/tilt.md#一根外腿的高阶相对估计)给出 $|W|$ 的全部固定指数矩一致有界。这里 $o_s(1)$ 指固定 $s$ 后沿图列趋零。

对任意子集 $S$，取 $A=z_{g\mathbf1_S}$ 或 $A=\sum_{i\in S}v_i z_i^2$。这两种读数均有统一的二阶界，分别用普通二点非负和二荷二点非负。故 (7) 对任意随图选择的 $S$ 成立，按差的符号取集合即得 (6)。

### 去掉相对误差大的点

若随图取 $S$，使 $V(g\mathbf1_S,F)\to0$，则
$$
                          \|g\mathbf1_S\|_V\longrightarrow0 .       \tag{8}
$$
置 $h=g\mathbf1_S$。由一访型在核上的符号，
$$
        \|h\|_V^2=V(g,h)\ -V(g\mathbf1_{S^c},h)
                   \le V(g,h)\le 2 B_v(F,h).
$$
由 (1) 可知 $\|Q-W^2\|_{L^2}\to0$ 且 $\||W|^2-1\|_{L^2}\to0$。因 $\|h\|_V$ 有界，两个磁窗的四阶矩也有界，故
$$
     2B_v(F,h)=\langle Q\bar W\bar z_h\rangle
              =\langle |W|^2 W\bar z_h\rangle+o(1)
              =V(F,h)+o(1)\to0 .
$$
这就证明 (8)。

固定 $s>0$。由 (6) 及 $g_i p_i^0=v_i q_i^0/2$，可删去集合 $S$，使 (8) 成立，且在其余 $g_i>0$ 的点上统一有
$$
          v_i q_i/m_i= \left(2c_2(s)/c_1(s)+o_s(1)\right)g_i .     \tag{9}
$$
只须以趋零够慢的小量为门槛，按 $g_i p_i^0$ 的权重对两个相对误差用 Markov。由 (8) 及磁矩界，固定 $s$ 后也有 $\langle Y_{g\mathbf1_S}^2\rangle_s\to0$。

## 送实场到大值

在 (5) 取 $h=g$，乘 $v_i$ 后求和。由 (9) 及横向二点非负，
$$
       \frac{2c_2(s)}{c_1(s)} \langle Y_g^2\rangle_s
                     \le \langle(\Im Q)Y_g\rangle_s+o_s(1).
$$
这里用 (8) 去掉坏点，$\langle Y_g^2\rangle_s$ 对固定 $s$ 有界。右端的 $Q$ 可换成 $W^2$，因零场下二者在 $L^2$ 中接近，而 $Y_g e^{s X_F}$ 有一致的二阶矩。由整体转动和共轭对称，
$$
       \langle(\Im W^2)Y_g\rangle_s
             =V(g,F)\,\frac{\int\sin(2t)\sin t\,e^{s\cos t}\,dt}
                             {\int e^{s\cos t}\,dt}+o_s(1)
             =V(g,F)\,\frac{2 c_2(s)}s+o_s(1).
$$
首式可先取 $(W,z_g)$ 的任一联合弱极限，磁指数矩保证收敛。极限的 $W$ 在单位圆上均匀，给定 $W$ 后 $z_g$ 的均值是 $\lim V(g,F)$ 乘 $W$。末式是角积分分部。因此
$$
                 \limsup\langle Y_g^2\rangle_s\le\frac{c_1(s)}{2s}.
                                                                    \tag{10}
$$
对任意 $0\le h\le C u$，有 $\langle Y_h^2\rangle_s\le4 C^2\langle Y_g^2\rangle_s$。用 (7) 于荷零的 $|z_h|^2$ 和一荷的 $z_h$，再用 (5) 及 (10)，
$$
 \begin{aligned}
      V(h,h)-c_1(s)^2 V(h,F)^2
        &=\operatorname{Var}_s X_h+\langle Y_h^2\rangle_s+o_s(1)\\
        &\le 4 C^2 c_1(s)/s+o_s(1).
 \end{aligned}
$$
因 $0<c_1(s)\le1$，先取图列上极限，再令 $s\to\infty$，得到 (2) 的一致估计。特别取 $h=u$，用 $V(u,F)\to1$ 得 (2) 首式。

## 留下一个逐点下解

对任何 $0\le h\le u$ 及点集 $S$，置 $r=V(h,F)$，$d(S)=V(u\mathbf1_S,F)$。有一致的近似
$$
 \begin{aligned}
    B_{v\mathbf1_S}(h,h)
          &=r^2 B_{v\mathbf1_S}(F,F)+o(1)
           =\tfrac12 r^2 d(S)+o(1),\\
    V(u\mathbf1_S,h)&=r d(S)+o(1).
 \end{aligned}                                                        \tag{11}
$$
第一行用 (2) 及高阶磁矩界插值得 $\|z_h-rW\|_{L^4}=o(1)$，再用 $\sum_{i\in S}v_i z_i^2$ 的二阶界。第二行直接用磁范数的 Cauchy。

任取 $0<\lambda<1/2$ 和 $2\lambda<b<1$。对每个满足 $0\le h\le u,\ V(h,F)\ge b$ 的窗，取 $S=\{i:(T_v h)_i<\lambda u_i\}$。按 (11)，
$$
       \tfrac12 r^2 d(S)+o(1)
             =\sum_{i\in S}(T_v h)_i V(i,h)
             \le \lambda V(u\mathbf1_S,h)
             =\lambda r d(S)+o(1).
$$
所以一致有 $d(S)=o(1)$。令
$$
                     A(h)=\min\{u,\lambda^{-1}T_v h\}
$$
为逐点最小值。则 $V(A(h),F)\ge V(u,F)-d(S)=1-o(1)>b$。从 $u$ 开始反复施行 $A$，由[序保持性](circuit.md#非线性映射)得到逐点不增列。其极限 $f$ 满足 $A(f)=f$，因为图有限，$T_v$ 在零分母处也连续，由 $0\le (T_v h)_i\le v_i V(i,h)$ 即知。于是 $T_v f\ge\lambda f$，$V(f,F)=1-o(1)$，由 (2) 又有 $\|f-F\|_V=o(1)$。令 $\lambda$ 足够慢地趋于 $1/2$ 即得 (3)。

在连通正半径图上，用本征窗的正倍数从上方恰好罩住 $f$，在相等且为正的位置用序保持性即得本征值下界。对任意图，由核上符号有
$2 B_v(w,f)\ge V(w,T_v f)$，故 (4) 成立。这里的逐点下解可以集中在 $v$ 的一小部分支撑上。尚未将 (4) 中的 $f$ 换成任意预定端窗，也未用它控制同一弱端的二访。
