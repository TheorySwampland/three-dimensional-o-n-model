# 球面热核树的两横轴比较

**研究推导，待复核。** 这里研究[有限图问题 (4)](../longitudinal/variance.md#一个有限图判据)的热核版本。图是一棵任意有限树，顶点放单位 $O(N)$ 自旋和非负同轴场 $h_i X_i$。每条边的权是球面 Laplace 算子热半群 $e^{t\Delta}$ 的核，边长 $t>0$ 可以各不相同。取 $N\ge3$，令 $m=N-1$。对任意 $v_i\ge0$ 和正交横轴 $Y,Z$，有
$$
 \boxed{\quad
 \operatorname{Var}\sum_i v_i(Y_i^2+Z_i^2)
 \le \big[3+2/m+384(m+2)\big]\,
             \operatorname{Var}\sum_i v_i(Y_i^2-Z_i^2).
 \quad}                                                            \tag{1}
$$
没有限制树的深度、顶点数或场强。常数没有优化。本页的边核是把一条边细分为很短的强耦合链后取得的极限。未将结论逆推到给定的单边 $e^{J s_i\cdot s_j}$，也未将树上的递推推广到有圈图。

## 一条边的消息

任取根，把子树向根的方向积分。每个位置的自旋为 $s=(x,p)$，$x=X$，$p$ 为 $m$ 个横向坐标。写 $q=1-x^2$，以下撇号对 $x$ 求导。沿一条边的变量 $t$ 从子端向父端增加。积分下方子树所得配分记 $w(t,x)>0$，包含已经经过的所有顶点场。令
$$
   M=\sum_{\text{下方 }i}v_i p_i p_i^{\mathsf T},\qquad
   E[M\mid s]=f(t,x)I_m+C(t,x)pp^{\mathsf T}.
$$
右侧只在该位置条件于一枚自旋，未把不同位置的条件律混用。汇合时 $w$ 相乘再乘 $e^{h x}$，$f$ 相加，$C$ 相加再加本点权 $v$。起始叶上的 $f=0,\ C=v$。先假设各顶点场严格正，最后由连续性取极限。

写
$$
       l=(\log w)',\quad H=-l',\quad
       \mathcal L=q\partial_x^2+B\partial_x,\quad B=-mx+2ql .
$$
$w$ 满足 $\partial_t w=(q\partial_x^2-mx\partial_x)w$，且
$$
         l>0,\qquad 0\le H\le l/(1+x),\qquad H\le l^2.              \tag{2}
$$
为看后两项，可把各热边换为 $n$ 条耦合 $n/(2t)$ 的球面边，逐边归一。对光滑球面函数，单步平均等于原函数加 $(t/n)\Delta$ 作用的值及 $o(1/n)$。确实，取核中心作北极，缩放 $\sqrt{n/(2t)}$ 后的各切向坐标趋于独立标准高斯，所有固定矩一致有界，远半球有指数尾。用测地正规坐标作 Taylor 展开即可，误差对有界的三阶光滑函数族一致。沿精确热演化作望远镜求和及使用平均算子的上确界收缩性，得所述近似。有限树递推使各固定位置的角配分也一致收敛。

在这些近似图上将全部纵场合为一枚固定外端，把所条件的自旋作为第二外端。[两源角度的代换](../../lee/phase/angle.md#相对转角的零点)适用，因为任意 $N$ 的[双荷源 (2)–(3)](../../continuity/cone-source.md#两个独立荷源及定向作用)给相同的两组次数平衡及半平面稳定逼近。两端夹角余弦为 $x$，得到 $w$ 是常数乘 $\prod_j(1-p_j+p_jx)$ 的极限，$0\le p_j\le1/2$。固定内点附近的导数也收敛。事实上在 $x=1$ 归一后，由 $x=0$ 的正极限得 $\sum p_j$ 一致有界，故有复紧集上的正规族。这样 $l$ 是非负数 $p_j/(1-p_j+p_jx)$ 之和的极限，$H$ 对应平方和，即得 (2)。严格正性也可用 $w'$ 的热方程，它是横向维数多二的标量热方程再减 $m w'$。由叶端正场和汇合规则，有限边段上 $w'$ 在闭区间均严格正。

## 二阶角分量

$w E[M\mid s]$ 逐项按热方程推进。对 $pp^{\mathsf T}$ 用球面 Laplace 算子，得到
$$
 \begin{aligned}
   (\partial_t-\mathcal L) f &=2C,\\
   (\partial_t-\mathcal L) C &=2q'C'+[-2(m+1)+2q'l]C .
 \end{aligned}                                                       \tag{3}
$$
特别地 $mf+qC$ 按 $\mathcal L$ 推进。还成立
$$
       C\ge0,\qquad
       0\le-C'\le\min\{l,\,2/(1+x)\}\, C,\qquad
                         |C'|^2\le4l C^2/q .                       \tag{4}
$$
确实 $w C$ 满足扩散项 $q\partial_x^2-(m+4)x\partial_x$ 加常数势 $-2(m+1)$ 的热方程。故其非负且递增的初值仍非负递增。汇合时 $w C$ 为这些函数乘其它递增正因子之和，另有本点项。于是 $C\ge0,\ C'\ge-l C$。

再对 (3) 第二式取导数。$C'$ 的方程中不含 $C'$ 或其导数的项为 $(-4l+4xH)C\le0$。故保持 $C'\le0$。为得另一侧，令 $D=(1+x)^2 C$。其方程为
$$
    \partial_t D=qD''+(B+2q'-4q/(1+x))D'+V D,\qquad
    V=\frac{6+(2m+2)x}{1+x}-2(m+1)-4l .
$$
有 $V'=(2m-4)/(1+x)^2+4H\ge0$，故保持 $D'\ge0$。这些一维符号比较可直接用带指数因子的首极值法。$x=1$ 的漂移向内，$C'$ 方程在 $x=-1$ 也向内。对 $D'$，左端值恒零，势的上界有限，因为 $m\ge2$，且开区间内 $V'D\ge0$。各符号在汇合时均保留，得到 (4)。

## 沿整棵树计算的导数

记 $E_t$ 为该位置自旋在整树的真实边缘期望。密度比例为
$q^{(m-2)/2} w(t,x) w_{\rm out}(t,x)$，其中外侧从父端反向推进，所以 $l_{\rm out}=(\log w_{\rm out})'\ge0$，且
$$
        \frac{d}{dt} E_t R=E_t[(\partial_t-\mathcal L)R].             \tag{5}
$$
这是两侧热方程及热核对称性。可在原根另加一段通往自由外端的热边，外侧恒为一，不改变原树分布。

令
$$
      U=f',\qquad A_0=l/q,\qquad P=U/A_0,\qquad R=U^2/A_0 .
$$
汇合时 $R$ 至多为各子项之和，因为 $U$ 相加而 $l$ 还多出非负的本点场。叶端 $R=0$。要用的是
$$
       \frac{d}{dt}E_t R\le
             -\frac14 E_t[q U^2]+96 E_t[q C^2].                 \tag{6}
$$
具体计算如下。由
$$
   (\partial_t-\mathcal L)l=q'l'-ml+q'l^2,\qquad
   (\partial_t-\mathcal L)U=q'U'+B'U+2C'
$$
展开商，得到
$$
 \begin{aligned}
 (\partial_t-\mathcal L)R
  ={}& -2qA_0(P')^2-4xA_0 PP'+4PC'\\
     &+R\left[\frac{2-m-(m+2)x^2}{q}
                        -2xl-4qH-\frac{2xH}{l}\right].
 \end{aligned}                                                       \tag{7}
$$
取 $\epsilon=1/4,\ a(x)=3/4+x/2$。用 $-2x l\le a l-\epsilon l$。按 (5) 中真实边缘对 $a lR$ 分部积分，去掉非正的 $-a l_{\rm out}R$，得到
$$
      E_t[a lR]\le E_t\left[
          -2a A_0 PP'
          +\left(-a'+a\frac{H}{l}+(m-4)\frac{ax}{q}\right)R
                                    \right].
$$
端点由 $R=qU^2/l$ 而消失。对 $P'$ 的二次式取最大值，再用
$$
           (a-2x)q H/l-4q^2H\le(a-2x)^2/16
$$
（由 $H\le l^2$）。除 $4PC'-\epsilon lR$ 之外的各项因而在积分中至多为以下系数乘 $R/q$，
$$
   2-m-(m+2)x^2-a'q+(m-4)ax+
               (2x+a)^2/2+(a-2x)^2/16 .
$$
对 $m\ge2$，增加 $m$ 的系数为 $-1-x^2+ax<0$，只需取 $m=2$。这时上式为
$$
        -2x^2-qa'+a^2/2+(a-2x)^2/16
          =(-47+60x-316x^2)/256\le-1/6 .
$$
最后由 (4)，
$$
        4PC'\le R/(6q)+24q^2(C')^2/l\le R/(6q)+96 q C^2 .
$$
代入 (5)、(7)，并用 $l R=q U^2$，即证 (6)。

## 总方差

记 $\mathcal I$ 为在各边沿 $t$ 积分 $E_t$ 后求和，包括根上的自由延长边。把 (6) 沿整树相加，汇合处的符号和自由端 $R\ge0$ 给出
$$
                  \mathcal I(q f'^2)\le384\,\mathcal I(q C^2).
                                                                    \tag{8}
$$
将自由延长边长度送至无穷。最外端的条件均值趋于常数。对 $M$ 的迹和无迹部分 $M^\circ$ 作条件方差分解，得
$$
 \begin{aligned}
 \operatorname{Var}\operatorname{tr}M
       &=2\mathcal I\big(q[m f'+(q C)']^2\big),\\
 E\|M^\circ\|_{\rm HS}^2
       &=2\mathcal I\left(\frac{m-1}{m}q[(q C)']^2
                                      +2(m-1)q C^2\right).
 \end{aligned}                                                       \tag{9}
$$
确实汇合时给定交点自旋，各子树独立，条件方差相加，本点的读数已定。在每段内部，条件均值 $G$ 满足 $\partial_tG=(\Delta+2\nabla\log w\cdot\nabla)G$，对 $G^2$ 用 (5) 的球面式，条件方差的平均值增加率为 $2E_t|\nabla G|^2$。无迹项用 $p/\sqrt q=n\in S^{m-1}$，条件均值是 $q C(nn^{\mathsf T}-I/m)$。括号的 Hilbert–Schmidt 范数平方为 $(m-1)/m$，角向梯度范数平方为 $2(m-1)$。球面度量对角向梯度再乘 $1/q$，正给第二式。

由 (8)、(9) 和平方和估计，
$$
       \operatorname{Var}\operatorname{tr}M
              \le\frac{384 m^2+2m}{m-1}E\|M^\circ\|_{\rm HS}^2 .
$$
按[共同转动](rank.md#只余一个秩亏的横向矩阵)换回两个实坐标即得 (1)。零场点由有限图连续性处理。
