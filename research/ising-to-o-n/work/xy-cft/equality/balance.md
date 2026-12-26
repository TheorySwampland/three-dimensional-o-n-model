# 两次镜像分解的保真度下界

**研究推导，待复核。** 取[角帽权的普通时间分解](../intersect/factor.md)和[四个象限的开口](../intersect/quarter.md)中的实基。以下给出另一种充分条件。分两次使用同一个保真度不等式，每次只须对应镜面有一份低成本展开。既不取真实边缘的逆，也无需四方的同时低秩展开。

## 一次镜像

设 $P,Q$ 为 $U\otimes\overline U$ 上的密度矩阵，$p,q$ 为第一份边缘。采用重排
$$
       (\mathscr R P)_{ik,jl}=P_{ij,kl} .
$$
要求存在分解
$$
 \begin{split}
 P&=\sum_i X_i\otimes\bar X_i,\qquad
       L(P)=\sum_i\|X_i\|_1<\infty ,\\
 Q&=\sum_j Y_j\otimes\bar Y_j,\qquad
       L(Q)=\sum_j\|Y_j\|_1<\infty .
 \end{split}                                                        \tag{1}
$$
$L$ 指所用展开的费用，不取下确界。$X_i,Y_j$ 可以非自伴。写 $F(P,Q)=\|\sqrt P\sqrt Q\|_1$，则
$$
       \boxed{\quad
       F(P,Q)\ \ge\ \frac{F(p,q)^4}{4L(P)L(Q)} .
       \quad}                                                       \tag{2}
$$

先取有限维。由 (1) 知 $\mathscr R P\ge0$，其在单位矩阵向量上的值为 $|p\rangle\rangle$，相应二次型为一。所以
$$
                  \mathscr R P\ge |p\rangle\rangle\langle\langle p| .
$$
$Q$ 同理。令 $a=\sum_i(|X_i|+|X_i^*|)$，$b$ 由 $Y_j$ 同样给出。由极分解和平方不等式，$D+D^*\le |D|+|D^*|$。在 $D=X_i\otimes\bar X_i$ 上代入后求和，得 $P\le a\otimes\bar a$，$Q\le b\otimes\bar b$。可以在 $a,b$ 上先加任意小的正标量。

任取收缩 $Z$，令 $B=b^{-1/2}Za^{-1/2}$。则 $\sqrt Q(B\otimes\bar B)\sqrt P$ 是收缩。对迹范数用对偶，继而将两个正重排各分解为边缘向量的秩一项及正余项的各秩一项，便有
$$
 \begin{aligned}
 F(P,Q)
   &\ge \operatorname{Tr}PQ(B\otimes\bar B)\\
   &\ge |\operatorname{Tr}pqB|^2 .
 \end{aligned}
$$
第二行因两份秩一项相乘都给迹的绝对值平方，故只保留首项即可。这是[单份权的迹界 (2)](../intersect/factor.md#一对有限矩阵)中再放入一枚可调收缩。对 $Z$ 优化得
$$
 F(P,Q)\ge \|a^{-1/2}p q b^{-1/2}\|_1^2 .
$$
用 Schatten 准范数，有
$$
 F(p,q)^2\le\|pq\|_{1/2}
 \le (\operatorname{Tr}a)^{1/2}
       \|a^{-1/2}p q b^{-1/2}\|_1(\operatorname{Tr}b)^{1/2}.
$$
为说明第一步，把 $p,q$ 暂取严格正。将三线不等式用于 $p^z q^z$ 的各次外幂，$0\le\Re z\le1$。在 $\Re z=0$ 上有酉性，$\Re z=1$ 上外幂范数是 $p q$ 的相应前若干个奇异值的乘积，故 $s(\sqrt p\sqrt q)$ 对数弱主序于 $s(p q)^{1/2}$。对数后用指数函数的凸性即得。第二步对三个因子的外幂取范数乘积，再对奇异值用标量 Hölder 即可。撤掉全部小正标量，代入 $\operatorname{Tr}a=2L(P)$ 及 $\operatorname{Tr}b=2L(Q)$，即得 (2)。

(1) 还蕴含每个 $\|X_i\|_1\le1$。事实上 $\sum_i|\operatorname{Tr}ZX_i|^2=\operatorname{Tr}P(Z\otimes\bar Z)\le1$。若先在第二个更大的张量空间上取得 (1)，再在 $U$ 和 $\bar U$ 两边迹去同一部分，所得分解的费用不增。这两点容许分开处理大项的个数和小项的绝对和。对可分空间，在两边同时取递增的有限秩实角落再归一化，(1) 的费用至多乘上保留下来的质量的负二分之一次幂。角落趋于全空间，迹类连续性给出相同结论。

## 四个象限

四个象限以 $(+,+),(+,-),(-,+),(-,-)$ 标记，每个因子用两个交换的反射同一化为 $U$。对实密度矩阵 $P,Q$，假设各自不变于两次反射。对每个固定 $M>0$ 和尺度 $d\to\infty$，考虑实正权
$$
       e^{-Md}I\le h\le e^{Md}I,\qquad H=h^{\otimes4},
       \qquad P_h=\frac{\sqrt H P\sqrt H}{\operatorname{Tr}P H},
       \quad Q_h=\frac{H^{-1/2}QH^{-1/2}}{\operatorname{Tr}Q H^{-1}} .
$$
假设

* $F(P,Q)\ge e^{-Cd}$，$C$ 可以是任一固定常数；
* 对 $P_h,Q_h$ 两个反射方向分别有 (1)，四个费用均至多 $e^{o_M(d)}$，对上述 $h$ 一致。一次反射取一整个半面为 $U$ 的位置，两边的另外一份象限一同保留。

那么
$$
 \boxed{\qquad
     \inf_h \sqrt{\operatorname{Tr}P H\ \operatorname{Tr}Q H^{-1}}
                \le e^{o(d)} F(P,Q) .
        \qquad}                                                     \tag{3}
$$
此处可取一个固定且充分大的 $M$。左侧总不小于 $F(P,Q)$，由[无约束变分](face.md#只在角帽优化权)得到。以下证明另一方向。

先取有限维，在所列谱约束内极小化
$\Phi(h)=\log\operatorname{Tr}P H+\log\operatorname{Tr}Q H^{-1}$。
以 $p_h,q_h$ 记 $P_h,Q_h$ 在任一单象限上的边缘，由反射对称性选哪一个都相同。导数为
$$
    D\Phi(h)[v]=4\operatorname{Tr}
           \left[h^{-1/2}(p_h-q_h)h^{-1/2}v\right].
$$
在极小点上，括号内的矩阵与 $h$ 交换，且在上端本征空间上非正，在下端非负，其余谱上为零。第一点由任意正交共轭变分，后三点由端点处的单侧及内点处的双侧变分。故
$$
       \operatorname{Tr}(p_h-q_h)\log h
                      =-Md\|p_h-q_h\|_1 .
$$
另一方面 $s\mapsto\Phi(h^s)$ 凸，这是在 $h$ 的本征基中对非负指数和取对数。它在零点为零，在一点至少为 $2\log F(P,Q)$。在一点的导数给出
$$
           -4 Md\|p_h-q_h\|_1\ge -2 C d .
$$
取 $M>C+1$，得到 $F(p_h,q_h)\ge1-\|p_h-q_h\|_1/2\ge 3/4$。所以并不需要无界权的极小点存在。

现在对 $P_h,Q_h$ 用第一反射的 (2)。所得两份半面边缘再用第二反射的 (2)，需要的展开是原来第二反射的展开在两侧各迹去一个象限。因而
$$
           F(P_h,Q_h)\ge e^{-o_M(d)} F(p_h,q_h)^{16}
                               \ge e^{-o(d)} .
$$
最后用极分解，
$$
       F(P_h,Q_h)=
          \frac{F(P,Q)}
          {\sqrt{\operatorname{Tr}P H\ \operatorname{Tr}Q H^{-1}}} .
$$
这就证明了 (3)。

在可分空间，先对每个固定 $d$ 将单个象限截到同一递增实角落，再令角落穷竭。截断权在角落外取一，在整空间中仍符合原来的谱约束。因 $d$ 固定，各项迹与压缩后迹的误差对所有这类权一致趋零。一份 $P_h$ 在四方同时截断并归一，即为压缩后的 $P$ 先归一再施加截断权的结果，(1) 的费用估计因此一致保留。取截断充分大可将 $C$ 略增，极小点处的边缘比较仍适用。故 (3) 不需对无限维的有界可逆权作紧性假设。

同一证明中 $Cd$ 可以换成非负函数 $B(d)$，只须相应把权谱限制的 $Md$ 换成大于 $B(d)$ 的量，并保持两次分解费用的对数为 $o(d)$。
