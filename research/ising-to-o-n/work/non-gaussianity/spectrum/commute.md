# 二荷的二次交换不需要向内复返

**研究稿，待复核。** 取[二荷质量谱 (1)](charge.md)的合格半径、磁高斯假设及两种荷全部分离词的共同极限。使用[二荷的最高磁 Wick 系数](../../embedding/association/harmonic-top.md)的 $G,K,R,C,D,L_x,J_x,A_y,d$。下文去掉该文最后额外要求的向内复返。

## 对选列的要求

原稿先取全整数荷同时正规子列。这里说明仅保留 $|q|\le2$ 时所需的输入，特别是没有为向内复返或更高整数荷另选子列。

* [只用一荷和二荷取得分离核](charge.md#只用一荷和二荷取得分离核)已给出这些标签全部固定分离构形上的实解析极限、反射空间与平移谱、分别径向三点。对任意长的词只需[任意多枚二荷的行和界 (1)–(2)](../../embedding/association/harmonic-row.md)，其格点前提恰为二荷合格，允许 $0<\lambda<1/2$。包括时间间距至少 $t$ 的对数行和以及一般最小距离 $t$ 的幂界。反射词与其共轭拼接时所有位置分离，没有将同一位置的荷相加。
* 于是[联合局域理论](../../embedding/association/harmonic-complete.md)的证明适用。其实点词截断仅用上述行和，双指数小的截断余项给全部有序词的复时间界。转角部分用 $\rho=3/2+\lambda<2$ 和固定词的分离解析性，联合重构所用的线性增长来自相同行和的一般分离版本。分离聚簇仍由[近处反射范数](../../continuity/prediction.md)逐词取得。这里用该文 (3) 取代只在词两端插入高荷时的增长估计。
* [有限磁 Wick 阶数](../../embedding/association/harmonic-chaos.md)只用固定标签反射上界、磁二点的 $\gamma=\rho<3$ 界及普通腿抽取，后者不更动固定标签。故两类标签已经足够。[非负 Wick 系数](../../embedding/association/harmonic-positive.md)中同号小窗所用的反射上下界和多点上界均为[分离解析图](../../embedding/association/harmonic-array.md)的 $M=2$ 情形。由此[磁 Fock 分解](../../embedding/association/harmonic-fock.md)及最高磁项证明中的右词都可在这个联合空间取。其中 $d(r)$ 谱缓增所用的分离幂界也由同一行和给出。

## 最高项

有
$$
                  \boxed{\qquad d(r)=1\quad(r>0).\qquad}           \tag{1}
$$
因此二荷向量的两磁粒子分量全部落在纯磁空间，其二点正是[质量谱 (2)](charge.md#谱中必有的部分)右侧给出的连续成分。未排除零磁和一磁粒子分量。

证明只需给一个与距离无关的 $d$ 上界。取 $r=|x-y|>0$，以 $a,b$ 表示两组非负普通磁窗，所有窗彼此及与 $x,y$ 分离，分别放正、负磁腿，合成线性源 $F$。写 $G=G(r), K=K(r)$。有
$$
 \begin{aligned}
  G\left[K+t^2 C(a,b)+t^4 d(r)J_y(a)J_x(b)\right]
    &\le K\left[G+t^2 L_x(b)L_y(a)\right]\\
    &\quad+t A_x(y;b)
              \left[t A_y(x;a)+t^3 L_x(b)J_y(a)\right]\quad(t\ge0).
 \end{aligned}                                                       \tag{2}
$$

确实在格点取 $P=x-y$，$B$ 为平衡普通荷表，按[差方向交换 (5) 第一式](../../embedding/association/harmonic-hidden.md#普通端移动与背景配对)，
$$
 c(2P+B)G_{\rm lat}(x-y)
       \le K_{\rm lat}(x-y)c(P+B)
                   +\sum_{v\in B_-} c(2x-y-v)c(x-2y+B+v) .
$$
这一步是有限图上的配对式，不用所引页后面的三点消失假设。每一项的定标完全一致，若 $B$ 含 $p$ 对普通腿，则总单位都是 $b(R)^2g(R)^{p+1}$，此处 $b(R)=\sqrt{K_{\rm lat}(Re_1)}$。对分离点先取极限，再用源窗逐点积分。相同符号的窗变量可重复积分，碰撞集为零测，积分与整级数界见[同号小窗 (2)](../../embedding/association/harmonic-positive.md#允许同号小窗内任意重合)。乘上指数展开系数求和，末项中指定的一根负磁腿贡献 $t A_x(y;b)$。所有三项各只含一份其余普通源的生成函数，同除以正的磁高斯生成函数。

第一项和主项由[最高项 (1)](../../embedding/association/harmonic-top.md#结论)和普通磁 Wick 公式计算。末项的其余生成函数是
$$
             \langle Z(x)\bar U(y):e^{t F}:\rangle
                        = t A_y(x;a)+t^3 L_x(b)J_y(a),
$$
这是[只增加一枚标签的比](../../embedding/association/harmonic-top.md#两个只增加一枚标签的比)中的原式。于是得到 (2)。不需要将逐项不等式乘带符号的 Wick 扣项，只在合并全部实正源以后作一次共同除法。

令 $t\to\infty$，约去 $J_y(a)>0$，得
$$
                   G\,d(r)\,J_x(b)\le A_x(y;b)L_x(b).
$$
取单位负磁窗趋于一点 $v$，$|v-x|=r$、$v\ne y$。由[分别径向与连续对角](../../embedding/association/harmonic-radial.md)，$A_x(y;b)\to J(r,r)>0$，$L_x(b)\to G$，$J_x(b)\to J(r,r)/2$。所以 $1\le d(r)\le2$ 对全部 $r$ 成立。

由[二粒子分量 (6)](../../embedding/association/harmonic-top.md#分离两枚磁粒子)，$d$ 是正谱的时间 Laplace 变换，且该谱在闭前锥上洛伦兹不变。刚得的上界使谱总质量有限。有限的推进不变正测度只能支在原点，因为任一 $E+p_j>0$ 的二进档在适当重复推进下给两两不交的等质量档，对 $E-p_j$ 同理。故那里出现的重数向量只有真空方向，由其真空配对为一得 (1)。全程未选任何更小半径。

## 联合词的连通磁腿数

由 (1) 及[同号对易和二次交换](../../embedding/association/harmonic-commutator.md)，对一枚二荷或其共轭 $U_j$ 和任意两磁槽 $X,Y$，
$$
           [X,[Y,U_j]]
                  =\langle\Omega,[X,[Y,U_j]]\Omega\rangle\,1 .
                                                                    \tag{3}
$$
该页的向内复返只用来取得 (1)。在上述联合词中，设 $P=U_1\cdots U_k$，$\Phi_1,\ldots,\Phi_l$ 为任意普通磁槽。则分离欧氏点上有
$$
 \boxed{\qquad
       \operatorname{cum}(U_1,\ldots,U_k,\Phi_1,\ldots,\Phi_l)=0
                           \qquad(k\ge2,\ l>k).
       \qquad}                                                       \tag{4}
$$
这是连通读数的结论。对普通磁腿的 Wick 排序，则在 $l=2k$ 时有
$$
   \left\langle P :\Phi_1\cdots\Phi_{2k}:\right\rangle
     =\sum_{\substack{(I_1,\dots,I_k)\ {\rm 分割}\\ |I_j|=2}}
                    \prod_{j=1}^k
        \left\langle U_j\prod_{i\in I_j}\Phi_i\right\rangle .          \tag{5}
$$
分割的块按二荷标签编号，荷不平衡的项自动为零。对比[磁 Wick 有限阶 (1)](../../embedding/association/harmonic-chaos.md)给出的 $l>2k$ 消失，(4) 的上限为 $k$。这里 $k=1,l=2$ 的三点保留。

### 先把磁端全放在最左

先在实时间严格按词序取真空读数，全部磁槽在左且测试只取湮灭方向，即单侧时间频率使每个 $X_i=\Phi_i(f_i)$ 消去真空。由磁场对易子为常数及真空期望为零，任意两个这样的 $X_i$ 对易。记 $\partial_i V=[X_i,V]$。按 Leibniz 公式，
$$
        \langle X_1\cdots X_l U_1\cdots U_k\rangle
          =\sum_{\varphi:\{1,\ldots,l\}\to\{1,\ldots,k\}}
                 \left\langle
                     \prod_{j=1}^k
                       \left(\prod_{i:\varphi(i)=j}\partial_i\right)U_j
                 \right\rangle .                                    \tag{6}
$$
右边各 $U_j$ 及其变换仍按原词序。由 (3)，任一标签接到三枚及以上磁槽时该项为零，接到两枚时恰提出一个三点常数。因此 $l=2k$ 时只剩 (5) 的指派，此时普通磁槽相互配对为零。

对连通读数，(6) 还给
$$
  \operatorname{cum}(X_1,\ldots,X_l,U_1,\ldots,U_k)
    =\sum_\varphi \operatorname{cum}\left(
           \left(\prod_{i:\varphi(i)=1}\partial_i\right)U_1,\ldots,
           \left(\prod_{i:\varphi(i)=k}\partial_i\right)U_k
                              \right).
$$
这里累积量按各块保持原序的普通集合分拆定义。对每块应用 (6) 时，纯磁非空块为零；其它分拆恰是先选 $\varphi$，再分拆二荷标签并把磁腿随其落点放进相应块。若 $l>k$，总有一个标签接到至少两枚。$k\ge2$ 时含常数槽的累积量为零，即得 (4)。

### 返回全部测试及欧氏分离点

在最左的普通磁串上先作真空 Wick 排序。由于磁对易子为常数，连通读数 $k\ge1$ 时，在分拆公式的每块内都可改用只对该块磁串排序的矩。一个验证是用带标签的形式变量生成全部子词的矩，统一乘以纯磁二点指数的倒数即得排序矩，取对数只改变纯磁二阶项。这里可令每个形式变量平方为零，故无须实时间上的指数矩。

对任意磁测试，排序磁串给出的真空左向量在纯磁 Fock 空间中是单粒子真空左向量的对称积乘规范系数。可用湮灭方向的测试逼近这些左向量。具体地，保留产生非零真空左向量的时间频率，先截到离零且有界的范围再平滑截断，另一侧频率不贡献；能量零点没有磁谱原子。每个固定子串同时在真空范数下逼近，见[分开频率 (6)](../../embedding/association/harmonic-fock.md#分开频率)。与任意固定二荷测试词向量配对时用 Cauchy–Schwarz。这证明左侧磁槽为任意测试时的 (4)–(5)。

最后将分布等式转到相同词序的严格欧氏时间室。分拆式中的每个因子只用互不相交的变量，故各项的谱条件允许同一次正深度延拓，边界相同即得欧氏等式。再由[分离核解析性](../../embedding/association/harmonic-array.md#解析图)延到所有互异欧氏构形。这里没有涉及二荷碰撞处分布的选择或任何格点同址的极限。
