# 用开关两端的后验均值控制额外报告的预测增益

**研究推导，待复核。** 在[额外读数](probe.md)的开关试验中，额外报告的后验不必保持格条件。给定实际历史后，按开关的两个值有序耦合原信号。把后验胜算中的配分函数分别用两端的支撑平面估计，只需控制每个端点自己所见的后验均值。在每一端用[共同历史后的稀有事件](../arrival/bracket.md)处理许多窗口同向偏移的情形。

## 一份端点估计

设 $\mathcal Y$ 为此前的历史，$H\in\{0,1\}$，振幅 $q$ 为有限维有界实向量，$(H,q)$ 在给定 $\mathcal Y$ 后正关联。给定实权 $w_{ij}$，取
$$
             A_i=\sum_j w_{ij}q_j,\qquad
             \overline A_i=\sum_j |w_{ij}|q_j,\qquad
             S=\sum_i\overline A_i,\qquad
             V=\sqrt t\,A+G ,
$$
其中 $G$ 是独立标准高斯。写 $p=\mathbb E[H\mid\mathcal Y]$，
$$
          f(v)=\Pr(H=1\mid\mathcal Y,V=v),\qquad
          m_b(v)=\mathbb E[A\mid\mathcal Y,H=b,V=v].
$$
用加上高斯密度所得的版本。给定 $\mathcal Y$ 取 $q^+,q^-$ 分别服从在 $H=1,0$ 上的条件律，且 $q^+\ge q^-$。此有序耦合存在，因为对每个递增函数 $g$ 有 $\operatorname{Cov}(g(q),H\mid\mathcal Y)\ge0$，故两份条件律按随机序排列，见[有序耦合](../reconnect/ordered.md#一次选择)。以下只在 $0<p<1$ 时需要耦合。用同一 $G$ 产生 $v^\pm=\sqrt t\,A^\pm+G$。有
$$
 \boxed{\quad
 \begin{aligned}
    \mathbb E[(f(V)-p)^2\mid\mathcal Y]
       &\le t p(1-p)\,
        \mathbb E\left[\sum_i(\overline A_i^+-\overline A_i^-)
          |m_{1,i}(v^+)-m_{0,i}(v^-)|\ \middle|\ \mathcal Y\right].
 \end{aligned}
             \quad}                                                \tag{1}
$$
事实上令 $L_b(v)=\mathbb E[\exp(\sqrt t\,v\cdot A-t|A|^2/2)\mid\mathcal Y,H=b]$。函数 $\log L_b$ 凸，梯度为 $\sqrt t\,m_b$，$\log(f/(1-f))$ 等于先验对数胜算加 $\log L_1-\log L_0$。把 $\log L_1$ 的增量用终点梯度上界，把 $\log L_0$ 的增量用起点梯度下界，有
$$
 \log\frac{f(v^+)}{1-f(v^+)}-\log\frac{f(v^-)}{1-f(v^-)}
       \le t(A^+-A^-)\cdot(m_1(v^+)-m_0(v^-)).
$$
逆变换递增且为一阶 Lipschitz，另有 $|A_i^+-A_i^-|\le\overline A_i^+-\overline A_i^-$。取条件期望，使用
$$
  \operatorname{Var}(f(V)\mid\mathcal Y)
     =\operatorname{Cov}(H,f(V)\mid\mathcal Y)
     =p(1-p)\mathbb E[f(v^+)-f(v^-)\mid\mathcal Y]
$$
即得 (1)。每一个端点 $m_b$ 都只用与自己匹配的样本计算。所有右端若用只含条件边缘的上界替代，可逐个历史证明，无须选出依赖历史的耦合核。

设 $u>0$，$J\ge1$，对真实 $V,H$ 记
$$
    E=\left\{\#\{i:|m_{H,i}(V)|>u\}>J\right\},\qquad
    B_*=\|\max_i(|A_i|+|\overline A_i|)\|_4.
$$
则
$$
 \boxed{\quad
   \mathbb E(f(V)-p)^2
       \le 2tu\,\mathbb E\operatorname{Cov}(H,S\mid\mathcal Y)
                + C t B_*^2\big(J+M\sqrt{\Pr(E)}\big),
       \qquad M=\#\{i\}.
          \quad}                                                   \tag{2}
$$
确实两端均不在 $E$ 时，至多 $2J$ 枚的均值差可能大于 $2u$。其余项取出 $2u$，利用
$$
   p(1-p)\,\mathbb E[S^+-S^-\mid\mathcal Y]
                 =\operatorname{Cov}(H,S\mid\mathcal Y).
$$
对例外坐标直接用两端的四个最大值之和的平方。乘 $p(1-p)$ 后，此平方的二阶矩至多 $C B_*^4$，因为可逐端使用 $p(1-p)\le\Pr(H=b\mid\mathcal Y)$ 并对条件均值用 Jensen。至少一端在 $E$ 时把 $2J$ 换成 $M$，同样加权后用 Cauchy 即得 (2)。

## 一面窗口的应用

用[开关试验](../cascade/switch.md#两个相反方向的开关)中 $N=3,4$ 的 $\beta_*$ 零场态 $\mu$、带开关律 $\nu$、$H=P$ 或 $Q$，及[未来窗口](../reconnect/array.md#平面与结论)。设 $n=h^{-1}$，$0<\delta<1/20$ 固定，
$$
      X=hR,\qquad r=Xn^{-\delta},\qquad
      B=b_R n^{(1+\delta)\rho},\qquad M\le C n^2.
$$
取 $A_i=q_{p_i}/B$，权 $p_i$ 允许带号，总绝对权至多一，高度至多 $C(1\vee r)^{-3}$，支在中心半径 $c' r$ 内。所有中心在同一未来坐标面上，彼此至少相隔 $c X$，位于测量盒的固定加厚中。$\mathcal Y$ 是距该面至少 $X$ 的实际历史，磁窗已在过去。以下用 $a>0$ 足够小且 $a<10^{-6}\delta$，
$$
                  0\le t\le n^{-1+a}.
$$
在此设定下，
$$
 \boxed{\qquad
        \mathbb E_\nu(f(V)-p)^2
                    \le C n^{-2a}.
          \qquad}                                                  \tag{3}
$$
这里的 $a$ 只用作增益参数。当额外剂量指数更小时，仍可使用 (3) 中原有的 $a$。

具体取 $u=4n^{-3a}$、$J=n^{1/2}$。下文证明对任意固定 $D$，
$$
               \nu(E)\le C_D n^{-D}.                               \tag{4}
$$
由[开关初值 (1)](../cascade/switch.md#两个相反方向的开关)和实际后验正关联，
$$
     \mathbb E_\nu\operatorname{Cov}(H,S\mid\mathcal Y)
          \le\operatorname{Cov}_\nu(H,S)
          \lesssim n^2 b_R/B
          \le C n^{1-\delta}.
$$
第一步也可直接对报告积分，两个预测鞅沿每个噪声的系数均非负。由[单窗矩](../reconnect/array.md#窗口总量)及有限个窗口的并界，$B_*\le C_a n^a$。代入 (2) 即得 (3)，第一项事实上至多 $C n^{-\delta-2a}$。

### 稀疏子表的选择

若 $X<n^{\delta/2}$，则 $b_R R^\rho\gtrsim1$ 给 $B\gtrsim n^{\delta\rho/2}$，故每个坐标本身的模都小于 $u$，不再需要下述证明。现令 $X\ge n^{\delta/2}$。以第一坐标为法向，取距中心面 $X$ 的整面为原点面，$\mathcal P$ 是此面及以前的全部真自旋。坐标记作 $(x,y,z)$。如 $X$ 不是整数，可向下取整并把下面的 $X$ 置换为此距离，所有倍率常数不变。给定 $\mathcal P$ 以后，未来读数的条件律仍为零场的条件律，$\mathcal Y$ 及 $H$ 不再提供其它信息。

令 $K=\lceil n^{60a}\rceil$，取 $b$ 为 $y$ 或 $z$。考虑大小为 $K$ 的子表 $I$，其中任意两点的 $b$ 坐标差均与 $0,\pm 2X$ 相隔至少 $X$。如果 $E$ 发生，则在同一符号、同一个 $b$ 方向上有一份这样的子表，且
$$
               \left|K^{-1}\sum_{i\in I}m_{H,i}(V)\right|>u .       \tag{5}
$$
确实取一半以上同号的异常位置。用边长 $X$ 的方格，每格至多有固定多个中心，所以在两条切向坐标中至少有一条占据 $c_0 n^{1/4}$ 个区间。每次留下一个区间和其中一枚中心，删去与所选区间距离至多 $4X$ 的其余区间，直到得到 $K$ 枚即可。所有候选子表总数至多 $(C n^2)^K$。

### 给定早期报告以后的初始尾界

用 $L=n^a$ 截幅，$U_i=\max(-L,\min(A_i,L))$。对任一候选 $I$，定义
$$
                 F_I=\left\{\left|K^{-1}\sum_{i\in I}U_i\right|
                                              >2n^{-3a}\right\}.
$$
则除 $\nu$ 概率为 $O_D(n^{-D})$ 的历史外，同时有
$$
         \Pr(F_I\mid\mathcal Y,H)\le \exp(-n^{50a})
                  \qquad\text{对所有候选 }I.                         \tag{6}
$$

证明时在每个方向 $b$ 上单独将 $U_i$ 作平移平均。取偶数 $d\asymp 1\vee r$ 且 $d\ge 4(1\vee r)$，令 $l=\lfloor n^{\delta/4}\rfloor$。取支在 $[-l,l]$ 中、总量一、总绝对量有界、高度至多 $C/l$、保持原点处低于 $k$ 次多项式的一维平均 $\psi_l$，见[消矩平均](overlap.md#确定方向)。$k$ 是稍后选的固定大整数。置
$$
       W_i=\sum_j\psi_l(j)\tau_{jd e_b} U_i,\qquad
                             T_i=U_i-W_i.
$$
因为 $d/X\lesssim n^{-\delta/2}$，这些平移只用比空带小的距离。对未平移的 $A_i$，由[正关联线性和 (2)](distant.md#未投影的加权和)及轴值上界，有 $\|A_i\|_{p,\mu}\le Cp$，故 $|\mu U_i|\le Ce^{-cL}$。同样对 $W_i$ 的 Lipschitz 包络用该页 (2)，有
$$
            \|W_i-\mu U_i\|_{p,\mu}\le C_k p\,l^{-1/2}.
$$
具体地，平移间协方差的绝对权上界为 $C(1+|j-j'|)^{-2\rho}$，两个编号相同处用归一单窗二阶矩。取 $p=\lceil n^{70a}\rceil$，对 $i$ 和两个方向取并，再用先验相对零场的有界二阶密度，即得
$$
             \Pr\left(\max_{i,b}|W_i|>n^{-3a}\right)
                                      \le \exp(-c n^{70a}).
$$
故给定 $\mathcal Y,H$ 后上式事件的条件概率超过 $\exp(-n^{55a})$ 的情形可一并排除。

对任意非空的 $J'\subset I$，整面反射及[分离插入的消矩](highpass.md#对分离的插入同时消矩)给
$$
 \left\|\mathbb E_\mu\left[\prod_{i\in J'} T_i\ \middle|\ \mathcal P
                   \right]\right\|_{2,\mu}
        \le\left[C_k L (dl/X)^k\right]^{|J'|}.                     \tag{7}
$$
确实左端平方是这些插入与其 $x$ 镜像的乘积期望。沿 $x+b$ 面对角法向，全部投影为 $b_i\pm X$，彼此至少隔 $X$。平移只沿 $e_b$，步长为偶数，分到法向及面内 $e_b-e_1$ 方向的整步数均受 $Cdl$ 控制。给每一枚保留前后各 $c X$ 的空带，作 $k$ 阶消矩。每枚的常数只依赖 $k$ 及固定几何，故可取 $|J'|$ 增长。

由于 $\mathcal Y,H$ 使用过去的信号和独立噪声，条件 Jensen 和开关先验的有界二阶密度将 (7) 右侧乘常数后给出
$$
            \mathbb E_\nu\left|\mathbb E_\nu
                \left[\prod_{i\in J'}T_i\ \middle|\ \mathcal Y,H\right]
                           \right|
$$
的上界。对两个方向及全部**互异的子集** $J'$ 求和，每种大小 $j$ 只需计至多 $2(Cn^2)^j$ 项。由于 $dl/X\lesssim n^{-\delta/4}$，取 $k$ 依赖 $D,\delta$ 足够大，非空集的总和在除 $O_D(n^{-D})$ 概率以外至多一。这里没有先对 $I$ 枚举再对 $J'$ 求和。

现在每一份 $I$ 都有
$$
       \mathbb E_\nu\left[\exp\left(s\sum_{i\in I}T_i\right)
                  \ \middle|\ \mathcal Y,H\right]
                       \le 2\exp(C_k K s^2 L^2),
                   \qquad |s|\le c_k/L.
$$
逐项用 $e^{sT_i}\le e^{C_k s^2L^2}(1+sT_i)$，括号非负，展开括号后恰好只读互异子集。取 $s=\pm c'_k n^{-3a}/L^2$，两尾概率之和至多 $4\exp(-c''_k n^{52a})$。加上 $W_i$ 的例外即得 (6)。

### 从初始尾界到两个端点

把 $(\mathcal Y,H)$ 合起来看作原有历史，所有逐点振幅倾斜的正关联仍成立。对这份初始律及额外报告 $V$ 使用[稀有事件的传递](../arrival/bracket.md)，取该文的 $\beta=50a$。因候选数至多 $(Cn^2)^K\le \exp(n^{61a})$ 且 $61a=1.22\beta$，(6) 达到所需门槛。所需正总量 $S$ 的任意固定阶矩范数是 $O(n)$，直接用[正权线性和](distant.md#未投影的加权和)及先验换律。两中心的绝对权核在距离为 $J_0 X$ 时至多 $C(1+J_0)^{-2\rho}$，有界距离处仍用单窗二阶矩，故各行之和一致有界。于是除概率 $O_D(n^{-D})$ 外，每份 $F_I$ 的条件概率在额外报告后都小于 $n^{-10}$。

最后一次性撤去截幅。由各个 $A_i$ 在先验的指数尾及条件 Jensen，除概率 $O_D(n^{-D})$ 外，
$$
          \mathbb E_\nu[\max_i|A_i-U_i|\mid\mathcal Y,H,V]\le n^{-10}.
$$
此时各份 $I$ 的后验均值平均模至多 $2n^{-3a}+L n^{-10}+n^{-10}$，与 (5) 矛盾。至此得到 (4)。以上推导没有把 $V$ 当成保格条件的逐点报告，也没有在给定 $V$ 以后对振幅作有序耦合。
