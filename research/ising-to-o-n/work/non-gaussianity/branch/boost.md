# 一根高斯腿上的独立洛伦兹不变性

**研究稿，待复核。** 本页、[生成下一根腿](module.md)、[二荷链](chain.md)使用[交换子空间](bracket.md)及其构造。另取 $3/2<\rho<2$，因而一荷、二荷的全部联合词满足[局域标量重构](../../embedding/association/harmonic-complete.md)。这里标量指时空洛伦兹变换。内部 $O(2)$ 仍作用在多种实分量上。具体分量和归一化见[链的规范](chain.md#规范)。

记 $\mathfrak h_1=\overline{\mathfrak v\Omega}$，$\mathfrak v$ 是由一枚普通磁槽与任意多枚二荷槽作迭代交换所得的空间。它的场在真空下联合高斯。下文也容许每个交换词的全部变量以一个联合 Schwartz 测试涂抹，仍记作 $\mathfrak v$。这是因为有限张量和在 Schwartz 拓扑稠密，词向量、内积和所有词乘积都由温和分布给出。若需扩大域，取全部这种联合涂抹词作用于真空的线性包。左添测试词尊重零范数关系，用伴随与原稠密词域配对即知。交换恒等式和高斯公式都传到这个域上。

选坐标 $p=(E,\mathbf p)$，$p\cdot x=E x^0-\mathbf p\cdot\mathbf x$，平移在正能量向量上按 $e^{{\rm i}p\cdot x}$ 作用。取一枚实二荷分量 $D$，写 $Q_2$ 为 $\mathfrak v$ 的二粒子层投影，即由 $V W\Omega-\langle VW\rangle\Omega$ 生成。以对称张量的正交投影记号 $\odot$，上述向量对应 $\sqrt2(V\Omega)\odot(W\Omega)$。定义
$$
                \Gamma_D=\sqrt2 Q_2 D(0)\Omega .
$$
其含义是能量有界部分的向量。任一固定正深度的指数阻尼后它是实际向量，按两粒子张量积的总动量平移，且在共同洛伦兹变换下不变。确实 $\mathfrak v$ 在平移和洛伦兹群作用下不变，故二粒子投影也与这两种作用对易。按 $D$ 的二点正谱在正深度读取，或将实时间测试的频率取成在所需有界集上一，即得上述断言。特别
$$
       \|\mathbf1_{E_1+E_2\le M}\Gamma_D\|^2
                           \lesssim (1+M)^{2\rho}.                  \tag{1}
$$
这里 $E_1,E_2$ 分别是两根腿的时间能量。由 $K(te_1)\lesssim t^{-2\rho}$ 于 $0<t\le1$，取深度 $1/(2M)$ 即得。

## 一枚输入场

设 $X$ 是自伴标量场，每个测试 $X(f)$ 在 $\mathfrak v$ 内，与全部 $D$ 类空局域。第一个例子就是 $\sqrt2\Re Z$。对其一粒子空间 $\mathfrak h_X=\overline{\{X(f)\Omega\}}$ 取标量谱坐标
$$
 \begin{aligned}
   \mathfrak h_X &= L^2(d\mu_X(m)\,d\sigma_m(p)),\\
   X(x)\Omega(p)&=e^{{\rm i}p\cdot x},\qquad
   d\sigma_m(p)=\frac{d^2\mathbf p}{2\pi E_m(\mathbf p)},\quad
   E_m(\mathbf p)=\sqrt{m^2+|\mathbf p|^2}.
 \end{aligned}                                                       \tag{2}
$$
零场可略。因共同平移的唯一不变方向是真空，高斯场中心化，谱无原点原子。标量协变及正谱的分解见[质量壳规范](../spectrum/charge.md#只用一荷和二荷取得分离核)。此处也可直接由温和的真空向量值分布得到平移谱表示。对有界动量片，取一个频率在片上为一的 Schwartz 测试，投影后的其它测试向量由各自频率乘它给出。这由平移协变和卷积恒等式得出，各片相容，谱增长至多多项式。

令 $\Gamma_{X,D}$ 是 $\Gamma_D$ 在第一腿投到 $\mathfrak h_X$ 的结果。则
$$
 \boxed{\qquad
             \Gamma_{X,D}(m,\mathbf p\,;\,\cdot)
                                =a_{X,D}(m\,;\,\cdot) .
            \qquad}                                                  \tag{3}
$$
对第二腿任意有界能量截断，右边是 $\mathfrak h_1$ 值、局部平方可积的质量函数。特别地，第一腿的推进不用同时变换第二腿。第二腿不必预先假定是标量表示。证明分三步。

## 一个复快度引理

设 $D_+(\xi)$ 和 $D_-(\xi)$ 是温和分布，分别以 $e^{-{\rm i}p\cdot \xi}$、$e^{{\rm i}p\cdot \xi}$ 合成，动量支撑都在闭前锥，且在类空开集上两分布相同。记 $\Lambda_s$ 是第一个空间方向的快度 $s$ 推进。对 $t>0,\ a\in\mathbb R$ 有
$$
     D_+(a e_2-{\rm i}t\Lambda_s e_0)
                         =\sum_{|j|\le N} c_j(t,a)e^{js}
                        \qquad(s\in\mathbb R) .                    \tag{4}
$$
$N$ 可依赖两份分布，不依赖 $t,a$。这里 $e_0$ 为时间单位向量，$e_2$ 是垂直于推进平面的空间单位向量。

事实上先令 $s$ 复化为 $s+{\rm i}\theta$。在 $\cos\theta>0$ 时取 $D_+$ 的管域延拓，在 $\cos\theta<0$ 时取 $D_-$。分界线上参数是实类空向量
$$
                  a e_2\pm t(\sinh s,\cosh s,0).
$$
为说明边界粘合，先把两个实分布都用同一个支在半径 $\epsilon$ 内的非负光滑逼近单位卷积。在任一固定有界 $s$ 区间取 $\epsilon$ 充分小，分界线上的卷积值处处相同，因为上述实向量离闭光锥有正距。卷积后的谱侧有任意幂衰减的 Schwartz 乘子，故各自到边界连续。由 Morera 定理在这些区间粘合。

在分界线以外，卷积前后都有估计
$$
         C_{t,a}\,e^{N_0 |s|}|\cos\theta|^{-N_0} .
$$
这是前锥上温和分布的 Laplace 估计。具体地，虚部到锥边的距离为 $t|\cos\theta|e^{-|s|}$ 的固定倍数，实虚各分量至多 $C_{t,a}e^{|s|}$。可在频率侧将指数乘以一个在闭前锥邻域为一的光滑截断，只扩张到离锥不超过 $(1+|\Im \xi|)^{-1}$ 的区域。各阶截断导数至多付 $(1+|\Im \xi|)$ 的相应幂，指数在扩张部分仅多常数。用有限个 Schwartz 半范数便给所写上界。卷积只取半径不超过一的实平移平均，故界与 $\epsilon$ 无关。

取 $0<\eta<1/N_0$，对已粘合的全纯函数的绝对值的 $\eta$ 次幂用固定小圆盘的次平均不等式。右端关于 $\theta$ 的奇性可积，因而得到穿过分界线的统一 $C'_{t,a}e^{N_0 |s|}$ 界。送 $\epsilon\downarrow0$，由局部正规族与开带内确定的极限得到整函数。它有周期 $2\pi{\rm i}$，用移线消去高次 Fourier 模即得 (4)。

若 $D_+$ 的频率侧为 $B(p)d\mu_X(m)d\sigma_m(p)$，其中 $B$ 在正能量指数阻尼后平方可积，则对几乎每个 $p$，按局部平方可积函数的等式有
$$
                    B(\Lambda_s p)=\sum_{|j|\le N}e^{js} B_j(p).
                                                                    \tag{5}
$$
这是因为 (4) 左侧是 $B(\Lambda_s p)$ 的变换，先取 $2N+1$ 个不同实数 $s$ 解出 $B_j$。对任意其它 $s$，差的变换为零。$t>0$ 和测试的推进参数跑遍时间与第一空间坐标的未来类时域，另一空间坐标 $a$ 给 Fourier 变换。具体可把 $s$ 换成 $s+u$，把这组消去关系作用于 $\Lambda_u p$；(4) 的每个 $e^{j(s+u)}$ 都被同一关系消去。变换唯一性由固定正深度后 Fourier 反演得到。因此 (5) 对每个固定 $s$ 成立。另一个空间方向同理。

## 对一根腿应用快度引理

取 $\psi=V\Omega$，$V\in\mathfrak v$，并把 $\psi$ 限在有界能量。可用对 $V$ 的共同平移作 Schwartz 卷积，频率乘子取紧支，产生的这样的向量在各开能带投影中稠密。取 $y$ 测试 $\chi$，其平移频率在 $\psi$ 的动量支撑附近为一。变量 $\xi$ 的两份分布取为
$$
 \begin{aligned}
 D_+(\xi)&=\int\chi(y)
              \langle\psi,X(y+\xi)D(y)\Omega\rangle\,dy,\\
 D_-(\xi)&=\int\chi(y)
              \langle\psi,D(y)X(y+\xi)\Omega\rangle\,dy .
 \end{aligned}                                                       \tag{6}
$$
这只是原温和词的可逆坐标变换再涂抹一个变量，不取同点乘积。局域性给类空相等。第二式的 $\xi$ 谱直接由最右场给出。第一式可移 $X$ 到 $V^\dagger$ 左边，因对易子为常数且 $\langle D\rangle=0$，故有相反频率。更精确地，将 $X(y+\xi)$ 移至左向量，二粒子部分为 $\sqrt2 X(y+\xi)\Omega\odot\psi$，与 $\Gamma_D/\sqrt2$ 配对给
$$
      D_+(\xi)=
         \int e^{-{\rm i}p\cdot\xi} B_\psi(p)d\mu_X(m)d\sigma_m(p),
             \qquad B_\psi(p)=
                     \langle\psi,\Gamma_{X,D}(m,\mathbf p\,;\,\cdot)\rangle .
                                                                    \tag{7}
$$
因为余下 $y$ 的相位只来自第二腿，已由 $\chi$ 的选择去除。等式可先在各有界动量片上验算，再用 (1) 去截断。一般 $\chi$ 只把第二腿乘相应频率函数。故 (5) 适用于 $B_\psi$。

## 平分推进量

固定第一腿的紧动量区域 $B$，第二腿取包含 $\psi$ 支撑的有界能量投影 $P_L$。有
$$
   \int_B |B_\psi(\Lambda_s p)|^2 d\mu_X d\sigma_m
     \ \le\ \|\psi\|^2
         \|(\mathbf1_{\Lambda_s B}\otimes P_L)\Gamma_{X,D}\|^2
     \ \lesssim_{B,L,\psi}\ e^{\rho |s|}.
                                                                    \tag{8}
$$
第二个不等式是关键。对两根腿同时施加 $\Lambda_{-s/2}$，第一腿的集合变成 $\Lambda_{s/2}B$，第二腿的原能量有界区域被推到能量至多 $C_L e^{|s|/2}$。二者的总能量至多 $C_{B,L} e^{|s|/2}$。共同洛伦兹不变性和 (1) 即给该界。这里第一腿的投影与洛伦兹群对易，因为 $X$ 是标量场；第二腿只用有界能量蕴含有界动量。

若 (5) 的最高正模 $j\ge1$ 在 $B$ 的二次范数非零，令 $s\to+\infty$ 即与 $2j>\rho$ 矛盾。最低负模同理。故 $B_\psi$ 在两个单独的坐标推进下不变。用上述 $\psi$ 的稠密性和局部平方可积性，这也给出第一腿向量值的推进不变性。按 $m,\mathbf p$ 分解，推进生成元为 $E_m\partial_{p_i}$，故在 $\mathbf p\ne0$ 上两根分布导数为零。该区域连通，且每个质量壳在 $\mathbf p=0$ 均无原子。得 (3)。

另外，(6) 对任意 $\chi$ 都有
$$
                        D_-(\xi)=D_+(-\xi).                          \tag{9}
$$
由 (3)，$D_+$ 是质量壳核的纯标量叠加，在类空域与其反向相同。对单质量壳可在类空向量取零时间的参考系，或由正深度的 Yukawa 核取类空边界；在类空紧集，高质量尾由指数衰减控制。于是 (9) 两侧同一单边谱且在类空开集相同。沿三根线性无关的未来类时方向依次用单边谱边界唯一性即得，见[局部零向量的论证](../../embedding/association/harmonic-commutator.md#局部零向量的使用)。对任意 $V$ 可由共同平移频率截断后在 Schwartz 拓扑中逼近，故保留 (9) 的分布等式。
