# 可见磁根的二次和与内窗

**研究推导，待复核。** 在[共同整个函数](divisor.md#初始极限)的三维最近邻零场、偶周期磁化率端点的周期极限、固定有限 $N\ge3$、W 和宽二荷纪录上，按主窗四阶亏损的四次根取极点单位。下文所有标量窗都放在时间色，$a=\mathbf1$ 表示闭盒 $D$ 上的常数一。用 $G$ 表示同一单位的**二点**极限核，即按主特征值定标的单色磁核。先取格距极限，再让内窗任意缩小。

## 结论

令 $\mathscr H$ 为[所有报告锥的凸包](hull.md#凸管)，沿实方向 $f$ 取 $\Phi(zf)$ 的非零根 $\lambda$，两种符号均按重数计。在 $f\in\mathscr H$ 记
$$
          H(f)=\sum_\lambda \lambda^{-2},\qquad
          V(f)=\sum_\lambda \lambda^{-4} .
$$
$V$ 是[可见四阶式](visible.md#结论)，$H$ 允许无穷大。这里的二次和不含格点磁方差中随格距逃走的根。若
$$
                              H(a)<\infty,                           \tag{1}
$$
则 $H$ 在此锥上是连续二次型的限制。对任意一列非负连续内窗 $b$，支撑都在给定的内紧集上，假设
$$
                \|G b\|_\infty\le C,\qquad
                  q=\int b\to0 .
$$
则
$$
     \boxed{\qquad
              H(b)=o(q),\qquad V(b)=o(q^2).
           \qquad}                                                   \tag{2}
$$
这里 $b$ 可在锥的边界，仍按实际沿线根表计算。没有假设内窗的总四阶式为 $O(q^2)$。结论无条件包括所有可见根都消失的情形。

例如 $b$ 为半径 $r$ 的非负光滑体窗除以 $p_r=\int_{|y|\le r}G(y)\,dy$，窗形固定非零。则 $q\asymp r^3/p_r\to0$，$G(b,b)\asymp q$。若小窗 $C_4(b;b)/q^2$ 有正下界，(1) 意味着这份小窗亏损渐近全部来自[无穷远余项](residue.md#两种情形)。反过来，若可见根在这份单位有不消失的贡献，**大窗的可见倒根必不平方可和**。

## 二次型与整个乘积

由[沿一条直线的矩阵表示](visible.md#一条实直线上的矩阵)，每条经过 $a$ 的实方向平面 $x a+y f$ 上可用同一个对角 $W$ 及该平面的有界自伴 $B$，使沿线根倒数取负后的非零表等于 $W(xI+yB)$ 的特征值表，$x a+y f\in\mathscr H$。为避免使用无穷阵的谱迹恒等式，也可直接使用该文的有限左上块收敛。$W$ 的非零对角元是 $a$ 上的根倒数取负，因而按 (1) 平方可和。将[四次和的尾估计](visible.md#四阶迹不再丢质量)中的四次幂改成二次幂，得有限块按模降序的特征值 $\alpha_j$ 满足
$$
           |\alpha_j|^2\le
                 \frac{C\|xI+yB\|^2}{j^2}
                    \sum_{i\le j}i\,|W_{ii}|^2 .
$$
上界可和，故 $H(x a+y f)=\operatorname{tr}(W(xI+yB))^2$，此处取的是算子平方的迹。平面基点可换为原未来锥中任意严格窗，因为其二次和已经有限。相同的[逐直线插值](visible.md#同一张量)给 $H$ 是连续二次型。在 $a$ 的一致小球上有界可由矩阵表示中的统一 $\|B\|$ 得到。

仍用 $H$ 表这个二次型。由[每枚实根的运动](hull.md#每枚实根的运动)，在 $\mathscr H$ 中，
$$
       \tfrac12\partial_h H(f)=
                       \sum_{\lambda}\lambda^{-2} r_\lambda(h)\ge0
                      \qquad(h\in\overline{\mathscr H}).            \tag{3}
$$
$r_\lambda$ 是[一枚根的归一响应](residue.md#多重根的梯度)。按根运动的局部指数界可逐项求导，边界 $h$ 由线性逼近。得 $H$ 在闭锥上按锥次序非减。若 $f$ 只在边界，$f+\epsilon a$ 的第 $j$ 大正根倒数随 $\epsilon\downarrow0$ 非增，限值按紧集收敛就是 $f$ 的相应倒根，不足补零。于是平方和由支配收敛也等于 $H(f)$。四次和同理。

写 $E(f)=C_4(f;f)-V(f)$。由[四阶余量及各高阶](residue.md#只移动一条腿)与偶性，整个函数
$$
       \Xi(f)=\Phi(f)\exp\{E(f)/4-H(f)/2\}
$$
满足
$$
           \Xi(zf)=\prod_{\lambda>0}(1-z^2/\lambda^2)
             \qquad(f\in\overline{\mathscr H}) .                   \tag{4}
$$
只须在原点附近比较各对数系数，再用 (1) 及二次型结论作整个延拓。$E,H$ 用其复多线性延拓，未改变 $\Phi$ 的零集。

## 平移选择与统一复盘

按[单腿势界 (3)](slot.md#一根有号腿的次序)，有一个固定 $c>0$ 使
$$
                a-2c b\in\mathscr H .
$$
对 $b$ 作一小球内的任意平移，仍可取同一 $c$。$H(b)$ 在这些平移下不变，因为 $\Phi(zb)$ 对共同平移不变。任取 $\epsilon>0$，在 $a$ 的全部根中取有限多群，使 (3) 在 $f=h=a$ 时群外余和至多 $\epsilon$。令 $L$ 为 $\partial H(a)$，$L_*$ 为其只保留这些根群的部分。$L,L-L_*$ 均在非负窗上为正，对 $a$ 的值分别为 $2H(a)$ 和至多 $2\epsilon$。因平移平均的 $b$ 在全盒至多 $Cq$，可选同一个平移使
$$
             L(b)\lesssim q,\qquad
                    (L-L_*)(b)\lesssim \epsilon q.                 \tag{5}
$$
以下用这份 $b$。二次型的导数在 $a-c b$ 沿 $b$ 仍非负，故先有
$$
                  0\le H(b)\le L(b)/(2c)\lesssim q .
$$
所以 $H(a+b/\sqrt q)$ 一致有界。由 (4)，
$$
             \Xi(xa+t b/\sqrt q)
$$
在任一固定复参数紧集上一致有界。具体地，当 $x,t$ 同为 $[0,1]$ 中的实数，沿 $x a+t b/\sqrt q$ 的复变量 $z$ 上界为 $\exp(C|z|^2)$。在半径 $\sqrt m$ 上作 Cauchy，再对 $x,t$ 的 $m$ 次齐次项插值，至多多付 $C^m$，足以对全部 $m$ 求和。

## 固定实根群的二次位移

以下一段也适用于任意有同一无零管的整个函数，只要求上述统一复盘，且各固定根的 $r_\lambda(b)=O(q)$。本页后一个条件来自 (3)、(5)。固定 $a$ 的其中一个根 $\lambda$，取不含零和其余根的固定小圆，在其中跟踪
$$
              \Xi(xa+t b)=0
$$
关于 $x$ 的一群根。$|t|\le c_\lambda/\sqrt q$ 时圆周上函数模有统一正底，由上节的复盘和 $t=0$ 时的正底给出。写 $\lambda_j(t)$ 为圆内根，置
$$
        M_l(t)=\sum_j(\lambda_j(t)-\lambda)^l,\qquad l=1,2 .
$$
圆周积分给 $M_l$ 在此盘内全纯，缩小固定比例后 $M_l^{(k)}=O_{\lambda,k}(q^{k/2})$。

对实 $t$，所有根都实，且每一根随 $t$ 不增。确实在任意实 $t_0$ 以对应实零点为中心放大，首个非零齐次项 $P$ 仍有[同一无零管](hull.md#凸管)。$P(u a+b)$ 的根均非正，因 $b\in\overline{\mathscr H}$，先加 $\delta a$ 用开锥，再送 $\delta\downarrow0$。如[实根运动](hull.md#每枚实根的运动)取一次展开，一侧导数均非正。故 $M_1'(t)\le0$，且
$$
   M_1'(0)=-\operatorname{mult}(\lambda) r_\lambda(b)=O_\lambda(q),
           \qquad 0\le M_2(t)\le M_1(t)^2\quad(t\text{ 实}).
$$
取 $t=\pm q^{-1/4}$，在 $M_1'$ 的一次展开中余项为 $O_\lambda(t^2q^{3/2})=O_\lambda(q)$。两种符号都要非正，因此
$$
                M_1''(0)=O_\lambda(q^{5/4}),\qquad
                M_2''(0)=O_\lambda(q^2).                           \tag{6}
$$
第二式用 $M_2(t)\le M_1(t)^2$。第一式的关键是实平移后的根仍单向运动，不需要 $a+t b$ 在这些大负值 $t$ 下属于方向锥。

改跟踪 $\Xi(x(a+s b))=0$ 在同一小圆内的根，令 $H_\lambda(s)$ 为这群根的二次倒数和。记 $\oint$ 含因子 $(2\pi\mathrm i)^{-1}$。圆周分部得
$$
   H_\lambda''(0)=2\oint x^{-1}\partial_b^2\log\Xi(xa)\,dx
           =-2M_1''(0)/\lambda+M_2''(0)/\lambda^2 .
$$
首式用 $\partial_s=x\partial_b$。第二式用
$M_l''(0)=-l\oint(x-\lambda)^{l-1}\partial_b^2\log\Xi(xa)\,dx$；
对数二次导数至多二阶极点，因 $\Xi$ 的最低总次数等于沿 $a$ 的根重数。$H_\lambda$ 同样在 $|s|\le c'_\lambda/\sqrt q$ 有统一有界复盘。因此在任一固定有界区间内，
$$
       H_\lambda'(s)-H_\lambda'(0)=O_\lambda(q^{5/4}).             \tag{7}
$$

## 先保留有限群再放开

在 $a-c b$ 读 (3)。根群外的每项非负。由 (7) 求有限和，
$$
    L(b)-2cH(b)=\partial_b H(a-c b)
             \ge L_*(b)-O_\epsilon(q^{5/4}) .
$$
用 (5) 得 $H(b)\lesssim\epsilon q+O_\epsilon(q^{5/4})$，先送内窗质量趋零再送 $\epsilon\downarrow0$ 即得首式。由 $V(b)\le H(b)^2$ 得 (2) 末式。这里不需要不同平移各自的尾和有同一个逐点上界。

(1) 是额外的谱条件。该论证并未排除不平方可和的可见根，也没有把无穷远的四阶质量换成二次和。
