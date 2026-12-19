# 两个弱增边窗的混合行列式上界

以下给出[单块必要条件](patch.md)相反方向的一项充分估计。它只用两个未增强的单窗谱半径，不限制增强矩阵的秩。上界消去了各窗自身增压。限制在于它要求处在单窗的高斯极点以下。

## 混合行列式

取有限零场铁磁 XY 图，$C_{ij}=\langle X_i X_j\rangle$ 是单分量二点。取不交的两个窗口 $U,V$，各自上有对称逐项非负矩阵 $A,B$，允许不定。增加的作用量分别是
$$
 V_A=\tfrac12\sum_{i,j}A_{ij}s_i\cdot s_j,\qquad V_B\ \text{同理}.
$$
矩阵补零到两窗并集；常数对角项在混合增压中约去。记 $\mathcal D$ 为混合对数增压。若 $\rho((A+B)C)<1$，则
$$
 \boxed{\quad 0\le\mathcal D\le
 \log\frac{\det(I-AC)\det(I-BC)}
           {\det(I-(A+B)C)}.\quad}                                   \tag{1}
$$
同样可用任一逐项支配 $C$ 的非负对称矩阵 $K$ 代入右侧及谱条件。

令 $C_{u,v}$ 是加入 $u V_A+v V_B$ 后的单分量核，$0\le u,v\le1$。由[逐分量 Wick 比较](../os/cluster.md)和正交分量平方项的非正协方差，逐项有
$$
 \partial_u C_{u,v}\le C_{u,v} A C_{u,v}.
$$
见[一层增边的矩阵方程](../dimer-hit/edge.md#先加有界的余项)。对 $v$ 同样成立。沿从零到当前耦合的线段应用非负矩阵比较，得
$$
 C_{u,v}\le K_{u,v}=K(I-(u A+v B)K)^{-1}
$$
逐项成立。具体地，右侧沿线段满足相应等号，逆矩阵 Neumann 级数非负，初值逐项支配；左右之差的正部用两侧矩阵范数和积分 Gronwall 控制即可。因自旋有两个分量，
$$
 \partial_v\partial_u\log Z
 =\operatorname{Tr}(A\,\partial_v C_{u,v})
 \le \operatorname{Tr}(A K_{u,v} B K_{u,v})
 =-\partial_v\partial_u\log\det(I-(uA+vB)K).
$$
积分给出 (1)。在零场 Ising 上用相同的单分量定义和 Lebowitz 比较，右侧再乘 $1/2$。

## 只看两个单窗

令 $K$ 是三维无穷格自由态的单分量二点，截取到两窗，$0\le\beta\le\beta_\chi$。原图允许是同温度下任意有限自由子图，因而 $C\le K$ 逐项。假设两窗分别在半径 $b\ge1$ 的格点立方体中，窗口间距至少 $n\ge b$。记
$$
 \alpha=\rho(A K_{UU}),\qquad
 \gamma=\rho(B K_{VV})
$$
其中 $A,B$ 各限制在自身窗口。若二者都小于一，存在绝对常数 $C_0$ 使得当
$$
 \Lambda=C_0\frac{b^2}{n^2}
          \frac{\alpha\gamma}{(1-\alpha)(1-\gamma)}<1
$$
时有
$$
 \boxed{\qquad \mathcal D\le-\log(1-\Lambda).\qquad}                  \tag{2}
$$
没有窗口点数或测试个数的附加因子。例如两边单窗谱半径都离一至少 $\delta$，且 $b/n=o(\delta)$，则混合增压趋零。

**证明。** 置
$$
 P=(I-AK_{UU})^{-1}A,\qquad Q=(I-BK_{VV})^{-1}B .
$$
它们对称、逐项非负，且 $\rho(P K_{UU})=\alpha/(1-\alpha)$，另一侧同理。写 $X_b=\sum_{|z|_\infty\le b}\langle s_0\cdot s_z\rangle$。有
$$
 \sum_{i,j}P_{ij}\le C\frac{b^3}{X_b}\frac{\alpha}{1-\alpha}.         \tag{3}
$$
在半径 $2b$ 的同心立方体上取指标向量 $f$，暂把 $K$ 扩大到包含它的有限限制，$P$ 以零扩展，故乘积的非零谱不变。逐点 $Kf\ge X_b/2$ 在 $U$ 上成立，而 $f^{\mathsf T}Kf\le C b^3X_b$，后者由[两尺度式 (1)](../infrared/scale.md#结论与临界点)给出。将 $K^{1/2}f$ 用于实对称矩阵 $K^{1/2}P K^{1/2}$ 的最大特征值上界，利用 $P$ 逐项非负即得 (3)。

同一两尺度式给出 $\sup K_{UV}\le C X_b/(b^2 n)$。写 $R=P K_{UV} Q K_{VU}$。对每个整数 $j\ge1$，直接展开闭迹，所有因子非负，每个跨窗核用上确界放大，可得
$$
 \operatorname{Tr}R^j\le
 [(\sup K_{UV})^2\sum P_{ik}\sum Q_{ab}]^j\le\Lambda^j .
$$
事实上谱半径也至多为 $\Lambda$，因为逐项把 $K_{UV}$ 换成其上确界的常矩阵后，所得非负秩一矩阵的迹即为中间的方括号。

现在将 $A,B$ 同时乘 $t\in[0,1]$，所得 $P_t,Q_t$ 逐项不超过 $P,Q$，对应的 $R_t$ 也有谱半径小于一。块行列式分解给
$$
 \det(I-t(A+B)K)=
 \det(I-tA K_{UU})\det(I-tB K_{VV})\det(I-R_t)>0 .
$$
若 $\rho((A+B)K)\ge1$，由非负矩阵的 Perron 根，左侧会在 $[0,1]$ 中为零，矛盾。故可在 (1) 中使用 $K$，右侧正是 $-\log\det(I-R)$。展开成 $\sum_{j\ge1}\operatorname{Tr}(R^j)/j$，得到 (2)。

因此对[小窗](patch.md)中的相同两侧核，混合增压发散至少迫使未增强的单窗谱半径达到 $1-O(b/n)$。该必要条件允许谱半径本身远大于一。局部小方片的归一化没有保证整个增强窗仍处在上述行列式可用的区间。

## 越过单窗高斯极点的版本

可以不要求单窗谱半径小于一，改用**单独**增强一个窗口时的实际二点响应。这不需要测量两窗同时增强的模型。沿用有限图的单分量核 $C_{u,v}$。记 $a=\sum_{i,j}A_{ij}$、$b=\sum_{i,j}B_{ij}$，此节 $b$ 不再表示窗半径。设
$$
 \begin{aligned}
 f_0&=\max_{i\in U,j\in V} C_{0,0}(i,j),\\
 l_A(u)&=\max_{i\in U}\sum_{k,j\in U}C_{u,0}(i,k)A_{kj},
 &L_A(u)&=\int_0^u l_A(s)\,ds,
 &I_A(u)&=\int_0^u e^{2L_A(s)}\,ds .
 \end{aligned}
$$
交换两窗定义 $l_B,L_B,I_B$。则
$$
 \boxed{\qquad
 ab f_0^2 I_A(1) I_B(1)<1\quad\Longrightarrow\quad
 \mathcal D\le-\log[1-ab f_0^2 I_A(1) I_B(1)] .
 \qquad}                                                            \tag{4}
$$

令 $f(u,v)=\max_{i\in U,j\in V} C_{u,v}(i,j)$。由第一节的逐项微分比较，对 $i,k\in U$ 有
$$
 C_{u,v}(i,k)\le C_{u,0}(i,k)+b\int_0^v f(u,s)^2ds.
$$
将其代入跨窗核的增边导数，得到
$$
 \partial_u f(u,v)\le
 \left[l_A(u)+ab\int_0^v f(u,s)^2ds\right] f(u,v),
 \qquad f(0,v)\le f_0 e^{L_B(v)} .
$$
最大值的导数可取上右导数，初值对 $v$ 方向直接积分。右端在非负函数上逐点递增，相应等号解为
$$
 F(u,v)=\frac{ f_0 e^{L_A(u)+L_B(v)} }
 {1-ab f_0^2 I_A(u) I_B(v)} .
$$
的确，积分 $F(u,s)^2$ 时用 $I_B(s)$ 换元，所得表达式正好给出分母的负对数导数。由 (4) 的条件，等号解在单位方块有界。原解也有界，故对 $\sup_v(f(u,v)-F(u,v))_+$ 使用积分 Gronwall 得 $f\le F$。最后第一节的混合二阶导数至多为
$$
 ab F(u,v)^2=\partial_u\partial_v[-\log(1-ab f_0^2 I_A(u) I_B(v))].
$$
积分即得 (4)。对 Ising 同样仅在结论的对数前多 $1/2$。

若 (4) 左边的乘积至少为一，则下式自动成立。因此不论谱半径多大，在镜像同窗、同一增强时都有必要条件
$$
 a f_0 I_A(1)\ge\sqrt{1-e^{-\mathcal D}} .
$$
这个结论将可能的强耦合效应限制在一个窗口自己的累积响应中；本页未在所需的三维尺度上控制该响应。

## 保留单窗的整个传播矩阵

式 (4) 可以不取任何最大值。写 $K=C_{0,0}|_{U\times V}$，引入两个只用本窗单独增强响应的基本解，
$$
 P'(u)=(C_{u,0})_{UU} A P(u),\qquad
 Q'(v)=(C_{0,v})_{VV} B Q(v),\qquad P(0)=I,\quad Q(0)=I.
$$
记
$$
 S(u)=\int_0^u P(t)^{\mathsf T}A P(t)\,dt,\qquad
 R(v)=\int_0^v Q(t)^{\mathsf T}B Q(t)\,dt,\qquad M(v)=K R(v) K^{\mathsf T}.
$$
这些矩阵逐项非负。若 $\rho(M(1)S(1))<1$，则
$$
 \boxed{\qquad \mathcal D\le-\log\det(I-M(1)S(1)).\qquad}              \tag{5}
$$

事实上，记 $H(u,v)=(C_{u,v})_{UV}$。逐项微分给出
$$
 \partial_u H\le\left[(C_{u,0})_{UU}
       +\int_0^v H(u,t)B H(u,t)^{\mathsf T}dt\right] A H,
 \qquad H(0,v)\le KQ(v)^{\mathsf T}.
$$
写 $Z=(I-MS)^{-1}$，参数按前式理解。谱条件保证全方块上 $Z$ 逐项非负。相应等号解为 $F=P Z K Q^{\mathsf T}$，因为
$$
 \partial_v(ZM)=Z M' Z^{\mathsf T},\qquad
 \int_0^v F(u,t)B F(u,t)^{\mathsf T}dt=P Z M P^{\mathsf T},\qquad
 \partial_u Z=Z M S' Z .
$$
第一式用 $(I-MS)^{-1}M=M(I-SM)^{-1}$，矩阵 $M,S$ 均对称。按上节的积分比较，取所有分量和 $v$ 的上确界即得 $H\le F$。因此混合导数受
$$
 \operatorname{Tr}(A F B F^{\mathsf T})
 =\operatorname{Tr}(S' Z M' Z^{\mathsf T})
 =\partial_u\partial_v[-\log\det(I-MS)]
$$
控制，这就证明了 (5)。该式只要求**两次跨窗**形成的乘积谱半径小于一，没有对单窗传播的谱半径设限。
