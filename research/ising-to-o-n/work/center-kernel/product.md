# 使真实中层逐点独立的高斯分解

取横截面 $\Lambda$，$d=N|\Lambda|$，自旋层 $x\in E=(S^{N-1})^\Lambda$ 看成 $\mathbb R^d$ 向量。记 $H$ 为水平邻接矩阵张量 $I_N$，每条无向边在矩阵中有两个方向。实层转移为
$$
      T(x,y)=U(x)e^{\beta x\cdot y}U(y),\qquad
                        U(x)=e^{\beta x^{\mathsf T} H x/4}.
$$
参考律 $\sigma$ 为球面乘积。以下给出[左右不同的正分解](directed.md)的一族。固定横截面和 $\beta>0$，暂不需要上界。

## 一　分解与中间层的真分布

取任意实对称正定 $d$ 阶矩阵 $D$。高斯变量 $z$ 以标准高斯概率 $\tau$ 为参考。置
$$
 \begin{aligned}
  A(x,z)&=U(x)
       \exp\left(\sqrt\beta\,x^{\mathsf T}D^{1/2}z
                                    -\tfrac{\beta}2 x^{\mathsf T}D x\right),\\
  B(x,z)&=U(x)
       \exp\left(\sqrt\beta\,x^{\mathsf T}D^{-1/2}z
                                    -\tfrac{\beta}2 x^{\mathsf T}D^{-1}x\right).
 \end{aligned}                                                        \tag{1}
$$
则 $AB^*=BA^*=T$，因为对 $z$ 的积分只留下交叉项。对相邻实层 $X,Y$ 用 $A,B$ 的顺序，真实中间变量是
$$
          Z=\sqrt\beta(D^{1/2}X+D^{-1/2}Y)+G,
                     \qquad G\sim\mathcal N(0,I_d)                  \tag{2}
$$
且 $G$ 独立。故 $D=I$ 是[两个中点比较](../center-plane/geodesic.md)的情形。单个 $A,B$ 的自耦合核现在一般不同。

在任何固定横截面和有限 $D$ 下，$\log A,\log B$ 及各个混合核的对数至多关于高斯变量线性增长。$Z$ 的边缘有二阶矩及有限高斯相对熵。在固定边缘的各个优化中，耦合紧且对数权一致可积，按实层或高斯层补入条件律的链式法则均适用。特别 (1) 的非紧空间符合[变分公式](directed.md#一半步及其两种自耦合)的论证。对于 $V_A(\rho)$ 中还需优化的实层，固定 $\rho$ 后线性项同样一致可积，$\tfrac12D(p\Vert\sigma)$ 和互信息均下半连续，可取极小；$B$ 同理。

## 二　消去全部水平键

选 $D$ 满足
$$
                  D+D^{-1}=H+c I_d                                   \tag{3}
$$
其中 $c>6$。因 $\|H\|\le4$，可以在 $H$ 的每个特征空间上选两个正实根之一。具体地，令
$$
              d_\pm(v)=\tfrac12(v\pm\sqrt{v^2-4}) .
$$
对 $H$ 的特征值 $h$ 用 $d_+(c+h)$ 或 $d_-(c+h)$，也可在同一个特征空间的正交分量上分别选择。逆矩阵就是反选。对固定的 $c$，这些矩阵及其逆的范数一致有界。

同向连续两步 (1) 之间，$z$ 连到 $B$，$w$ 连到 $A$，于是
$$
 \boxed{\quad
  K_{BA}(z,w)=(B^*A)(z,w)
   = e^{-\beta c|\Lambda|/2}
          \prod_{i\in\Lambda}\Phi_N(h_i),\qquad
        h=\sqrt\beta(D^{-1/2}z+D^{1/2}w).
 \quad}                                                              \tag{4}
$$
这里 $\Phi_N(h_i)=\int e^{h_i\cdot s}d\sigma_N(s)$，$\sigma_N$ 为单点球面概率。事实上在 $B(x,z)A(x,w)$ 的指数中，二次项为
$\tfrac\beta2 x^{\mathsf T}(H-D^{-1}-D)x$，故在整个实层空间上是常数。给定 $z,w$，中间的球面自旋就严格独立，各自只受 $h_i$ 作用。即使改动两个高斯层的外部，给定它们后的这个结论也不变。若 (3) 右边的 $cI_d$ 换成按格点分块的 $c_i I_N$，只要右边至少为 $2I_d$，同一构造成立，前因子相应换成 $\exp(-\beta\sum_i c_i/2)$。

在[跨步比较 (5)](directed.md#三同步比较)中，若相关的三次分解都取相同的 (1)，三个代价 $S_{BA}$ 的交叉核全部是 (4)。不过扣除的两侧项用的是 $K_{BB}$ 和 $K_{AA}$，两者不一定有此分解。因此这里的逐点独立指给定两个中间变量的实际实层，未声称任何自耦合也逐点独立。

## 三　混合导数

令 $M(h)$ 按格点分块对角，$i$ 处为单点场 $h_i$ 下自旋的协方差。写 $J(z,w)=\nabla_z\nabla_w\log K_{BA}(z,w)$，第一下标为行。由 (4) 有
$$
   J(z,w)=\beta D^{-1/2}M(h)D^{1/2},
              \qquad 0\preceq M(h)\preceq N^{-1}I.
$$
上界见[单点线性方差](../center-plane/pair.md#带权梯度)。所以即便取不同的 $z,w$，
$$
 \boxed{\quad
   \|J(z_1,w_1)\cdots J(z_k,w_k)\|_{\rm op}
          \le \sqrt{\|D\|\|D^{-1}\|}\,(\beta/N)^k .
 \quad}                                                              \tag{5}
$$
中间各对 $D^{1/2},D^{-1/2}$ 完全相消。若全用大根，令 $c\to\infty$，前因子趋于一，一致于截面。在 $\beta\le\beta_{\rm ord}$ 时，可用 $\beta/N\le0.2529$。不过 (5) 不含实际迭代中中间边缘的再加权，不能由此直接断定长柱的相关沿时间衰减。

此外可从 $\log K_{BA}$ 扣去两个单侧二次项，
$$
      \log K_{BA}(z,w)
       -\tfrac{\beta}{2N}(z^{\mathsf T} D^{-1}z+w^{\mathsf T}D w)
       =\text{常数}+\tfrac{\beta}N z\cdot w
         +\sum_i\left[\log\Phi_N(h_i)-\frac{|h_i|^2}{2N}\right].
$$
方括号是凹函数。单侧权在 (2) 型混合代价中消去时，也须在两种自耦合中用相应的单侧权。此处的凹性同样没有给中间真实边缘的全局对数凹性。
