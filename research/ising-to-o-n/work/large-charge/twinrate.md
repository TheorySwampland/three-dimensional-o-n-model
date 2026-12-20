# 缓变端点下两条独立重配开迹的定量回返

三维最近邻临界 XY，零场，自由态。写 $G(x)=\langle z_0\bar z_x\rangle$，$|x|=|x|_\infty$，$g_i=G(2^i e_1)$，$i\ge0$。假定
$$
 g_i\asymp 2^{-3i/2}L(2^i),\qquad L(2^{i+1})/L(2^i)\longrightarrow1 .
$$
置
$$
 A_i=\{x:2^i\le |x|<2^{i+1}\},\quad X_i=\sum_{A_i}G,
 \quad D_i=2^{3i}g_i^2,\qquad B_j=1+\sum_{i=0}^j D_i .
$$
由[位置比较](../infrared/scale.md)，$G|_{A_i}\asymp g_i$，$X_i\asymp2^{3i}g_i$。对 $j\ge i$ 有
$c2^{-7(j-i)/4}\le g_j/g_i\le C2^{-5(j-i)/4}$。
临界性通过[反射下界](../sector/fold.md)给 $B_j\gtrsim 1+j$。

令 $b=2^n e_1$，每份都用[单荷与真空合并后重配的开迹](../ising-i/trace.md)，各自独立抽取从 $0$ 至 $b$ 的一条。每份含两个物理副本。记其访问集为 $D,D'$。置
$$
 M=M_n=\min_{0\le i\le n,\ B_i\ge\sqrt{B_n}} B_i/D_i .
$$
则 $M\to\infty$，并有常数 $c,C>0$ 使
$$
 \boxed{\quad
 \Pr\left(D\cap D'\cap
  \bigcup_{\substack{i<n,\ B_i\ge B_n/\sqrt M}} A_i=\varnothing\right)
 \le C M^{-c}.
 \quad}                                                           \tag{1}
$$
确实 $B_i/D_i\to\infty$，因为最后任意固定多项与 $D_i$ 可比，按缓变比较可用同一个下比较常数。又 $D_i\ge c_0>0$ 由[临界反射式 (12)](../sector/fold.md)及上述几何比较得到，所以 $M\le C\sqrt{B_n}$，取首次越过 $\sqrt{B_n}$ 的指标即可。常数允许依赖假设中的序列与模型。先固定 $n$ 取热力学极限，估计对任意局部极限成立。本文没有用荷二下界。下文的 $c,C$ 可逐行改变。

## 单份的远处回避

从 $a$ 到 $b$ 的未归一开迹测度除以 $G(b)$ 后记作 $m_a$。$m_0$ 为概率。记 $T_x$ 为开迹所得单纯形份额的两倍，$0\le T_x\le2\mathbf1_{x\in D}$。取 $W$ 在半径 $2^{j+h}$ 以外，$j+h\le n$，写
$$
 s_W(a)=m_a(D\cap W=\varnothing),\qquad
 d_W=g_j^{-1}\sum_{w\in W}G(w)^2,\qquad s_W=s_W(0).
$$
以下 $h$ 为充分大的整数。只需有限 $W$。按[标号单访 (3)](../sector/annulus.md)，
$$
 \left|m_a(T_y\mathbf1_{D\cap W=\varnothing})-G(y-a)s_W(y)\right|
 \le C\sqrt{G(y-a)\sum_{w\in W}G(w-a)G(w-y)}                         \tag{2}
$$
当 $a,y$ 离原点至多 $2^{n-2}$。还允许以独立 Poisson 个中性自环标记代替要求不访指定点，改为所有标记都不在开迹上。此时 (2) 左侧用同一回避条件，右侧的和加上各点标记数的期望作权。为核对，固定标记数，每枚标记是一对异号红外腿，配对时视为自环。只披露含任一标记的闭迹，以 Beta 积分拆开配对阶乘。余下的未标记边不必避开标记点，故这些点仍取 $p=\sqrt t$。对无源配对方向，每枚标记必在闭迹上，故余图向量 $F_A$ 的范数仍为 $C(A)$，与所引单访证明相同。由该文三标记前的标号插入计算，给定原配对与份额后，每枚标记落在开迹上的概率独立为 $T_w/2$。所以内腿 $a\to y$ 的损失至多是未归一的原单访质量之和乘相应标记数。对标记数平均即得所述推广。这里单访点 $y$ 均不在标记支撑。

先证明
$$
 \sup_{|a|\le 2^{j+1}} |s_W(a)-s_W|
 \le C\big(h^{-1/2}+2^{2h}\sqrt{d_W}\big).                            \tag{3}
$$
取 $j+h/4\le i\le j+h/2$ 的整数，写 $N_i=X_i^{-1}\sum_{x\in A_i}T_x$。对这些 $a$，
$$
 m_a(1)=1+O(2^{-h/8}),\quad
 m_a(N_i)=1+O(2^{-h/8}),\quad m_a(N_i^{2+\delta})\le C,               \tag{4}
$$
其中 $\delta>0$ 固定且 $(1+\delta)7/4<3$。首两式用轴向凸性和 $G(b-x)/G(b)=1+O(|x|/|b|)$（由轴值夹逼），以及平移壳后边缘损失 $O(|a|2^{-i})$。末式由[壳矩 (2)](../sector/annulus.md)。

若 $i<l$ 都在所用区间，
$$
 m_a(N_iN_l)=1+O(2^{-c(l-i)}).
$$
在 $A_l$ 每点用均值 $2t/X_l$ 的 Poisson 标记，回避权是 $e^{-tN_l}$。将 (2) 从无标记的等式中减去，除以 $t$ 后按 $x\in A_i$ 平均，得
$$
 m_a\left(N_i\frac{1-e^{-tN_l}}t\right)
 =\sum_{x\in A_i}\frac{G(x-a)}{X_i}\,
 m_x\left(\frac{1-e^{-tN_l}}t\right)
 +O\left(\sqrt{g_l/(t g_i)}\right).
$$
确实根号内的标记加权和至多 $C t g_l$。指数差商换回 $N_l$ 的误差由 (4) 与 Hölder 至多 $Ct^\delta$，对 $m_x$ 在 $l-i\ge4$ 时同样适用。此时 $m_x(N_l)=1+O(2^{i-l}+2^{-h/8})$。取 $t=2^{-(l-i)/2}$ 得证，小间距直接由二矩。故 $N_i$ 在所用区间的平均与一之差的二范数至多 $C h^{-1/2}$。在 $s_W(a)$ 中插入该平均，用 (2) 逐点换成 $G(x-a)s_W(x)$，归一误差至多 $C2^{2h}\sqrt{d_W}$。将 $x$ 换为 $x-a$ 不能直接移动 $W$，故还要比较两个壳权。对固定 $a$，有
$$
 \sum_{A_i}|G(x-a)-G(x)|\le C(|a|+1)2^{2i}g_i .
$$
沿各坐标逐次平移，横截线上由[坐标反射单调性](../infrared/scale.md)两侧分别单调，限制到壳上的每段，端值为 $O(g_i)$，望远镜即得。因 $s_W(x)\le C$，换成 $G(x)$ 即与 $a$ 无关，证明 (3)。

## 修剪后的二访

以下在半径指标块 $I=[k,j]$ 上工作，写 $V=\bigcup_{i\in I}A_i$，$B=B_j$，并要求 $\sum_I D_i\asymp B$。为利用 (3)，把实际旧标记支撑移到 $2^{j+10h}$ 以外，仍用参数 $h$，$j+10h\le n$。置
$$
 \epsilon_W=\min\{1,h^{-1/2}+2^{2h}\sqrt{d_W}\}.
$$
写 $m^W$ 为 $m_0$ 限制到避开旧标记。披露碰到 $W$ 的闭迹，使用 (2) 的余向量记号，$e=F_0$，$u_y=p_0p_yF_{0-y}$，$v_y=p_bp_yF_{y-b}$，下标 $0-y$ 表示原点单位荷减去 $y$ 处单位荷。称 $y\in V$ 合格若 $e>0$ 且 $u_y\le2G(y)e$。写 $T_y^+=T_y\mathbf1_{y\text{ 合格}}$，$T_y^-=T_y-T_y^+$。则
$$
 \begin{aligned}
 m^W(T_y^-)&\le C G(y)\epsilon_W,\\
 m^W(T_y^+)&=G(y)(s_W+O(\epsilon_W)),\\
 m^W(T_y^+T_z^+)&\le C (G(y)+G(z))G(y-z)(s_W+\epsilon_W).
 \end{aligned}                                                     \tag{5}
$$
确实 $\|u_y-G(y)e\|^2\le C G(y)g_j d_W$，$\|v_y\|\le G(y-b)$。在不合格处 $u_y\le2|u_y-G(y)e|$，而单访为 $\langle u_y,v_y\rangle/G(b)$。结合 (2)、(3) 得前两式。对不同的 $y,z$，给定披露在余图用[背景双访 (1)](../switch/background.md)，每处的份额至多 $2p_y^2,2p_z^2$。第一个次序的上界为常数倍
$$
 \frac1{G(b)}\int_{\text{两点合格}}
 \frac{u_y}{e}\,p_y p_z F_{y-z}\, v_z\,d\rho .
$$
先把 $u_y/e$ 换成 $2G(y)$ 再扩大积分，所得正是 $2G(y)$ 乘起点 $y$ 的带回避单访。用 (2)、(3) 即得；另一次序对称。同点用 $T_y\le2$。这里从未在 $e=0$ 处相除。

## 一条链在旧回避下的自身势

定义 $U_y=\sum_{z\in V}(G(z)+G(y-z))T_z$。对某个固定 $0<\theta<1$，
$$
 m^W\left(\sum_{y\in V} G(y) T_y U_y\right)
 \le C B^2(s_W+\epsilon_W^\theta).                                  \tag{6}
$$
两点均合格时用 (5)，只需
$$
 \sum_{y,z\in V} G(y)(G(z)+G(y-z))(G(y)+G(z))G(y-z)\le C B^2 .
$$
记三个核为 $a=G(y),b'=G(z),d=G(y-z)$，被加项展开后由 $C(a^2b'^2+a^2d^2+b'^2d^2)$ 控制，直接求和即可。

以下控制至少一点不合格的部分。对 $A_i$ 中位于边长 $O(2^l)$ 的立方体内的点集 $Q$，$0\le l\le i$，有
$$
 m_0\left(\sum_Q T_y\right)^{2+\delta}\le C X_l^{2+\delta}g_i/g_l .      \tag{7}
$$
这里及以下幂置于期望内。用[壳矩 (2) 的证明](../sector/annulus.md)核对，三点式 (1) 中与原点相接的一项至多 $C g_i$，与 $b$ 相接的一项至多 $C G(b)$，其余两项是三标记之间的核。第三点与前两点的核均不超过所选最强对时，其余两项均至多为该最强对核。双访同样至多 $C g_i G(y-z)$。故该文分数矩证明将总质量因子换成 $g_i/g_l$，局部尺度核取 $g_l$ 即得 (7)。可用 $2^{-3l}$ 代替均匀概率权，行和估计仅需上界。$\delta$ 的选取保证局部 $1+\delta$ 次核可和且归一后一致有界。

令 $H_Q=X_l^{-1}\sum_Q T_y$，$H_Q^-$ 同理。则 $m^W(H_Q^-)\le C\epsilon_W g_i/g_l$，而两者的 $2+\delta$ 次矩均至多 $Cg_i/g_l$。由插值和 Hölder，
$$
 m^W(H_Q^- H_Q)\le C\epsilon_W^\theta g_i/g_l.
$$
对不相邻的两壳 $A_i,A_p$（$|i-p|\ge2$），权 $G(y)(G(z)+G(y-z))\le Cg_i g_p$。用同一插值，分别在两整壳取 $l=i,p$，贡献至多 $C\epsilon_W^\theta D_i D_p$。对相邻或相同壳，按 $1+|y-z|\asymp2^l$ 分层，取 $O(2^{3(i-l)})$ 个放大的 $2^l$ 立方体覆盖所有此类点对，常数倍边长与 $l=i+O(1)$ 均按 $i$ 计。上式适用于两相邻壳与同一立方体的交之并。总贡献至多
$$
 C\epsilon_W^\theta\sum_{i\in I}\sum_{0\le l\le i}
       2^{3(i-l)}g_i g_l X_l^2 (g_i/g_l)
 \le C'\epsilon_W^\theta B^2 .
$$
这就得到 (6)。

## 两份交替使用回避

固定旧标记的候选位置在 $2^{j+10h}$ 以外，每点独立入选，$w\in A_i$ 的概率至多 $C/B_i$，只用 $i\le n-3$。写 $E$ 为两条独立链在旧标记上无共同访问，$s=\Pr(E)$。给定第二条链及旧标记，将第二条链访问的旧标记组成 $W$。第一条在 $E$ 上的积分就是 $m^W$，且 $\mathbb E s_W=s$。交换两条链也成立。由单访
$$
 \mathbb E d_W\le C\sum_{i\ge j+10h} D_i g_i/(B_i g_j)\le C 2^{-12h}.
$$
故 $\mathbb E\epsilon_W^\theta\le Ch^{-c}$。给第二条链的量加撇号，按 (6) 在给定第一条链后积分第二条，得到
$$
 \mathbb E\left[\mathbf1_E\sum_{y\in V}G(y)T'_y U'_y\right]
 \le C B^2(s+h^{-c}).
$$
令 $Z'=\sum_{V}G(y)T'_y$，则 $\mathbb E (Z')^2\le C B^2$ 由 (7) 和三角不等式。由 (2)、(3) 在给定第一条链后积分第二条，
$$
 \mathbb E[\mathbf1_E Z']\ge c B s-CBh^{-c}.
$$
记 $F=\{y\in V:U'_y\le A B\}$，其中 $A$ 为充分大固定常数。于是把 $Z'$ 的和限于 $F$ 后该下界仍成立，只需减少主项常数。

给定第二条链及旧标记，按第一条链的披露定义
$N=\sum_{y\in F} T_y^+ T'_y$。由 (5) 和
$\mathbb E[\epsilon_W Z']\le C B h^{-c}$，得到
$$
 \mathbb E[\mathbf1_E N]\ge c B s-C B h^{-c},\qquad
 \mathbb E[\mathbf1_E N^2]\le C B^2(s+h^{-c}).                       \tag{8}
$$
为见第二式，(5) 直接给条件上界
$C(s_W+\epsilon_W)\sum_{y\in F} G(y)T'_y U'_y
 \le C A B(s_W+\epsilon_W) Z'$。
其中 $\mathbb E s_W Z'=\mathbb E\mathbf1_E Z'\le CB(s+h^{-c})$ 是再次交换两份、用 (2)、(3) 得到的上界。这里不需要两份披露相互独立。

在当前块每点以概率 $1-e^{-1/B}$ 独立标记。因 $N$ 至多是共同访问点数的四倍，(8) 和 Cauchy–Schwarz 给
$$
 \Pr(E\text{ 且新标记有共同访问})
 \ge \mathbb E[\mathbf1_E(1-e^{-N/(4B)})]
 \ge c s-C h^{-c}.
$$
最后一步用 $1-e^{-u}\ge u/(1+u)$，若 $s$ 小于误差的固定倍则下界自动成立。

## 选择块

令 $h=\lfloor\sqrt M\rfloor$。对 $q=0,1,\ldots,\lfloor(\log_2 M)/3\rfloor$，取满足
$$
 2^{-q-1}B_n\le B_i\le (3/4)2^{-q}B_n
$$
的连续指标块。只需考虑 $M$ 足够大。这些区间及其间隙的泡图值都超过 $\sqrt{B_n}$，且每步相对增加 $D_i/B_i\le M^{-1}$。故每块 $\sum_I D_i\asymp B_j$，相邻块间及第一块到 $n$ 均相隔至少 $cM>10h+3$ 个指标。各块均在 (1) 所列范围内。依次由外到内应用上节，各点旧标记概率满足所需上界，生存率每步至多 $(1-c)s+C h^{-c}$。迭代即得 (1)。

所有删环和单纯形计算可先在有限盒内做。对固定 $n$ 只涉及有限多位置，先使盒趋于全空间，所有无标记二点因子收敛。需要比较不同起点的回避量时取共同收敛子列即可。Poisson 标号先逐固定个数取极限，再由有界回避权求和。合格事件可始终在有限盒定义，只在 (8) 后对原开迹的概率取极限，不要求这些辅助变量在局部图中可读。

本结论处理同点起步，给出了缓变端点下的定量重复相遇机制。它尚未给宏观随机起点的相遇概率上界，也没有把两条独立重配开迹换成同一份镜面折叠流中的两条半迹。
