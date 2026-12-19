# 两点钉扎的条件均值与四端分离

取任意有限铁磁 $O(N)$ 图，零外场自由态，点积二点为 $g$。本页在 $N\ge4$ 直接证明条件均值的定量估计。最后的两交叉积之和上界对 $N=1,2,3$ 可直接用[两轴比较](../../os/cluster.md)及[两块比较](../../os/vector/cluster.md)。

## 条件磁化

固定不同点 $b,d$，记 $s_b=e,s_d=f,t=e\cdot f$，$\tau=g_{bd}$。条件均值的向量记为
$$
 m_a(e,f)=x_a(t)e+y_a(t)f .
$$
对任意 $a$，有
$$
 \boxed{\quad
 \big\|m_a(e,f)-g_{ab}e\big\|_{L^2(e,f)}\le C_N g_{ad}.
 \quad}                                                               \tag{1}
$$
这里取原图两端的联合概率。若 $\tau$ 小于只依赖 $N$ 的常数，(1) 还对一致范数成立。

**证明。** 当 $a=b$ 或 $a=d$ 时显然。对小 $\tau$，由[角核式 (8)](angle.md#条件均值的系数)和[单点传递](../pin.md)的 $\tau g_{ab}\le g_{ad}$ 立即得到一致范数版本。

对于一般 $\tau$，写 $x=x_a,y=y_a$。在 $t\ge0$ 时，[角核微分界 (4)](angle.md)的交叉项 $2t x' y'$ 非负，故 $-x'\le2y$、$-y'\le2x$。于是 $h=x+y$ 满足 $h(0)e^{-2t}\le h(t)\le h(0)$。由角核 $k$ 不减，$t\ge0$ 的概率至少为 $1/2$。又
$$
 g_{ab}+g_{ad}=\int(1+t)h(t)k(t)\,d\nu_N ,
$$
故 $h(0)\le2e^2(g_{ab}+g_{ad})$。当 $t=\cos\theta<0$，有 $|m_a|\ge y\sin\theta$。由[角核式 (3)](angle.md)，
$$
 |d m_a/d\theta|\le |m_a|/\sin\theta .
$$
自 $\pi/2$ 积分，得 $|m_a|\le h(0)\tan(\theta/2)$。$k(t)\le k(0)\le 1$ 在负半轴成立，而
$\int_{-1}^0 (1-t)/(1+t)\,d\nu_N(t)<\infty$ 正是 $N>3$。所以
$$
 \|m_a\|_2\le C_N(g_{ab}+g_{ad}).
$$
若 $\tau$ 下有固定正界，传递式给出 $g_{ab}\le g_{ad}/\tau$，证毕。

## 分离结论

若删除 $b,d$ 后，$a,c$ 位于不同分支，或其中之一已被删去，则
$$
 \boxed{
 |\operatorname{Cov}(s_a\cdot s_b,s_c\cdot s_d)|
 \le C_N g_{ad}g_{bc}.}
 \tag{2}
$$
事实上给定两端自旋，两读数条件独立。条件均值分别为 $m_a\cdot e,m_c\cdot f$，故 (2) 是 (1) 的两次应用与 Cauchy–Schwarz。特别允许两侧各含任意大的含环三端图，不要求这些图能再[压缩成有界核心](core.md)。

在任何图上令 $A=s_a^i s_b^j$、$B=s_c^k s_d^l$，分别对两组作独立的正交旋转平均为 $\bar A,\bar B$。由[两个交叉配对](../../continuity/cut.md)，
$$
 |\mathbb E AB-\mathbb E\bar A\bar B|
 \le C_N(g_{ac}g_{bd}+g_{ad}g_{bc}).
$$
因为无跨组链的配对贡献未变，其余两种正配对由该界控制。单组均值不变，而 $\bar A=(\delta_{ij}/N)s_a\cdot s_b$。故在 (2) 的分离条件下，任意四条基分量也满足两交叉二点积之和的上界。

未分离时仍有精确的余项。记 $C_{ac}^{e,f}=\operatorname{Cov}(s_a,s_c\mid e,f)$。则
$$
 \left|
 \operatorname{Cov}(s_a\cdot s_b,s_c\cdot s_d)
 -\mathbb E_{e,f}[e^{\mathsf T} C_{ac}^{e,f}f]
 \right|\le C_N g_{ad}g_{bc}.
 \tag{3}
$$
余项的逐点算子范数由[共同横向支配](../../ising-ii/lorentz.md)给出，但单独使用该范数会丢掉 $g_{bd}$ 因子。

## 横向读数的角度变化

取 $N\ge5$，$a,c$ 不在 $b,d$ 中。固定坐标 $Z$，令 $e,f$ 在其垂直空间内，记 $T(t)=\langle Z_a Z_c\mid e,f\rangle$、$S=k T$，其中 $Z_i$ 是第 $i$ 个自旋的 $Z$ 坐标。$\tau=g_{bd}$ 充分小时有
$$
 \sup_{-1\le t\le1}|T(t)-T(0)|\le C_N(\tau g_{ac}+g_{ad}g_{bc}+\tau^2).       \tag{4}
$$
选 $g_{bd}\le g_{ac}$ 时，末项可省去。

以原图零场配分函数为分母，给未钉住点增加沿 $Z$ 的场，所得角核为
$L(t)=k(t)\langle\exp(Z_a+Z_c)\mid e,f\rangle$。用[两端角核](angle.md)的证明，$\log L$ 仍不减且凹。全部场最多张成三维，仍有两个未受场坐标。内部均值多出沿 $Z$ 的系数。转动 $e,f$ 所在平面时该系数导数的平方加在[角核微分界 (4)](angle.md)的左边，可丢弃。用平面与一个未受场方向的旋转仍给出 $x_i,y_i$ 与横向协方差矩阵的表达，故其余论证不变。

$L,S$ 的幂系数非负。开链展开中，一端为 $e$ 或 $f$、另一端为 $Z$ 的项为零，其余只给 $1$ 或 $t$。从指数展开保留 $Z_a Z_c$ 一项可知逐系数 $S\le L$。当 $a=c$ 时指数二次项的系数为二，比较仍成立。

取另一坐标 $X\perp Z$。把 $e,f$ 恢复为整个球面上的独立方向并对原展开乘 $X_b X_d$ 积分。原来被丢弃的 $e,f$ 至 $Z$ 的链此时给非负项，因为它们只增加 $Z$ 坐标的次数，展开 $t=e\cdot f$ 的各次幂后逐点使用偶矩。保留 $L$ 的一次项得到
$$
 [t]L/N^2\le \langle X_b X_d\exp(Z_a+Z_c)\rangle\le \exp(2) g_{bd}/N .
$$
末步用给定其他分量后 $X$ 符号是零场铁磁 Ising，其条件二点非负。另一方面由非负展开 $L(0)\ge k(0)\ge1/2$，由原点的对数凹切线，
$$
 \sum_{j\ge2}[t^j]S\le\sum_{j\ge2}[t^j]L\le C_N\tau^2 .
$$
同样恢复整球面积分，在 $S$ 的展开中分别不加插入、加入 $X_b X_d$，得到
$$
 [t^0]S\le g_{ac}/N,\qquad [t]S\le N^2\langle Z_a Z_c X_b X_d\rangle
 \le C_N(g_{ac}g_{bd}+g_{ad}g_{bc}).
$$
最后使用[两个交叉配对](../../continuity/cut.md)。合并各阶，再用 $\inf k\ge1/2$、$\|k-1\|_\infty=O_N(\tau)$ 得 (4)。

不要求小 $\tau$ 时，取 $S$ 的全部奇次项，同一整球面积分也直接给出
$$
 0\le \int t S(t)\,d\nu_N(t)\le N\langle Z_a Z_c X_b X_d\rangle
 \le C_N(g_{ac}g_{bd}+g_{ad}g_{bc}).                                  \tag{5}
$$
事实上 $\int (e\cdot X)(f\cdot X)t^j\,de\,df=m_{j+1}/N$。故 (3) 中的横向恒等矩阵部分 $T I$ 已有交叉乘积界，余下的是场平面内的偏差。式 (5) 本身对 $N\ge3$ 就成立。

## 只剩正交两端的一个混合响应

以下取任意 $N\ge2$。两端 $b,d$ 不同，另两点 $a,c$ 不在 $\{b,d\}$，允许 $a=c$。记
$$
 \Lambda=g_{ac}g_{bd}+g_{ad}g_{bc},\qquad
 D=\operatorname{Cov}(s_a\cdot s_b,s_c\cdot s_d).
$$
固定任意一对正交单位向量 $e_0,f_0$，则
$$
 \boxed{\quad
 |D-k(0)e_0^{\mathsf T} C_{ac}^{e_0,f_0} f_0|\le C_N \Lambda .
 \quad}                                                               \tag{6}
$$
这里无需小 $\tau$ 条件。与 (3) 相比，剩余项只在一个夹角读取。若去掉两端后场为 $A_i e_0+B_i f_0$，则混合响应恰为 $\partial_{B_c} x_a(0)$。

**两腿的零阶项。** 以下积分若不注明，均对独立均匀方向 $e,f$ 进行，故 $t$ 按 $\nu_N$ 分布。写 $P_2(t)=(Nt^2-1)/(N-1)$、$h_N=1/[N(N+2)]$。给定 $t$，对正交坐标 $X,Y$，
$$
 \mathbb E[e_X e_Y f_X f_Y\mid t]=h_N P_2(t),\quad
 \mathbb E[e_X^2 e_Y f_Y\mid t]=\mathbb E[f_X^2 e_Y f_Y\mid t]=h_N t,\quad
 \mathbb E[e_Y^2 f_X^2\mid t]\ge h_N .
$$
第一式用 $\mathbb E[ff^{\mathsf T}\mid e,t]=t^2 ee^{\mathsf T}+(1-t^2)(I-ee^{\mathsf T})/(N-1)$，第三式同理。对任意非负幂系数函数 $F$，
$$
 \int tF\ge0,\qquad
 \int P_2 F\ge \frac2{N+2}\int (F-F(0))\ge0,                         \tag{7}
$$
见[角核式 (5)](angle.md)。令 $X_i,Y_i$ 表示自旋的相应坐标，沿用 $W_{ij|kl}=\langle X_i X_j Y_k Y_l\rangle$。在 $W_{ad|bd}$ 中先求 $s_a$ 的条件期望，有
$$
 W_{ad|bd}= h_N\int\left[P_2 k x_a + t k y_a\right].
$$
由 $k x_a,k y_a$ 的非负幂系数及[两个交叉配对](../../continuity/cut.md)在最后两个指标均取 $d$ 的情形，得
$$
 0\le g_{ab}-k(0)x_a(0)=\int (k x_a - k(0)x_a(0)+t k y_a)
 \le C_N W_{ad|bd}\le C_N g_{ad}\tau .                              \tag{8}
$$
互换两组同理得 $0\le g_{cd}-k(0)y_c(0)\le C_N g_{bc}\tau$。

还有 $x_a(0)\le C_N g_{ab}$。当 $k(0)\ge1/2$ 时这来自 (8)。否则由[角核式 (5)](angle.md)有 $\tau\ge 1/\sqrt{N+2}$，而前面用 $t\ge0$ 得到的 $x_a(0)+y_a(0)\le 2\exp(2)(g_{ab}+g_{ad})$ 对所有 $N\ge2$ 成立。用[传递](../pin.md)的 $\tau g_{ad}\le g_{ab}$ 即得。故 $y_c(0)\le C_N g_{cd}$ 也成立。由 $1-k(0)\le C_N\tau^2$、$\tau g_{ab}\le g_{ad}$、$\tau g_{cd}\le g_{bc}$ 与 (8)，先比较两边同乘了 $k(0)$ 的均值的乘积，再移去一个因子，得
$$
 |g_{ab}g_{cd}-k(0)x_a(0)y_c(0)|\le C_N g_{ad}g_{bc}.                 \tag{9}
$$

**四腿的零阶项。** 球面配对直接给出
$$
 k(t)\mathbb E[s_a s_c^{\mathsf T}\mid e,f]
 = S(t) I+U(t) ee^{\mathsf T}+V(t) ff^{\mathsf T}
       +R(t) ef^{\mathsf T}+L(t) fe^{\mathsf T}.
$$
五个系数函数都有非负幂系数。两条标号腿互连时贡献 $I$，分别抵达给定方向时给出相应外积，其余跨端链贡献 $t$ 的幂。$N=2$ 时这些矩阵线性相关，直接用配对定义系数即可。这里的 $L$ 只在本节使用。

给定夹角后用前述球面矩，即得
$$
 \begin{aligned}
 W_{ac|bd}
 &= \frac1N \int tS+h_N\int [t(U+V)+P_2(R+L)],\\
 W_{ad|bc}
 &= h_N \int [t(U+V)+P_2 R]+\int L(t)\mathbb E[e_Y^2 f_X^2\mid t] .
 \end{aligned}
$$
右侧逐项积分后均非负，且 $W_{ac|bd}+W_{ad|bc}\le C_N\Lambda$。用 (7) 处理 $R$ 并用 $\int t^2 L\le\int L$，得
$$
 0\le
 \langle(s_a\cdot s_b)(s_c\cdot s_d)\rangle-R(0)
 =\int[t(S+U+V)+R-R(0)+t^2L]\le C_N\Lambda.                          \tag{10}
$$
正交两端恰有 $R(0)=k(0)\mathbb E[(s_a\cdot e_0)(s_c\cdot f_0)\mid e_0,f_0]$。结合 (9) 即证 (6)。

因此绝对协方差的交叉乘积界等价于控制这一个混合响应的加权绝对值。该归约没有证明这个剩余估计。

在 (8)、(10) 中都可以取 $C_N=(N+2)^2/N$。事实上 (8) 的右边在代入四腿比较之前至多为 $(N+2)W_{ad|bd}/(2h_N)$，而 $W_{ad|bd}\le2g_{ad}\tau/N^2$。(10) 的右边至多为 $(N+2)(W_{ac|bd}+W_{ad|bc})/(2h_N)$，而括号内至多 $2\Lambda/N^2$。
