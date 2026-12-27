# 先读一条端臂后，用余图的一访换近端

研究推导，待复核。在纯圆周上给出无距离权、无体积误差的二次矩。也给出向三、四分量移用时所缺的单侧比较。这个办法不需要三枚时间彼此分离。

## 有限图的式子

取任意有限零场圆周铁磁图，半径可任意固定。用 $K_{xy}=\langle z_x\bar z_y\rangle$ 及 $H_{uv}(x)=\langle z_x^2\bar z_u\bar z_v\rangle$，$z$ 是带半径的复自旋。$b$ 为非负窗，$S_v=K_{vb}$。对每个 $x$ 选一张非负近端表 $a=a(x)$，记
$$
     X_x=K_{xa},\quad F_{xy}=H_{ya}(x),\qquad
                   J_{xy}(a,b)= C(2x-2y-a+b).
$$
$a,b$ 各作一次求和，$C$ 表相应的荷矩。令 $T_{xy}$ 为 $xy,xb,yb$ 三条指定连接的权，每条用**复腿**单位，即实空轴单位的二倍。则
$$
\boxed{\begin{aligned}
 X_x T_{xy}
 &\le C H_{ab}(x) H_{xb}(y)+ C S_x J_{xy}(a,b)\\
 &\quad + C K_{xy} S_x
     \sum_i a_i\big[\sqrt{K_{xi}S_y K_{xy}S_i}
                          +K_{xy}S_i+K_{yi}S_x\big] .
\end{aligned}}                                                     \tag{1}
$$
整盒窗 $b$ 的自配质量没有出现。

从 $y$ 到 $b$ 单独读[一条实际臂](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#普通链的绝对时间)，测度为 $\mu$，质量 $S_y$。余图的各平方半径减去此次的时间，读数加撇。于是
$$
       \int H'_{yb}(x)=2T_{xy},\qquad
       \int K'_{xy}=H_{xb}(y)/2,\qquad
       \int H'_{ya}(x)\le J_{xy}(a,b).
                                                                    \tag{2}
$$
省略积分的 $d\mu$。末式指定 $y$ 的一枚负腿接 $b$，另有两枚 $+x$ 分别接 $-y$ 和 $-a$，可逐条接回。在圆周上 $K',H'$ 均不超过原值，由各项的外半径及零场圆周 Ginibre。对每份余图用[一访换端 (3)](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#换端时的两项)给
$$
       X'_x H'_{yb}(x)
          \le 2 K'_{xy}H'_{ab}(x)+2 S'_x H'_{ya}(x).
$$
右边用 $H'_{ab}(x)\le H_{ab}(x)$ 和 $S'_x\le S_x$，然后积分得 (1) 前两项。为补回 $X_x-X'_x$，用 $0\le H'_{yb}(x)\lesssim K_{xy}S_x$。只须证明
$$
       \int(K_{xi}-K'_{xi})
          \le C\left(\sqrt{K_{xi}S_y K_{xy}S_i}
                          +K_{xy}S_i+K_{yi}S_x\right).
                                                                    \tag{3}
$$
写 $P=\int K'_{xi}$，这是 $xi,yb$ 的两条指定连接。$C(x-y-i+b)$ 除 $P$ 外只有 $xy,ib$，其质量至多 $C(K_{xy} S_i+K_{yi}S_x)$，因为可以单读 $C(x+i-y-b)$ 的两种外连，再用普通配对上界。而[四标签三角 (1)](../../../ising-to-o-n/work/large-charge/labelexchange.md#三角不等式)给
$$
         \sqrt{K_{xi} S_y}
             \le \sqrt{C(x-y-i+b)}+\sqrt{K_{xy} S_i}.
$$
可逐个 $b$ 的位置用此式，再按带权二范数求和。移项平方即为 (3)，从而有 (1)。

## 三维实际纯圆周

取原先验为单位圆的三维有限偶周期，普通键近零场参考点 $\beta_*$。采用[两端包络](double.md)的尺度，$b=\Sigma,\ a=\mathbf1_{Q_x}$，$Q_x=x+Q_R$，记 $X=X_R,\theta=m(R)/X$，$S_v=S$。下列纯圆周版本所用的[弱腿](../../../ising-to-o-n/work/non-gaussianity/twoplane/weak.md)以及[局部输运](../fieldpower/outer.md#弱腿一次矩的统一范围)都允许 $N=2$。实际需要的式子为
$$
 \begin{aligned}
        X_x&\asymp X,\qquad H_{ab}(x)\lesssim m(R) S ,\\
        \sum_x H_{xb}(y)&\lesssim\theta S^2,\\
        \sum_x F_{xy}^2/K_{xy}&\lesssim m(R)^2 S,\qquad
        \sum_x H_{xb}(y)^2/K_{xy}\lesssim\theta^2 S^3 .
 \end{aligned}
$$
这分别由[两端包络 (3)–(7)](double.md)给出，该段的推导仅用指定近域的局部输运、活动角交换和反射。还令 $S\gtrsim R^{1200}$。第一行小 $R$ 时只需放大常数。

若 $L\le\sqrt S$，则直接在[两空轴比较 (1)](pair.md)保留整盒 $\Sigma$。用[两端包络 (1)](double.md)及[平方和 (1)](shell.md)得 $\mathbf E D^2\lesssim \theta^2 S^2$，因为体积误差为 $O(V\sum p_x)\lesssim\theta^2 S^2$。切口不合并可用[端点窗口](window.md#路上的两枚编号)的证明。同样所用有限阶局部估计在纯圆周成立。

设 $L\ge\sqrt S$。则普通核满足
$$
        \sum_x K_{xy}^2\lesssim\sqrt S,\qquad
          \sum_x K_{xy}^{3/2}\lesssim S^{3/4}
$$
由周期红外和 Cauchy。为估 (1) 的第二项，用[六标签交换 (2)](../../../ising-to-o-n/work/large-charge/labelexchange.md#三角不等式)，
$$
 \begin{aligned}
   K_{xy}J_{xy}(a,b)
      &\le 2 H_{yy}(x) C(x-y-a+b)+2 F_{xy} H_{xb}(y),\\
   C(x-y-a+b)
      &\lesssim S\sum_{i\in Q_x}(K_{xy}+K_{xi}).
 \end{aligned}
$$
右边含有 $K_{xi}$ 的大项。所需的第一份配法是 $xy,ib$，另一份为 $xi,yb$，所以该上界中这一项真实存在。不能直接以 $R^3 K_{xy}$ 估计它。这里使用 $H_{yy}(x)\lesssim K_{xy}^2$ 以及[两端包络 (1)](double.md)中的
$\sum_x H_{yy}(x)/K_{xy}\lesssim\theta^2 S$。从而
$$
    \sum_x J_{xy}(a,b)
     \lesssim S R^3\sqrt S+ S X\theta^2 S
                  +m(R)\theta S^2
             \lesssim X\theta^2 S^2 .
$$
最后的乘积和用了上列两个平方和。由 (3) 对 $x$ 求和并乘 $K_{xy}$ 后，涉及 $K_{yi}$ 的项对 $i-x$ 固定用平移 Cauchy，其余用普通核的两个幂和。于是 (1) 得
$$
        \boxed{\qquad
        \sum_x T_{xy}
             \le C\theta^2 S^3+C S^2 R^3 S^{3/4}/X
             \lesssim\theta^2 S^3 .
        \qquad}                                                     \tag{4}
$$

按[实际时间与指定路](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#普通链的绝对时间)，两端在 $\Sigma$ 时以 $VS$ 归一，$T$ 为总时间，则 $\mathbf E T^2\lesssim\theta^2 S^2$。由等密度公式在每条步列有 $d$ 步时，$T\le\epsilon d$ 部分总质量至多
$$
       (6\beta/2)^d(\epsilon d)^{d+1}/(d+1)!
$$
，这里先固定起点、其余点放开，余图配分比至多一。取固定小 $\epsilon$ 后这个余项对 $d^2$ 可和，故同样有 $\mathbf E D^2\lesssim\theta^2 S^2$。

## 移向真实三、四分量

取[三、四分量的实际易面](triplet.md)参数，全部半径在一条臂删除后仍可用真实物理球面的剩余长度 $p_v=\sqrt{1-T_v}$ 读，见[计时前后的两次报告](../turn/length.md#两个标记)。余图键相应地乘 $p_i p_j$，被动场乘 $p_i$。式 (2)、(3) 以及 (4) 证明中的原图求和条件均保持。由[两轴交换](../stream/packet.md)余图的一访换端仍成立。余图配分比不超过一，因为作用逐实色展开后系数均非负。

待解决的是把圆周 Ginibre 对削弱半径的比较移入这一图。一个充分条件是对这些历史有
$$
        K'_{uv}\le K_{uv},\qquad H'_{ab}(x)\le C H_{ab}(x).
$$
其中第一个比较的常数一用来确保 $X_x-X'_x$ 逐项非负，不能略掉。条件于未删图所有活动半径后再删除角图上的一臂，确实有这些比较，但还要平均半径，不能把条件乘积读成原物理读数的乘积。
