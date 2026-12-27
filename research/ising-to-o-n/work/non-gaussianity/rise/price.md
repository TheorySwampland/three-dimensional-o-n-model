# 四分量的同窗双臂质量至多付直连一访

**研究推导，待复核。** 用[两条任意弱臂的矩](tandem.md#两个单位)的三维最近邻零场、四分量、偶周期磁化率端点及选态、W、共同纪录、严格向外幂和有效图。取 $s$ 级固定格盒 $D$，$g=g_s,b=b_s$，令 $F=\mathbf1_D/(s^3\sqrt g)$。$z$ 读当前图 $q$ 的实际磁腿。外腿 $U,P$ 皆任意非负，可以在看到 $q$ 后选择。记
$$
    L_E=T_E/(s^3 b),\quad
    A=\int L_D\,d\mu^q_{U,P},\qquad
    M=\tfrac12\langle z_U z_P\bar z_F^2\rangle_q.
$$
以 $\Pi$ 表从 $U,P$ 各往 $F$ 的两条共表普通桥，质量为 $M$，相应两份时间写作 $L^1,L^2$。

## 结论

有与两端及格距无关的常数，使
$$
 \boxed{\begin{aligned}
         M&\le C A,\\
         \int L_D^p\,d\mu^q_{U,P}
                +\int(L_D^1+L_D^2)^p d\Pi
                      &\le C_p A,\qquad 1\le p<\infty .
 \end{aligned}}                                                     \tag{1}
$$
特别地，给定一枚直连桥在 $D$ 内的实际时间切口，在该概率下看桥本身，整个 $D$ 的定标时间有任意固定阶矩的一致上界。该概率正是直连桥以 $L_D/A$ 加权（$A>0$ 时）。没有对单臂磁行或直连桥总质量作假设。下述证明中两臂相对于两份单臂磁质量之积允许小任意倍。

## 一枚共同负腿

写 $C$ 为平面荷表，窗名直接代表对应标签，格点 $i$ 用未定标实际磁腿。对 $E\subset D$ 置
$$
      M_E=\tfrac12 C(U+P-F-F_E),\qquad F_E=F\mathbf1_E .
$$
两端不同时，$M_E$ 是按等概率选择一条臂后，该臂终点在 $E$ 的质量。则
$$
    \boxed{\qquad
        M_E\lesssim
             \int L_E\,d\mu^q_{U,P}
                       + \int (L_E^1+L_E^2)d\Pi .
             \qquad}                                                \tag{2}
$$
取 $i\in D$。在 $U+P-i-F$ 与 $2F-2i$ 中冻结共同的 $-i$。从第二表的另一枚 $-i$ 出发，按[指定交换 (3)](../../xy-cft/endpoint/groups.md#只指定一枚时)，只有带走一枚第二表的 $+F$ 或换回第一表的 $-F$。因此
$$
 \begin{aligned}
     C(U+P-i-F)C(2F-2i)
       \ \lesssim\ &
        C(U+P+F-F-2i)C(F-i)\\
                &+C(U+P-2i)C(2F-i-F).
 \end{aligned}
$$
由[一处真点与可穿过的窗](../frame/chamber.md#结论)，$C(2F-2i)\gtrsim b$，$C(F-i),C(2F-i-F)\lesssim\sqrt g$，位置在盒缘也一致。下界只在 $F$ 中留一块有正距离的普通窗即可。

按实际配对拆开
$$
 C(U+P+F-F-2i)=
   2\int T_i V_{q'}(F,F)\,d\mu^q_{U,P}
                 +2\int (T_i^1+T_i^2)\,d\Pi ,
$$
其中 $q'$ 为直连桥的末图。确实正 $F$ 可以接负 $F$，或接 $i$ 点的两根腿之一。[指定普通配对](../larger/ordinary.md#背景与普通响应)使第一项至多为 $V_q(F,F)C(U+P-2i)\lesssim C(U+P-2i)$。合并，在 $E$ 按 $1/(s^3\sqrt g)$ 求和，得 (2)。

## 终点边缘的一致可积性

反设有一列 $M>0$ 且 $A/M\to0$。对 $E\subset D$ 记 $\delta=|E|/s^3$。按[同号树的分格](concentration.md#从浓度到高次时间消失)里保留一枚无树费的自由分量根，某个充分大奇数 $k$ 上
$$
           \int (L_E^1+L_E^2)^k\,d\Pi
                              \lesssim_k \delta(M+A) .
$$
该处末节写出直连桥，双臂在[同一分格](tandem.md#一层不能承载正量时间)中使用 $P_1$ 而非 $P_0$，固定的真点仍至多四枚，层折扣改为 $\min(1,L^3\delta)$ 一次即可。这个界在 (1) 之前成立。于是 (2) 和 Hölder 给
$$
                M_E/M\lesssim A/M+\delta^{1/k}.                     \tag{3}
$$

在[相对一访消失的判据](bulk.md#不需统一可积的前提)里，$\lambda_s$ 的积分为 $2 A/(\alpha M)\to0$。然而取该文的边缘密度 $m_s(i)$ 和 $E=\{m_s>L_0\}$，有 $\delta\le1/L_0$。按 (3) 选 $L_0$ 足够大，充分晚时 $M_E/M\le1/4$。故两枚终点同时在 $E^c$ 的归一质量至少为 $1/2$，与该判据 (2) 矛盾。得到 (1) 首行，次行由[两臂高矩 (1)](tandem.md#结论)立得。

### 对真正时间切口的推论

取 $A>0$，按 $L_D/A$ 读直连桥。此律给出整桥，而给出切口时可用原始时间在 $D$ 中均匀选取。对任意真点集 $E\subset D$，
$$
 \begin{aligned}
    &\Pr\{L_D>t\}\lesssim_p t^{-p},\qquad
           \mathbb E L_E\lesssim_k (|E|/s^3)^{1/k},\\
    &\mathbb E\left[L_D^{-1}\right]
                               \le V_q(U,P)/A .
 \end{aligned}
$$
其中 $p$ 可任意大，$k$ 是上节给定的大奇数。首行用 (1) 及[带体积的时间矩](concentration.md#从浓度到高次时间消失)，在桥测度下对 $L_E,L_D$ 取 $k,k/(k-1)$ 次 Hölder。次行直接取消密度。上界的 $V_q(U,P)/A$ 未知是否有界。因此目前可以一致估计在看到外端后指定的稀薄集上这条桥的**时间量**，还不能直接估计切口位置落在该集合的概率。
