# 两份报告拼接时的有号余量

**条件推导，待复核。** 保留[有噪格胞](noisy.md)的共形基场、有限径向谱带、选表及尺度。将只给定字典序过去换成给定中心两侧的全部报告，真实输入按[两份样本的一道切口](../screen/splice.md)拼接。这样在内部点四周都有报告。这里比较的是**两份场律**，长距离误差只要求按一份 $Q$ 和一份 $P$ 拼成的真实输入作截断的一阶估计。保留了单环收缩需要的额外输入，尚未证明临界模型满足这些条件。

## 两种配对的密度

先取任意两个相互等价的报告律 $P,Q$，置 $L=\log(dQ/dP)$。取 $Y,Y'$ 两表，写
$$
       \alpha=Q\otimes P,\qquad
       \beta=P\otimes Q,\qquad \gamma=P\otimes P,\qquad
       D=L(Y)-L(Y').
$$
对可测实函数 $C=C(Y,Y')$，记
$$
       r=\mathbb E_\alpha[1\wedge|D-C|],\qquad
       b^2=\mathbb E_\alpha C^2+\mathbb E_\gamma C^2 .
$$
任意有界测试 $F$ 满足
$$
 \boxed{\quad
  \left|\mathbb E_Q F-\mathbb E_P F
        -\tfrac12\mathbb E_\gamma[(F(Y)-F(Y')) C]\right|
                              \le C_0\|F\|_\infty(r+b^2).
   \quad}                                                          \tag{1}
$$
不要求 $C$ 反对称。事实上 $(d\alpha-d\beta)/(d\alpha+d\beta)=\tanh(D/2)$。两表互换时这函数和 $F(Y)-F(Y')$ 都反号，故
$$
          \mathbb E_Q F-\mathbb E_P F
                =\mathbb E_\alpha[(F(Y)-F(Y'))\tanh(D/2)].
$$
由有界性和 Lipschitz 性及 $|\tanh(c/2)-c/2|\le C_0 c^2$，可按 (1) 的误差把 $\tanh(D/2)$ 换成 $C/2$。用 $H^2(\mu,\nu)=\int(\sqrt{d\mu}-\sqrt{d\nu})^2$，
$$
       H^2(\alpha,\gamma)=H^2(Q,P)
        \le H^2(\alpha,\beta)
        \le2\mathbb E_\alpha\tanh^2(D/2)
        \le C_0(r+b^2).
$$
倒数第二步用 $(\sqrt a-\sqrt b)^2\le(a-b)^2/(a+b)$ 及交换对称。再对 $\int |C|\,|d\alpha-d\gamma|$ 拆开平方差用 Cauchy，代价至多 $\sqrt2 b H(\alpha,\gamma)$。这给 (1)。特别地，在罕见拼接数据上长程似然可以很大。

## 从一个坐标到局部变量

把整表按任意次序从 $Y'$ 换成 $Y$。记 $V_i^-,V_i^+$ 为更换第 $i$ 格的前后拼接表，只在该格不同。对邻域 $D_i$ 取包含 $i$ 的全部局部索引。记 $L_i=\log(dQ_{D_i}/dP_{D_i})$，令
$$
          C_i=L_i(V_i^+|_{D_i})-L_i(V_i^-|_{D_i}),
                \qquad C=\sum_i C_i .
$$
对 $D_i$ 以外没有要求。因为对数联合密度在单格换值时等于条件对数密度的改变量，$L_i$ 只需用到给定 $D_i\setminus\{i\}$ 后的本站条件密度。记 $\partial_i L(V)=L(V_i^+)-L(V_i^-)$ 为换值差。则
$$
    r\le\sum_i\mathbb E_\alpha[1\wedge|\partial_i L(V)-C_i|],
    \qquad
    \tfrac12\mathbb E_\gamma[(F(Y)-F(Y')) C]
                                =\sum_i\operatorname{Cov}_P(F,U_i),
                                                                    \tag{2}
$$
其中
$$
        U_i(Y)=\tfrac12\int [C_i(Y,y')-C_i(y',Y)]\,dP(y').
$$
$U_i$ 中心化，只读 $Y|_{D_i}$，且 $\|U_i\|_{L^p(P)}\le\|C_i\|_{L^p(\gamma)}$。这是一次积分和交换变量的结果。

对于高斯加性噪声，固定 $V_i(s)$ 为本站在 $Y'_i,Y_i$ 间的直线插值，其余坐标不变。以 $m_{i,S}^Q$ 记按 $Q$ 模型、给定 $S$ 上的报告预测本站真实信号，$S$ 包含 $i$。对全部索引 $I$，精确有
$$
   \partial_iL(V)-C_i =
     \int_0^1 (Y_i-Y'_i)\cdot
       \big[m_{i,I}^Q-m_{i,D_i}^Q-m_{i,I}^P+m_{i,D_i}^P\big](V_i(s))\,ds .
                                                                    \tag{3}
$$
这是高斯对数密度梯度之差，原始的 $-V_i(s)$ 项相消。对 (2) 的首式可在积分以后作截断，不必另控任意插值的高矩。若不希望用插值，直接用单格条件密度在两个实际端值的差即可。

## 一次缩放的替代条件

在[格胞证明](noisy.md#两项定量输入)中，仍取给出的 $M,\epsilon,L,k,\eta,p$ 及全部尺度关系。$P,Q$ 在本段表示这两份场律所生的整表报告律。$D_i$ 取距本站不超过 $M$ 的全部格。字典序只规定拼接，不裁掉 $D_i$ 后方或前方。假定
$$
 \begin{aligned}
       \sup_i\big(\|C_i\|_{L^p(\gamma)}+
                      \|C_i\|_{L^2(\alpha)}\big)
                               &\le C_* d\,\epsilon^{-\eta/4},\\
       \sum_i\mathbb E_\alpha[1\wedge|\partial_i L(V)-C_i|]&=o(d).
 \end{aligned}                                                       \tag{4}
$$
第一条只在短表和局部规则上使用，第二条允许取旋转平移平均。则同样得到[固定表的全部一步余量 (1)](noisy.md)。

确实 $b^2\le C n^2d^2\epsilon^{-\eta/2}=o(d)$。将 (1)–(2) 用于去噪后的有界余弦，即得[格胞式 (5)](noisy.md#再生与噪声)，把那里的 $C_i$ 换成 $U_i$。在基场上内部同时旋转 $Y$、$Y'$，报告律及两种对数密度均不变，所以 $U_i$ 内部不变。内部位置的 $U_i$ 是格点平移相同的规则，整张表转动后相应旋转。局部支撑与 $L^p$ 界由 (2)、(4) 给出。故[撤去局部噪声](noisy.md#先撤去局部噪声)时的一阶项仍由 $N$ 消去，位置平均后的低谱项也仍由 $R_F$ 消去。其余估计与该页相同。

(4) 允许直接比较两模型的预测差尾。仅有 $P$ 下的一条匹配报告的估计不够，因为拼接过的输入可能在界面处不典型。它和[真实前史条件](noisy.md#两项定量输入)各自构成独立的充分条件。
