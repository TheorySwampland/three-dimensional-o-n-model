# 两端薄区间、逐带相对熵与高荷传递

**研究推导，待复核。** 接续[真实分隔带的逐荷下界](../space/band.md#有限图结论)。这里改用两端的零场边缘作平方可积归一，考察的指数由 $\operatorname{arcosh}(1/c)$ 变为 $\log(1/c)$。新指数在全部 $q\le\delta/d$ 范围只付 $Cdq^2$ 的对数误差。两种归一不同，不能用这里的指数直接改写该页的 $B_q$ 下界。

先给一项只用两个磁窗的实概率检验，给出与高斯律相同的幂次前因子。再给出允许经过许多真实分隔带的熵检验，以及只用两面联合密度的平方积分检验。尚未证明临界模型中有一个检验能排除四点 Wick。

## 真实磁窗上的薄区间

在任意零场有限铁磁球面图上固定 $3\le N<\infty$。令 $X,Y$ 为两枚非负权的 $N$ 分量磁窗，各按单轴标准差归一。记
$$
 Z=(X_1+\mathrm i X_2)/\sqrt2,\quad W=(Y_1+\mathrm iY_2)/\sqrt2,
 \quad x=|Z|^2,\quad y=|W|^2,\quad \vartheta=\arg Z-\arg W ,
$$
$$
 c=\mathbb E X_1Y_1,\qquad
 d=1-\tfrac13\mathbb E\left(\frac{X_1+Y_1}{\sqrt{2+2c}}\right)^4,
 \qquad v=\log(1/c).
$$
$c$ 在 $(0,1)$ 的一个固定紧区间。以下常数可依赖该紧区间及 $N$。存在 $a,\delta>0$ 和 $D,C<\infty$，使得对每个整数 $1\le q\le\delta/d$，都有两个区间 $I,J\subset[aq,Cq]$，长度至多一，满足
$$
 \boxed{\begin{aligned}
  &p=\Pr(x\in I)\ge e^{-Dq},\qquad r=\Pr(y\in J)\ge e^{-Dq},\\
  &\frac{\mathbb E[\mathbf1_I(x)\mathbf1_J(y)\cos(q\vartheta)]}
                 {\sqrt{pr}}
       \ \ge\ a q^{-1/2} \exp(-vq-Cdq^2).
 \end{aligned}}                                                     \tag{1}
$$
区间允许依赖图和 $q$。若改用两对匹配的标准高斯，则任意两个正概率区间的商都至多 $C q^{-1/2}e^{-vq}$。因此即使完全放开区间长度，对高斯也不能一般地去掉 $q^{-1/2}$。下界保留了角相位的符号。

证明用两个输入。置 $h_q(t)=t^{q/2}/\sqrt{q!}$，由[无阻尼处的正底](../space/band.md#在无阻尼处保留正底)有
$$
 \mathbb E[h_q(x)h_q(y)\cos(q\vartheta)]
       \ \ge\ c^q e^{-C_0dq^2} \qquad (1\le q\le\delta_0/d).        \tag{2}
$$
这里该页的 $P_q(0)$ 还需乘 $c^q$。其次对每个非负整数 $k$ 有
$$
                        \mathbb E x^k,\ \mathbb E y^k\le k! .
$$
确实非负单轴源的 Lee–Yang 乘积系数逐项至多对应方差的高斯系数，由旋转不变性，单轴偶矩与平面半径偶矩的比对两种律相同。因此 $h_q$ 的两端 $L^2$ 范数都至多一。

固定 $\delta\le\delta_0$，使 (2) 右侧至少为 $e^{-Kq}$，$K$ 只用相关区间和固定常数。两端都可截到 $[bq,Bq]$，代价至多 $e^{-Kq}/4$。在低端用 $h_q^2\le(eb)^q$，在高端用
$$
       \mathbb E[h_q(x)^2\,;\,x>Bq]\le(2q)!/(q!(Bq)^q)\le (2/B)^q ,
$$
分别取 $b$ 小、$B$ 大，使用 Cauchy。以下所有截断都在这个区间上。

按非负整数 $i$ 分割为 $A_i=[i,i+1)\cap[bq,Bq]$，只计非空块。置 $U_i=h_q(i+1)$。则
$$
               \sum_i U_i\sqrt{\Pr(x\in A_i)}\le C q^{1/4}.         \tag{3}
$$
为证此式，先注意当 $t\in A_i$ 时 $U_i\le e^{1/(2b)} h_q(t)$。取 $m=\lfloor\sqrt q\rfloor$。有
$$
 \mathbb E h_q(x)^2 (x/q)^m\le (q+m)!/(q!q^m)\le C,\quad
 \mathbb E h_q(x)^2 (q/x)^m\le q^m(q-m)!/q!\le C .
$$
指数为零的幂按一取。最后两界由连乘的对数为 $O(m^2/q+1)$，小 $q$ 直接改常数。在截断区间上 $|\log(t/q)|\gtrsim_{b,B}|t-q|/q$。故某个 $\gamma>0$ 下，
$$
      \sum_i e^{\gamma |i-q|/\sqrt q} U_i^2 \Pr(x\in A_i)\le C .
$$
Cauchy 及相反指数的和为 $O(\sqrt q)$ 给出 (3)。另一端相同。

在每块上把 $h_q(t)\mathbf1_{A_i}(t)$ 写成若干区间指示函数的正积分，即对 $0\le u\le U_i$ 取 $A_i\cap\{h_q>u\}$。只保留概率至少 $e^{-Dq}$ 的区间。由三角不等式，删去部分的 $L^2$ 范数至多
$$
                 e^{-Dq/2}\sum_i U_i\le e^{-Dq/2+C_Bq}.
$$
将 $D$ 取大，两端所付总误差可再限于 $e^{-Kq}/4$。余下的 (2) 左侧展开成正权的区间相关。各区间概率平方根的正权积分由 (3) 至多 $Cq^{1/4}$。因此总有一对区间满足 (1)，减小 $a$ 即可。匹配高斯的下界同样成立，从 (2) 中取 $d=0$ 即得。

再证高斯上界。记 $I_q(t)$ 为 $e^{t\cos\theta}$ 的第 $q$ 个 Fourier 系数。对高斯联合密度积掉辐角，余下带 $\cos(q\vartheta)$ 的密度相对 $dx\,dy$ 等于 $e^{-(x+y)/2}$ 乘
$$
   \frac1{1-c^2}
       \exp\left[-\frac{(1+c^2)(x+y)}{2(1-c^2)}\right]
                  I_q\left(\frac{2c\sqrt{xy}}{1-c^2}\right).
$$
此式中去掉 $e^{-(x+y)/2}$ 后的核一致至多 $C c^q/\sqrt q$。确实置 $t=2c\sqrt{xy}/(1-c^2)$，在 Fourier 积分移线给
$$
           I_q(t)\le C e^{-u q+t\cosh u}/\sqrt{1+t\cosh u}
                      \qquad (u\ge0).
$$
在 $t\ge \epsilon q$ 取 $u=v$，用 $\cosh v=(1+c^2)/(2c)$ 和 $2\sqrt{xy}\le x+y$。在 $t<\epsilon q$ 取 $u=v+1$，选固定充分小的 $\epsilon$ 即多出 $e^{-q/2}$。因为 $\int_I e^{-x/2}dx\le 2\sqrt{\int_I e^{-x}dx}$，两端积分给出所述上界。

## 逐带的熵费用

现在用[真实界面](../weight/band.md#真实界面)的分块、形状及角增量。两窗分别在 $F_0,F_m$。记全部形状的零场律为 $P$，第 $j$ 个形状为 $\omega_j$，边缘为 $P_j$。积分掉各带内部和相对角后，密度是点权与相邻两形状函数的积，故 $P$ 是非齐次 Markov 链。置
$$
   V_j(\omega_{j-1},\omega_j)=-\log|p_j[q]|,\qquad -\log0=+\infty .
$$
对形状路径上的任意概率 $Q\ll P$，以 $D$ 表示相对熵，记
$$
  \mathcal E(Q)=D(Q\Vert P)
          -\tfrac12D(Q_0\Vert P_0)-\tfrac12D(Q_m\Vert P_m).
$$
只考虑 $D(Q\Vert P)<\infty$。$\mathcal E(Q)$ 非负，等于正、反两向逐步条件相对熵之和的一半，由熵链式法则。特别 $Q$ 也为 Markov 时，每一步都只需比较相邻两形状的转移。

对 $1\le q\le\delta/d$，有一个 Markov 律 $Q$ 使
$$
 \boxed{\qquad
       D(Q\Vert P)\le Cq,\qquad
       \mathcal E(Q)+\mathbb E_Q\sum_j V_j
                       \le vq+Cdq^2+Ce^{-q}.
        \qquad}                                                     \tag{4}
$$
此外可要求 $Q$ 两端都落在 $[bq,Bq]$ 的平方模范围。这里保留了从两端各自获得的熵，逐带数目 $m$ 不进入误差项。

证明时将 (2) 两端截断，调小 $b$、调大 $B$ 可使误差至多 $e^{-Kq-q}/4$。令 $f,g$ 为截断后的两个非负 $h_q$。固定全部形状后，$\cos(q\vartheta)$ 的条件平均至多 $\prod_j|p_j[q]|$。故
$$
     M=\mathbb E_P f g\,e^{-\sum_jV_j}
           \ge e^{-vq-C_0dq^2}(1-e^{-q}/4).
$$
取 $dQ/dP=fg\,e^{-\sum_j V_j}/M$。这是链上的点权和边权，仍为 Markov。由于 $f,g\le e^{C_Bq}$，密度至多 $e^{Cq}$。写出熵等式
$$
 D(Q\Vert P)+\mathbb E_Q\sum_j V_j
          =\mathbb E_Q(\log f+\log g)-\log M .
$$
由 $\mathbb E_P f^2,\mathbb E_P g^2\le1$，右边前两项分别至多相应端点相对熵的一半，得 (4)。

也有不含任何磁窗的等式。令
$$
   (S_{j,q}h)(\omega_{j-1})=
            \mathbb E_P[e^{-V_j}h(\omega_j)\mid\omega_{j-1}] .
$$
在各自零场边缘的 $L^2$ 间有
$$
 -\log\|S_{1,q}\cdots S_{m,q}\|_{2\to2}
       =\inf_Q\left\{\mathcal E(Q)+\mathbb E_Q\sum_j V_j\right\}.    \tag{5}
$$
下确界可只取 Markov 律。确实取非负且范数一的两个端点函数，先限为有界且离零，再由稠密性逼近。将上面的 $M$ 改用这两个函数。只要 $M>0$，对应的倾斜 Markov 律就给出右边不超过 $-\log M$。反向对任意 $Q$ 以相对熵变分式上界 $-\log M$，再将两个函数的平方分别选成 $dQ_0/dP_0,dQ_m/dP_m$，即得。此方向直接允许无界函数，$M$ 由 Cauchy 有界，端点对数在 $Q$ 下可积。若乘积算子为零则 $\sum V_j=+\infty$ 几乎处处，等式仍成立。

因此也可逐带相加 $-\log\|S_{j,q}\|_{2\to2}$，由次乘性所得和至多为 (5) 的左侧。直接从未截断的 (2) 得此和至多 $vq+C_0dq^2$。逐带费用中仍允许真实形状出现罕见的高传递状态。(4) 还限制了能选中这类状态的换测度代价。

## 两面联合密度的平方积分

只留两端自旋的完整构形 $A,B$，分别有边缘 $\mu,\nu$，这里 $\nu$ 暂指有限图右端边缘。令 $K=dP_{AB}/d(\mu\otimes\nu)$，$T$ 为这个核从右端到左端的条件期望算子。可以在两端磁窗与间隙之间各取一层真正分离的界面，只用这两面的 $K$。此时由 Gibbs 条件独立，整个两端算子经过两面算子分解，前后各为一个条件期望。这些条件期望都是旋转等变的 $L^2$ 收缩。

令 $h=\lfloor N/2\rfloor$，以 $R_\theta$ 同时转动 $h$ 个正交坐标平面相同角度。给 $T$ 限于 $F(R_\theta B)=e^{\mathrm i q\theta}F(B)$ 的子空间，记为 $T_q$。其第 $\binom{q+h-1}{h-1}$ 大奇异值满足
$$
            \boxed{\quad \sigma_{\binom{q+h-1}{h-1}}(T_q)
                    \ge c^q e^{-C_0dq^2},\qquad
                       1\le q\le\delta/d .\quad}                    \tag{6}
$$
这里奇异值按重数计。给 $X,Y$ 的每个坐标平面分别作出 $Z_l,W_l$。对任意单位复向量 $a\in\mathbb C^h$，两个和 $\sum_l a_l Z_l,\sum_l a_l W_l$ 由同一个实正交变换化为第一对。展开其 $q$ 次幂和共轭 $q$ 次幂的相关，再比较 $a,\bar a$ 的系数，由齐次性可先去掉单位限制。得
$$
 \mathbb E\frac{Z^\alpha\overline{W^\gamma}}{\sqrt{\alpha!\gamma!}}
       =\mathbf1_{\alpha=\gamma}\,
              \mathbb E[Z_1^q\overline{W_1^q}]/q!,
                           \qquad |\alpha|=|\gamma|=q .
$$
同端的 Gram 矩阵也是标量阵，标量至多一。故由 (2) 及极小极大原理得到 (6)。换为真正分离的两面时，用上述收缩分解及奇异值的理想性质。

对这两面的联合密度记
$$
       \mathcal H(u)=\int |K(A,R_{\mathrm i u} B)|^2
                                         d\mu(A)d\nu(B).
$$
这是把实转角的函数解析延拓。真实边缘密度沿整体实旋转不变，分母无需延拓，分子直接在有限图的边权中延拓即可。在任何固定图上，紧复角条带中一致有界。由实角平移不变性，可先在被积式中加一重实角平均，随后用 Parseval，得到
$$
 \mathcal H(u)=\sum_{q\in\mathbb Z} e^{2uq}\|T_q\|_{\rm HS}^2 .
$$
正负荷范数相同。对 $0\le u\le v$，由 (6) 取 $q\lesssim(\sqrt d+v-u)^{-1}$ 并相加。对 $u>v$ 可只用一个荷数 $q=\lfloor\delta_\epsilon/d\rfloor$。由常数函数还有 $\mathcal H(u)\ge1$。故
$$
   \boxed{\begin{aligned}
      \mathcal H(u)&\gtrsim(\sqrt d+v-u)^{-h} &&(0\le u\le v),\\
      \log\mathcal H(v+\epsilon)&\gtrsim_\epsilon d^{-1}
                                         &&(d\text{ 充分小}).
   \end{aligned}}                                                    \tag{7}
$$
以两枚匹配的 $N$ 分量标准高斯为例，$\mathcal H$ 恰为
$$
   (1-c^2)^{-(N-2h)}
    \big[(1-c^2 e^{2u})(1-c^2e^{-2u})\big]^{-h}
                            \qquad (0\le u<v).
$$
确实单个平面的联合密度除以两个边缘后作虚转、取模平方、乘回独立边缘密度，所得二次型在每对坐标上的对角系数为 $(1+c^2)/(1-c^2)$，非对角系数为 $-2c\cosh u/(1-c^2)$，直接积分即得。$u\ge v$ 时发散。由此 (7) 中的角度和极点阶数同时与高斯匹配。

## 临界应用和限制

取[偶周期磁化率阈值、热力学态及体窗单位](../space/README.md#零场模型和目标)，不预设它等于自发磁化起点。取固定两枚非负光滑磁窗，例如由同心方壳分隔。沿单色方差都有正底、相关落在上述紧区间的尺度列，逐尺度取充分大的偶周期图，使两窗二、四次矩逼近热力学态。若四点 W 成立，则相应 $d\to0$。例如以下任一格点上界都排除 W。

* 设 $U_{R,q}$ 为 (1) 中允许的两个区间的商的上确界。若沿无穷多个整数 $q\to\infty$ 有
  $\liminf_R \sqrt q\,c_R^{-q}U_{R,q}\to0$，即可。先固定 $q$ 再取 $R$ 的下极限，区间限制须覆盖 (1) 中的常数。也可直接放开限制。
* 若对某一充分大的固定 $q$，(5) 的逐带费用和沿子列超过 $qv_R$ 一个固定正量，即可。也可直接排除 (4) 中总熵至多 $Cq$ 的 Markov 律，须计入该式的指数小误差。
* 在两面上若有 $\mathcal H(v_R)$ 一致有界，即可。这里的两面只需隔开两窗。上界必须包含 $\mathcal H(0)$ 本身，单独控制比值还不够。

以上都从 $d$ 不趋零经四点判据和[分离位置与重构](../README.md#必须再证什么)回到截断四点。只用裸电导的虚旋转仍不够。例如选 $\psi$ 在两面分别为零和一，中间线性铺开，按[格点移线](../space/band.md#回到真实角信息与格点)同时转动所有平面，逐边取模给出
$$
 \mathcal H(u)\le\mathcal H(0)\exp\left\{
        2\sum_{e=ij}J_e(\cosh(u(\psi_i-\psi_j))-1)\right\}.
$$
这里用真实边缘作分母，分子取模后与原联合密度逐点比较。三维固定比例厚度的带在固定虚角下仍付 $O(R)$ 的对数费用。尚缺真实条件角的抵消估计或 (1) 中薄区间上的直接上界，不能据此断定 W 为假。
