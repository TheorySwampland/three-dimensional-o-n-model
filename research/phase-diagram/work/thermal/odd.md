# 小磁化下的奇次矩、取根占用与方向差

任意 $N\ge3$ 的有限球面铁磁图，实场 $h_i\ge0$ 沿 $T$ 轴。写
$$
   a_i=\mu T_i,\qquad K_{ij}=\mu(Y_iY_j),\qquad \zeta_i=T_i+\mathrm iY_i .
$$
给非负表 $f\not\equiv0$，用下标 $f$ 表示相应的线性组合，令
$$
          M=\mu T_f,\qquad K=K(f,f),\qquad R=K+M^2.
$$
允许不齐次场与重复标号。以下为研究推导，待复核。

## 奇数次的一个小因子

对所有 $k\ge1$ 有绝对常数 $C$ 使
$$
 \boxed{\begin{aligned}
  0\le \mu(T_i T_f^{2k})&\le
        \left(a_i+\frac{M K_{if}}R\right)(Ck R)^k,\\
  0\le \mu(T_f^{2k+1})&\le 2 M(Ck R)^k .
 \end{aligned}}                                                     \tag{1}
$$
这些不等式亦可先在任意固定的支撑上取体极限再撤场。特别，奇次矩相对磁化只剩横向二点尺度与均值平方，不要求三个空轴。

### 单侧源的增量

记
$$
    P(p,q)=\mu\exp(p\cdot\zeta+q\cdot\bar\zeta),\qquad
    r_i(q)=\partial_{p_i}\log P(0,q).
$$
对 $p,q$ 在零处的展开系数全部非负。由[任意分量的两荷源](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)，将实际场计入两类源各 $h_i/2$ 后，已有配分的多项式逼近。对任意 $q\ge0$，
$$
 \begin{aligned}
      P(0,q)&\le e^{a\cdot q},\\
      \partial_{p_{i_1}}\cdots\partial_{p_{i_l}}P(0,q)
             &\le P(0,q)\prod_{n=1}^l r_{i_n}(q),\\
      0\le r_i(q)&\le a_i+2K(i,q).
 \end{aligned}                                                       \tag{2}
$$
前两行用[固定一侧源后的逐次比较](../../../ising-to-o-n/work/dimer-hit/cubic/capacity-wick.md#固定负荷源)。确实，先固定严格正的一侧源，另一侧为有非负系数的实稳定多项式，再平移到当前场，允许对任意列求导，最后取极限。第一行也可由同侧对数 Hessian 逐项非正直接积分。

为证第三行，取逼近中的严格正实际场。$P(-u e_i,t q)$ 在变量 $u,t$ 上有实稳定多项式逼近。具体地，当 $u,t$ 都在上半平面时，计入实际场的正荷源在闭下半平面、负荷源在闭上半平面。整组正荷源乘 $\mathrm i$，整组负荷源乘 $-\mathrm i$，两组实部变为非负，按两类总次数相同，配分不变。用严格开管逼近并按 Hurwitz 取边界。

对每个多项式，令 $r(t)=-\partial_u\log P(-u e_i,tq)|_{u=0}$。它把上半平面映入闭上半平面，因固定 $t$ 后 $u$ 的全部根在闭下半平面。极点只可能是负实数，且 $r(t)$ 在非负实轴非负。于是 $r(t)$ 在非负实轴递增且凹。直接看实有理函数的部分分式即可，每个极点都简单，留数非正，否则沿不同角度靠近极点虚部会变号或为负。无穷处同理，至多有非负斜率的线性项。所以 $r(1)\le r(0)+r'(0)$。取逼近极限，
$$
          r'(0)=K(i,q)+\operatorname{Cov}(T_i,T_q)\le2K(i,q)
$$
由[纵横协方差支配](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)。这证明 (2)，再用连续性允许实际场有零分量。

### 取系数

先用小的正场保证 $a_i,M>0$，写
$$
        c_i=1+\frac{M K_{if}}{a_i R},\qquad
        t=\min\{kM/R,\sqrt{k/R}\},\qquad d=M+tR .
$$
有 $tM\le k$，$d/M\le k+1$，$d\le2\sqrt{kR}$，$d/t\le2R$。把 $T_i T_f^{2k}$ 展成复荷矩的凸组合，按共轭对称可将枚数较少的一侧取成负荷，记其枚数为 $l\le k$。

* 若 $i$ 是正荷，取 $q=tf$，从 (2) 第二行在 $t$ 的展开只留第 $l$ 次，得
  $$
      \mu(\zeta_i\zeta_f^{2k-l}\bar\zeta_f^l)
        \le l!\,t^{-l}e^{tM}(a_i+2tK_{if})(M+2tK)^{2k-l}.
  $$
  其中 $a_i+2tK_{if}\le(1+2k)c_i a_i$。
* 若 $i$ 是负荷，取 $q=t f+u e_i$，$u=tM/(a_i c_i)$，只留 $t^{l-1}u$，得
  $$
     \mu(\bar\zeta_i\zeta_f^{2k+1-l}\bar\zeta_f^{l-1})
        \le (l-1)!\, t^{1-l}u^{-1} e^{2tM}
                       (M+2tK+2u K_{if})^{2k+1-l}.
  $$
  末括号至多 $4d$，分母中的 $u$ 给 $c_i a_i/(tM)$，额外一个 $d/M$ 至多 $k+1$。

两式均至多
$$
   c_i a_i C^k l!\, d^{2k-2l}(d/t)^l
        \le c_i a_i (C' k R)^k .
$$
这证明第一行，零场情况按连续性。按 $f_i$ 求和即得第二行。

## 定向轨迹的取根时间

使用[定向图](return.md)的点时间。对一条轨迹写 $W_\gamma=\sum_j f_j w_j(\gamma)$，对所有无限轨迹合计为 $I_f$，有限有场图中换成开迹。$Q_i$ 为[以 $i$ 处无限轨迹时间取根](palm.md#一条有根轨迹的极限)的律，$Q_f$ 为按权 $a_i f_i/M$ 混合各个 $Q_i$，需要 $M>0$。以 $T_f$ 表示[两空位及圈色给出的实坐标和](return.md#幂零插入)，颜色另取，取根偏置不改颜色的条件律。则有绝对常数 $b,C>0$ 使
$$
  \boxed{\quad
  \mathbb E_{Q_f}\left[
       e^{b T_f^2/R}+ e^{b I_f^2/R}
       +\sum_{\gamma\ \text{有限}}(e^{b W_\gamma^2/R}-1)
                        \right]\le C .
     \quad}                                                         \tag{3}
$$
在 $Q_i$ 下相同的上界乘 $c_i$ 即可。给定图和时间，每条有限圈的颜色及空位差的符号都是独立公平的。故
$$
          \mu(T_i T_f^{2k})
             \ge \mathbb E I_i T_f^{2k}
             \ge \mathbb E I_i\left(I_f^{2k}+
                              \sum_{\gamma\ \text{有限}}W_\gamma^{2k}\right).
$$
确实把所有符号的幂展开，系数非负，用到空位差的项先把绝对值提出。第一行 (1) 除以 $a_i$，或第二行除以 $M$，再按指数级数求和即得 (3)。取足够小的 $b$，因为 $k^k/k!\le e^k$。在取根轴 $i$ 不要求位于 $f$ 的支撑内。

## 与两个相反方向的全变差

设 $\mu_+,\mu_-$ 取两种相反的轴场，撤场纯态同理。由同一图上的取色，实读数 $T_f$ 的两种律可以耦合为 $U_f\pm I_f$，其中 $U_f$ 只计有限圈和空位。于是对任意 $C^1$ 的一元测试 $g$，
$$
       \frac{(\mu_+-\mu_-)g(T_f)}{2M}
             =\mathbb E_{Q_f}g'(U_f+\eta I_f),                      \tag{4}
$$
$\eta$ 另取 $[-1,1]$ 均匀数。由 (3) 或取符号的二次矩，有 $\mathbb E_{Q_f}(U_f+\eta I_f)^2\le CR$。取 $g(x)=\sin(c x/\sqrt R)$，$c>0$ 充分小，由 $\cos x\ge1-x^2/2$ 得
$$
     \boxed{\qquad
        \Pr(I_f>0)\ \ge\ d_{\rm TV}(\mu_+^{(T_i)_{i\in D}},
                                   \mu_-^{(T_i)_{i\in D}})
                   \ge d_{\rm TV}(\mu_+^{T_f},\mu_-^{T_f})\ge c' M/\sqrt R .
       \qquad}                                                       \tag{5}
$$
这里 $D=\operatorname{supp}f$，上标表示所选实坐标的分布。左端的上界只需耦合这些实坐标，不用于其余内部坐标。全变差距离取半个变差范数。反过来在 $M$ 较大时，$\Pr(I_f=0)\le K/M^2$，因为 $I_f$ 是给定图和时间的 $T_f$ 条件均值，而 $\operatorname{Var}(T_f)\le K$。

特别，三维正紧温区内取 $f$ 为边长 $r$ 的立方体指标，$K\le C r^5$ 由[横向红外界](../../../ising-to-o-n/work/continuity/maximal.md)求和。对沿 $T$ 选向的有序纯态，(5) 给出
$$
       \Pr(\text{无限轨迹进入该盒})\ge
                   c\min\{1,m\sqrt r\}.
$$
在[临界线性泛函](linear.md)的任一子列极限上，窗 $D$ 内任意非负 $f\not\equiv0$ 还给
$$
     \|L_T\|_D\ge c\frac{\sum_i f_i}{\sqrt{K(f,f)}} .
$$
先保持 $D,f$ 固定，用 (5) 的同一个正弦测试再取极限即可。因而立方盒上有 $c\sqrt r$ 下界。此前的[方向反射](tangent.md)给上界 $C r^2$，两者之间仍有空隙。这里没有把 $L_T$ 延拓成全格上的有界带符号测度。
