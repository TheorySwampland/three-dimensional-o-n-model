# 改变端面方向，把径向混合导数移到两个荷强度上

三维单位球面最近邻铁磁柱取 $N\ge5$，固定 $\beta>0$。端面 $L,R$ 相距 $n$，横截面积 $S\le C_0 n^2$，两端之外可各有任意有限自由延伸，$D=S/n$。用[单侧荷源](../infrared/null.md)的 $T,Z,Y$ 三轴再加正交的 $X_1,X_2$。记 $\zeta=e_T+\mathrm i e_Z$，中间三分之一的每点加 $\mu\zeta$，两原端面加
$$
     t v_L,\qquad s v_R,\quad |v_i|=1,\qquad
     \zeta\cdot v_i=c_i,\qquad v_L\cdot v_R=d .
$$
两个 $v_i$ 取在 $T,X_1,X_2$ 的实张成中。取 $0<c_i\le1/4$，$|d|\le1/2$，故总可以实现。以下复内积均双线性。定义
$$
  x=\log t,\qquad y=\log s,\qquad u=\log c_L,\qquad v=\log c_R,
                       \qquad P=P(x,y,u,v,d)
$$
为对数配分。配分严格正，由给定平面外坐标后 $T,Z$ 角展开可见。

## 主估计

取 $W\gg\log n$，先取 $W\le n$，$\mu=\exp(6W)$，令 $u,v$ 独立均匀取在 $[-2W,-W]$，以下平均符号只表示此抽样。则在 $d=0$ 有
$$
 \boxed{\qquad
       \mathbb E_{u,v}|P_{xy}|
           \ \le\ C\,\frac{S\log(2n)}{W^2}+C D e^{-6W}.
 \qquad}                                                              \tag{1}
$$
对任意 $x,y\in\mathbb R$ 一致。因而在任一边长为 $O(\log n)$ 的对数端场矩形上，取 $W=n^{4/5}$ 即有
$$
         \mathbb E_{u,v}\iint |P_{xy}|\,dx\,dy
                    \le C D n^{-3/5}\log^3(2n)=o(D).                  \tag{2}
$$
同一组 $u,v$ 可用于[四张延伸图](../ising-ii/center.md#两面加场和自由端的交比)。更大范围的 $W$ 只需[中段截面估计](../infrared/slice.md)及[横核估计](../infrared/null.md#单侧转动)仍然适用。

## Gram 变量

记三种源向量为 $U_L=t v_L,U_R=s v_R,U_B=\mu\zeta$。配分只依赖它们的双线性 Gram 矩阵，其非常数读数恰是
$$
             t^2,\quad s^2,\quad tsd,\quad t\mu c_L,\quad s\mu c_R.
$$
事实上展开全部边和源，各点偶阶球面矩由所有配对以相同正系数给出。闭迹求和得 $N$，开迹沿迹收缩成两端源向量的内积。所有 Gram 变量的系数非负，在紧集上各阶导数都可逐项计算。绝对值可由所有向量取足够大的同向实向量时的配分控制。于是允许对向量作复变分，并在 $d=0$ 有
$$
                        P_{dd}\ge -P_d^2 .                           \tag{3}
$$
令 $K_{ij}=\langle Y_iY_j\rangle$，则
$$
       0\le P_d=ts\sum_{i\in L,j\in R}K_{ij}
           \le C D/(\mu^2 c_L c_R)\le C D e^{-8W}.                   \tag{4}
$$
等号对 $v_L,v_R$ 分别加 $a e_Y,b e_Y$ 取混合导数，两个平方模均无一阶变化。上界用[单侧转动 (6)](../infrared/null.md#单侧转动)，负荷源分别为 $tc_L/2,sc_R/2$，过渡带居中、宽度与 $n$ 同阶。其余实轴场可以不同。

## 两端的复切向量

置 $w_i=\zeta/c_i-v_i$。则
$$
      w_i\cdot v_i=0,\qquad w_i^2=-1,\qquad w_i\cdot\zeta=-c_i .
$$
两向量 $w_i\pm v_i$ 都在[协方差锥](../infrared/probe.md#任意两点的上界)中。确实 $w_i+v_i=\zeta/c_i$。将 $v_i=c_i e_T+\xi_i$ 代入，
$$
      w_i-v_i=(1/c_i-c_i)\zeta-c_i\bar\zeta-2\xi_i,\qquad
             |\xi_i|^2=(1/c_i-c_i)c_i .
$$
写 $C(a,b)$ 为 $t a\cdot\sum_L s_i$ 和 $s b\cdot\sum_R s_i$ 的双线性协方差。给 $C(w_L\pm v_L,w_R\pm v_R)\le0$ 取四种符号，得
$$
            |P_{xy}|=|C(v_L,v_R)|\le-C(w_L,w_R).
$$
这是在完整积分上的符号，不是在给定圆周半径后对协方差取平均。

令 $a=c_R/c_L,b=c_L/c_R$。在 $d=0$，对 $v_L,v_R$ 分别沿 $w_L,w_R$ 作线性变化，两个模的一阶变化为零，$u,v$ 各有一阶变化 $-1$，$d$ 的一阶变化为 $a,b$，混合变化为 $w_L\cdot w_R=-a-b$。故
$$
  |P_{xy}|\le -P_{uv}+bP_{ud}+aP_{vd}-P_{dd}+(a+b)P_d .                \tag{5}
$$
特别 $bP_{ud}+aP_{vd}+(a+b)P_d=\partial_u(bP_d)+\partial_v(aP_d)$。对方形平均，由 (3)、(4) 及 $a,b\le e^W$，这些边界项和 $-P_{dd}$ 的总上界至多 $C D e^{-6W}$。对 $-P_{uv}$ 积分只剩四角交替和。由[同时删缝](../infrared/slice.md#收回穿面箭头)可在同一截面删边，各个角的代价至多 $C S\log(2n)$。删边后左、右部分配分分别只依赖本侧向量的模与对 $\zeta$ 的投影，故交替和为零。除以 $W^2$，即得 (1)。

## 到零端场尚缺的部分

固定有限图时，任一端场趋无穷可用[角点相消](charge.md#加中段源的代价与零端场相消)。但 (2) 没有把任意小端场换成零。即使 $t=n^{-k}$，固定 $k>0$，Gram 变量 $t\mu c_L$ 仍至少为 $n^{-k}e^{4W}$。在零端场时它严格为零。直接将两对数区间都扩到长度 $O(W)$，(1) 只给 $O(S\log n)$，尚大于精确中心所需的 $o(D\log n)$。因此不能在 (2) 后照搬[无复源端场的截断](../ising-ii/center.md#两面加场和自由端的交比)。
