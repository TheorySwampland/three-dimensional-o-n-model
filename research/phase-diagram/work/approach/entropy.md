# 用真实场路的熵传递活动二点的扩散尺度

研究推导，待复核。取[两块模型](profile.md)，$u=t=0$，$\gamma=\kappa+q\ge\kappa>0$，被动实场 $h Z$，$h>0$。两键在固定正紧区间，有限偶立方环面边长 $L$ 体积 $V$，位移距离取最大范数的周期最短值。令
$$
       K(x)=E_q X_0 X_x,\qquad \chi=\sum_x K(x),\qquad
       T=P_0\cdot P_{e_1}.
$$
$E_0$ 仅指 $q=0$，保留同一被动实场。用 $N=3,4$，本页实际上适用于任一 $N\ge3$，多余分量均在被动块。

## 结论

定义
$$
              d=3\gamma\log(\gamma/\kappa) E_q T
                        -V^{-1}\log(Z_q/Z_0).
$$
则 $0\le d\le C q^2+3q(E_q T-E_0 T)$。存在常数 $C$，使 $R\ge1$、$n\ge1$ 时有
$$
 \boxed{\quad
        \sum_{|x|_\infty>R}K(x)
          \le C \chi^2/n+
                C e^{Cqn} h^{-2}(d+R^{-2}) .
      \quad}                                                       \tag{1}
$$
若 $q=O(h)$、$h\downarrow0$，$h\chi$ 有界且 $E_q T-E_0 T\to0$，则
$$
          \lim_{A\to\infty}\limsup
                h \sum_{|x|_\infty>A/\sqrt h}K(x)=0.               \tag{2}
$$
确实令 $n=\lceil B/h\rceil$，则上极限至多 $C/B+C e^{C' B}/A^2$，先送 $A$ 再送 $B$ 至无穷。此处没有使用普通键偏导数的卷积上界。三分量只有一根被动轴，仍满足 (1)。

## 一份未加活动标签的图

在实坐标配对展开中，普通键逐颜色记录副本和配对，$Z$ 色场腿也带编号，场端开链和闭圈均保留，得归一化概率 $\mathbb P_q$。改变 $q$ 只给每步活动色普通边副本乘 $\gamma/\kappa$，故 $V^{-1}\operatorname{Ent}(\mathbb P_q\mid\mathbb P_0)=d$，活动副本数均值为 $3V\gamma E_q T$。原自旋压强对 $q$ 凸，且 $\gamma\log(\gamma/\kappa)\le q+Cq^2$，给出上界。

对任意 $|f_i|\le1$ 的实表，在各条场端开链 $(a,b)$ 上各计一次，含零步。则
$$
    \log\mathbb E_0\prod_{(a,b)}\cosh(f_a-f_b)
                             \le C\sum_{i\sim j}(f_i-f_j)^2 .       \tag{3}
$$
只在此处使用各向同性参考图。确实将场换为 $h(\cosh f_i\,Z_i+\mathrm i\sinh f_i\,X_i)$，对同一份普通配对逐链求色，闭圈不变，每条开链的场向量双线性收缩正给所写因子。从积分看，在各点 $Z,X$ 平面作相应虚转角消去场方向，边上的双曲余弦减一至多为 $C(f_i-f_j)^2$，双曲正弦项是纯虚，取绝对值得 (3)。换元先在所有实转角上做，再由整函数延拓，故没有移动球面积分域的问题。$N=3$ 也未额外添轴。

因 $|f_a-f_b|\le2$，$\log\cosh(f_a-f_b)\ge c(f_a-f_b)^2$，由熵变分得
$$
      \mathbb E_q\sum_{(a,b)}(f_a-f_b)^2
                 \le C V d+C\sum_{i\sim j}(f_i-f_j)^2.             \tag{4}
$$
为抽取距离，若 $R<L/2$，可取周期频率 $f_i=\cos(k i_\alpha+s)$，对 $s$ 均匀平均，$\alpha$ 在三方向均匀，$k=2\pi l/L$，$1\le l\le\lceil 2L/R\rceil$ 均匀，允许重复频率。右端第二项至多 $C V/R^2$。左端若某一坐标周期差 $j>R$，则该方向的余弦平均绝对值至多 $1/(\lceil2L/R\rceil|\sin(\pi j/L)|)\le1/4$。所以两端相距超过 $R$ 的场路期望数至多 $C V(d+R^{-2})$。$R\ge L/2$ 时显然。

## 换色，随后截断步数

以 $\Pi_{0x}$ 记插入 $X_0 X_x$、按原配分除过的非负路权，质量 $K(x)$，特指两枚标签之间的普通路，步数为 $D$。抽出一条 $Z$ 场路的两枚场腿，将该路换成 $X$ 色，按[真实配对换色](../stream/packet.md#一个保留长度的等式)得到
$$
      \mathbb E_q\#\{(a,b):|a-b|_\infty>R\}
              =\frac{Vh^2}{2}\sum_{|x|_\infty>R}
                             \Pi_{0x}[(\kappa/\gamma)^D].           \tag{5}
$$
系数二来自场路的两个方向，两端的标号选择抵消场腿阶乘。于是 (1) 中 $D\le n$ 部分已由 (4) 支付。

另一部分用
$$
       \sum_x\Pi_{0x}[D]
         =\gamma\sum_x\sum_{(i,j):i\sim j}
                   E_q[X_0 X_i Y_j Y_x]\le C\chi^2 ,               \tag{6}
$$
此处 $(i,j)$ 为有向邻边。确实在标记路上从 $0$ 向 $x$ 指定一次过边，断开此副本并把后半路换成另一根活动色 $Y$，两段的颜色强制所需的互连，未断边的阶乘不变。四位重合亦按标签身份操作。由[有垂直实场的四点 (5)](../../../ising-to-o-n/work/continuity/charge-mass.md#二有垂直实场的切面与四点)背后的[两种跨组配对 (2)](../../../ising-to-o-n/work/continuity/cut.md#两个交叉配对)，
$$
         0\le E_q[X_0 X_i Y_j Y_x]
                   \le 2[K(i)K(x-j)+K(j)K(x-i)] .
$$
所引证明在本图不变，因另加任意有号 $X$ 场后，$Y$ 仍是[实场协方差比较 (1)](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)中的等号方向，最强的两根轴正是 $X,Y$。无 $X$ 场时关于这两轴共同旋转不变，所有实色配对非负。按三角不等式估计四点再对 $i,j,x$ 求和即证 (6)。这控制的是指定路本身的步数，不包括加路后其它闭圈数的变化。用 $D/n$ 支付长路即得 (1)。
