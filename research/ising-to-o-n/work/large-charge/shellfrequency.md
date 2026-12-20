# 普通泡图有正幂增长时，荷二大壳必须占正比例

**研究稿，待复核。** 三维最近邻铁磁 XY，零场，单点 Haar 概率，取自由磁化率阈值 $\beta_\chi$。记 $z_x=e^{\mathrm i\theta_x}$，始终先取全格自由极限。用最大范数及 $Q_R=\{|x|\le R\}$，写
$$
 \begin{gathered}
 G(x)=\langle z_x\bar z_0\rangle,\quad K(x)=\langle z_x^2\bar z_0^2\rangle,
 \quad g(r)=G(re_1),\quad k(r)=K(re_1),\\
 X_r=\sum_{Q_r}G,\quad a_r=X_r/r^3,\quad \mathcal B_r=\sum_{Q_r}G^2,\qquad
 A_i=2^{-3i/2} X_{2^i},\quad w_i=2^{3i} k(2^i).
 \end{gathered}
$$
称 W 为按方差归一的磁场每个标度子列极限的四点都满足 Wick 分解。

## 结论

在 W 下，对每个 $\sigma>0$，若沿任意一列 $N\to\infty$ 有
$$
                      \mathcal B_{2^N}\ge 2^{\sigma N},
$$
那么有只依赖 $\sigma$ 和模型的 $\delta>0$，使**每个固定** $B<\infty$ 都满足
$$
 \boxed{\qquad
 \liminf_{N\to\infty}\frac1N\#\{0\le i\le N:w_i>B\}\ge\delta .
 \qquad}                                                            \tag{1}
$$
下极限沿该列取。故若在普通平方泡图有正幂增长的同一列上，均匀抽取一个二进指标所得的 $w_i$ 分布是紧的，则存在非高斯重构子列。也可在 (1) 把 $w_i$ 换成倍壳 $\sum_{2^{i-1}<|x|\le 2^i}K(x)$，因为内移两级后壳内各点的一范数不超过 $2^i$。这里用[磁场紧性和矩收敛](../os/field.md)及[四点与重构判据](../os/gaussian.md)。

特别地，在 W 和上述泡图增长下，对任何不减且趋于无穷的 $\Phi:[0,\infty)\to[0,\infty)$，都有
$$
                   \frac1N\sum_{i=0}^N\Phi(w_i)\longrightarrow\infty.
$$
[壳分数矩判据](fracjump.md)需要 $\Phi(t)=t^\theta$、$\theta>1/2$。这里允许任意慢的发散，甚至无需对少数异常大的壳作积分控制。若改用 $X_{2^N}\ge 2^{(3/2+\sigma)N}$，则由 Cauchy–Schwarz 也可直接应用 (1)。

## 相邻纪录间只付对数代价

固定 $\eta=1/4$，置
$$
 \begin{split}
 L_i&=\max_{0\le l\le i}2^{-\eta(i-l)} A_l,\quad
 V_i=\max_{0\le l\le i}2^{-\eta(i-l)}\sqrt{w_l},\quad q_i=V_i/L_i,\\
 Z_l&=\log_2(1+w_l),\qquad
 F_i=\sup_{l\ge0}\big(Z_l-|l-i|/4\big).
 \end{split}
$$
由[荷二增长判据](chargecriterion.md)，W 蕴含 $\sum_{Q_R}K=R^{o(1)}$，因此 $Z_l=o(l)$，$F_i$ 有限且最大值可取到。恒有
$$
          V_i^2\le2^{F_i},\qquad F_d\le F_j+|d-j|/4 .
$$
称 $A_i=L_i$ 为纪录。在相邻纪录 $i<j$ 之间，由[平滑荷比](chargeratio.md)有
$$
           V_d\le C 2^{-\eta(d-i)} V_i\quad (i\le d<j).              \tag{2}
$$
因为 $q_d\le Cq_i$ 而 $L_d=2^{-\eta(d-i)}A_i$。此外 $V_{d+1}\le 2^{3/2}V_d$，由 $k$ 不增。

下面列出从[四点行列式](conedrop.md)和[分数矩传递](fracjump.md)采用的输入。固定一个末纪录 $n$，$D=2^n$，取
$$
 \begin{gathered}
 \mathcal Y=[-102D,-98D]^3\cap\mathbb Z^3,\qquad
 S_r=\{u:r\le u_1<5r/4,\ \delta_0 r\le u_2,u_3<2\delta_0 r\},\\
 D^y_{uv}=\langle z_0 z_u\bar z_y\bar z_v\rangle/G(y),\qquad
 h_y(v)=D^y_{0v}/G(v),\quad B_D=\sqrt{k(D/8)}/a_D .
 \end{gathered}
$$
$\delta_0<1/32$ 为所引证明中的固定小数。$P_i$ 是 $S_{2^i}$ 上 $\min_{y\in\mathcal Y}h_y$ 的上中位数。纪录半径 $r$ 的固定比例环带上 $G\asymp a_r$，因为 $X_l/X_r\lesssim(l/r)^{3/2-\eta}$，可用[单尺度比较 (3)](localcost.md)的普通二点部分。$P_n\le C B_D$，每个固定的充分大纪录 $i$ 有 $P_i\ge c_i>0$，与末纪录无关。对任意充分大的两个纪录 $i<j\le n$ 有
$$
 P_j\ge c 2^{-(j-i)}P_i,\qquad
 P_j\ge c P_i-C B_D\quad (j-i\le M,\ i\ge i_0(M),\ \mathrm W).
                                                                        \tag{3}
$$
$c,C$ 与 $M$ 无关。第二项用[一个远端的相对 Wick 误差](outerleg.md)和背景二访，第一项只用行列式和背景二访。这里的纪录与[分数矩文](fracjump.md)完全相同。

新的传递是对每对充分大的**相邻**纪录 $i<j\le n$ 有
$$
 \boxed{\quad
 P_j\ge P_i\,2^{-C\min\{j-i,\ 1+F_i+F_j\}} .
 \quad}                                                              \tag{4}
$$
所需常数与末纪录无关。核心是将中间盒移到普通轴值首次足够小的位置。在这里之前，轴向对数凸性控制移动的损失。在这里之后，真实的轴值使两条普通桥的重叠变小。

### 中间盒

记 $m=j-i,r=2^i,s=2^j$。由 (3) 可设 $m\ge C_*(1+F_i+F_j)$，$C_*$ 是充分大的绝对常数。取
$$
 T=\lceil 8(1+F_i)\rceil,\qquad
 t=\min\big(\{0\le h\le T:g(2^h r)\le 2^{-5T}a_r\}\cup\{T\}\big),
 \qquad b=2^{t+8}r ,
$$
$h$ 取整数。增大 $C_*$ 可保证 $b\le s/16$。则
$$
                  g(2b)\ge 2^{-CT} a_r .                            \tag{5}
$$
当 $t\le1$，这是纪录处固定倍率比较。当 $t\ge2$，在 $2^{t-1}r$ 有 $g>2^{-5T}a_r$，在一半处有 $g\le C a_r$。把这两点的 $\log g$ 割线延伸到 $2b$，距离比有固定上界，由凸性即得 (5)。

固定 $y\in\mathcal Y$，暂记 $D'=D^y$。若有限 $S$ 上 $D'_{0u}\ge H>0$，$\sup_{w\in S}\sum_{u\in S} D'_{uw}\le J$，则[背景二访](../switch/window.md)给
$$
                    D'_{0v}\ge \frac H{4J}\sum_{u\in S}D'_{uv}.     \tag{6}
$$
这是用权 $\mathbf1_S(u)/D'_{0u}$ 后约掉一次相同求和，见[分数矩文 (5)](fracjump.md)。取细长盒
$$
          E=\{v:b\le v_1<5b/4,\quad r/8\le v_2,v_3<r/4\}.
$$
对 $u\in S_r,v\in E$，由四点行列式、逐坐标单调性和[轴差分](fracjump.md#先移到细长盒损失的对数至多为距离比)，
$$
 D'_{uv}\ge G(v-u)-G(v)G(y-u)/G(y)
     \ge g(v_1-r/2)-g(v_1)\gtrsim (r/b)g(v_1).
$$
在 (6) 取 $S_r$ 中达到中位数的点作 $S$，可取 $H=cP_i a_r$、$J=CX_r$。后者用复 Wick 界 $D'_{uw}\le G(w-u)+G(w)$，这里 $u$ 在正卦限，$y$ 在负卦限。由 (5) 得
$$
                   D'_{0v}\ge 2^{-CT}P_i a_r\qquad(v\in E).         \tag{7}
$$

### 保留一座桥的实际轴值

取 $u\in E,\ v\in S_s$。按[两条普通开迹合并](twotrail.md)，有
$$
 D'_{uv}\ge G(v-u)\exp(-C I),\qquad
 I=\sum_x p_{0y}(x)p_{uv}(x),\qquad
 p_{ab}(x)=\frac{\langle z_x^2\bar z_a\bar z_b\rangle}{G(a-b)} .
$$
具体地，两条独立普通开迹合并时相对权至少为二的负重叠次数幂，平均接合次数受一访概率的常数倍控制，用 Jensen 即得。先用有限自由盒二点归一，固定几何后将分子由 Ginibre 放大到全格、分母过极限，见[纪录跳跃 (7)](recordjump.md)。下证 $I\le C$。

每座桥的端距与某个纪录半径 $U$ 可比，分别为 $D,s$。设最近端距与一取最大后的二进指标为 $l$。有两种上界，
$$
 \begin{aligned}
 p_{ab}(x)&\le C 2^{-3l/2} V_l\min(1,U/2^l),\\
 p_{ab}(x)&\le C q_i g(2^{l-2})\qquad(l\ge i,\ i\ge2).
 \end{aligned}                                                       \tag{8}
$$
第一式为[近腿估计 (1)](nearleg.md)，较远腿长度至少为 $c\max(U,2^l)$，用滑动红外 $a_d\lesssim(U/d)a_U$ 对 $d\ge U$ 成立。第二式用[单端桥比较 (2)](ordinarybubble.md)
$$
 p_{ab}(x)\le
       [P(x-a)G(x-b)+P(x-b)G(x-a)]/G(a-b),
$$
其中 $P(z)$ 是单份物理流从零至无穷的普通配对链访问概率，区别于中位数 $P_i$。由[全方向荷比 (1)](directionalratio.md)，对 $|z|\ge 2^l$ 有 $P(z)\le C q_i g(\lfloor |z|/4\rfloor)$，这里还用 $q_h\le C q_i$ 对 $h\ge i$ 成立。两个因子中较远腿的轴值至多 $C a_U\lesssim G(a-b)$，证得 (8)。送走单端链远端的极限在每个固定位置先取。

将两座桥的最近端距指标中较大者记为 $d$，较小者为 $l$，对应贡献对 $l\le d$ 求和记为 $I_d$。两个端点集互距至少 $b$，故 $d\ge i+t+6$。给定 $l,d$ 的点数至多 $C2^{3l}$，又 $V_l\le 2^{\eta(d-l)}V_d$。两边都用 (8) 第一式得到
$$
 I_d\le C V_d^2\min(1,2^{j-d}).                                     \tag{9}
$$
确实，$s$ 桥上的截断移到较大指标至多损失 $2^{d-l}$，仍有 $2^{-(1/2-\eta)(d-l)}$ 可和。若较大指标一侧改用 (8) 第二式，较小一侧不用截断，则
$$
 I_d\le C\,2^{3d/2}V_d q_i g(2^{d-2}).                              \tag{10}
$$
这次几何比为 $2^{-(3/2-\eta)}$。

* $d<i+T$ 时必有 $t<T$，故 $g(2^{d-2})\le 2^{-5T}a_r$。代入 (10)，用 $V_d\le CV_i$、$q_i=V_i/A_i$、$A_i=2^{3i/2}a_r$，这一段之和至多 $C2^{-7T/2}V_i^2$。
* $i+T\le d<j$ 时，由 (9) 和 (2)，和至多 $C2^{-T/2} V_i^2$。
* $j\le d\le j+\lfloor m/16\rfloor$ 时，从 (2) 的 $j-1$ 项用 $V_{h+1}\le 2^{3/2}V_h$，得 $V_d^2\lesssim V_i^2 2^{-m/2+3(d-j)}$。代入 (9) 求和至多 $C V_i^2 2^{-3m/8}$。
* $d>j+\lfloor m/16\rfloor$ 时用 $V_d^2\le 2^{F_j+(d-j)/4}$，(9) 求和至多 $C 2^{F_j-3m/64}$。

按 $T,m$ 的选取和 $V_i^2\le2^{F_i}$，四项之和有统一上界。所以 $D'_{uv}\gtrsim a_s$ 对 $u\in E,v\in S_s$ 成立。再在 (6) 取 $S=E$，$H$ 用 (7)，$J\le C X_{4b}\le C(b/r)^2 X_r$，因为 $\sum_{u\in E}G(w-u)\le X_{4b}$ 且 $|E|G(w)\lesssim X_{4b}$。由 $|E|\gtrsim br^2$ 得
$$
                 h_y(v)\ge c2^{-CT}(r/b)P_i\ge 2^{-C'T}P_i .
$$
这证明 (4)。这里不需要在 $b$ 处有普通二点和的增长。若不在 (10) 保留真实轴值，移动到固定距离倍数 $2^T$ 时只能从轴向对数凸性读出 $2^{-C2^T}$，正是之前需要分数矩的地方。

## 对整段计数

由位置比较和分壳 $\mathcal B_{2^N}\lesssim\sum_{l=0}^N A_l^2$。故在题设列取 $n\le N$ 使 $A_n$ 为历史最大值，$A_n\ge2^{\sigma N/3}$ 对充分大 $N$ 成立。于是 $n$ 是纪录且趋于无穷，$B_D=2^{9/2}\sqrt{w_{n-3}}/A_n$ 给
$$
                    \log_2(1/B_D)\ge \sigma N/4 .                  \tag{11}
$$
这里使用了 W 给出的 $Z_l=o(l)$。

固定充分大整数 $M$，从超过 (3) 门槛的某个固定纪录出发，若前方 $M$ 步内有纪录，就移至其中最远者，用 (3) 的短步界。否则移至下一纪录，用 (4)，称为长步。到 $n$ 停止。相邻两步之和大于 $M$，步数至多 $2N/M+2$。将各乘法下界系数缩至不超过 $1/2$，每步至多多付一的对数代价，全部加性误差累积至多 $C B_D$。由起点下界和终点上界，
$$
 \log_2(1/B_D)\le C(M)+C N/M+
     C\sum_{i\to j\ \text{长步}}\min(j-i,1+F_i+F_j).                 \tag{12}
$$
固定起点的代价在 $C(M)$ 中，其余常数均与 $M$ 无关。

关键是不用对所有 $F_i$ 求和。给定常数 $B\ge1$，令 $b_*=\log_2(1+B)$，取 $H_*\ge 16(1+b_*)$。对每个长步，从左右两端各向步内取长度至多 $1+H_*$ 的部分，再在 $F_i>H_*$ 或 $F_j>H_*$ 的相应一端取距该端至多 $\lceil 2F_i\rceil$ 或 $\lceil 2F_j\rceil$ 的全部步内指标。用半开区间 $[i,j)$ 计数。这些段的长度和足以覆盖 (12) 中该步的代价，若左右重叠则取并即可。短端段的总费用为 $O((1+H_*)(N/M+1))$。

考虑后面所取的长端段，记对应端为 $e$。选 $l$ 实现 $F_e=Z_l-|l-e|/4$。则 $|l-e|\le4Z_l$，该段含于 $[l-8Z_l,l+8Z_l]$。由于 $k$ 不增，$Z_{p+1}\le Z_p+3$。故
$$
        l-\lfloor Z_l/6\rfloor\le p\le l
              \quad\Longrightarrow\quad Z_p\ge Z_l/2>b_* .
$$
这里 $Z_0\le1$，故上述整数均非负。所有这样的高壳小区间长度至少为 $Z_l/6$（按整数点数计）。把它们分别扩大到上述 $[l-8Z_l,l+8Z_l]$ 后，并集长度至多为原并集长度的绝对常数倍。具体地，按长到短贪心选互不相交的小区间，每个未选者与不短于它的已选者相交，故其扩大区间落在后者固定倍扩大内。长步按半开区间彼此不交，故各步内长端段并集的总长度也满足这个界。

最后 $l$ 可超过 $N$，但 $l\le N+4Z_l$ 和 $Z_l=o(l)$ 使超出部分统一为 $o(N)$。这给出
$$
 \sum_{\rm 长步}\min(j-i,1+F_i+F_j)
 \le C(1+H_*)(N/M+1)+C\#\{0\le p\le N:w_p>B\}+o(N).
$$
回代 (11)–(12)，对固定 $B$ 先将 $M$ 取得使第一项的线性系数小于所需的 $\sigma$ 固定小倍数，再沿原列取下极限。计数项前的常数不依赖 $B,M$，遂得 (1)。

临界性用于滑动红外、单点预测、磁场矩紧性、普通链的近腿与全方向估计及荷二增长判据。尚未排除荷二大壳占正比例但总和只有次幂增长的情形，也未排除 $\mathcal B_R=R^{o(1)}$。本页没有证明 $\mathcal B_R\lesssim X_R^2/R^3$。
