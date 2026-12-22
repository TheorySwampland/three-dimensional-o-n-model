# 任意分量的横向三阶符号与当前点径向导数

**研究推导，待复核。** 任意有限铁磁图、零场，固定整数 $N\ge2$，自旋平方半径表为 $q>0$，每根磁腿均含实际半径。取两个正交实坐标 $Y,X$，这里 $Y$ 用作纵轴，$z=Y+\mathrm i X$。写
$$
      V_q(g,h)=\langle Y_gY_h\rangle_q,\qquad
      U_i(f,f)=\langle z_f^2\bar z_i^2\rangle_q .
$$
取非负窗 $f$。从 $i$ 读一条真实终点窗为 $f$ 的普通球面桥，按其质量归一为概率，$V_q(i,f)>0$ 可以任意小。记
$$
      V=V_q(f,f),\qquad
      D_i=V-\mathbb E^q_{if} V_{q-T}(f,f),\qquad
      J_i=\frac{U_i(f,f)}{4q_i}.
$$
$T$ 为所读桥的全程实际时间。$J_i$ 则是另一条**未归一** $f,f$ 单实轴桥在 $i$ 的时间质量除以 $q_i$，见[一次切口](active.md#普通链的绝对时间)。

## 结论

对所有 $N$ 如上有
$$
 \boxed{\begin{aligned}
         D_i&\ge J_i,\\
         D_i+(N-1)J_i&\ge \frac{2N^2}{N+2}\frac{V_q(i,f)^2}{q_i},\\
       q_i|\partial_{q_i}V_q(f,f)|
                    &\le \frac{(N+2)(2+\sqrt N)}4 D_i .
 \end{aligned}}                                                     \tag{1}
$$
前两式特别给出 $D_i\ge 2N V_q(i,f)^2/((N+2)q_i)$。这里主桥的终点窗和探针窗必须相同，本证明不使用一般球面上的增边比较。$N=3,4$ 时，[整张平衡荷表 (1)](charge.md#当前点的直接代价)允许终点和探针分开；[双向导数 (1)](slope.md#普通两点和一枚标记)还可直接只付 $J_i$。

## 一个带任意纵向背景的三阶符号

暂在任意球面图加沿 $Y$ 的非负纵向实场 $h$。定义
$$
     L(a,b)=\log\left\langle
                 \exp\left(\sum_j (a_j z_j+b_j\bar z_j)\right)
                                              \right\rangle_0 .
$$
下标 $a_v$ 指正源沿实向量 $v$ 的偏导，$b_v$ 指负源的同类偏导。在 $a=b=h/2$ 对任意实 $v$ 和非负 $g$，
$$
       L_{a_v a_v a_g}\ge0,\qquad
       L_{a_v a_v b_g}\le0,\qquad L_{a_v a_v}\le0.                  \tag{2}
$$
前两项作为 $v$ 的二次型有确定符号，允许带号 $v$ 很重要。

证明用[平面荷源的稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)。先给 $h$ 各点加任意小正背景。把每个逼近多项式的负源换成倒数并乘足够次幂，得到齐次实稳定多项式
$$
               p(a,y)=\prod_j y_j^{m_j}\,Z_{\rm app}(a,1/y)
$$
且系数非负。齐次性来自正负总次数相等。具体也可从 $Z_{\rm app}(-\mathrm i a,-\mathrm i b)$ 在两组变量上半平面无零出发，取 $b_j=-1/y_j$，总次数配平消去相位。

若 $x$ 是全部坐标严格正的向量，$d$ 任意实向量，$w$ 非负，则
$$
        D_w\log p(d+s x)=\sum_j\frac{c_j}{s-s_j},
                             \qquad c_j\ge0,\qquad s_j\in\mathbb R .
$$
确实分母只有实根，分子次数严格较低；在 $\Im s>0$ 时按新增变量 $u$ 对 $p(d+s x+u w)$ 取原点对数导数，虚部非正。因为 $u$ 的根均在闭下半平面。从实极点周围的小上半圆即知约去公共项后的极点全是一阶且留数非负。由齐次性，
$$
         D_w\log p(x+t d)=\sum_j\frac{c_j}{1-s_j t}.
$$
取二次导数得 $D_d^2D_w\log p(x)\ge0$。$d$ 只作用于正源，$w$ 分别取作用于 $a$ 的 $g$ 及作用于 $y$ 的 $(g_j y_j^2)_j$，后者在原负源上给 $-g$，额外的幂在取正源导数时消失。二次导数符号由 $p(x+t d)$ 只有实根得到。过紧集一致逼近，再撤掉小背景即证 (2)。

令 $U=Y_f,\ M=X_f$，暂按实场取期望，置
$$
    C=\operatorname{Cov}(U,M^2),\qquad
    k=\mathbb E(U-\mathbb E U)^3,\qquad
    G=\mathbb EM^2-\operatorname{Var}U .
$$
关于 $X$ 的反号对称及 (2) 给
$$
         G\ge0,\qquad k-3C\ge0,\qquad k+C\le0 .
$$
因此 $C\le0$，亦即任意非负背景 $h$ 下，横向同窗二点
$\langle X_f^2\rangle_{h+s f}$ 随 $s\ge0$ 不增。还得到
$$
          0\le -k-C\le -k-(N-1)C .                                \tag{3}
$$
这些式子加上 $U$ 的任意确定平移仍成立。

## 固定活动点的方向

回到零场原图。固定点 $i$ 的方向为纵轴正向，令 $r=\sqrt{q_i}$，$c=r f_i$。其余点的律恰为删去 $i$ 的图加纵场 $h_j=r J_{ij}$。仍写 $U=Y_f$，包括常数 $c$，$M=X_f$ 不含 $i$ 项。下文 $\mathbb E$、累积量及 $C,k,G$ 均按此固定方向的律取。令
$$
      m=\mathbb E U,\qquad P=\mathbb E U^2,\qquad Q=\mathbb E M^2 .
$$
对整体方向转回平均，有
$$
     V=\frac{P+(N-1)Q}{N},\qquad
     V_q(i,f)=\frac{r m}{N},\qquad
     J_i=\frac{2(P-Q)}{N(N+2)}=\frac{2(m^2-G)}{N(N+2)} .             \tag{4}
$$
末式因给定 $i$ 点单位方向 $n$ 时整组 $f$ 向量的二阶矩阵为
$Q I+(P-Q)nn^{\mathsf T}$，而均匀方向满足
$\mathbb E_n|n_Y+\mathrm i n_X|^4=8/[N(N+2)]$。特别 $m>0$。

给主桥纵轴色，将另两根 $f$ 腿染横轴色。[正交配对](../tensor/passive.md#不带标记)或直接球面配对展开给
$$
 \begin{aligned}
      \mathbb E_{if}^q V_{q-T}(f,f)
       &=\frac{\langle Y_iY_f X_f^2\rangle_q}{V_q(i,f)}\\
       &=\frac{\mathbb E U^3+(N-1)\mathbb E(UM^2)}{(N+2)m}.
 \end{aligned}
$$
第二行是在共同方向平均中使用
$\mathbb E_R[(R n)_Y(R v)_Y(R v)_X^2]=(n\cdot v)|v|^2/[N(N+2)]$。代入 $P,Q$ 及 $k,C$ 得到
$$
 \boxed{\quad
       D_i=\frac{2\{m^2+(N-1)G\}}{N(N+2)}
                  +\frac{-k-(N-1)C}{(N+2)m}.
 \quad}                                                            \tag{5}
$$
结合 (3)、(4) 即证 (1) 前两行。以下把 (5) 右侧两项分别记为 $D^{(1)},D^{(2)}$。

## 控制改变纵场方向的导数

令 $H=Y_h,\ K=X_h$，只在删点图上取值。记三阶联合累积量为 $\operatorname{cum}$，定义
$$
     A=\operatorname{cum}(U,U,H),\qquad B=\operatorname{Cov}(M^2,H),
     \qquad m_0=m-c\ge0,\qquad R=\operatorname{Cov}(U,H).
$$
把删点图的所有方向在 $X,Y$ 平面中一起转动，取转动生成元满足 $X\mapsto Y,\ Y\mapsto-X$。作用中 $H$ 的导数为 $-K$。对 $M$、$M(U-c)$、$M H$ 分别求导，得到
$$
 \begin{aligned}
        \mathbb E MK&=m_0,\\
      \operatorname{cum}(U,M,K)&=-G,\\
      \operatorname{cum}(H,K,M)&=R-m_0 .
 \end{aligned}                                                       \tag{6}
$$
例如第二项由 $\mathbb E[KM(U-c)]=\mathbb E[(U-c)^2-M^2]$ 再减均值得到。

还有 $|R|\le m_0$。确实沿纵场 $s h$，删点图的 $\langle Y_{f\setminus i}\rangle_{s h}$ 是 $s$ 的正实部函数，指 $\Re s>0$ 时该函数的实部非负。由[实源锥管](../../continuity/cone-source.md#实铁磁图)沿新增非负实源取对数导数即可，零场坐标先给微小背景再取限。也可在[单标签交错](tilt.md#与普通源相同的交错)中取磁窗为 $h$，外腿为删点后的 $f$。当 $s=1$ 的值 $m_0>0$ 时，右半平面到自身的 Schwarz 引理给出导数绝对值至多 $m_0$，此导数正是 $R$。若 $m_0=0$，实部最小值原理给恒零；$h=0$ 时也直接成立。

在 (2) 中方向 $f$ 一律限制在删点图。由 (6)，
$$
 \begin{aligned}
       L_{a_f a_f a_h}&=A-B+2G\ge0,\\
       L_{a_f a_f b_h}&=A-B-2G\le0 .
 \end{aligned}
$$
故 $|A-B|\le2G$。互换 $f,h$ 后，两个三阶导之差为 $4(m_0-R)$，从而
$$
               0\le-L_{a_h a_h b_f}\le 4(m_0-R)\le8m .
$$
而 $L_{a_f a_h b_f}=A+B$，两个只含一次 $M$ 和一次 $K$ 的项相消。用 (2) 的负号二次型作 Cauchy，
$$
      |A+B|^2
         \le (-L_{a_f a_f b_f})(-L_{a_h a_h b_f})
         \le 8(N+2)m^2 D^{(2)} .                                   \tag{7}
$$
最后一步用了 (3)、(5)。

改变 $r$ 同时线性改变 $c,h$，故
$$
       2q_i\partial_{q_i} V
         =\frac{2m(c+R)+A+(N-1)B}{N}.
$$
由 $|c+R|\le m$ 及 (7)，
$$
 \begin{aligned}
   q_i|\partial_{q_i}V|
      &\le \frac{m^2}{N}+\frac{N-2}{2N}G+\frac14|A+B|\\
      &\le\frac{N+2}{2}D^{(1)}
          +\frac{N+2}{2}\sqrt{N D^{(1)}D^{(2)}}
       \le\frac{(N+2)(2+\sqrt N)}4 D_i ,
 \end{aligned}
$$
证明了 (1) 末行。

因此[路径上的熵等式 (2)](charge.md#末图和连续路径)对所有 $N\ge2$ 的**同一窗**仍可使用，沿途 $D_t\ge0$。例如末图方差的充分条件是 $\mathbb E\int_0^\zeta D_t^2/q_{t,i_t}\,dt\to0$。这里没有把此积分用初始四点亏损控制，也未断言在一般分量下可任意拆分探针的两根腿。
