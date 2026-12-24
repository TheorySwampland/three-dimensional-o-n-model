# 接触密度的剩余方差等于一枚圈上的两次交叉接触

**研究推导，待复核。** 用[接触密度](density.md)和[交叉矩 (5)](total.md#与第二个交点的交叉矩)的 W、三维 $\beta_*$ 偶周期选态及牛顿平台。固定有限 $N\ge3$，沿 $1<\rho<3/2$ 的二荷纪录，$g=g_R$，$b=b_R$，$b/g\to\zeta>0$。若 $\zeta=0$ 则已有 $M=0$，下述涉及除以 $\zeta$ 的判据不适用。

## 两处四荷的一个系数

用[位势展开 (2)](shift.md#位势的局部性)，取 $k=h=4$，保留 $l=2$ 的系数，记作 $c_2(x,y;4,4)$。沿共同子列固定[单点系数](product.md) $a_2=\alpha\zeta,\ a_4$。取共同端窗 $f$ 非零非负光滑紧支，$\int fGf=1$，$p=Gf$。两桥极限中的接触测度记为 $M=HJ$，$\vartheta=a_4/a_2^2$。设
$$
        D(x,y)=c_2(x,y;4,4)-72 a_4^2 G(x-y)^2 .
$$
只需按下述弱极限理解系数。则
$$
 \boxed{\quad
   \mathbb E[(M-\vartheta J)(dx)(M-\vartheta J)(dy)]
      = \frac{p(x)^2p(y)^2}{18\,\zeta^4}D(x,y)\,dx\,dy .
       \quad}                                                        \tag{1}
$$
$D$ 是半正定核，$|D(x,y)|\le C_K G(x-y)^2$ 在每个紧区 $K$ 几乎处处成立。因此，$H=\vartheta$ 在 $\mathbb P(d\omega)J_\omega(dx)$ 下几乎处处成立，当且仅当这个核为零。未断言 $D$ 逐点非负。

## 六条分段

取三枚复零向量 $v,w,u$，两两内积为正，可用共同实轴及与之正交的同一实平面上的三个不同单位方向。写 $\Phi(i)=\sqrt{2/g}\,s_i$，$X(u f)=R^{-3}\sum_k u\cdot\Phi(k) f(k/R)$。一条普通桥两端用 $\sqrt2$ 实色单位，端窗权 $f_R(k)=R^{-3}g^{-1/2}f(k/R)$。有限图上不再除以桥质量，指定配对只除一次原真空配分。记 $B_{ij}$ 为下述指定配对的质量，格点腿尚未乘 $g^{-1/2}$。

* 两段从 $i$ 到 $j$。
* 两段从 $i$ 到 $f_R$，两段从 $j$ 到 $f_R$。

三组各有四个编号端点，同组不能相配。故
$$
 \begin{aligned}
  \frac{\left\langle
        (v\cdot\Phi(i))^4(w\cdot\Phi(j))^4 X(u f)^4\right\rangle}
       {(v\cdot w)^2(v\cdot u)^2(w\cdot u)^2}
       &=\binom42^3(2!)^3\,g^{-4}B_{ij},\\
  \int T_i^1 T_i^2 T_j^1 T_j^2\,d\Pi_2 &=4B_{ij}
                                                 \qquad (i\ne j).
 \end{aligned}                                                       \tag{2}
$$
首式给每组先分出与另一组相连的两端，再分别配对。次式是[同点时间切口](../symmetric/shared.md#共同预算下的高阶上界)，每条桥上有两个访问顺序。同窗、无向，四个顺序组合的分段有完全相同的权。

当 $i/R\to x,\ j/R\to y,\ x\ne y$，首式左侧沿位势系数收敛的子列趋于
$$
                   4!\,c_2(x,y;4,4)\,p(x)^2p(y)^2 .
$$
确实 $\langle e^{tX(u f)}\rangle=1$，四次幂只能来自 $l=2$。为免假设两个位置同时有连续系数，可先选一个基准窗，在离开对角的紧区取 (2) 首式左侧除以 $4!\,p(i/R)^2p(j/R)^2$ 的格盒常值延拓的弱星极限。由[分离位置上的上界](density.md#极限的尖锐局部矩)有局部一致界，按可数个紧区穷竭即可。换任意另一端窗时两个商在这些紧区上一致相差 $o(1)$，否则抽取位置聚点及两窗的共同位势展开就矛盾。沿任一给定的接触联合极限也可再抽取这个子列。

以 $M_R=Y_R^{-1}\sum_i T_i^1T_i^2\delta_{i/R}$，$Y_R=R^3b^2$，由 (2) 和[接触的矩控制](density.md#极限的尖锐局部矩)，
$$
           \mathbb E M(dx)M(dy)
             = \frac{c_2(x,y;4,4)}{18\,\zeta^4}
                                      p(x)^2p(y)^2\,dx\,dy .
$$
这里没有对角质量。对 $J$，由[单桥二访](measure.md#交点局部时间)的平方得
$$
         \mathbb E J(dx)J(dy)
                 =4\alpha^4 G(x-y)^2 p(x)^2p(y)^2\,dx\,dy .
$$
交叉项用[同窗的交点恒等式](total.md#与第二个交点的交叉矩)。这就给出 (1)。核的上界用[尖锐二阶上界 (4)](density.md#极限的尖锐局部矩)，半正定由方差及 $p>0$。若核消失，依次取可数稠密的紧支测试即可认出两份随机测度相等。

## 用一枚真空圈连接两条桥

开出两条同窗桥之后，在末图上抽取[全体无色真空圈](../insert/sample.md#真空圈的大小)。对普通桥 $a$ 和其中一枚圈 $\gamma$，写
$$
       M_{a\gamma,R}(dx)=Y_R^{-1}
                         \sum_i T_i^a T_i^\gamma\,\delta_{i/R}(dx).
$$
期望仍用 $d\Pi_2$ 及这份条件抽样，$\kappa=N/2$。在有限图上有
$$
  \boxed{\qquad
     \mathbb E\,[M_R(dx)M_R(dy)]
       =\frac4\kappa\,
          \mathbb E\!\sum_\gamma
                M_{1\gamma,R}(dx)M_{2\gamma,R}(dy),
                    \qquad x\ne y .
        \qquad}                                                      \tag{3}
$$
确实给一枚圈各在 $i,j$ 放一次时间标记，就得到两条 $i$ 到 $j$ 的普通分段以及系数 $\kappa$。第一枚标记开根，第二枚切开，见[真空抽样 (2)](../insert/sample.md#真空圈的大小)。第一条普通桥只在 $i$ 切开，第二条只在 $j$ 切开。所余正是 (2) 中 $\kappa B_{ij}$。此式可另保留与分段配法无关的读数，例如全部分段的占用总和以及扣去它们以后的整张余图。

故沿上述极限，离对角的右侧如果在每个测试下达到把两次接触分别换为
$$
          \vartheta\,\alpha p(x)^2 L_\gamma(dx),\qquad
          L_\gamma=(R^3b)^{-1}\sum_i T_i^\gamma\delta_{i/R}
$$
所得的值，即可消去 $D$。确实[指定真空圈的二访极限](../saturation/loop/palm.md#指定真空表)在[零余核](../plateau/selector.md)下给
$\mathbb E\sum_\gamma L_\gamma(dx)L_\gamma(dy)\to\kappa\alpha^2 G(x-y)^2dx\,dy$，正好得到 $\vartheta^2\mathbb E J(dx)J(dy)$。这是对**两条不同桥在同一枚圈上**所需的交叉矩，仅有各自的混合一阶极限尚不够。
