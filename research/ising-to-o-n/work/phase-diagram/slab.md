# Q1　平板变温与一条开链的配分比

固定 $N\ge3$ 和任意有序逆温 $\alpha$。用原温度的同一对图律检验所有 $\theta>\alpha$。只在厚度 $n$ 的平板增大耦合。和[盒内变温](transfer.md)相比，这里读出一个单点磁化比，无须标记宏观环、平均观察点或对配分比取体积次根。

## 一　两份原温度的图律

横截面为偶边长 $L$ 的二维方环面，面积 $A=L^2$。纵向先取无限长圆柱。纵场 $h_L=L^{-1/2}$ 沿 $X$，处处相同。先在全圆柱用 $\alpha$。指定点的纵坐标为 $i$，横坐标为零。取两种图律。

* $\mathbb P_L$ 为通常的正场配对图。
* $\mathbb R_{L,i}$ 在指定点额外插入一个 $X$ 标签再归一化。该标签沿配对接到一个纵场腿。在有限图上，删掉这条链后其余图的球面分母仍按两者合计的访问数计算。

这两个律均可先取纵向有限周期图再令纵长趋于无穷。只用有限边集的副本数，所需的指数矩都由下文的转移表示确定。令 $M_L$ 为原磁化。对 $n\ge2$，定义
$$
 B_{n,L}(s)=
    \exp\left\{s K_{\rm full}+
                 \log\frac{1+e^s}{2}\ K_{\rm end}\right\},
 \qquad s=\log(\theta/\alpha).
$$
$K_{\rm full}$ 计层 $0,\ldots,n$ 之间的纵键及层 $1,\ldots,n-1$ 内的横键，$K_{\rm end}$ 计层 $0,n$ 内的横键。每个副本计一次。写
$$
 R_{n,L,i}=\frac{\mathbb E_{\mathbb R_{L,i}} B_{n,L}(s)}
                 {\mathbb E_{\mathbb P_L} B_{n,L}(s)},\qquad
                    d_i=\min(i,n-i).
$$
取 $0\le i\le n$。对固定目标温度，沿 $L\to\infty$ 取整个可数数组 $(R_{n,L,i})_{n,i}$ 的任一同时聚点 $(R_{n,i})_{n,i}$，然后才把观察层到两个端面的距离送往无穷。

**定理。** 有 $M_L\to m_*(\alpha)>0$，上述聚点存在且每一个都满足
$$
 \boxed{\quad
 \lim_{D\to\infty}\ \sup_{n,i:\,d_i\ge D} R_{n,i}
                  \le\frac{m_*(\theta)}{m_*(\alpha)} .
 \quad}                                                              \tag{1}
$$
特别地，若重入，两份配分的比在所有深层都趋零。若目标温度的零场点积二点 $g_\theta$ 可和，令
$$
 \kappa_\theta=\liminf_{r\to\infty}
     -\frac1r\log\max_{|x|_\infty=r}g_\theta(x)>0 .
$$
则对每个 $0<\lambda<\kappa_\theta$，更有
$$
 \boxed{\qquad R_{n,i}\le C e^{-\lambda d_i}\quad(0\le i\le n).
 \qquad}                                                            \tag{2}
$$
这里 $C$ 可依赖聚点和 $\alpha,\theta,\lambda$。正指数来自[切面收缩](../continuity/cut.md)。由[横动量表示](crowd.md)，定义中最大值也可直接用 $g_\theta(r e_1)$。

## 二　转移与端面代价

一层自旋记作 $\sigma$，参考概率为单点球面概率的乘积，$U(\sigma)$ 为层内横键点积和，$X(\sigma)$ 为层内纵向自旋分量和。取对称转移核
$$
 T_{b,h}(\sigma,\tau)=
 \exp\left\{b\sum_x\sigma_x\cdot\tau_x+
 \tfrac b2[U(\sigma)+U(\tau)]+\tfrac h2[X(\sigma)+X(\tau)]\right\}.
$$
这是紧、自伴、半正定算子，因耦合指数按非负张量幂展开，两侧是同一乘子。连续严格正核保证最大特征值简单且有严格正的单位特征函数。记 $f_L$ 为 $T_{\alpha,h_L}$ 的此函数，$T=T_{\theta,h_L}$，$\rho=\|T\|$。在下式中两端外侧的投影恰由无限长圆柱给出，
$$
               Z_n=\langle f_L,T^n f_L\rangle .
$$
具体地在周期图长为 $l$ 时，改温后配分为 $\operatorname{Tr}(T^n T_{\alpha,h_L}^{l-n})$。固定 $n,L$ 除以原转移最大特征值的 $l-n$ 次幂取极限即为 $Z_n$，插入有限段有界观测同理。由图展开，平板变温后第 $i$ 层磁化 $M_{n,L,i}$ 恰为
$$
                    M_{n,L,i}=M_L R_{n,L,i}.                        \tag{3}
$$
这是分别对带标签与不带标签的配分改权，端层横耦合为 $(\theta+\alpha)/2$。所有强度都为正。对有限边集再任意改强都仍有转移极限，所以两种副本数律的矩母函数确实收敛。

对固定 $b$，圆柱每点压强 $A^{-1}\log\|T_{b,h}\|$ 与全空间压强 $p_b(h)$ 的差为 $O_b(1/L)$。把大横截面分成 $L$ 宽的小环面，每点只改 $O(1/L)$ 条有界边，先令纵长再令横截面趋于无穷即可。用 $0,h_L,2h_L$ 的两条割线夹住原磁化，误差 $O(1/(Lh_L))$ 趋零，由[零场支撑式](../os/vector/trade.md)得 $M_L\to m_*(\alpha)$。所以 (3) 的非负比值有一致上界，聚点存在。

令
$$
                  c_{j,L}=A^{-1}\log(Z_j/\rho^j).
$$
由正谱它从零开始不增，且 $c_{j,L}\ge-C_{\alpha,\theta}$。后一式因 $Z_j/\rho^j$ 至少为两单位正主特征函数的内积平方，核逐点介于 $e^{-CA},e^{CA}$ 使每个特征函数的最大最小值之比至多 $e^{2CA}$。沿所选数组聚点再取子列，使所有 $c_{j,L}$ 同时趋于 $c_j$，并使每个固定厚度的自旋局部律收敛。于是 $c_j\downarrow c_\infty>-\infty$。这个极限次序很重要，单调有界本身不给出对横截面一致的收敛速度。

## 三　每个深层的局部极限

记上述平板极限为 $\omega_n$。证明以任意 $d_i\to\infty$ 的层为原点所见的每个局部聚点都是 $\theta$ 的**全平移不变** Gibbs 态。DLR 性质由局部规格立即得到。需要证明纵向平移不变，不能只对层号求平均。

取实连续局部读数 $F$，以第 $i$ 层为原点，支撑严格落在 $k$ 步转移的内部，$k$ 固定。记这段前后各有 $a,b$ 步，$n=a+k+b$。在此段的核 $T^k$ 内部积分中插入
$$
                 \exp\left(t\sum_{x\text{ 横向}}F\circ\tau_x\right)
$$
得到算子 $D(t)$，平移遍及整层。由横向平移不变、Jensen 及 Cauchy–Schwarz，
$$
 t\langle F\rangle_{n,L,i}\le
 A^{-1}\log\frac{\|D(t)\|}{\rho^k}
       +\frac{c_{2a,L}+c_{2b,L}}2-c_{n,L}.                         \tag{4}
$$
确实左右向量分别是 $T^a f_L,T^b f_L$，范数平方为 $Z_{2a},Z_{2b}$。对固定 $n$ 先取横截面极限，随后 $d_i\to\infty$ 时，最后三个端面项之和趋零。

为计算第一项，在 $2k$ 层的周期格上每周期放两份横向平移和，一份在前半段，另一份是后半段的纵向镜像。令 $p_F(t)$ 为在 $\theta$ 零场背景上每格点的此周期扰动压强。则
$$
             \lim_L A^{-1}\log\frac{\|D(t)\|}{\rho^k}
                        = k[p_F(t)-p_F(0)] .
$$
事实上把 $D(t)^*D(t)$ 重复 $q$ 次取迹，正好得到上述两种方向交替的圆柱配分（仍有场 $h_L$）。对数除以 $2kqA$，先令 $q\to\infty$ 即为 $\log\|D(t)\|/(kA)$。横截面拼接误差仍为 $O_{F,k,t}(1/L)$，撤场误差至多 $h_L$。无需假定 $D(t)$ 对称。

用 $\mathcal G_\theta$ 表示全平移不变的零场 Gibbs 态。由周期扰动的变分原理，
$$
                  k p_F'(0+)=\max_{\nu\in\mathcal G_\theta}\nu(F).
                                                                        \tag{5}
$$
说明两个细节。把每 $2k$ 层归成一胞，右导数为零扰动时胞平移不变平衡态中每点扰动均值的最大值。也可从正参数极大态抽极限，零扰动极大性由熵上半连续得到。零扰动时每个这样的 Gibbs 态 $\eta$ 其实全平移不变。把它的 $2k$ 个纵向平移等权平均为 $\bar\eta$，则 $\eta\le 2k\bar\eta$。由[球面分类](../continuity/sphere.md)和[纯性](../continuity/glue.md)，$\bar\eta$ 的平移遍历分量是混合态，故在胞平移子群下仍遍历。于是任何胞平移不变且绝对连续于 $\bar\eta$ 的概率都只是在这些分量上改混合权。具体地，其密度在子群下不变，在几乎每份分量上为常数。因此 $\eta$ 本身也全平移不变。各分量在纵向镜面下不变，因为反射不改磁化向量而该向量唯一确定分量。故每个胞内两处读数均值相同，每格点扰动均值是 $\nu(F)/k$，证明 (5)。

对任何深层聚点 $\omega$，取 (4) 的上述极限后令 $t\downarrow0$，得
$$
                        \omega(F)\le\max_{\nu\in\mathcal G_\theta}\nu(F).
$$
对任意局部 $H$ 取 $F=\pm(H-H\circ\tau_{e_3})$ 就证明纵向不变性。取 $F=X_0$，结合 (3) 得 (1)。取任意固定点积及其相反数，由所有分量对点积给出相同读数，还得到
$$
 \lim_{D\to\infty}\sup_{n,i:\,d_i\ge D}
   \left|\omega_n(s_{(0,i)}\cdot s_{(0,i)+x})-g_\theta(x)\right|=0
                      \qquad(x\text{ 固定}).                        \tag{6}
$$
这里 $(0,i)$ 指横坐标为零的点。本节没有假定一般非平移不变 Gibbs 态的分类。

## 四　逐层切开通往纵场的路径

记 $m_{n,i}=\omega_n X_{(0,i)}\ge0$。在有限周期圆柱加一个公共球面点 $o$，从每点到 $o$ 连强度 $h_L$ 的边，转成零场。到 $o$ 的点积二点即原单点磁化。以 $z=(0,i)$ 为中心，对半径 $r$ 的立方体 $Q$ 使用[首次出割](../continuity/cut.md)。场边不能用强度有下界的邻点比较，直接每个四腿矩用一估计，它们对上界合计至多 $N |Q|h_L$。格边用该文 (2)–(4)，只需格边的邻点比较，所涉移动点的入射总强度至多 $6\max(\alpha,\theta)+1$，无需控制 $o$ 的入射强度。依次取纵长、横截面极限，得
$$
 m_{n,i}\le C_0\sum_{x\in Q,\,y\notin Q,\,x\sim y}
            \omega_n(s_z\cdot s_x)\,m_{n,y_3},
                        \qquad d_i\ge r+2 .                          \tag{7}
$$
$C_0$ 与 $r,n$ 无关。

给定 $0<\lambda<\kappa_\theta$，先固定足够大的 $r$，使得
$$
 C_0\cdot 6(2r+1)^2\max_{|x|_\infty=r}g_\theta(x)
                      <\tfrac12 e^{-\lambda(r+1)} .
$$
用 (6) 取 $D\ge r+2$，使 $d_i\ge D$ 时 (7) 的系数和至多 $e^{-\lambda(r+1)}$。每步至多损失深度 $r+1$，故迭代 $\lfloor(d_i-D)/(r+1)\rfloor+1$ 步，再用磁化至多一，即得 (2)。不要求沿途只向某一个端面移动。

## 五　须控制的负响应

固定 $n,L,i$，把两图律分别按 $B_{n,L}(v)$ 倾斜归一，记为 $\mathbb R^v,\mathbb P^v$。令
$$
                     K(v)=K_{\rm full}+\frac{e^v}{1+e^v}K_{\rm end}.
$$
有精确公式
$$
 -\log R_{n,L,i}=
 \int_0^s\big(\mathbb E_{\mathbb P^v} K(v)
                  -\mathbb E_{\mathbb R^v} K(v)\big)\,dv .          \tag{8}
$$
因此若 $\alpha$ 有序而 $\theta$ 无序，沿每份同时聚点，取中层 $i=\lfloor n/2\rfloor$，式 (8) 先取横截面子列极限再令 $n\to\infty$ 必趋正无穷，允许某个内极限已为正无穷。若 $\chi_\theta<\infty$，除以 $d_i$ 后下极限至少为 $\kappa_\theta$。只要在任一份同时聚点上沿某列深层把净亏损控制在常数以内，就得到 $m_*(\theta)>0$。在可和区，排除线性亏损已经足够。真正的阻碍仍是增大耦合时，额外开链周围的其它副本怎样重新分布。
