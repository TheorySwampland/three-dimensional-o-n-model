# 给定无限线以后的电荷代价

三维最近邻模型，$2\le N<\infty$，$\beta=e^s$。令 $R$ 为平移遍历的配对图，只含双向无限路径，律 $\lambda$ 满足[点记录矩条件](../ordering/equilibrium.md)。允许空图。给定 $R$ 后用 $u_x=n_x(R)$ 的[随机维数自旋](pressure.md)。本页允许任意这样的环境，不要求按平衡图删线。下文为研究证明，待复核。

## 盒边界与变分式

在立方体 $D$ 内用单个平面的[时间偏移](../ordering/velocity.md) $a$，在所有向外边上放固定外自旋，活动平面分量为 $(1,0)$，其余各坐标为一。这里允许外向量模大于一，它只是实现一组边界场腿的方便约定。偏移也用于竖直向外边，时间仍取第一格轴。记配分为 $Z_D^a(u)$。零偏移时其对数与自由盒相差 $O_\beta(|\partial D|)$。则几乎处处及于 $L^1$ 有
$$
  \mathcal P_\lambda(a)=\lim_{D\uparrow\mathbb Z^3}
                                |D|^{-1}\log Z_D^a(u)
     =\max_{\omega}\big\{
                  \mathcal F_s(\mu)-\mathcal F_s(\lambda)
                         +|a| J(B)\big\}.                            \tag{1}
$$
取居中立方体。$\omega$ 是平移不变联合律 $(R,B)$，第一边缘固定为 $\lambda$，$B$ 可含有限环和无限路径，要求同一矩条件。$\mu$ 为均匀交错编号的并图。$J$ 是[无限路径的轴向速度绝对值密度](../ordering/velocity.md#速度变分式)。因此右端只奖励**蓝图自己的**速度。不论 $R$ 本身如何行进，它的有向流都不记入该项。

令
$$
 \begin{aligned}
    G_\lambda(a)&=\mathcal P_\lambda(a)-\mathcal P_\lambda(0),\\
    I(\lambda)&=p(s)-\mathcal F_s(\lambda)-\mathcal P_\lambda(0)
                        =\min_{\omega}\mathcal D_s(\mu)\ \ge0 .
 \end{aligned}
$$
$G_\lambda$ 非负、凸、偶。尤其 $G_\lambda$ 只取决于环境访问表的律，而 $I(\lambda)$ 还使用路径的熵。在 $a\ge0$ 有
$$
     \boxed{\quad
             G_\lambda(a)=\max_\omega\big\{a J(B)
                              -\mathcal D_s(\mu)+I(\lambda)\big\}.
        \quad}                                                       \tag{2}
$$

## 证明

用[复坐标展开](../ordering/palette.md#两套坐标与平衡熵)于蓝图，活动平面上两个指标为正反向，余轴各一实标签。内边权为通常的阶乘与 $\beta$ 的幂，点分母为 $D_{N+2u_x}(b_x)$，$b_x=n_x(B)$。时间方向的净流另乘 $e^{a}$ 的相应幂。跨界半边在盒内照常配对，外端不需配对，活动标签各有 $1/\sqrt2$ 的附加因子，实标签附加因子为一。所有项非负，故 $Z_D^a(u)>0$。

先固定一份环境，使其周期延拓再在盒内均匀平移的经验局部律趋于 $\lambda$，环境点矩的空间平均也收敛。这里只需在跨缝处允许点记录不相容，局部极限几乎必然相容。以 $\widehat B$ 表示含标签的蓝图。[逐表变分](../ordering/quenched.md#逐表变分式)的上界原样给出
$$
  \limsup_D |D|^{-1}\log Z_D^a(u)
   \le \sup \left\{h(\widehat B\mid R)+
       \mathbb E\left[s b_0-\log D_{N+2u_0}(b_0)
                   -\sum_{j=1}^3\log(k^B_{\{0,\mathbf e_j\}}!)
                   +a j_0\right]\right\}.
                                                                    \tag{3}
$$
$j_0$ 为蓝图从原点到第一正邻的有向副本数之差。具体地，给定表取最优蓝图，在盒面保留每条向外边的标记。蓝点字母含半边方向或颜色，熵上界只多 $C_N b_x$。阶乘按两端均分，跨界时仅留盒内的一半作上界。由空图下界，仍有蓝点矩 $b_0\log(2+b_0)$ 的一致期望界。均匀根落在边层的概率趋零，一阶矩一致可积，故边层的线性读数可忽略。条件熵及负局部项的上半连续性见[小盒条件相对熵](../ordering/moment.md#上极限及紧性)。这也给出 (3) 右边的达到性。

反向，对任一容许的平稳联合律给定全环境抽取 $\widehat B$，截在盒内，向外半边直接作边界场腿。其条件熵按[字典序的证明](../ordering/quenched.md#逐表变分式)至少是各点给定全部环境及过去蓝字母的条件信息的条件均值之和。此处没有改接损失。边界对数权的额外费用至多是可积函数平移的边层和，几乎必然为 $o(|D|)$。故下极限至少为 (3) 的每一试验值，用一份极大律即可。取模后的自旋积分上界及空图下界还给 $L^1$ 收敛。

给定无色蓝图后，有限环独立均匀赋标签，无限线朝偏移有利方向定向，同速零时任选平稳定向。与[速度式 (3)](../ordering/velocity.md#一把速度写成局部量)相同，条件熵增量至多为 $(\log N)c(B)$，且这一上界与流量上界同时达到。最后以[均匀交错](../ordering/equilibrium.md#涂色与忘色)合并。虽然蓝图可含无限线，红图没有有限环，所以盒内颜色可凭出盒半边颜色恢复，合并后有限环也都来自蓝图。给定红图的蓝图条件熵率与点、边权的和就是 $\mathcal F_s(\mu)-\mathcal F_s(\lambda)$，得 (1)。

## 取速度极大律中的全部无限线

设 $a>0$，$\nu$ 为[原体化学势 (1)](../ordering/velocity.md#速度变分式)的任一平移遍历极大律，$\lambda$ 为其中全部无限路径保序压紧后的律。记 $J_*=J(\nu)$。那么
$$
 \boxed{\begin{aligned}
     I(\lambda)&=\mathcal D_s(\nu)=a J_*-g_s(a),\\
     0\le G_\lambda(b)&\le
              g_s(b)-g_s(a)-(b-a)J_* \qquad(b\ge0),\\
     G_\lambda(b)&=0\qquad (|b|\le a).
 \end{aligned}}                                                       \tag{4}
$$
固定这张环境，蓝图不只在零偏移有零流量，还能抵抗一整段真正的非零偏移。$N=2$ 也成立。

事实上按有限与无限拆开 $\nu$ 后再均匀交错，速度不变，熵率不减。由极大性，亏损仍为 $\mathcal D_s(\nu)$。这给 $I(\lambda)\le\mathcal D_s(\nu)$。而任一补全的并图都满足 $J(\mu)=J_*+J(B)$，故
$$
             \mathcal D_s(\mu)\ge a J_*+a J(B)-g_s(a).
$$
这同时给相反方向和 $G_\lambda(a)=0$。用 $b$ 替换上式中的 $a$ 再用 (2)，即得第二行。最末行由偶性和凸性。

例如在有序点 $N\ge3$，取 $a$ 趋零的这类极大律，[速度响应 (1)–(2)](../ordering/einstein.md#结论)给出红图局部律趋于零场平衡图的全部无限线，且
$$
      I(\lambda)\sim \rho a^2/2,\qquad
      \limsup_{a\downarrow0} G_\lambda(t a)/a^2
                                  \le \rho(t-1)_+^2/2\quad(t\ge0).
$$
红色环境在这里随 $a$ 变化。若[直接固定零场删线环境](stiffness.md)，即使删去全部无限路径，任意非零偏移仍有严格正增压。
